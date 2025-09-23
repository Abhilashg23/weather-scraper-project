import requests
import json
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import os

class OpenWeatherMapAPI:
    """
    Enhanced weather API using OpenWeatherMap for more accurate data.
    """
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv('OPENWEATHER_API_KEY', 'demo_key')
        self.base_url = "https://api.openweathermap.org/data/2.5"
        self.geocoding_url = "http://api.openweathermap.org/geo/1.0"
        
        # Indian city mappings for better location resolution
        self.indian_cities = {
            "hassan": "Hassan,Karnataka,IN",
            "mysore": "Mysore,Karnataka,IN", 
            "bangalore": "Bangalore,Karnataka,IN",
            "bengaluru": "Bangalore,Karnataka,IN",
            "delhi": "Delhi,IN",
            "mumbai": "Mumbai,Maharashtra,IN",
            "kolkata": "Kolkata,West Bengal,IN",
            "chennai": "Chennai,Tamil Nadu,IN",
            "hyderabad": "Hyderabad,Telangana,IN",
            "pune": "Pune,Maharashtra,IN",
            "ahmedabad": "Ahmedabad,Gujarat,IN",
            "jaipur": "Jaipur,Rajasthan,IN",
            "lucknow": "Lucknow,Uttar Pradesh,IN",
            "kanpur": "Kanpur,Uttar Pradesh,IN",
            "nagpur": "Nagpur,Maharashtra,IN",
            "indore": "Indore,Madhya Pradesh,IN",
            "thane": "Thane,Maharashtra,IN",
            "bhopal": "Bhopal,Madhya Pradesh,IN",
            "visakhapatnam": "Visakhapatnam,Andhra Pradesh,IN",
            "pimpri": "Pimpri,Maharashtra,IN",
            "patna": "Patna,Bihar,IN",
            "vadodara": "Vadodara,Gujarat,IN",
            "ludhiana": "Ludhiana,Punjab,IN",
            "agra": "Agra,Uttar Pradesh,IN",
            "nashik": "Nashik,Maharashtra,IN",
            "faridabad": "Faridabad,Haryana,IN",
            "meerut": "Meerut,Uttar Pradesh,IN",
            "rajkot": "Rajkot,Gujarat,IN",
            "kalyan": "Kalyan,Maharashtra,IN",
            "vasai": "Vasai,Maharashtra,IN",
            "varanasi": "Varanasi,Uttar Pradesh,IN",
            "srinagar": "Srinagar,Jammu and Kashmir,IN",
            "aurangabad": "Aurangabad,Maharashtra,IN",
            "noida": "Noida,Uttar Pradesh,IN",
            "solapur": "Solapur,Maharashtra,IN",
            "vijayawada": "Vijayawada,Andhra Pradesh,IN",
            "kolhapur": "Kolhapur,Maharashtra,IN",
            "amritsar": "Amritsar,Punjab,IN",
            "navi mumbai": "Navi Mumbai,Maharashtra,IN",
            "allahabad": "Allahabad,Uttar Pradesh,IN",
            "ranchi": "Ranchi,Jharkhand,IN",
            "howrah": "Howrah,West Bengal,IN",
            "coimbatore": "Coimbatore,Tamil Nadu,IN",
            "raipur": "Raipur,Chhattisgarh,IN",
            "gwalior": "Gwalior,Madhya Pradesh,IN",
            "jabalpur": "Jabalpur,Madhya Pradesh,IN",
            "chandigarh": "Chandigarh,IN",
            "tiruchirapalli": "Tiruchirapalli,Tamil Nadu,IN",
            "mysuru": "Mysore,Karnataka,IN",
            "hubli": "Hubli,Karnataka,IN",
            "hubballi": "Hubli,Karnataka,IN",
            "mangalore": "Mangalore,Karnataka,IN",
            "mangaluru": "Mangalore,Karnataka,IN",
            "belgaum": "Belgaum,Karnataka,IN",
            "belagavi": "Belgaum,Karnataka,IN",
            "gulbarga": "Gulbarga,Karnataka,IN",
            "kalaburagi": "Gulbarga,Karnataka,IN",
            "davangere": "Davangere,Karnataka,IN",
            "bellary": "Bellary,Karnataka,IN",
            "ballari": "Bellary,Karnataka,IN",
            "bijapur": "Bijapur,Karnataka,IN",
            "vijayapura": "Bijapur,Karnataka,IN",
            "shimoga": "Shimoga,Karnataka,IN",
            "shivamogga": "Shimoga,Karnataka,IN",
            "tumkur": "Tumkur,Karnataka,IN",
            "tumakuru": "Tumkur,Karnataka,IN",
            "raichur": "Raichur,Karnataka,IN",
            "bidar": "Bidar,Karnataka,IN",
            "hospet": "Hospet,Karnataka,IN",
            "gadag": "Gadag,Karnataka,IN",
            "bagalkot": "Bagalkot,Karnataka,IN",
            "karwar": "Karwar,Karnataka,IN",
            "udupi": "Udupi,Karnataka,IN",
            "chitradurga": "Chitradurga,Karnataka,IN",
            "kolar": "Kolar,Karnataka,IN",
            "mandya": "Mandya,Karnataka,IN",
            "chikmagalur": "Chikmagalur,Karnataka,IN",
            "chikkamagaluru": "Chikmagalur,Karnataka,IN",
            "kodagu": "Madikeri,Karnataka,IN",
            "madikeri": "Madikeri,Karnataka,IN",
            "coorg": "Madikeri,Karnataka,IN",
            "chamrajanagar": "Chamrajanagar,Karnataka,IN",
            "chamarajanagar": "Chamrajanagar,Karnataka,IN",
            "yadgir": "Yadgir,Karnataka,IN",
            "chikkaballapur": "Chikkaballapur,Karnataka,IN",
            "chikkaballapura": "Chikkaballapur,Karnataka,IN",
            "bangarapet": "Bangarapet,Karnataka,IN",
            "malur": "Malur,Karnataka,IN",
            "mulbagal": "Mulbagal,Karnataka,IN",
            "srinivaspur": "Srinivaspur,Karnataka,IN",
            "gudibanda": "Gudibanda,Karnataka,IN",
            "banglore": "Bangalore,Karnataka,IN",
            "sakleshpur": "Sakleshpur,Karnataka,IN",
            # Major Indian cities
            "kochi": "Kochi,Kerala,IN",
            "cochin": "Kochi,Kerala,IN",
            "trivandrum": "Thiruvananthapuram,Kerala,IN",
            "thiruvananthapuram": "Thiruvananthapuram,Kerala,IN",
            "coimbatore": "Coimbatore,Tamil Nadu,IN",
            "madurai": "Madurai,Tamil Nadu,IN",
            "salem": "Salem,Tamil Nadu,IN",
            "tiruchirappalli": "Tiruchirappalli,Tamil Nadu,IN",
            "tirupur": "Tirupur,Tamil Nadu,IN",
            "erode": "Erode,Tamil Nadu,IN",
            "vellore": "Vellore,Tamil Nadu,IN",
            "tirunelveli": "Tirunelveli,Tamil Nadu,IN",
            "thoothukudi": "Thoothukudi,Tamil Nadu,IN",
            "dindigul": "Dindigul,Tamil Nadu,IN",
            "thanjavur": "Thanjavur,Tamil Nadu,IN",
            "karur": "Karur,Tamil Nadu,IN",
            "udupi": "Udupi,Karnataka,IN",
            "mangalore": "Mangalore,Karnataka,IN",
            "mangaluru": "Mangalore,Karnataka,IN",
            "hubli": "Hubli,Karnataka,IN",
            "dharwad": "Dharwad,Karnataka,IN",
            "belgaum": "Belgaum,Karnataka,IN",
            "belagavi": "Belgaum,Karnataka,IN",
            "gulbarga": "Gulbarga,Karnataka,IN",
            "kalaburagi": "Gulbarga,Karnataka,IN",
            "bijapur": "Bijapur,Karnataka,IN",
            "vijayapura": "Bijapur,Karnataka,IN",
            "tumkur": "Tumkur,Karnataka,IN",
            "tumakuru": "Tumkur,Karnataka,IN",
            "raichur": "Raichur,Karnataka,IN",
            "bidar": "Bidar,Karnataka,IN",
            "hospet": "Hospet,Karnataka,IN",
            "gadag": "Gadag,Karnataka,IN",
            "haveri": "Haveri,Karnataka,IN",
            "kolar": "Kolar,Karnataka,IN",
            "mandya": "Mandya,Karnataka,IN",
            "hassan": "Hassan,Karnataka,IN",
            "shimoga": "Shimoga,Karnataka,IN",
            "shivamogga": "Shimoga,Karnataka,IN",
            "udupi": "Udupi,Karnataka,IN",
            "chitradurga": "Chitradurga,Karnataka,IN",
            "kolar": "Kolar,Karnataka,IN",
            "chikkamagaluru": "Chikkamagaluru,Karnataka,IN",
            "chikmagalur": "Chikkamagaluru,Karnataka,IN",
            "bellary": "Bellary,Karnataka,IN",
            "ballari": "Bellary,Karnataka,IN",
            "davangere": "Davangere,Karnataka,IN",
            "bijapur": "Bijapur,Karnataka,IN",
            "bagalkot": "Bagalkot,Karnataka,IN",
            "koppal": "Koppal,Karnataka,IN",
            "raichur": "Raichur,Karnataka,IN",
            "yadgir": "Yadgir,Karnataka,IN",
            "kalaburagi": "Kalaburagi,Karnataka,IN",
            "bidar": "Bidar,Karnataka,IN",
            "vijayapura": "Vijayapura,Karnataka,IN",
            "belagavi": "Belagavi,Karnataka,IN",
            "dharwad": "Dharwad,Karnataka,IN",
            "gadag": "Gadag,Karnataka,IN",
            "haveri": "Haveri,Karnataka,IN",
            "uttara kannada": "Uttara Kannada,Karnataka,IN",
            "karwar": "Karwar,Karnataka,IN",
            "sirsi": "Sirsi,Karnataka,IN",
            "ankola": "Ankola,Karnataka,IN",
            "kumta": "Kumta,Karnataka,IN",
            "honnavar": "Honnavar,Karnataka,IN",
            "bhatkal": "Bhatkal,Karnataka,IN",
            "murdeshwar": "Murdeshwar,Karnataka,IN",
            "gokarna": "Gokarna,Karnataka,IN",
            "kundapur": "Kundapur,Karnataka,IN",
            "brahmavar": "Brahmavar,Karnataka,IN",
            "byndoor": "Byndoor,Karnataka,IN",
            "gangolli": "Gangolli,Karnataka,IN",
            "malpe": "Malpe,Karnataka,IN",
            "kapu": "Kapu,Karnataka,IN",
            "katapadi": "Katapadi,Karnataka,IN",
            "karkala": "Karkala,Karnataka,IN",
            "moodbidri": "Moodbidri,Karnataka,IN",
            "mulki": "Mulki,Karnataka,IN",
            "surathkal": "Surathkal,Karnataka,IN",
            "padubidri": "Padubidri,Karnataka,IN",
            "udupi": "Udupi,Karnataka,IN",
            "manipal": "Manipal,Karnataka,IN",
            "katapadi": "Katapadi,Karnataka,IN",
            "karkala": "Karkala,Karnataka,IN",
            "moodbidri": "Moodbidri,Karnataka,IN",
            "mulki": "Mulki,Karnataka,IN",
            "surathkal": "Surathkal,Karnataka,IN",
            "padubidri": "Padubidri,Karnataka,IN",
            "udupi": "Udupi,Karnataka,IN",
            "manipal": "Manipal,Karnataka,IN",
        }
    
    def normalize_location(self, location: str) -> str:
        """
        Normalize location input for better weather data retrieval.
        """
        location = location.strip().lower()
        
        # Validate input length - reject very short inputs
        if len(location) < 2:
            raise ValueError("Location name must be at least 2 characters long")
        
        # If it's a pincode (6 digits), validate and return
        if location.isdigit() and len(location) == 6:
            pincode = int(location)
            # Basic validation for Indian pincodes (100000-999999)
            if 100000 <= pincode <= 999999:
                return location
            else:
                raise ValueError("Invalid pincode range. Please enter a valid 6-digit Indian pincode.")
        
        # Reject invalid pincode lengths
        if location.isdigit() and len(location) != 6:
            raise ValueError("Pincode must be exactly 6 digits")
        
        # Check if it's a known Indian city
        if location in self.indian_cities:
            return self.indian_cities[location]
        
        # For single character or very short inputs, reject
        if len(location) < 3:
            raise ValueError("Please enter a valid city name or pincode (at least 3 characters)")
        
        # For other locations, try to add India context if not already present
        if "india" not in location and "in" not in location:
            return f"{location},India"
        
        return location
    
    def get_coordinates(self, location: str) -> tuple:
        """
        Get latitude and longitude for a location using geocoding.
        """
        try:
            if self.api_key == 'demo_key':
                # Fallback to wttr.in for demo
                return self._get_coordinates_fallback(location)
            
            url = f"{self.geocoding_url}/direct"
            params = {
                'q': location,
                'limit': 1,
                'appid': self.api_key
            }
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            if data:
                return data[0]['lat'], data[0]['lon']
            else:
                return self._get_coordinates_fallback(location)
                
        except Exception:
            return self._get_coordinates_fallback(location)
    
    def _get_coordinates_fallback(self, location: str) -> tuple:
        """
        Fallback method using wttr.in for coordinates.
        """
        try:
            url = f"https://wttr.in/{location}?format=j1"
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            nearest_area = data.get("nearest_area", [{}])[0]
            lat = nearest_area.get("latitude", "0")
            lon = nearest_area.get("longitude", "0")
            
            return float(lat), float(lon)
        except:
            # Default to Bangalore coordinates
            return 12.9716, 77.5946
    
    def fetch_weather_data(self, location: str) -> Dict:
        """
        Fetch comprehensive weather data using OpenWeatherMap API.
        """
        try:
            normalized_location = self.normalize_location(location)
        except ValueError as e:
            # Return error response for invalid input
            return {
                "error": str(e),
                "location": location,
                "source": "validation",
                "scraped_at_utc": datetime.utcnow().isoformat() + "Z"
            }
        
        try:
            if self.api_key == 'demo_key':
                return self._fetch_weather_fallback(normalized_location)
            
            # Get coordinates
            lat, lon = self.get_coordinates(normalized_location)
            
            # Fetch current weather
            current_url = f"{self.base_url}/weather"
            current_params = {
                'lat': lat,
                'lon': lon,
                'appid': self.api_key,
                'units': 'metric'
            }
            
            current_response = requests.get(current_url, params=current_params, timeout=10)
            current_response.raise_for_status()
            current_data = current_response.json()
            
            # Fetch 5-day forecast
            forecast_url = f"{self.base_url}/forecast"
            forecast_params = {
                'lat': lat,
                'lon': lon,
                'appid': self.api_key,
                'units': 'metric'
            }
            
            forecast_response = requests.get(forecast_url, params=forecast_params, timeout=10)
            forecast_response.raise_for_status()
            forecast_data = forecast_response.json()
            
            # Process current weather with proper type conversion
            current_weather = {
                "temperature_c": float(current_data['main']['temp']),
                "feels_like_c": float(current_data['main']['feels_like']),
                "humidity": int(current_data['main']['humidity']),
                "pressure": int(current_data['main']['pressure']),
                "visibility": float(current_data.get('visibility', 0) / 1000),  # Convert to km
                "wind_speed_kmph": float(current_data['wind']['speed'] * 3.6),  # Convert m/s to km/h
                "wind_direction": self._get_wind_direction(current_data['wind'].get('deg', 0)),
                "weather_description": current_data['weather'][0]['description'].title(),
                "weather_icon": current_data['weather'][0]['icon'],
                "cloud_cover": int(current_data['clouds']['all']),
                "uv_index": 0,  # Not available in free tier
                "sunrise": datetime.fromtimestamp(current_data['sys']['sunrise']).strftime('%H:%M'),
                "sunset": datetime.fromtimestamp(current_data['sys']['sunset']).strftime('%H:%M')
            }
            
            # Process forecast data
            forecast = self._process_forecast_data(forecast_data['list'])
            
            # Build comprehensive weather report
            weather_report = {
                "location": f"{current_data['name']}, {current_data['sys']['country']}",
                "requested_location": location,
                "coordinates": {"lat": lat, "lon": lon},
                "current_conditions": current_weather,
                "forecast": forecast,
                "source": "OpenWeatherMap",
                "scraped_at_utc": datetime.utcnow().isoformat() + "Z",
                "data_quality": "high"
            }
            
            return weather_report
            
        except Exception as e:
            # Fallback to wttr.in if OpenWeatherMap fails
            return self._fetch_weather_fallback(normalized_location)
    
    def _fetch_weather_fallback(self, location: str) -> Dict:
        """
        Fallback to wttr.in API if OpenWeatherMap fails.
        """
        try:
            url = f"https://wttr.in/{location}?format=j1"
            response = requests.get(url, timeout=15)
            response.raise_for_status()
            data = response.json()
            
            # Process wttr.in data (same as before)
            current = data.get("current_condition", [{}])[0]
            nearest_area = data.get("nearest_area", [{}])[0]
            
            area = nearest_area.get("areaName", [{}])[0].get("value", "")
            region = nearest_area.get("region", [{}])[0].get("value", "")
            country = nearest_area.get("country", [{}])[0].get("value", "")
            
            location_name = f"{area}, {region}, {country}".strip(", ")
            
            # Process forecast data
            weather_data = data.get("weather", [])
            forecast = []
            
            for i, day_data in enumerate(weather_data):
                day_info = {
                    "date": day_data.get("date"),
                    "day": "Today" if i == 0 else f"Day {i+1}",
                    "max_temp_c": float(day_data.get("maxtempC", 0)),
                    "min_temp_c": float(day_data.get("mintempC", 0)),
                    "avg_temp_c": float(day_data.get("avgtempC", 0)),
                    "sun_hours": float(day_data.get("sunHour", 0)),
                    "uv_index": int(day_data.get("uvIndex", 0)),
                    "weather_description": day_data.get("hourly", [{}])[0].get("weatherDesc", [{}])[0].get("value", ""),
                    "weather_icon": "01d"  # Default icon
                }
                forecast.append(day_info)
            
            return {
                "location": location_name,
                "requested_location": location,
                "current_conditions": {
                    "temperature_c": float(current.get("temp_C", 0)),
                    "feels_like_c": float(current.get("FeelsLikeC", 0)),
                    "humidity": int(current.get("humidity", 0)),
                    "pressure": int(current.get("pressure", 0)),
                    "visibility": float(current.get("visibility", 0)),
                    "wind_speed_kmph": float(current.get("windspeedKmph", 0)),
                    "wind_direction": current.get("winddir16Point", "N"),
                    "weather_description": current.get("weatherDesc", [{}])[0].get("value", ""),
                    "weather_icon": "01d",
                    "cloud_cover": int(current.get("cloudcover", 0)),
                    "uv_index": int(current.get("uvIndex", 0)),
                    "sunrise": "06:00",
                    "sunset": "18:00"
                },
                "forecast": forecast,
                "source": "wttr.in (fallback)",
                "scraped_at_utc": datetime.utcnow().isoformat() + "Z",
                "data_quality": "medium"
            }
            
        except Exception as e:
            return {
                "location": location,
                "error": f"Failed to fetch weather data: {str(e)}",
                "source": "none",
                "scraped_at_utc": datetime.utcnow().isoformat() + "Z"
            }
    
    def _get_wind_direction(self, degrees: float) -> str:
        """
        Convert wind degrees to direction.
        """
        directions = ["N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE",
                     "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW"]
        index = round(degrees / 22.5) % 16
        return directions[index]
    
    def _process_forecast_data(self, forecast_list: List) -> List:
        """
        Process 5-day forecast data into daily summaries.
        """
        daily_forecasts = {}
        
        for item in forecast_list:
            date = item['dt_txt'].split(' ')[0]
            if date not in daily_forecasts:
                daily_forecasts[date] = {
                    'date': date,
                    'day': self._get_day_name(date),
                    'temps': [],
                    'descriptions': [],
                    'icons': []
                }
            
            daily_forecasts[date]['temps'].append(item['main']['temp'])
            daily_forecasts[date]['descriptions'].append(item['weather'][0]['description'])
            daily_forecasts[date]['icons'].append(item['weather'][0]['icon'])
        
        # Convert to list and calculate daily summaries
        forecast = []
        for i, (date, data) in enumerate(daily_forecasts.items()):
            if i >= 3:  # Limit to 3 days
                break
                
            day_info = {
                'date': date,
                'day': data['day'],
                'max_temp_c': float(round(max(data['temps']), 1)),
                'min_temp_c': float(round(min(data['temps']), 1)),
                'avg_temp_c': float(round(sum(data['temps']) / len(data['temps']), 1)),
                'weather_description': data['descriptions'][0].title(),
                'weather_icon': data['icons'][0],
                'sun_hours': 10.0,  # Default value
                'uv_index': 3  # Default value
            }
            forecast.append(day_info)
        
        return forecast
    
    def _get_day_name(self, date_str: str) -> str:
        """
        Get day name from date string.
        """
        date_obj = datetime.strptime(date_str, '%Y-%m-%d')
        today = datetime.now().date()
        
        if date_obj.date() == today:
            return "Today"
        elif date_obj.date() == today + timedelta(days=1):
            return "Tomorrow"
        else:
            return date_obj.strftime('%A')

# Convenience functions
def get_weather_data(location: str, api_key: str = None) -> Dict:
    """
    Get weather data for a location.
    """
    api = OpenWeatherMapAPI(api_key)
    return api.fetch_weather_data(location)

def get_weather_summary(location: str, api_key: str = None) -> str:
    """
    Get formatted weather summary for a location.
    """
    api = OpenWeatherMapAPI(api_key)
    data = api.fetch_weather_data(location)
    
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
  Sunrise: {current['sunrise']} | Sunset: {current['sunset']}

3-Day Forecast:
"""
    
    for day in forecast[:3]:
        summary += f"""
  {day['day']} ({day['date']}):
    High: {day['max_temp_c']}°C / Low: {day['min_temp_c']}°C
    Average: {day['avg_temp_c']}°C
    Weather: {day['weather_description']}
"""
    
    summary += f"\nSource: {data['source']}\nScraped at: {data['scraped_at_utc']}"
    
    return summary
