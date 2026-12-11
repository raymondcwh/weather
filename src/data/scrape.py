import datetime
import requests


class DataScraper:
    def __init__(self, source_url):
        self.source_url = source_url

    def scrape_data(self):
        # Logic to scrape data from the source URL
        pass

    def process_data(self, raw_data):
        # Logic to process the scraped data
        pass

    def save_data(self, processed_data, file_path):
        # Logic to save the processed data to a file
        pass



class HKOForecastExtract:
    def __init__(self):
        self.base_url = "https://maps.weather.gov.hk/ocf/dat/HKO.xml"

    def get_forecast(self):
        hkt = datetime.timezone(datetime.timedelta(hours=8))
        version_tag = datetime.now(hkt).strftime("%Y%m%d%H%M")

        url = self.base_url + f"?v={version_tag}"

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
        for day in daily_forecasts:
            print(
                f"{day.get('ForecastDate')}: "
                f"Max {day.get('ForecastMaximumTemperature')}°C / "
                f"Min {day.get('ForecastMinimumTemperature')}°C | "
                f"Rain Prob: {day.get('ForecastChanceOfRain')}%"
            )

        return {"max": [day.get('ForecastMaximumTemperature') for day in daily_forecasts],}