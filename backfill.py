from datetime import datetime, timezone

import requests

from weather import BUCKET, FIELDS, LAT, LON, make_point, write_api

URL = "https://archive-api.open-meteo.com/v1/archive"
params = {
    "latitude": LAT,
    "longitude": LON,
    "start_date": "2023-01-01",
    "end_date": "2025-12-31",
    "hourly": FIELDS,
    "timeformat": "unixtime",
}
hourly = requests.get(URL, params=params, timeout=120).json()["hourly"]

points = []
for ts, temp, feels, humidity, precip, wind in zip(
    hourly["time"],
    hourly["temperature_2m"],
    hourly["apparent_temperature"],
    hourly["relative_humidity_2m"],
    hourly["precipitation"],
    hourly["wind_speed_10m"],
):
    t = datetime.fromtimestamp(ts, timezone.utc)
    points.append(make_point("weather_history", t, temp, feels, humidity, precip, wind))

write_api.write(bucket=BUCKET, record=points)
print(len(points), "hours loaded")
