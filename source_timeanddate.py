from fetcher import get

def url_for(city_name: str, country: str = "india") -> str:
    path_city = city_name.lower().replace(" ", "-")
    return f"https://www.timeanddate.com/weather/{country}/{path_city}"

def fetch_html(city_name: str, country: str = "india") -> str:
    resp = get(url_for(city_name, country))
    return resp.text
