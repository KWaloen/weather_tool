import geocoder

def get_location():
    g = geocoder.ip("me")
    lat, lng = g.latlng
    return lat, lng, g.city, g.country