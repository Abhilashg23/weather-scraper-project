import requests
from datetime import datetime

def get(url: str) -> requests.Response:
    """
    Simple HTTP GET request function used by source files.
    """
    return requests.get(url, timeout=10)

def fetch_weather(query: str) -> dict:
    """
    Fetch weather information from wttr.in for a given city or pincode.
    Returns a dictionary with standardized fields.
    """
    try:
        url = f"https://wttr.in/{query}?format=j1"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        # Extract weather data
        current = data["current_condition"][0]

        report = {
            "location": query.title(),
            "conditions": current.get("weatherDesc", [{}])[0].get("value", "N/A"),
            "temperature": current.get("temp_C", "N/A") + " °C",
            "humidity": current.get("humidity", "N/A") + " %",
            "wind": current.get("windspeedKmph", "N/A") + " km/h",
            "source": "wttr.in",
            "scraped_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }
        return report

    except Exception as e:
        return {
            "location": query,
            "conditions": "Error fetching weather",
            "temperature": "N/A",
            "humidity": "N/A",
            "wind": "N/A",
            "source": "wttr.in",
            "scraped_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "error": str(e),
        }
