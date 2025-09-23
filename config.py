from dataclasses import dataclass

@dataclass
class City:
    name: str
    country: str = "india"

OUT_DIR = "out"
USER_AGENT = "Mozilla/5.0 (compatible; WeatherScraper/1.0; +https://example.com/bot)"
