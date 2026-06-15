SAFE_LAT = 18.5204
SAFE_LON = 73.8567

RADIUS = 0.01

def is_inside_geofence(lat, lon):

    if abs(lat - SAFE_LAT) <= RADIUS and \
       abs(lon - SAFE_LON) <= RADIUS:
        return True

    return False