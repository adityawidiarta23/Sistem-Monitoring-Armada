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

def show_fleet():
  print("\n=== DAFTAR ARMADA ===")
  if not vehicles:
    print("Belum ada data armada.")
    return
  print(
      f"{'ID':<3} | {'No. Polisi':<12} | {'Model':<17} | {'Tipe':<4} |"
      f" {'Lokasi':<18} | {'Koordinat (Lat, Lon)':<22} | {'Odometer':>10}"
  )
  print("-" * 102)
  for v in sorted(vehicles, key=lambda x: x["id"]):
    if v["lat"] is not None and v["lon"] is not None:
      coord_str = f"{v['lat']:.5f}, {v['lon']:.5f}"
    else:
      coord_str = "Tidak ditemukan"
    print(
        f"{v['id']:<3} | {v['plate']:<12} | {v['model']:<17} | {v['type']:<4} |"
        f" {v['location'][:18]:<18} | {coord_str:<22} | {v['odometer']:>7,.1f} km"
    )

def add_trip():
  show_fleet()
  if not vehicles:
    return
  v_id = int(input("\nID Armada               : "))
  v = find_vehicle(v_id)
  if not v:
    print("[GAGAL] ID armada tidak ditemukan.")
    return

 end_km = float(input(f"Odometer Akhir (> {v['odometer']:,.1f}): "))
  if end_km <= v["odometer"]:
    print("[GAGAL] Odometer akhir harus lebih besar dari odometer saat ini.")
    return

  cost = float(input("Biaya Pengisian (Rp)    : "))
  notes = input("Catatan (opsional)      : ").strip()

  dist = end_km - v["odometer"]
  v["odometer"] = end_km
  trip_logs.append({
      "plate": v["plate"],
      "distance": dist,
      "cost": cost,
      "notes": notes or "-",
  })
  print(
      f"\n[SUKSES] Perjalanan {dist:,.1f} km tercatat. Odometer diperbarui ke"
      f" {end_km:,.1f} km."
  )

def complete_service():
  show_maintenance()
  if not vehicles:
    return
  v_id = int(input("\nMasukkan ID Armada (mis. 1): "))
  v = find_vehicle(v_id)
  if not v:
    print("[GAGAL] ID armada tidak ditemukan.")
    return

  rule_no = int(input("Nomor Komponen (angka setelah titik, mis. 1): "))
  if not (1 <= rule_no <= len(v["rules"])):
    print("[GAGAL] Nomor komponen tidak valid.")
    return

  rule = v["rules"][rule_no - 1]
  rule["last_service"] = v["odometer"]
  print(
      f"\n[SUKSES] {v['plate']} - {rule['component']} direset pada"
      f" {v['odometer']:,.1f} km."
  )


def register_vehicle():
  print("\n=== REGISTRASI ARMADA BARU ===")
  plate = input("Nomor Polisi          : ").strip().upper()
  model = input("Model Kendaraan       : ").strip()
  p_type = input("Tipe (EV / BBM)       : ").strip().upper()
  if p_type not in ("EV", "BBM"):
    print("[GAGAL] Tipe harus EV atau BBM.")
    return

  odo = float(input("Odometer Awal (km)    : "))
  loc = input("Lokasi (alamat/kota)  : ").strip()

  print("Mencari koordinat lokasi via Geopy...")
  lat, lon = geocode_address(loc)
  if lat is not None and lon is not None:
    print(f"[GEO] Ditemukan: Lat {lat:.5f}, Lon {lon:.5f}")
  else:
    print(
        "[GEO] Koordinat tidak ditemukan (kendaraan tetap disimpan tanpa"
        " koordinat)."
    )

  rules = (
      [
          {"component": "Kampas Rem", "interval": 5000.0, "last_service": odo},
          {
              "component": "V-Belt & Baterai",
              "interval": 10000.0,
              "last_service": odo,
          },
      ]
      if p_type == "EV"
      else [
          {
              "component": "Ganti Oli & Filter",
              "interval": 10000.0,
              "last_service": odo,
          },
          {
              "component": "Tune Up & Rem",
              "interval": 15000.0,
              "last_service": odo,
          },
      ]
  )

  new_id = next_id()
  vehicles.append({
      "id": new_id,
      "plate": plate,
      "model": model,
      "type": p_type,
      "odometer": odo,
      "location": loc,
      "lat": lat,
      "lon": lon,
      "rules": rules,
  })
  print(f"\n[SUKSES] Armada '{plate}' terdaftar dengan ID {new_id}.")


def delete_vehicle():
  show_fleet()
  if not vehicles:
    return
  v_id = int(input("\nMasukkan ID Armada yang akan dihapus: "))
  v = find_vehicle(v_id)
  if not v:
    print("[GAGAL] ID armada tidak ditemukan.")
    return

  vehicles.remove(v)
  print(f"\n[SUKSES] Armada '{v['plate']}' berhasil dihapus.")