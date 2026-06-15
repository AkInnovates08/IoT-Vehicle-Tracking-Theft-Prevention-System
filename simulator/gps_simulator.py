import random

SAFE_LAT = 18.5204
SAFE_LON = 73.8567

def normal_movement():
    lat = SAFE_LAT + random.uniform(-0.005, 0.005)
    lon = SAFE_LON + random.uniform(-0.005, 0.005)
    return lat, lon

def theft_movement():
    lat = SAFE_LAT + random.uniform(0.05, 0.1)
    lon = SAFE_LON + random.uniform(0.05, 0.1)
    return lat, lon