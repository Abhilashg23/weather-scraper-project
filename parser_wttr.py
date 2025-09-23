def parse_wttr(json_obj: dict) -> dict:
    current = json_obj.get("current_condition", [{}])[0]
    nearest_area = json_obj.get("nearest_area", [{}])[0]
    area = nearest_area.get("areaName", [{}])[0].get("value", "")
    region = nearest_area.get("region", [{}])[0].get("value", "")
    country = nearest_area.get("country", [{}])[0].get("value", "")
    return {
        "location": f"{area}, {region}, {country}",
        "temp_C": current.get("temp_C"),
        "feels_like_C": current.get("FeelsLikeC"),
        "humidity_pct": current.get("humidity"),
        "wind_kph": current.get("windspeedKmph"),
        "wind_dir": current.get("winddir16Point"),
        "description": current.get("weatherDesc", [{}])[0].get("value"),
        "source": "wttr.in"
    }
