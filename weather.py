from zoneinfo import ZoneInfo

from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.write_api import SYNCHRONOUS

LAT = 40.7128
LON = -74.006
FIELDS = "temperature_2m,apparent_temperature,relative_humidity_2m,precipitation,wind_speed_10m"
BUCKET = "weather"
NY = ZoneInfo("America/New_York")

client = InfluxDBClient.from_env_properties()
write_api = client.write_api(write_options=SYNCHRONOUS)


def temp_cat(temp):
    if temp < 0:
        return "freezing"
    if temp < 10:
        return "cold"
    if temp < 20:
        return "mild"
    if temp < 28:
        return "warm"
    return "hot"


def wind_cat(wind):
    if wind < 5:
        return "calm"
    if wind < 20:
        return "breeze"
    if wind < 40:
        return "windy"
    return "storm"


def make_point(name, t, temp, feels, humidity, precip, wind):
    local = t.astimezone(NY)
    return (
        Point(name)
        .time(t)
        .field("temp", float(temp))
        .field("feels_like", float(feels))
        .field("humidity", float(humidity))
        .field("precip", float(precip))
        .field("wind", float(wind))
        .field("temp_cat", temp_cat(temp))
        .field("wind_cat", wind_cat(wind))
        .field("is_rain", int(precip > 0))
        .field("feels_diff", round(float(feels - temp), 1))
        .field("hour", local.hour)
        .field("is_weekend", int(local.weekday() >= 5))
    )
