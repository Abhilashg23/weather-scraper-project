import json
from fetcher import get

def url_for(city_name: str) -> str:
    q = city_name.replace(" ", "+")
    return f"https://wttr.in/{q}?format=j1"

def fetch(city_name: str) -> dict:
    resp = get(url_for(city_name))
    return json.loads(resp.text)
