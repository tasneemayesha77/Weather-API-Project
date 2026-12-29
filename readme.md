# Weather Information App

## Project Description
This is a simple terminal-based weather application developed using Python. It connects to the Open-Meteo public API to fetch current weather information for Mangaluru and displays the results in the terminal.

## API Used
- **API Name:** Open-Meteo Weather API
- **API Endpoint:** https://api.open-meteo.com/v1/forecast
- **API Key:** Not required.

## Features
- Fetches current weather information.
- Displays temperature.
- Displays feels-like temperature.
- Displays humidity.
- Displays wind speed.
- Displays the latest available update time.

## Technologies Used
- Python
- JSON
- urllib.request
- Open-Meteo API

## How to Run the Application

1. Install Python.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Run the following command:

```bash
python weather_app.py
```

6. The current weather information will be displayed in the terminal.

## API Integration
The API integration code is present in:

`weather_app.py`

The program sends an HTTP request to the Open-Meteo API, receives JSON data, processes the response and displays the required weather information.

## API Key Storage
No API key or `.env` file is required because the Open-Meteo API used in this project does not require authentication for this use case.