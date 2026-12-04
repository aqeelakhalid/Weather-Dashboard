import requests


def get_weather(city):
    url = f"https://wttr.in/{city}?format=j1"

    try:
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()

            current = data["current_condition"][0]

            temperature = current["temp_C"]
            feels_like = current["FeelsLikeC"]
            humidity = current["humidity"]
            description = current["weatherDesc"][0]["value"]

            print("\n===================================")
            print("        WEATHER DASHBOARD")
            print("===================================")
            print(f"City          : {city}")
            print(f"Temperature   : {temperature}°C")
            print(f"Feels Like    : {feels_like}°C")
            print(f"Humidity      : {humidity}%")
            print(f"Condition     : {description}")
            print("===================================")

        else:
            print("Unable to fetch weather data.")

    except requests.exceptions.RequestException:
        print("Network error. Please check your internet connection.")


def main():
    print("===================================")
    print("        WEATHER DASHBOARD")
    print("===================================")

    city = input("Enter city name: ").strip()

    if city:
        get_weather(city)
    else:
        print("City name cannot be empty.")


if __name__ == "__main__":
    main()