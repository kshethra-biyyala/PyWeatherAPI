"""
1.Shows the application menu.
2.Takes user input.
3.Fetches weather information.
4.Displays formatted weather reports.
5.Handles exceptions so the program never crashes.
"""

from config import UNITS, DEFAULT_CITY
from weather_api import get_weather, WeatherAPIError
from logger import write_log, write_error
from utils import validate_city_name,print_weather,save_to_history,print_summary,print_heading


def display_menu():

    print_heading("PYTHON WEATHER API")
    print("1. Search Weather")
    print("2. Exit") 


# Searches weather information for the entered city.

def search_weather():
    
    city = input(
        f"\nEnter City Name "
        f"[Press Enter for {DEFAULT_CITY}] : "
    ).strip()

    if city == "":
        city = DEFAULT_CITY

    if not validate_city_name(city):

        print("\nInvalid city name.")

        print(
            "Example:\n"
            "Jabalpur\n"
            "Jabalpur,MP\n"
            "Jabalpur,MP,IN"
        )

        write_error(f"Invalid City Entered : {city}")

        return

    try:

        print("\nFetching Weather Data...\n")

        weather_data = get_weather(city)

        print_weather(weather_data, UNITS)

        print_summary(weather_data)

        save_to_history(weather_data, UNITS)

        write_log(f"Weather searched successfully : {city}")

    except WeatherAPIError as error:

        print("\nError")
        print("----------------------------------")
        print(error)
        write_error(str(error))

    except Exception as error:

        print("\nUnexpected Error")
        print("----------------------------------")
        print(error)
        write_error(str(error))



def main():
    write_log("Program Started")

    while True:
        display_menu()

        try:
            choice = input(
                "Enter your choice (1-2): "
            ).strip()

            if choice == "1":

                print_heading("SEARCH WEATHER")
                search_weather()

            elif choice == "2":

                print("\nThank you for using PyWeatherAPI.")
                write_log("Program Closed")
                break

            else:
                print("\nInvalid Choice!")
                print("Please enter 1 or 2.")

        except KeyboardInterrupt:

            print("\n\nProgram interrupted by user.")
            write_error("KeyboardInterrupt")
            break

        except Exception as error:

            print("\nUnexpected Error:",error)
            write_error(str(error))

if __name__ == "__main__":
    main()
