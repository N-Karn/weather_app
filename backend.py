import os

import requests

def get_data(place, forcast_days, kind):
    api_key = os.environ.get("OPENWEATHER_API_KEY")
    if not api_key:
        raise RuntimeError("Set the OPENWEATHER_API_KEY environment variable.")
    response = requests.get(
        "https://api.openweathermap.org/data/2.5/forecast",
        params={"q": place, "appid": api_key},
        timeout=10,
    )
    data  = response.json()
    filtered_data = data["list"]
    nr_values = 8 * forcast_days
    filtered_data = filtered_data[:nr_values]
    return filtered_data

if __name__ == "__main__":
    print(get_data(place="Vancouver", forcast_days=4, kind="Temperature"))