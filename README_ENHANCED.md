# 🌤️ Enhanced Weather Scraper Project

A modern, responsive weather application with accurate data and beautiful UI, built with Python Flask and Tailwind CSS.

## ✨ Key Features

### 🎯 **Accurate Weather Data**
- **OpenWeatherMap API Integration** for reliable weather information
- **Fallback to wttr.in** for maximum reliability
- **Smart Location Resolution** for Indian cities, villages, and pincodes
- **3-Day Forecast** with detailed hourly data

### 🎨 **Modern Web Interface**
- **Tailwind CSS** for beautiful, responsive design
- **Gradient Backgrounds** and glassmorphism effects
- **Mobile-First Design** that works on all devices
- **Interactive Elements** with smooth animations
- **Dark/Light Theme** support

### 🚀 **Enhanced Functionality**
- **Real-time Weather Data** with current conditions
- **Historical Data** (3 days forecast)
- **PDF Report Generation** for offline viewing
- **API Endpoints** for programmatic access
- **Error Handling** with graceful fallbacks

## 🛠️ Technology Stack

- **Backend**: Python Flask
- **Frontend**: HTML5, Tailwind CSS, JavaScript
- **Weather API**: OpenWeatherMap + wttr.in fallback
- **Icons**: Font Awesome
- **PDF Generation**: FPDF2
- **Data Storage**: JSON, CSV

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- Virtual environment
- Internet connection

### Installation
```bash
# Clone or download the project
cd weather_scraper_project

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Running the Application

#### 1. Web Interface (Recommended)
```bash
python3 app.py
```
Then open: `http://localhost:5000`

#### 2. Command Line Interface
```bash
python3 main.py --city "Hassan"
python3 main.py --city "570001"
python3 main.py --city "Bangalore"
```

#### 3. API Endpoints
```bash
# Get weather data as JSON
curl http://localhost:5000/api/weather/Hassan
curl http://localhost:5000/api/weather/570001
```

## 🎨 Web Interface Features

### 🏠 **Home Page**
- **Modern Search Interface** with gradient backgrounds
- **Quick Search Buttons** for popular cities
- **Loading Animations** for better UX
- **Responsive Design** for all screen sizes

### 📊 **Weather Report Page**
- **Current Conditions** with large temperature display
- **Weather Details Grid** (Humidity, Wind, Pressure, Visibility)
- **3-Day Forecast** with daily summaries
- **Sun Information** (Sunrise, Sunset, Cloud Cover)
- **Data Quality Indicators**
- **PDF Download** functionality

### 🎯 **Smart Features**
- **Auto-complete** for city names
- **Pincode Support** (6-digit Indian pincodes)
- **Error Handling** with user-friendly messages
- **Fallback Data Sources** for maximum reliability

## 🔧 Configuration

### OpenWeatherMap API (Optional)
For enhanced accuracy, get a free API key:

1. Sign up at [OpenWeatherMap](https://openweathermap.org/api)
2. Get your free API key
3. Set environment variable:
   ```bash
   export OPENWEATHER_API_KEY="your_api_key_here"
   ```

**Note**: The app works without an API key using fallback sources.

## 📱 Responsive Design

The web interface is fully responsive and optimized for:
- **Desktop** (1200px+)
- **Tablet** (768px - 1199px)
- **Mobile** (320px - 767px)

### Mobile Features
- Touch-friendly buttons
- Swipe gestures
- Optimized layouts
- Fast loading

## 🌍 Location Support

### Indian Cities (50+ mapped)
- Major cities: Bangalore, Delhi, Mumbai, Chennai, Hyderabad
- State capitals: Mysore, Hassan, Hubli, Mangalore
- Small towns: Chikmagalur, Sakleshpur, Madikeri
- Villages: Various Karnataka villages

### Pincode Support
- 6-digit Indian pincodes
- Automatic location resolution
- Fallback to nearest city

### International Support
- Any global location
- Smart geocoding
- Automatic country detection

## 📊 Data Structure

### Current Weather
```json
{
  "location": "Hassan, Karnataka, India",
  "current_conditions": {
    "temperature_c": 20.0,
    "feels_like_c": 20.0,
    "humidity": 98,
    "pressure": 1010,
    "visibility": 5.0,
    "wind_speed_kmph": 11.0,
    "wind_direction": "WSW",
    "weather_description": "Heavy rain",
    "sunrise": "06:00",
    "sunset": "18:00"
  }
}
```

### 3-Day Forecast
```json
{
  "forecast": [
    {
      "date": "2025-09-17",
      "day": "Today",
      "max_temp_c": 26.0,
      "min_temp_c": 19.0,
      "avg_temp_c": 22.0,
      "weather_description": "Overcast",
      "sun_hours": 10.0,
      "uv_index": 3
    }
  ]
}
```

## 🧪 Testing

### Test Different Locations
```bash
# Test major cities
python3 main.py --city "Bangalore"
python3 main.py --city "Delhi"
python3 main.py --city "Mumbai"

# Test pincodes
python3 main.py --city "560001"  # Bangalore
python3 main.py --city "110001"  # Delhi
python3 main.py --city "400001"  # Mumbai

# Test small towns
python3 main.py --city "Chikmagalur"
python3 main.py --city "Sakleshpur"
python3 main.py --city "Hubli"
```

### Web Interface Testing
1. Open `http://localhost:5000`
2. Try different cities and pincodes
3. Test responsive design on different screen sizes
4. Download PDF reports

## 📁 Project Structure

```
weather_scraper_project/
├── app.py                 # Flask web application
├── main.py               # CLI interface
├── weather_api.py        # Enhanced weather API
├── improved_weather.py   # Legacy weather fetcher
├── templates/
│   ├── index.html        # Home page (Tailwind CSS)
│   └── report.html       # Weather report page
├── static/
│   └── reports/          # Generated PDF reports
├── out/                  # JSON data and CSV logs
├── config_example.py     # API configuration
└── requirements.txt      # Python dependencies
```

## 🚀 Deployment

### Local Development
```bash
python3 app.py
```

### Production (using Gunicorn)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Docker (Optional)
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["python3", "app.py"]
```

## 🔄 API Integration

### Weather Data Endpoint
```bash
GET /api/weather/<location>
```

Example:
```bash
curl http://localhost:5000/api/weather/Hassan
```

### Response Format
```json
{
  "location": "Hassan, Karnataka, India",
  "current_conditions": { ... },
  "forecast": [ ... ],
  "source": "OpenWeatherMap",
  "data_quality": "high"
}
```

## 🎯 Improvements Made

### ✅ **Weather Data Accuracy**
- OpenWeatherMap API integration
- Smart fallback mechanisms
- Better location resolution
- Enhanced error handling

### ✅ **Modern Web Interface**
- Tailwind CSS for beautiful design
- Responsive mobile-first layout
- Interactive animations
- Glassmorphism effects

### ✅ **Enhanced User Experience**
- Quick search buttons
- Loading indicators
- Error messages
- PDF download functionality

### ✅ **Better Performance**
- Optimized API calls
- Caching mechanisms
- Fast loading times
- Mobile optimization

## 🐛 Troubleshooting

### Common Issues
1. **API Key Issues**: App works without API key using fallback
2. **Location Not Found**: Try different city names or pincodes
3. **Network Errors**: Check internet connection
4. **Port Already in Use**: Change port in app.py

### Error Messages
- `Weather data unavailable`: Location not found or network issue
- `API rate limit exceeded`: Too many requests (use fallback)
- `Invalid API key`: Check your OpenWeatherMap API key

## 📈 Future Enhancements

- [ ] Weather alerts and warnings
- [ ] Air quality data
- [ ] Historical weather charts
- [ ] Weather maps integration
- [ ] Push notifications
- [ ] Multi-language support
- [ ] Weather widgets
- [ ] Social sharing features

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- OpenWeatherMap for weather data
- Tailwind CSS for beautiful styling
- Font Awesome for icons
- Flask community for the framework

---

**🎉 Enjoy your enhanced weather scraper with accurate data and beautiful UI!**
