vehicles = [
    {
        "id": 1,
        "plate": "B 4120 KXZ",
        "model": "ALVA Cervo EV",
        "type": "EV",
        "odometer": 4820.0,
        "location": "Galaxy Bekasi",
        "rules": [
            {
                "component": "Kampas Rem",
                "interval": 5000.0,
                "last_service": 0.0,
            },
            {
                "component": "V-Belt & Baterai",
                "interval": 10000.0,
                "last_service": 0.0,
            },
        ],
    },
    {
        "id": 2,
        "plate": "B 9012 TGH",
        "model": "Daihatsu GranMax",
        "type": "BBM",
        "odometer": 29950.0,
        "location": "Cilodong Depok",
        "rules": [
            {
                "component": "Ganti Oli & Filter",
                "interval": 10000.0,
                "last_service": 19800.0,
            },
            {
                "component": "Tune Up & Rem",
                "interval": 15000.0,
                "last_service": 20000.0,
            },
        ],
    },
]

trip_logs = []

def pause():
  input("\nTekan [Enter] untuk kembali...")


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
      f" {'Lokasi':<16} | {'Odometer':>10}"
  )
  print("-" * 76)
  for v in sorted(vehicles, key=lambda x: x["id"]):
    print(
        f"{v['id']:<3} | {v['plate']:<12} | {v['model']:<17} | {v['type']:<4} |"
        f" {v['location']:<16} | {v['odometer']:>7,.1f} km"
    )
def show_maintenance():
  print("\n=== STATUS PERAWATAN (PREDICTIVE MAINTENANCE) ===")
  print(
      f"{'ID':<3} | {'No. Polisi':<12} | {'Komponen':<18} | {'Keausan':>8} |"
      f" {'Sisa Jarak':>11} | {'Status'}"
  )
  print("-" * 76)
  for v in sorted(vehicles, key=lambda x: x["id"]):
    for idx, r in enumerate(v["rules"], start=1):
      used = v["odometer"] - r["last_service"]
      wear = (used / r["interval"]) * 100
      sisa = max(0.0, r["interval"] - used)
      status = (
          "KRITIS" if wear >= 100 else ("PERINGATAN" if wear >= 85 else "NORMAL")
      )
      print(
          f"{v['id']}.{idx:<1} | {v['plate']:<12} | {r['component']:<18} |"
          f" {wear:>7.1f}% | {sisa:>8,.1f} km | {status}"
      )