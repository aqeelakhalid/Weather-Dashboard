# Weather Dashboard

A lightweight Python command-line application that fetches current weather information for a city using the [wttr.in](https://wttr.in/) JSON endpoint.

## Features

- Accepts a city name from the command line.
- Retrieves current weather data from wttr.in.
- Displays:
  - Temperature (°C)
  - Feels-like temperature (°C)
  - Humidity (%)
  - Weather condition
- Handles unsuccessful HTTP responses.
- Handles request/network exceptions.
- Validates that the city input is not empty.

## Technologies

- Python 3
- Requests
- HTTP / JSON
- wttr.in weather service

## Requirements

- Python 3.8 or later
- Internet connection

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/aqeelakhalid/Weather-Dashboard.git
   cd Weather-Dashboard
   ```

2. Install the dependency:

   ```bash
   pip install requests
   ```

## Run the application

Run the Python file (use the actual filename in your repository):

```bash
python weather_dashboard.py
```

Enter a city name when prompted, for example:

```text
Enter city name: London
```

## Example output

Output values depend on the city and current weather at the time of the request.

```text
===================================
        WEATHER DASHBOARD
===================================
City          : London
Temperature   : 18°C
Feels Like    : 17°C
Humidity      : 72%
Condition     : Partly cloudy
===================================
```

## Error handling

- If the API responds with a non-200 status code, the application displays an unable-to-fetch message.
- If a request/network error occurs, the application displays a network error message.
- If the user submits an empty city name, the application asks for a city name.

## Project structure

```text
Weather-Dashboard/
├── weather_dashboard.py
└── README.md
```

## Limitations

This is a terminal-based application, not a web dashboard. It currently displays current conditions only and does not include a graphical interface, forecast view, unit selector, or saved search history.

## Author

Aqeela Khalid

GitHub: https://github.com/aqeelakhalid

## License

No license is specified in the provided project source. Add a license file if you intend to publish reuse permissions.
