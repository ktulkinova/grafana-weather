import os
import time
from datetime import datetime, timezone

import requests
from influxdb_client import Point

from weather import BUCKET, FIELDS, LAT, LON, make_point, write_api

URL = "https://api.open-meteo.com/v1/forecast"
PARAMS = {"latitude": LAT, "longitude": LON, "current": FIELDS}
INTERVAL = int(os.environ["INTERVAL"])

while True:
    cur = requests.get(URL, params=PARAMS, timeout=30).json()["current"]
    t = datetime.now(timezone.utc)
    point = make_point(
        "weather",
        t,
        cur["temperature_2m"],
        cur["apparent_temperature"],
        cur["relative_humidity_2m"],
        cur["precipitation"],
        cur["wind_speed_10m"],
    )
    run = Point("job_run").time(t).field("ok", 1)
    write_api.write(bucket=BUCKET, record=[point, run])
    print(t, cur["temperature_2m"])
    time.sleep(INTERVAL)
