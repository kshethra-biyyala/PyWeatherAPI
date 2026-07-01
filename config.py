"""
1.Stores project configuration.
2.Stores API details.
3.Stores application settings.
4.Stores file locations.

Replace API_KEY with your own OpenWeatherMap API key.
Get one free at: https://openweathermap.org/api
"""

#REPLACE "YOUR_API_KEY" WITH YOUR OWN OPENWEATHERMAP API KEY BEFORE RUNNING THE APPLICATION
API_KEY = "YOUR_API_KEY"  

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

# Units: "metric" = Celsius , "imperial" = Fahrenheit
UNITS = "metric"

# Default city used when the user presses Enter without typing a city name.
DEFAULT_CITY = "Jabalpur,IN"

LOG_FILE = "logs/api.log"

HISTORY_FILE = "assets/sample_output.txt"
