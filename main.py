import argparse
from weather_api import get_weather_data, get_weather_summary
from storage import save_json, append_csv, timestamp
from pdf_report import make_pdf
from report_text import build_text_report

def get_weather_legacy(city: str, country: str = "india"):
    """
    Legacy weather function for backward compatibility.
    """
    from source_timeanddate import fetch_html
    from parser_timeanddate import parse_timeanddate
    from source_wttr import fetch as fetch_wttr
    from parser_wttr import parse_wttr
    
    try:
        html = fetch_html(city, country)
        rec = parse_timeanddate(html)
    except Exception:
        raw = fetch_wttr(city)
        rec = parse_wttr(raw)

    rec["scraped_at_utc"] = timestamp()
    return rec

def run_cli(city: str):
    rec = get_weather_data(city)
    fname_safe = city.lower().replace(" ", "_")
    save_json(rec, f"{fname_safe}.json")
    
    # Create a simplified record for CSV compatibility
    csv_record = {
        "location": rec.get("location", city),
        "temp_C": rec.get("current_conditions", {}).get("temperature_c"),
        "feels_like_C": rec.get("current_conditions", {}).get("feels_like_c"),
        "humidity_pct": rec.get("current_conditions", {}).get("humidity"),
        "wind_kph": rec.get("current_conditions", {}).get("wind_speed_kmph"),
        "wind_dir": rec.get("current_conditions", {}).get("wind_direction"),
        "description": rec.get("current_conditions", {}).get("weather_description"),
        "source": rec.get("source", "weather_api"),
        "scraped_at_utc": rec.get("scraped_at_utc"),
        "requested_city": city
    }
    
    append_csv(csv_record)
    pdf_path = make_pdf(rec, f"{fname_safe}.pdf")
    print(get_weather_summary(city))
    print(f"\nSaved JSON and PDF to out/ and appended to CSV. PDF: {pdf_path}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--city", required=True)
    args = ap.parse_args()
    run_cli(args.city)
