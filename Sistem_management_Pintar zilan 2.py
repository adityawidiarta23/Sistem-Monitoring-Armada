# ==================================================================
# DATA IN-MEMORY (Pengganti Database)
# ==================================================================
vehicles = [
    {
        "id": 1,
        "plate": "B 4120 KXZ",
        "model": "ALVA Cervo EV",
        "type": "EV",
        "odometer": 482.0,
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
        "odometer": 29550.0,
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


# =====================================================================
# FUNGSI BANTU & FITUR UTAMA
# =====================================================================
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
            f"{v['id']:<3} | {v['plate']:<12} | {v['model']:<17} |"
            f" {v['type']:<4} | {v['location']:<16} |"
            f" {v['odometer']:>7,.1f} km"
        )


def show_maintenance():
    print("\n=== STATUS PERAWATAN (PREDICTIVE MAINTENANCE) ===")
    print(
        f"{'ID':<4} | {'No. Polisi':<12} | {'Komponen':<18} | {'Keausan':>8} |"
        f" {'Sisa Jarak':>12} | Status"
    )
    print("-" * 76)
    for v in sorted(vehicles, key=lambda x: x["id"]):
        for idx, r in enumerate(v["rules"], start=1):
            used = v["odometer"] - r["last_service"]
            wear = (used / r["interval"]) * 100
            sisa = max(0.0, r["interval"] - used)
            status = (
                "KRITIS"
                if wear >= 100
                else ("PERINGATAN" if wear >= 85 else "NORMAL")
            )
            print(
                f"{str(v['id']) + '.' + str(idx):<4} | {v['plate']:<12} |"
                f" {r['component']:<18} | {wear:>7.1f}% |"
                f" {sisa:>9,.1f} km | {status}"
            )


def add_trip():
    show_fleet()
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
    if cost < 0:
        print("[GAGAL] Biaya tidak boleh negatif.")
        return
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
    if not plate:
        print("[GAGAL] Nomor polisi tidak boleh kosong.")
        return
    if any(v["plate"] == plate for v in vehicles):
        print("[GAGAL] Nomor polisi sudah terdaftar.")
        return

    model = input("Model Kendaraan       : ").strip()
    p_type = input("Tipe (EV / BBM)       : ").strip().upper()
    if p_type not in ("EV", "BBM"):
        print("[GAGAL] Tipe harus EV atau BBM.")
        return

    odo = float(input("Odometer Awal (km)    : "))
    if odo < 0:
        print("[GAGAL] Odometer tidak boleh negatif.")
        return
    loc = input("Lokasi                : ").strip()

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
        "rules": rules,
    })
    print(f"\n[SUKSES] Armada '{plate}' terdaftar dengan ID {new_id}.")


def delete_vehicle():
    show_fleet()
    v_id = int(input("\nMasukkan ID Armada yang akan dihapus: "))
    v = find_vehicle(v_id)
    if not v:
        print("[GAGAL] ID armada tidak ditemukan.")
        return

    vehicles.remove(v)
    print(f"\n[SUKSES] Armada '{v['plate']}' berhasil dihapus.")


# ==============================================================================
# MENU UTAMA
# ==============================================================================
def main():
    while True:
        print("\n" + "=" * 46)
        print("  SMART FLEET SYSTEM (NO IMPORT & NO DB)")
        print("=" * 46)
        print(" [1] Daftar Armada")
        print(" [2] Monitoring Kesehatan Komponen")
        print(" [3] Catat Perjalanan & Update Odometer")
        print(" [4] Selesaikan Servis (Reset Komponen)")
        print(" [5] Tambah Armada Baru")
        print(" [6] Hapus Armada")
        print(" [7] Riwayat Perjalanan")
        print(" [0] Keluar")
        print("-" * 46)

        choice = input("Pilih menu [0-7]: ").strip()

        try:
            if choice == "1":
                show_fleet()
            elif choice == "2":
                show_maintenance()
            elif choice == "3":
                add_trip()
            elif choice == "4":
                complete_service()
            elif choice == "5":
                register_vehicle()
            elif choice == "6":
                delete_vehicle()
            elif choice == "7":
                print("\n=== RIWAYAT PERJALANAN ===")
                if not trip_logs:
                    print("Belum ada log perjalanan.")
                for idx, t in enumerate(reversed(trip_logs), start=1):
                    print(
                        f"[{idx}] {t['plate']} | {t['distance']:,.1f} km | Rp"
                        f" {t['cost']:,.0f} | {t['notes']}"
                    )
            elif choice == "0":
                print("\nKeluar dari program. Terima kasih!")
                break
            else:
                print("\n[PERINGATAN] Menu tidak dikenali.")
        except ValueError:
            print("\n[VALIDASI] Pastikan input angka diisi dengan benar.")

        pause()


if __name__ == "__main__":
    main()