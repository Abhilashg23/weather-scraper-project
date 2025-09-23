import requests
import json
from datetime import datetime, timedelta
from typing import Dict, List, Optional

class ImprovedWeatherFetcher:
    """
    Improved weather fetcher that handles Indian cities better and provides historical data.
    """
    
    def __init__(self):
        self.base_url = "https://wttr.in"
        # Common Indian city mappings for better location resolution
        self.indian_cities = {
            "hassan": "Hassan,Karnataka,India",
            "mysore": "Mysore,Karnataka,India", 
            "bangalore": "Bangalore,Karnataka,India",
            "bengaluru": "Bangalore,Karnataka,India",
            "delhi": "Delhi,India",
            "mumbai": "Mumbai,Maharashtra,India",
            "kolkata": "Kolkata,West Bengal,India",
            "chennai": "Chennai,Tamil Nadu,India",
            "hyderabad": "Hyderabad,Telangana,India",
            "pune": "Pune,Maharashtra,India",
            "ahmedabad": "Ahmedabad,Gujarat,India",
            "jaipur": "Jaipur,Rajasthan,India",
            "lucknow": "Lucknow,Uttar Pradesh,India",
            "kanpur": "Kanpur,Uttar Pradesh,India",
            "nagpur": "Nagpur,Maharashtra,India",
            "indore": "Indore,Madhya Pradesh,India",
            "thane": "Thane,Maharashtra,India",
            "bhopal": "Bhopal,Madhya Pradesh,India",
            "visakhapatnam": "Visakhapatnam,Andhra Pradesh,India",
            "pimpri": "Pimpri,Maharashtra,India",
            "patna": "Patna,Bihar,India",
            "vadodara": "Vadodara,Gujarat,India",
            "ludhiana": "Ludhiana,Punjab,India",
            "agra": "Agra,Uttar Pradesh,India",
            "nashik": "Nashik,Maharashtra,India",
            "faridabad": "Faridabad,Haryana,India",
            "meerut": "Meerut,Uttar Pradesh,India",
            "rajkot": "Rajkot,Gujarat,India",
            "kalyan": "Kalyan,Maharashtra,India",
            "vasai": "Vasai,Maharashtra,India",
            "varanasi": "Varanasi,Uttar Pradesh,India",
            "srinagar": "Srinagar,Jammu and Kashmir,India",
            "aurangabad": "Aurangabad,Maharashtra,India",
            "noida": "Noida,Uttar Pradesh,India",
            "solapur": "Solapur,Maharashtra,India",
            "vijayawada": "Vijayawada,Andhra Pradesh,India",
            "kolhapur": "Kolhapur,Maharashtra,India",
            "amritsar": "Amritsar,Punjab,India",
            "navi mumbai": "Navi Mumbai,Maharashtra,India",
            "allahabad": "Allahabad,Uttar Pradesh,India",
            "ranchi": "Ranchi,Jharkhand,India",
            "howrah": "Howrah,West Bengal,India",
            "coimbatore": "Coimbatore,Tamil Nadu,India",
            "raipur": "Raipur,Chhattisgarh,India",
            "gwalior": "Gwalior,Madhya Pradesh,India",
            "jabalpur": "Jabalpur,Madhya Pradesh,India",
            "chandigarh": "Chandigarh,India",
            "tiruchirapalli": "Tiruchirapalli,Tamil Nadu,India",
            "mysuru": "Mysore,Karnataka,India",
            "hubli": "Hubli,Karnataka,India",
            "hubballi": "Hubli,Karnataka,India",
            "mangalore": "Mangalore,Karnataka,India",
            "mangaluru": "Mangalore,Karnataka,India",
            "belgaum": "Belgaum,Karnataka,India",
            "belagavi": "Belgaum,Karnataka,India",
            "gulbarga": "Gulbarga,Karnataka,India",
            "kalaburagi": "Gulbarga,Karnataka,India",
            "davangere": "Davangere,Karnataka,India",
            "bellary": "Bellary,Karnataka,India",
            "ballari": "Bellary,Karnataka,India",
            "bijapur": "Bijapur,Karnataka,India",
            "vijayapura": "Bijapur,Karnataka,India",
            "shimoga": "Shimoga,Karnataka,India",
            "shivamogga": "Shimoga,Karnataka,India",
            "tumkur": "Tumkur,Karnataka,India",
            "tumakuru": "Tumkur,Karnataka,India",
            "raichur": "Raichur,Karnataka,India",
            "bidar": "Bidar,Karnataka,India",
            "hospet": "Hospet,Karnataka,India",
            "gadag": "Gadag,Karnataka,India",
            "bagalkot": "Bagalkot,Karnataka,India",
            "karwar": "Karwar,Karnataka,India",
            "udupi": "Udupi,Karnataka,India",
            "chitradurga": "Chitradurga,Karnataka,India",
            "kolar": "Kolar,Karnataka,India",
            "mandya": "Mandya,Karnataka,India",
            "hassan": "Hassan,Karnataka,India",
            "chikmagalur": "Chikmagalur,Karnataka,India",
            "chikkamagaluru": "Chikmagalur,Karnataka,India",
            "kodagu": "Madikeri,Karnataka,India",
            "madikeri": "Madikeri,Karnataka,India",
            "coorg": "Madikeri,Karnataka,India",
            "chamrajanagar": "Chamrajanagar,Karnataka,India",
            "chamarajanagar": "Chamrajanagar,Karnataka,India",
            "yadgir": "Yadgir,Karnataka,India",
            "kolar": "Kolar,Karnataka,India",
            "chikkaballapur": "Chikkaballapur,Karnataka,India",
            "chikkaballapura": "Chikkaballapur,Karnataka,India",
            "kolar": "Kolar,Karnataka,India",
            "bangarapet": "Bangarapet,Karnataka,India",
            "malur": "Malur,Karnataka,India",
            "mulbagal": "Mulbagal,Karnataka,India",
            "srinivaspur": "Srinivaspur,Karnataka,India",
            "gudibanda": "Gudibanda,Karnataka,India",
            "banglore": "Bangalore,Karnataka,India",
            "bengaluru": "Bangalore,Karnataka,India",
            "bengaluru": "Bangalore,Karnataka,India",
        }
    
    def normalize_location(self, location: str) -> str:
        """
        Normalize location input to improve weather data retrieval.
        Handles pincodes, city names, and common variations.
        """
        location = location.strip().lower()
        
        # If it's a pincode (6 digits), return as is
        if location.isdigit() and len(location) == 6:
            return location
        
        # Check if it's a known Indian city
        if location in self.indian_cities:
            return self.indian_cities[location]
        
        # For other locations, try to add India context if not already present
        if "india" not in location and "in" not in location:
            return f"{location},India"
        
        return location
    
    def fetch_weather_data(self, location: str) -> Dict:
        """
        Fetch comprehensive weather data including current conditions and 3-day forecast.
        """
        normalized_location = self.normalize_location(location)
        
        try:
            # Fetch current weather and 3-day forecast
            url = f"{self.base_url}/{normalized_location}?format=j1"
            response = requests.get(url, timeout=15)
            response.raise_for_status()
            data = response.json()
            
            # Parse current conditions
            current = data.get("current_condition", [{}])[0]
            nearest_area = data.get("nearest_area", [{}])[0]
            
            # Extract location info
            area = nearest_area.get("areaName", [{}])[0].get("value", "")
            region = nearest_area.get("region", [{}])[0].get("value", "")
            country = nearest_area.get("country", [{}])[0].get("value", "")
            
            location_name = f"{area}, {region}, {country}".strip(", ")
            
            # Parse historical and forecast data
            weather_data = data.get("weather", [])
            historical_forecast = []
            
            for i, day_data in enumerate(weather_data):
                day_info = {
                    "date": day_data.get("date"),
                    "day": "Today" if i == 0 else f"Day {i+1}",
                    "max_temp_c": day_data.get("maxtempC"),
                    "min_temp_c": day_data.get("mintempC"),
                    "avg_temp_c": day_data.get("avgtempC"),
                    "max_temp_f": day_data.get("maxtempF"),
                    "min_temp_f": day_data.get("mintempF"),
                    "avg_temp_f": day_data.get("avgtempF"),
                    "sun_hours": day_data.get("sunHour"),
                    "uv_index": day_data.get("uvIndex"),
                    "total_snow_cm": day_data.get("totalSnow_cm"),
                    "hourly_data": []
                }
                
                # Parse hourly data for each day
                hourly = day_data.get("hourly", [])
                for hour_data in hourly:
                    hour_info = {
                        "time": hour_data.get("time"),
                        "temp_c": hour_data.get("tempC"),
                        "temp_f": hour_data.get("tempF"),
                        "weather_desc": hour_data.get("weatherDesc", [{}])[0].get("value", ""),
                        "humidity": hour_data.get("humidity"),
                        "wind_speed_kmph": hour_data.get("windspeedKmph"),
                        "wind_dir": hour_data.get("winddir16Point"),
                        "pressure": hour_data.get("pressure"),
                        "visibility": hour_data.get("visibility"),
                        "cloudcover": hour_data.get("cloudcover"),
                        "feels_like_c": hour_data.get("FeelsLikeC"),
                        "feels_like_f": hour_data.get("FeelsLikeF"),
                        "chance_of_rain": hour_data.get("chanceofrain"),
                        "chance_of_snow": hour_data.get("chanceofsnow"),
                    }
                    day_info["hourly_data"].append(hour_info)
                
                historical_forecast.append(day_info)
            
            # Build comprehensive weather report
            weather_report = {
                "location": location_name,
                "requested_location": location,
                "current_conditions": {
                    "temperature_c": current.get("temp_C"),
                    "feels_like_c": current.get("FeelsLikeC"),
                    "temperature_f": current.get("temp_F"),
                    "feels_like_f": current.get("FeelsLikeF"),
                    "humidity": current.get("humidity"),
                    "wind_speed_kmph": current.get("windspeedKmph"),
                    "wind_direction": current.get("winddir16Point"),
                    "pressure": current.get("pressure"),
                    "visibility": current.get("visibility"),
                    "cloud_cover": current.get("cloudcover"),
                    "weather_description": current.get("weatherDesc", [{}])[0].get("value", ""),
                    "uv_index": current.get("uvIndex"),
                },
                "forecast": historical_forecast,
                "source": "wttr.in",
                "scraped_at_utc": datetime.utcnow().isoformat() + "Z",
                "data_quality": "high" if len(historical_forecast) >= 3 else "partial"
            }
            
            return weather_report
            
        except requests.exceptions.RequestException as e:
            return {
                "location": location,
                "error": f"Network error: {str(e)}",
                "source": "wttr.in",
                "scraped_at_utc": datetime.utcnow().isoformat() + "Z"
            }
        except Exception as e:
            return {
                "location": location,
                "error": f"Parsing error: {str(e)}",
                "source": "wttr.in", 
                "scraped_at_utc": datetime.utcnow().isoformat() + "Z"
            }
    
    def get_weather_summary(self, location: str) -> str:
        """
        Get a formatted weather summary for the location.
        """
        data = self.fetch_weather_data(location)
        
        if "error" in data:
            return f"Weather data unavailable for {location}: {data['error']}"
        
        current = data["current_conditions"]
        forecast = data["forecast"]
        
        summary = f"""
Weather Report: {data['location']}
{'='*50}
Current Conditions:
  Temperature: {current['temperature_c']}°C (feels {current['feels_like_c']}°C)
  Weather: {current['weather_description']}
  Humidity: {current['humidity']}%
  Wind: {current['wind_speed_kmph']} km/h {current['wind_direction']}
  Pressure: {current['pressure']} mb
  Visibility: {current['visibility']} km
  UV Index: {current['uv_index']}

3-Day Forecast:
"""
        
        for day in forecast[:3]:
            summary += f"""
  {day['day']} ({day['date']}):
    High: {day['max_temp_c']}°C / Low: {day['min_temp_c']}°C
    Average: {day['avg_temp_c']}°C
    Sun Hours: {day['sun_hours']}h
    UV Index: {day['uv_index']}
"""
        
        summary += f"\nSource: {data['source']}\nScraped at: {data['scraped_at_utc']}"
        
        return summary

# Convenience function for backward compatibility
def get_weather(location: str) -> Dict:
    """
    Get weather data for a location (backward compatibility function).
    """
    fetcher = ImprovedWeatherFetcher()
    return fetcher.fetch_weather_data(location)

def get_weather_summary(location: str) -> str:
    """
    Get formatted weather summary for a location.
    """
    fetcher = ImprovedWeatherFetcher()
    return fetcher.get_weather_summary(location)
