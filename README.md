# 🌤️ Enhanced Weather Scraper

A modern, feature-rich weather application built with Python Flask, featuring beautiful animations, 3-day forecasts, and comprehensive Indian city support.

![Weather Scraper](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)
![OpenWeatherMap](https://img.shields.io/badge/API-OpenWeatherMap-orange.svg)
![Tailwind CSS](https://img.shields.io/badge/Style-Tailwind%20CSS-38B2AC.svg)

## ✨ Features

### 🌟 **Core Features**
- **Real-time Weather Data** - Powered by OpenWeatherMap API
- **3-Day Forecast** - Detailed weather predictions with hourly data
- **Smart Location Resolution** - Supports Indian cities, pincodes, and villages
- **Beautiful Animations** - Smooth, engaging UI with Tailwind CSS
- **PDF Reports** - Download weather data as professional PDF reports
- **Responsive Design** - Works perfectly on desktop and mobile

### 🎨 **UI/UX Features**
- **Modern Glassmorphism Design** - Beautiful frosted glass effects
- **Smooth Animations** - Fade-in, slide-up, bounce, and float effects
- **Interactive Elements** - Hover effects and smooth transitions
- **Gradient Backgrounds** - Stunning visual appeal
- **Mobile Optimized** - Perfect on all screen sizes

### 🗺️ **Location Support**
- **100+ Indian Cities** - Comprehensive database of Indian locations
- **Pincode Support** - 6-digit Indian pincode validation
- **City Name Variations** - Bangalore/Bengaluru, Mysore/Maisuru, etc.
- **Smart Validation** - Input validation with helpful error messages

## 🚀 Quick Start

### **Prerequisites**
- Python 3.8 or higher
- pip (Python package installer)

### **Installation**

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/weather-scraper-project.git
   cd weather-scraper-project
   ```

2. **Create virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up API key (Optional)**
   ```bash
   cp config_example.py config.py
   # Edit config.py and add your OpenWeatherMap API key
   ```

5. **Run the application**
   ```bash
   python3 app.py
   ```

6. **Open in browser**
   ```
   http://localhost:5001
   ```

## 📖 Usage

### **Web Interface**
1. Open **http://localhost:5001** in your browser
2. Enter a city name or pincode (e.g., "Hassan", "570001")
3. Click "Get Weather" to fetch data
4. View detailed weather information with animations
5. Download PDF report if needed

### **Command Line**
```bash
# Get weather for a city
python3 main.py --city "Hassan"

# Get weather for a pincode
python3 main.py --city "570001"

# Get weather for any location
python3 main.py --city "Bangalore"
```

## 🏗️ Project Structure

```
weather_scraper_project/
├── app.py                 # Flask web application
├── main.py               # Command-line interface
├── weather_api.py        # Weather data fetching logic
├── pdf_report.py         # PDF generation
├── templates/            # HTML templates
│   ├── index.html        # Home page
│   └── report.html       # Weather report page
├── static/               # Static files
│   └── reports/          # Generated PDF reports
├── out/                  # Output directory
├── requirements.txt      # Python dependencies
├── config_example.py     # Configuration template
└── README.md            # This file
```

## 🛠️ Technologies Used

### **Backend**
- **Python 3.8+** - Core programming language
- **Flask** - Web framework
- **OpenWeatherMap API** - Weather data source
- **wttr.in** - Fallback weather data
- **FPDF** - PDF generation
- **Requests** - HTTP client

### **Frontend**
- **HTML5** - Markup language
- **Tailwind CSS** - Utility-first CSS framework
- **JavaScript** - Interactive functionality
- **Font Awesome** - Icons
- **CSS Animations** - Smooth transitions

### **Data Sources**
- **OpenWeatherMap API** - Primary weather data
- **wttr.in** - Fallback weather data
- **Indian City Database** - Custom location mapping

## 📊 Features in Detail

### **Weather Data**
- **Current Conditions**: Temperature, humidity, wind, pressure, visibility
- **3-Day Forecast**: High/low temps, weather descriptions, UV index
- **Sun Information**: Sunrise, sunset, cloud cover
- **Data Quality**: Source tracking and quality indicators

### **Location Resolution**
- **Indian Cities**: 100+ cities with proper state mapping
- **Pincodes**: 6-digit validation with range checking
- **Smart Fallback**: Automatic fallback to wttr.in if needed
- **Error Handling**: Clear error messages for invalid inputs

### **Animations**
- **Fade In**: Smooth opacity transitions
- **Slide Up**: Elements slide from bottom
- **Bounce In**: Playful bounce effects
- **Float**: Continuous floating motion
- **Glow**: Pulsing glow effects
- **Hover**: Interactive hover feedback

## 🔧 Configuration

### **API Keys**
Create a `config.py` file with your OpenWeatherMap API key:
```python
OPENWEATHER_API_KEY = "your_api_key_here"
```

### **Customization**
- **Colors**: Modify Tailwind classes in templates
- **Animations**: Adjust CSS animation properties
- **Cities**: Add more cities to `weather_api.py`
- **Styling**: Customize CSS in template files

## 📱 Screenshots

### **Home Page**
- Modern search interface
- Feature highlights
- Quick search buttons
- Responsive design

### **Weather Report**
- Current weather display
- 3-day forecast
- Detailed weather metrics
- Download PDF option

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **OpenWeatherMap** - Weather data API
- **wttr.in** - Fallback weather service
- **Tailwind CSS** - CSS framework
- **Font Awesome** - Icons
- **Flask** - Web framework

## 📞 Support

If you have any questions or need help:
- Open an issue on GitHub
- Check the documentation
- Review the code comments

## 🎯 Roadmap

- [ ] Add more weather data sources
- [ ] Implement weather alerts
- [ ] Add historical weather data
- [ ] Create mobile app version
- [ ] Add weather maps
- [ ] Implement user preferences

---

**Made with ❤️ and ☕ by [Your Name]**

*Enhanced Weather Scraper - Bringing you accurate weather data with beautiful animations!*
