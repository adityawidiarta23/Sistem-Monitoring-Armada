from geopy.exc import GeocoderServiceError, GeocoderTimedOut
from geopy.geocoders import Nominatim

geolocator = Nominatim(user_agent="smart_fleet_system_app", timeout=10)

vehicles = []
trip_logs = []
