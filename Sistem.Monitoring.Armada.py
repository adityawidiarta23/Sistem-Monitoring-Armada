from geopy.exc import GeocoderServiceError, GeocoderTimedOut
from geopy.geocoders import Nominatim

geolocator = Nominatim(user_agent="smart_fleet_system_app", timeout=10)

vehicles = []
trip_logs = []

def pause():
  input("\nTekan [Enter] untuk kembali...")


def geocode_address(address):
  """Mengubah teks alamat menjadi pasangan (latitude, longitude)."""
  try:
    location = geolocator.geocode(address)
    if location:
      return location.latitude, location.longitude
    return None, None
  except (GeocoderTimedOut, GeocoderServiceError) as e:
    print(f"[INFO] Layanan geopy sedang tidak tersedia/timeout: {e}")
    return None, None


def find_vehicle(v_id):
  for v in vehicles:
    if v["id"] == v_id:
      return v
  return None


def next_id():
  existing = sorted(v["id"] for v in vehicles)
  expected = 1
  for i in existing:
    if i == expected:
      expected += 1
    elif i > expected:
      break
  return expected