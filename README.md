# PyWeatherAPI

## Overview

A Python-based weather application that fetches and displays real-time weather information using the OpenWeatherMap API and the requests module. The application provides an interactive, menu-driven command-line interface with comprehensive exception handling, formatted weather reports, persistent search history, and detailed operation logging.

---

## Features

### 1. Search Weather by City

Searches current weather information for any city around the world. Users can also search using state and country codes for more accurate results.

Examples:

```
Jabalpur
Hyderabad
London
Jaalpur,MP,IN
```

---

### 2. Display Detailed Weather Report

Displays the following weather information in a clean, formatted layout:

- Weather Condition
- Temperature
- Feels Like Temperature
- Humidity
- Atmospheric Pressure
- Wind Speed
- Report Generation Time

---

### 3. City Name Validation

Validates user input before sending a request to the API.

Accepted formats include:

```
Jabalpur
Jabalpur,MP
Jabalpur,MP,IN
New York
```

Invalid characters are automatically rejected to prevent unnecessary API requests.

---

### 4. Weather Search History

Every successful search is automatically saved to:

```
assets/sample_output.txt
```

Each record contains:

- Date & Time
- City
- Country
- Weather Condition
- Temperature
- Feels Like Temperature
- Country code

This allows users to review previous searches even after closing the application.

---

### 5. Logging & Error Handling

Every program event is recorded inside:

```
logs/api.log
```

Examples include:

- Program Started
- Successful Weather Search
- Invalid City Name
- Invalid API Key
- Network Errors
- Program Closed

The application also handles:

- No Internet Connection
- Request Timeout
- Invalid API Key
- Invalid City Name
- Unexpected API Errors
- JSON Parsing Errors

without crashing.

---

## Folder Structure

```text
PyWeatherAPI/
├── main.py                 # Application entry point and menu
├── weather_api.py          # Handles API communication
├── config.py              # API configuration and application settings
├── logger.py              # Logging configuration
├── utils.py               # Helper and formatting functions
├── README.md              # Project documentation
├── requirements.txt       # Required Python packages
├── .gitignore             # Files excluded from Git
├── logs/
│   └── api.log
├── screenshots/
└── assets/
    └── sample_output.txt
```

> The `logs/` and `assets/` folders are automatically created when required. The `screenshots/` folder contains sample program outputs for the GitHub repository.

---

## Requirements

- Python 3.9 or later
- Internet connection
- OpenWeatherMap API Key

---

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/kshethra-biyyala/PyWeatherAPI.git
```

### 2. Navigate to the project folder

```bash
cd PyWeatherAPI
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## API Key Setup

This project uses the OpenWeatherMap Current Weather API.

Open `config.py` and replace:

```python
API_KEY = "YOUR_API_KEY"
```

with your own API key.

You can obtain a free API key from:

https://openweathermap.org/api

### Optional (Developer Setup)

During development, I used a separate `config_local.py` file containing my personal API key.

This file is intentionally excluded from GitHub to keep the API key private.

If `config_local.py` exists, the application automatically uses it. Otherwise, it falls back to the API key defined in `config.py`.

---

## Run the Application

```bash
python main.py
```

---

## Sample Menu Interface

```text

           PYTHON WEATHER API
----------------------------------------------

1. Search Weather

2. Exit

```

---

## Sample Weather Report

```text

        Weather Report : Bhopal, IN
----------------------------------------------

Condition      : Clear Sky

Temperature    : 33°C

Feels Like     : 36°C

Humidity       : 54%

Pressure       : 1003 hPa

Wind Speed     : 2.3 m/s

Report Time    : 30-06-2026 08:35:17 PM

----------------------------------------------

             SEARCH SUMMARY
----------------------------------------------

City           : Bhopal

Country        : IN

Condition      : Clear Sky

Status         : Success

----------------------------------------------
```

---

## Technologies Used

- Python 3
- `requests` module — API communication
- `json` response parsing
- `logging` module — application logs
- `os` module — file handling
- Exception handling — graceful error recovery
- OpenWeatherMap REST API

---

## API Used

OpenWeatherMap Current Weather API

Returns live weather information in JSON format, including:

- Temperature
- Feels Like Temperature
- Humidity
- Pressure
- Wind Speed
- Weather Description

---

## Future Improvements

Possible enhancements for future versions include:

- 5-Day Weather Forecast
- Air Quality Index (AQI)
- Weather Icons
- Favorite Cities
- Current Location Weather
- Weather Alerts
- Temperature Unit Switching (°C / °F)
- Search History Viewer
- Export Search History to CSV

---

## Author

Biyyala Kshethra