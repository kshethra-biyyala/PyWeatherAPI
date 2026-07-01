"""
1.Sends requests to the OpenWeatherMap API.
2.Fetches weather information for a given city.
3.Parses the JSON response.
4.Returns formatted weather data.
5.Handles API and network exceptions.
"""

import requests

from config import BASE_URL, UNITS
"""
During development, I created a 'config_local.py' file containing
my own OpenWeatherMap API key. 
This file is intentionally not uploaded to GitHub to keep the API key private.

If 'config_local.py' is available, the application uses the API key stored in it.
Otherwise, it automatically falls back to the API_KEY defined in 'config.py'.

If you downloaded this project from GitHub, replace "YOUR_API_KEY" in 'config.py'
 with  your own free OpenWeatherMap API key before running the application.
"""
try:
    from config_local import API_KEY
except ImportError:
    from config import API_KEY


from logger import write_log, write_error


class WeatherAPIError(Exception):
   #Custom exception for Weather API errors.
    pass


def get_weather(city):
    """
    Fetch current weather information for the given city.

    Returns:
        Dictionary containing weather information.

    Raises:
        WeatherAPIError
    """

    # API request parameters
    parameters = {
        "q": city,
        "appid": API_KEY,
        "units": UNITS
    }

    try:

        # Send request to API
        response = requests.get(
            BASE_URL,
            params=parameters,
            timeout=10
        )

    except requests.exceptions.ConnectionError:

        write_error("No Internet Connection")
        raise WeatherAPIError("No internet connection.\nPlease check your network and try again.")

    except requests.exceptions.Timeout:

        write_error("Request Timed Out")
        raise WeatherAPIError("The request timed out.\nPlease try again.")

    except requests.exceptions.RequestException as error:

        write_error(str(error))
        raise WeatherAPIError(f"Request failed:\n{error}")

    # Handle API Status Codes
    
    if response.status_code == 401:

        write_error("Invalid API Key")
        raise WeatherAPIError("Invalid API Key.\nPlease check config.py.")

    elif response.status_code == 403:

        write_error("API Access Forbidden")
        raise WeatherAPIError("Access to the Weather API was denied.")

    elif response.status_code == 404:

        write_error(f"City Not Found : {city}")
        raise WeatherAPIError(f"City '{city}' not found.\nPlease check the spelling.")

    elif response.status_code != 200:

        write_error(f"Unexpected Status Code : {response.status_code}")
        raise WeatherAPIError(f"Unexpected Error.\nStatus Code : {response.status_code}")

    
    # JSON Response
    
    try:

        weather_data = response.json()

        formatted_data = {

            "city":weather_data["name"],

            "country":weather_data["sys"]["country"],

            "description":weather_data["weather"][0]["description"],

            "temperature":weather_data["main"]["temp"],

            "feels_like":weather_data["main"]["feels_like"],

            "humidity":weather_data["main"]["humidity"],

            "pressure":weather_data["main"]["pressure"],

            "wind_speed":weather_data["wind"]["speed"]

        }

        write_log(f"Weather data fetched successfully for {city}")

        return formatted_data

    except (KeyError, IndexError, ValueError) as error:

        write_error(f"JSON Parsing Error : {error}")
        raise WeatherAPIError(f"Unable to parse weather data.\n{error}")