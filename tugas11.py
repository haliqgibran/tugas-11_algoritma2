"""
================================================================================
Nama Program    : Sistem Pembaca File Log - Parsing Data (Tugas 11)
Nama Developer  : Gibran
NIM             : 301250011
Tanggal Pembuatan: 10/06/2026
Nama File       : tugas11.py
================================================================================
Deskripsi:
  Program sistem pembaca file log dengan fitur:
  - Generate contoh file log otomatis
  - Parsing file log baris per baris
  - Menghitung jumlah setiap aktivitas menggunakan dictionary
  - Menghitung user unik menggunakan set
  - Menampilkan statistik lengkap dari log
================================================================================
Format Log:
  YYYY-MM-DD HH:MM:SS | USER | AKTIVITAS
  Contoh:
  2026-06-10 08:23:11 | alice   | LOGIN
  2026-06-10 08:25:44 | bob     | UPLOAD
================================================================================
"""

import os
import random
from datetime import datetime, timedelta

NAMA_FILE_LOG = "aktivitas.log"

def clear_screen():
    """Membersihkan layar terminal agar tampilan rapi."""
    os.system('cls' if os.name == 'nt' else 'clear')

# --- GENERATOR FILE LOG (untuk keperluan demo) ---

def generate_file_log(nama_file: str = NAMA_FILE_LOG, jumlah_baris: int = 50):
    """
    Membuat file log contoh secara otomatis.
    Setiap baris berformat: YYYY-MM-DD HH:MM:SS | USER | AKTIVITAS
    """
    users = ["alice", "bob", "charlie", "diana", "evan",
             "fiona", "gibran", "hana", "ivan", "julia"]
    aktivitas = ["LOGIN", "LOGOUT", "UPLOAD", "DOWNLOAD",
                 "DELETE", "SEARCH", "VIEW", "EDIT"]

    waktu_awal = datetime(2026, 6, 10, 7, 0, 0)

    try:
        with open(nama_file, 'w', encoding='utf-8') as f:
            for _ in range(jumlah_baris):
                # Tambah waktu random antara 1-30 menit
                waktu_awal += timedelta(minutes=random.randint(1, 30))
                user = random.choice(users)
                aktv = random.choice(aktivitas)
                baris = f"{waktu_awal.strftime('%Y-%m-%d %H:%M:%S')} | {user:<10} | {aktv}\n"
                f.write(baris)
        print(f"[BERHASIL] File log '{nama_file}' dibuat ({jumlah_baris} baris).")
        return True
    except IOError as e:
        print(f"[ERROR] Gagal membuat file log: {e}")
        return False

# --- PARSING LOG ---

def parse_log(nama_file: str = NAMA_FILE_LOG):
    """
    Membaca dan mem-parsing file log.
    Mengembalikan:
      - jumlah_aktivitas (dict): {'AKTIVITAS': jumlah, ...}
      - user_unik (set)        : {'alice', 'bob', ...}
      - total_baris (int)      : total baris valid
      - baris_error (int)      : baris yang gagal di-parse
      - rekaman (list of dict) : daftar semua log yang berhasil diparsing
    """
    jumlah_aktivitas = {}   # dictionary: menghitung tiap aktivitas
    user_unik = set()       # set: menyimpan user unik

    total_baris = 0
    baris_error = 0
    rekaman = []

    if not os.path.exists(nama_file):
        print(f"[ERROR] File '{nama_file}' tidak ditemukan.")
        return {}, set(), 0, 0, []

    with open(nama_file, 'r', encoding='utf-8') as f:
        for nomor, baris in enumerate(f, start=1):
            baris = baris.strip()
            if not baris:
                continue  # lewati baris kosong

            bagian = baris.split('|')
            if len(bagian) != 3:
                baris_error += 1
                continue

            try:
                waktu_str = bagian[0].strip()
                user      = bagian[1].strip()
                aktv      = bagian[2].strip()

                # Validasi format waktu
                waktu = datetime.strptime(waktu_str, "%Y-%m-%d %H:%M:%S")

                total_baris += 1

                # Tambahkan user ke set (otomatis unik)
                user_unik.add(user)

                # Hitung aktivitas di dictionary
                if aktv in jumlah_aktivitas:
                    jumlah_aktivitas[aktv] += 1
                else:
                    jumlah_aktivitas[aktv] = 1

                rekaman.append({
                    "waktu" : waktu,
                    "user"  : user,
                    "aktv"  : aktv
                })

            except ValueError:
                baris_error += 1

    return jumlah_aktivitas, user_unik, total_baris, baris_error, rekaman

# --- TAMPILAN STATISTIK ---

def tampilkan_statistik(jumlah_aktivitas: dict, user_unik: set,
                        total_baris: int, baris_error: int, rekaman: list):
    """Menampilkan hasil parsing secara terstruktur."""
    print("\n" + "=" * 50)
    print("       HASIL PARSING FILE LOG")
    print("=" * 50)
    print(f"  Total Baris Valid   : {total_baris}")
    print(f"  Baris Error/Skip    : {baris_error}")
    print(f"  Jumlah User Unik    : {len(user_unik)}")
    print("=" * 50)

    # Tabel aktivitas (dictionary, diurutkan dari terbanyak)
    print("\n  JUMLAH SETIAP AKTIVITAS:")
    print("  " + "-" * 30)
    aktivitas_urut = sorted(jumlah_aktivitas.items(), key=lambda x: x[1], reverse=True)
    for aktv, jml in aktivitas_urut:
        bar = "█" * jml
        print(f"  {aktv:<12} : {jml:>4}  {bar}")

    # Daftar user unik (set)
    print("\n  USER UNIK (menggunakan set):")
    print("  " + "-" * 30)
    for user in sorted(user_unik):
        # Hitung aktivitas per user
        jml_user = sum(1 for r in rekaman if r["user"] == user)
        print(f"  {user:<12} → {jml_user} aktivitas")

    # Statistik tambahan dari rekaman
    if rekaman:
        print("\n  INFORMASI TAMBAHAN:")
        print("  " + "-" * 30)
        waktu_pertama = rekaman[0]["waktu"].strftime("%Y-%m-%d %H:%M:%S")
        waktu_terakhir = rekaman[-1]["waktu"].strftime("%Y-%m-%d %H:%M:%S")
        print(f"  Log Pertama : {waktu_pertama}")
        print(f"  Log Terakhir: {waktu_terakhir}")

        aktivitas_paling_sering = max(jumlah_aktivitas, key=jumlah_aktivitas.get)
        print(f"  Aktivitas Terbanyak: {aktivitas_paling_sering} ({jumlah_aktivitas[aktivitas_paling_sering]}x)")

    print("=" * 50)


def tampilkan_log_mentah(rekaman: list, batas: int = 10):
    """Menampilkan baris log mentah (preview)."""
    print(f"\n  PREVIEW LOG (maks {batas} baris pertama):")
    print("  " + "-" * 50)
    for r in rekaman[:batas]:
        waktu_str = r["waktu"].strftime("%Y-%m-%d %H:%M:%S")
        print(f"  {waktu_str}  |  {r['user']:<12}  |  {r['aktv']}")
    if len(rekaman) > batas:
        print(f"  ... dan {len(rekaman) - batas} baris lainnya.")


def cari_log_per_user(rekaman: list, user_target: str):
    """Filter log berdasarkan nama user."""
    hasil = [r for r in rekaman if r["user"].lower() == user_target.lower()]
    if not hasil:
        print(f"\n  [TIDAK DITEMUKAN] Tidak ada log untuk user '{user_target}'.")
        return
    print(f"\n  LOG USER '{user_target.upper()}' ({len(hasil)} entri):")
    print("  " + "-" * 50)
    for r in hasil:
        waktu_str = r["waktu"].strftime("%Y-%m-%d %H:%M:%S")
        print(f"  {waktu_str}  |  {r['aktv']}")


def cari_log_per_aktivitas(rekaman: list, aktv_target: str):
    """Filter log berdasarkan jenis aktivitas."""
    hasil = [r for r in rekaman if r["aktv"].upper() == aktv_target.upper()]
    if not hasil:
        print(f"\n  [TIDAK DITEMUKAN] Tidak ada log aktivitas '{aktv_target}'.")
        return
    print(f"\n  LOG AKTIVITAS '{aktv_target.upper()}' ({len(hasil)} entri):")
    print("  " + "-" * 50)
    for r in hasil:
        waktu_str = r["waktu"].strftime("%Y-%m-%d %H:%M:%S")
        print(f"  {waktu_str}  |  {r['user']}")

# --- MENU ---

def menu():
    print("=" * 50)
    print("   SISTEM PEMBACA FILE LOG - TUGAS 11     ")
    print("   (Parsing Data dengan Dictionary & Set)")
    print("=" * 50)
    print("1. Generate File Log Contoh")
    print("2. Parse & Analisis File Log")
    print("3. Cari Log per User")
    print("4. Cari Log per Aktivitas")
    print("5. Lihat Preview Log Mentah")
    print("6. Keluar")
    print("=" * 50)


def main():
    rekaman = []
    jumlah_aktivitas = {}
    user_unik = set()
    sudah_diparse = False

    while True:
        clear_screen()
        menu()
        print(f"  File Log : {NAMA_FILE_LOG}")
        if sudah_diparse:
            print(f"  Status   : Sudah diparsing ({len(rekaman)} entri, "
                  f"{len(user_unik)} user unik)")
        else:
            print(f"  Status   : Belum diparsing")
        print("=" * 50)
        pilihan = input("Pilih menu (1-6): ").strip()

        # ── 1. GENERATE FILE LOG ──────────────────────────────────────────
        if pilihan == '1':
            clear_screen()
            print("--- GENERATE FILE LOG ---")
            try:
                n = int(input("Jumlah baris log yang akan dibuat (default 50): ").strip() or "50")
            except ValueError:
                n = 50
            generate_file_log(NAMA_FILE_LOG, n)
            sudah_diparse = False
            input("\nTekan Enter untuk kembali ke menu...")

        # ── 2. PARSE & ANALISIS ───────────────────────────────────────────
        elif pilihan == '2':
            clear_screen()
            print(f"--- PARSING FILE LOG: '{NAMA_FILE_LOG}' ---")
            jumlah_aktivitas, user_unik, total_baris, baris_error, rekaman = parse_log(NAMA_FILE_LOG)
            if rekaman:
                sudah_diparse = True
                tampilkan_statistik(jumlah_aktivitas, user_unik, total_baris, baris_error, rekaman)
            input("\nTekan Enter untuk kembali ke menu...")

        # ── 3. CARI PER USER ──────────────────────────────────────────────
        elif pilihan == '3':
            if not sudah_diparse:
                print("\n[INFO] Lakukan parsing log terlebih dahulu (Menu 2).")
                input("\nTekan Enter...")
                continue
            clear_screen()
            print("--- CARI LOG PER USER ---")
            print(f"User tersedia: {', '.join(sorted(user_unik))}")
            target = input("\nMasukkan nama user: ").strip()
            cari_log_per_user(rekaman, target)
            input("\nTekan Enter untuk kembali ke menu...")

        # ── 4. CARI PER AKTIVITAS ─────────────────────────────────────────
        elif pilihan == '4':
            if not sudah_diparse:
                print("\n[INFO] Lakukan parsing log terlebih dahulu (Menu 2).")
                input("\nTekan Enter...")
                continue
            clear_screen()
            print("--- CARI LOG PER AKTIVITAS ---")
            print(f"Aktivitas tersedia: {', '.join(sorted(jumlah_aktivitas.keys()))}")
            target = input("\nMasukkan nama aktivitas: ").strip()
            cari_log_per_aktivitas(rekaman, target)
            input("\nTekan Enter untuk kembali ke menu...")

        # ── 5. PREVIEW LOG MENTAH ─────────────────────────────────────────
        elif pilihan == '5':
            if not sudah_diparse:
                print("\n[INFO] Lakukan parsing log terlebih dahulu (Menu 2).")
                input("\nTekan Enter...")
                continue
            clear_screen()
            print("--- PREVIEW LOG MENTAH ---")
            try:
                batas = int(input("Tampilkan berapa baris pertama? (default 10): ").strip() or "10")
            except ValueError:
                batas = 10
            tampilkan_log_mentah(rekaman, batas)
            input("\nTekan Enter untuk kembali ke menu...")

        # ── 6. KELUAR ─────────────────────────────────────────────────────
        elif pilihan == '6':
            print("\nKeluar dari sistem. Sampai jumpa!")
            break


if __name__ == "__main__":
    main()
