from bs4 import BeautifulSoup
import re

def parse_timeanddate(html: str) -> dict:
    soup = BeautifulSoup(html, "lxml")

    temp = None
    qlook = soup.select_one("#qlook")
    if qlook:
        h2 = qlook.select_one(".h2")
        if h2:
            m = re.search(r"(-?\d+)", h2.get_text())
            if m:
                temp = m.group(1)

    desc = qlook.select_one("p").get_text(strip=True) if qlook and qlook.select_one("p") else None

    page_text = soup.get_text(" ", strip=True)
    def find(pattern):
        m = re.search(pattern, page_text, re.I)
        return m.group(1) if m else None

    humidity = find(r"Humidity[:\s]*?(\d+)\s*%")
    wind = find(r"Wind[:\s]*?(\d+(?:\.\d+)?)\s*(?:km/h|kph|mph)")
    pressure = find(r"Pressure[:\s]*?(\d+(?:\.\d+)?)")

    h1 = soup.select_one("h1")
    location = h1.get_text(strip=True) if h1 else None

    return {
        "location": location,
        "temp_C": temp,
        "feels_like_C": None,
        "humidity_pct": humidity,
        "wind_kph": wind,
        "pressure_mb": pressure,
        "description": desc,
        "source": "timeanddate.com"
    }
