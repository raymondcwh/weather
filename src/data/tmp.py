from datetime import datetime, timezone, timedelta
import requests

# Generate current Hong Kong Time (UTC+8) timestamp for the ?v= parameter
hkt = timezone(timedelta(hours=8))
version_tag = datetime.now(hkt).strftime("%Y%m%d%H%M")

url = f"https://maps.weather.gov.hk/ocf/dat/HKO.xml?v={version_tag}"

headers = {
    "User-Agent": "Mozilla/5.0",
    "Referer": "https://maps.weather.gov.hk/ocf/index_e.html?station=HKO&data=mmt",
}

resp = requests.get(url, headers=headers, timeout=10)
resp.raise_for_status()

# HKO.xml returns a JSON payload despite the .xml extension
data = resp.json()

# Extract the 9-day / 10-day daily forecast list
daily_forecasts = data.get("DailyForecast", [])
print(daily_forecasts)
# for day in daily_forecasts:
#     print(
#         f"{day.get('ForecastDate')}: "
#         f"Max {day.get('ForecastMaximumTemperature')}°C / "
#         f"Min {day.get('ForecastMinimumTemperature')}°C | "
#         f"Rain Prob: {day.get('ForecastChanceOfRain')}%"
#     )