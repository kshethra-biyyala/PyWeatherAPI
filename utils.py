"""
1.Validates city names.
2.Formats weather information.
3.Displays weather reports.
4.Saves weather history.
5.Provides helper functions for the application.
"""

import os
from datetime import datetime
from config import HISTORY_FILE


# Display Functions

def print_separator():
    #Prints a separator line.  
    print("-" * 45)


def print_heading(title):
    #Prints a formatted heading.

    print()
    #print_separator()
    print(title.center(45))
    print_separator()



# Validation Functions


def validate_city_name(city):
    """
    Validates the city name entered by the user.
    Allows Letters, Spaces, Hyphens, Commas
    Example:
        Jabalpur
        Jabalpur,MP
        Jabalpur,MP,IN      
    """

    city = city.strip()

    if city == "":
        return False

    for character in city:

        if (
            not character.isalpha()
            and not character.isspace()
            and character not in "-,"
        ):
            return False

    return True


# Formatting Functions

def format_temperature(temperature, units="metric"):
    #Returns the formatted temperature.

    if units == "metric":
        symbol = "°C"
    else:
        symbol = "°F"

    return f"{temperature}{symbol}"


def print_weather(weather_data, units="metric"):
    #Displays the weather report.
    
    print_heading(f"Weather Report : {weather_data['city']}, {weather_data['country']}")
    
    print(f"Condition      : {weather_data['description'].title()}")
    
    print(
        f"Temperature    : "
        f"{format_temperature(weather_data['temperature'], units)}"
    )
    
    print(
        f"Feels Like     : "
        f"{format_temperature(weather_data['feels_like'], units)}"
    )
   
    
    print(f"Humidity       : {weather_data['humidity']}%")
    
    print(f"Pressure       : {weather_data['pressure']} hPa")
    
    print(f"Wind Speed     : {weather_data['wind_speed']} m/s")
    
    print(
        f"Report Time    : "
        f"{datetime.now().strftime('%d-%m-%Y %I:%M:%S %p')}"
    )

    print_separator()



def save_to_history(weather_data, units="metric"):
    #Saves every successful search to the history file.

    history_folder = os.path.dirname(HISTORY_FILE)

    if history_folder and not os.path.exists(history_folder):

        os.makedirs(history_folder)

    current_time = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

    history = (
        f"[{current_time}] "

        f"{weather_data['city']}, "
        
        f"{weather_data['country']} | "
        
        f"{weather_data['description'].title()} | "
        
        f"{format_temperature(weather_data['temperature'], units)} | "
        
        f"Feels Like: "
        
        f"{format_temperature(weather_data['feels_like'], units)}"
        
        "\n"
    )

    with open(
        HISTORY_FILE,
        "a",
        encoding="utf-8"
    ) as history_file:

        history_file.write(history)

# Summary


def print_summary(weather_data):  
    #Displays a summary after every successful weather search.

    print()
    print("SEARCH SUMMARY".center(45))
    print_separator()

    print(f"City            : {weather_data['city']}")
    print(f"Country         : {weather_data['country']}")
    print(f"Condition       : {weather_data['description'].title()}")
    print("Status          : Success")
    print_separator()