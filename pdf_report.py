from fpdf import FPDF
import os
from datetime import datetime

def make_pdf(report, filename="weather_report.pdf"):
    pdf = FPDF()
    pdf.add_page()

    # Header
    pdf.set_font("Arial", "B", 20)
    pdf.cell(0, 15, "Automated Weather Report", ln=True, align="C")
    pdf.ln(5)
    
    # Add a line separator
    pdf.set_draw_color(0, 0, 0)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(10)

    pdf.set_font("Arial", "", 12)

    def add_line(label, value, bold=False):
        if bold:
            pdf.set_font("Arial", "B", 12)
        else:
            pdf.set_font("Arial", "", 12)
        pdf.cell(60, 8, f"{label}:", 0, 0)
        pdf.set_font("Arial", "", 12)
        pdf.cell(0, 8, str(value), ln=True)

    def add_section(title):
        pdf.ln(5)
        pdf.set_font("Arial", "B", 14)
        pdf.cell(0, 10, title, ln=True)
        pdf.set_draw_color(100, 100, 100)
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(5)

    # Check if there's an error
    if "error" in report:
        add_line("Error", report["error"], bold=True)
        add_line("Location", report.get("location", "N/A"))
        add_line("Source", report.get("source", "N/A"))
    else:
        # Current Weather Section
        add_section("Current Weather Conditions")
        
        current = report.get("current_conditions", {})
        add_line("Location", report.get("location", "N/A"), bold=True)
        add_line("Weather", current.get("weather_description", "N/A"))
        add_line("Temperature", f"{current.get('temperature_c', 'N/A')}°C")
        add_line("Feels Like", f"{current.get('feels_like_c', 'N/A')}°C")
        add_line("Humidity", f"{current.get('humidity', 'N/A')}%")
        add_line("Wind Speed", f"{current.get('wind_speed_kmph', 'N/A')} km/h")
        add_line("Wind Direction", current.get("wind_direction", "N/A"))
        add_line("Pressure", f"{current.get('pressure', 'N/A')} mb")
        add_line("Visibility", f"{current.get('visibility', 'N/A')} km")
        add_line("Cloud Cover", f"{current.get('cloud_cover', 'N/A')}%")
        add_line("UV Index", current.get("uv_index", "N/A"))
        add_line("Sunrise", current.get("sunrise", "N/A"))
        add_line("Sunset", current.get("sunset", "N/A"))

        # 3-Day Forecast Section
        forecast = report.get("forecast", [])
        if forecast:
            add_section("3-Day Weather Forecast")
            
            for i, day in enumerate(forecast[:3]):  # Limit to 3 days
                pdf.ln(3)
                pdf.set_font("Arial", "B", 12)
                pdf.cell(0, 8, f"{day.get('day', f'Day {i+1}')} - {day.get('date', 'N/A')}", ln=True)
                pdf.set_font("Arial", "", 10)
                
                # Day forecast details
                add_line("  High Temperature", f"{day.get('max_temp_c', 'N/A')}°C")
                add_line("  Low Temperature", f"{day.get('min_temp_c', 'N/A')}°C")
                add_line("  Average Temperature", f"{day.get('avg_temp_c', 'N/A')}°C")
                add_line("  Weather", day.get('weather_description', 'N/A'))
                add_line("  Sun Hours", f"{day.get('sun_hours', 'N/A')} hours")
                add_line("  UV Index", day.get('uv_index', 'N/A'))
                
                if i < len(forecast) - 1:  # Don't add line after last day
                    pdf.ln(2)
                    pdf.set_draw_color(200, 200, 200)
                    pdf.line(10, pdf.get_y(), 200, pdf.get_y())

        # Data Information Section
        add_section("Report Information")
        add_line("Data Source", report.get("source", "N/A"))
        add_line("Data Quality", report.get("data_quality", "N/A"))
        add_line("Generated At", report.get("scraped_at_utc", "N/A"))
        add_line("Requested Location", report.get("requested_location", "N/A"))
        
        # Add coordinates if available
        coordinates = report.get("coordinates", {})
        if coordinates:
            add_line("Latitude", coordinates.get("lat", "N/A"))
            add_line("Longitude", coordinates.get("lon", "N/A"))

    # Footer
    pdf.ln(10)
    pdf.set_draw_color(0, 0, 0)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(5)
    pdf.set_font("Arial", "I", 10)
    pdf.cell(0, 8, f"Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", ln=True, align="C")
    pdf.cell(0, 8, "Enhanced Weather Scraper - Powered by OpenWeatherMap API", ln=True, align="C")

    # Save inside static/reports/
    os.makedirs("static/reports", exist_ok=True)
    filepath = os.path.join("static", "reports", filename)
    pdf.output(filepath)

    return filepath
