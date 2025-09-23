def build_text_report(record: dict) -> str:
    lines = []
    lines.append(f"Weather Report: {record.get('location', 'Unknown')}")
    lines.append("-" * 50)
    lines.append(f"Conditions : {record.get('description', 'N/A')}")
    lines.append(f"Temperature: {record.get('temp_C')} °C (feels {record.get('feels_like_C')})")
    lines.append(f"Humidity   : {record.get('humidity_pct')} %")
    lines.append(f"Wind       : {record.get('wind_kph')} kph")
    lines.append(f"Source     : {record.get('source')}")
    lines.append(f"Scraped at : {record.get('scraped_at_utc')}")
    return "\n".join(lines)
