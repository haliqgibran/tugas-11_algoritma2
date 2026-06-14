"""
================================================================================
Nama Program    : Sistem Integrasi Algoritma - Integrasi File (Tugas 10)
Nama Developer  : Gibran
NIM             : 301250011
Tanggal Pembuatan: 10/06/2026
Nama File       : tugas10.py
================================================================================
Deskripsi:
  Pengembangan dari Tugas 9. Menambahkan fitur:
  - Simpan semua dataset (dictionary) ke file JSON
  - Baca dan muat data dari file JSON saat program dijalankan
  - Otomatis memuat data terakhir bila file tersedia
================================================================================
"""

import random
import os
import json

NAMA_FILE = "data_algoritma.json"

def clear_screen():
    """Membersihkan layar terminal agar tampilan rapi."""
    os.system('cls' if os.name == 'nt' else 'clear')

# --- MODUL SORTING ---

def bubble_sort(arr):
    """Implementasi Bubble Sort dengan menghitung perbandingan."""
    data = arr.copy()
    n = len(data)
    comparisons = 0
    for i in range(n):
        for j in range(0, n - i - 1):
            comparisons += 1
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
    return data, comparisons


def insertion_sort(arr):
    """Implementasi Insertion Sort dengan menghitung perbandingan."""
    data = arr.copy()
    comparisons = 0
    for i in range(1, len(data)):
        key = data[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if data[j] > key:
                data[j + 1] = data[j]
                j -= 1
            else:
                break
        data[j + 1] = key
    return data, comparisons

# --- MODUL SEARCHING ---

def linear_search(arr, target):
    """Implementasi Linear Search dengan menghitung langkah."""
    steps = 0
    for i, val in enumerate(arr):
        steps += 1
        if val == target:
            return i, steps
    return -1, steps


def binary_search(arr, target):
    """Implementasi Binary Search (Data harus urut)."""
    steps = 0
    left, right = 0, len(arr) - 1
    while left <= right:
        steps += 1
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid, steps
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1, steps

# --- MANAJEMEN DICTIONARY ---

def buat_dataset_baru(db: dict, nama: str, data: list):
    """Menambah atau mengganti dataset di database dictionary."""
    db[nama] = {
        "data": data,
        "is_sorted": False
    }


def cari_dataset(db: dict, nama: str):
    """Mencari dataset berdasarkan nama kunci (O(1))."""
    return db.get(nama, None)


def tampilkan_semua_dataset(db: dict):
    """Menampilkan semua dataset yang tersimpan."""
    if not db:
        print("  (Belum ada dataset)")
        return
    for nama, info in db.items():
        status = "Terurut" if info["is_sorted"] else "Belum Terurut"
        print(f"  [{nama}]  {len(info['data'])} elemen  |  Status: {status}")

# --- MANAJEMEN FILE ---

def simpan_ke_file(db: dict, nama_file: str = NAMA_FILE):
    """
    Menyimpan seluruh database dictionary ke file JSON.
    Format file:
    {
        "nama_dataset": {"data": [...], "is_sorted": true/false},
        ...
    }
    """
    try:
        with open(nama_file, 'w', encoding='utf-8') as f:
            json.dump(db, f, indent=4, ensure_ascii=False)
        print(f"[BERHASIL] Data disimpan ke '{nama_file}'.")
        return True
    except IOError as e:
        print(f"[ERROR] Gagal menyimpan file: {e}")
        return False


def baca_dari_file(nama_file: str = NAMA_FILE):
    """
    Membaca database dari file JSON.
    Mengembalikan dictionary atau dict kosong jika file tidak ditemukan.
    """
    if not os.path.exists(nama_file):
        print(f"[INFO] File '{nama_file}' belum ada. Memulai dengan database kosong.")
        return {}
    try:
        with open(nama_file, 'r', encoding='utf-8') as f:
            db = json.load(f)
        print(f"[BERHASIL] Data dimuat dari '{nama_file}'.")
        return db
    except (json.JSONDecodeError, IOError) as e:
        print(f"[ERROR] Gagal membaca file: {e}. Memulai dengan database kosong.")
        return {}

# --- MENU ---

def menu(db: dict, aktif: str):
    print("=" * 50)
    print("   SISTEM INTEGRASI ALGORITMA - TUGAS 10  ")
    print("   (Dictionary + Integrasi File JSON)")
    print("=" * 50)
    print(f"  File Penyimpanan : {NAMA_FILE}")
    print(f"  Dataset Aktif    : {aktif if aktif else '-'}")
    print("=" * 50)
    print("1. Kelola Dataset")
    print("2. Sorting (Bubble vs Insertion)")
    print("3. Searching (Linear vs Binary)")
    print("4. Tampilkan Data Aktif")
    print("5. Simpan Data ke File")
    print("6. Muat Data dari File")
    print("7. Keluar")
    print("=" * 50)


def main():
    # ── MUAT DATA SAAT PROGRAM DIJALANKAN ────────────────────────────────
    print("=" * 50)
    print("   SISTEM INTEGRASI ALGORITMA - TUGAS 10  ")
    print("=" * 50)
    db = baca_dari_file()

    # Jika file tidak ada, buat dataset default
    if not db:
        data_default = [random.randint(1, 100) for _ in range(20)]
        buat_dataset_baru(db, "default", data_default)
        print(f"[INFO] Dataset 'default' dibuat otomatis (20 data random).")

    # Aktifkan dataset pertama yang tersedia
    dataset_aktif = list(db.keys())[0] if db else "default"
    input("\nTekan Enter untuk melanjutkan...")

    while True:
        clear_screen()
        menu(db, dataset_aktif)
        pilihan = input("Pilih menu (1-7): ").strip()

        # ── 1. KELOLA DATASET ─────────────────────────────────────────────
        if pilihan == '1':
            clear_screen()
            print("--- KELOLA DATASET ---")
            print("1. Buat dataset baru (random 20 angka)")
            print("2. Buat dataset baru (input manual)")
            print("3. Pilih dataset aktif")
            print("4. Lihat semua dataset")
            print("5. Hapus dataset")
            sub = input("Pilih: ").strip()

            if sub == '1':
                nama = input("Nama dataset baru: ").strip()
                if not nama:
                    print("[ERROR] Nama tidak boleh kosong.")
                else:
                    data_baru = [random.randint(1, 100) for _ in range(20)]
                    buat_dataset_baru(db, nama, data_baru)
                    dataset_aktif = nama
                    print(f"\n[BERHASIL] Dataset '{nama}' dibuat.")
                    print(db[nama]["data"])

            elif sub == '2':
                nama = input("Nama dataset baru: ").strip()
                if not nama:
                    print("[ERROR] Nama tidak boleh kosong.")
                else:
                    raw = input("Masukkan angka (pisahkan spasi): ")
                    try:
                        data_baru = [int(x) for x in raw.split()]
                        buat_dataset_baru(db, nama, data_baru)
                        dataset_aktif = nama
                        print(f"\n[BERHASIL] Dataset '{nama}' disimpan ({len(data_baru)} elemen).")
                    except ValueError:
                        print("[ERROR] Input salah! Gunakan angka saja.")

            elif sub == '3':
                print("\nDataset tersedia:")
                tampilkan_semua_dataset(db)
                nama = input("\nNama dataset yang ingin diaktifkan: ").strip()
                if nama in db:
                    dataset_aktif = nama
                    print(f"[BERHASIL] Dataset '{nama}' kini aktif.")
                else:
                    print(f"[ERROR] Dataset '{nama}' tidak ditemukan.")

            elif sub == '4':
                print("\nSemua Dataset:")
                tampilkan_semua_dataset(db)

            elif sub == '5':
                print("\nDataset tersedia:")
                tampilkan_semua_dataset(db)
                nama = input("\nNama dataset yang akan dihapus: ").strip()
                if nama in db:
                    konfirmasi = input(f"Hapus '{nama}'? (y/n): ").strip().lower()
                    if konfirmasi == 'y':
                        del db[nama]
                        if dataset_aktif == nama:
                            dataset_aktif = list(db.keys())[0] if db else ""
                        print(f"[BERHASIL] Dataset '{nama}' dihapus.")
                else:
                    print(f"[ERROR] Dataset '{nama}' tidak ditemukan.")

            input("\nTekan Enter untuk kembali ke menu...")

        # ── 2. SORTING ────────────────────────────────────────────────────
        elif pilihan == '2':
            dataset = cari_dataset(db, dataset_aktif)
            if dataset is None:
                print("[ERROR] Tidak ada dataset aktif.")
                input("\nTekan Enter...")
                continue

            clear_screen()
            print(f"--- ANALISIS SORTING | Dataset: '{dataset_aktif}' ---")
            print(f"Data Awal: {dataset['data']}\n")

            d_bubble, c_bubble = bubble_sort(dataset["data"])
            d_insertion, c_insertion = insertion_sort(dataset["data"])

            print(f"Bubble Sort    : {c_bubble} perbandingan")
            print(f"Insertion Sort : {c_insertion} perbandingan")

            db[dataset_aktif]["data"] = d_insertion
            db[dataset_aktif]["is_sorted"] = True

            print("\n[HASIL] Data berhasil diurutkan:")
            print(d_insertion)
            input("\nTekan Enter untuk kembali ke menu...")

        # ── 3. SEARCHING ──────────────────────────────────────────────────
        elif pilihan == '3':
            dataset = cari_dataset(db, dataset_aktif)
            if dataset is None:
                print("[ERROR] Tidak ada dataset aktif.")
                input("\nTekan Enter...")
                continue

            clear_screen()
            print(f"--- ANALISIS SEARCHING | Dataset: '{dataset_aktif}' ---")
            print(f"Data Saat Ini: {dataset['data']}\n")

            try:
                target = int(input("Masukkan angka yang dicari: "))
                idx_l, s_l = linear_search(dataset["data"], target)
                print(f"\nLinear Search : Index {idx_l} ({s_l} langkah)")

                if dataset["is_sorted"]:
                    idx_b, s_b = binary_search(dataset["data"], target)
                    print(f"Binary Search : Index {idx_b} ({s_b} langkah)")
                else:
                    print("Binary Search : Lewati (urutkan data di Menu 2 dahulu)")
            except ValueError:
                print("\n[ERROR] Input harus berupa angka!")

            input("\nTekan Enter untuk kembali ke menu...")

        # ── 4. TAMPILKAN DATA AKTIF ───────────────────────────────────────
        elif pilihan == '4':
            dataset = cari_dataset(db, dataset_aktif)
            clear_screen()
            print(f"--- TAMPILAN DATA | Dataset: '{dataset_aktif}' ---")
            if dataset:
                print(f"Jumlah Elemen : {len(dataset['data'])}")
                print(f"Status        : {'Terurut' if dataset['is_sorted'] else 'Belum Terurut'}")
                print("-" * 40)
                print(dataset["data"])
            else:
                print("(Tidak ada data)")
            input("\nTekan Enter untuk kembali ke menu...")

        # ── 5. SIMPAN DATA KE FILE ────────────────────────────────────────
        elif pilihan == '5':
            clear_screen()
            print("--- SIMPAN DATA ---")
            simpan_ke_file(db)
            input("\nTekan Enter untuk kembali ke menu...")

        # ── 6. MUAT DATA DARI FILE ────────────────────────────────────────
        elif pilihan == '6':
            clear_screen()
            print("--- MUAT DATA ---")
            db_baru = baca_dari_file()
            if db_baru:
                db = db_baru
                dataset_aktif = list(db.keys())[0]
                print(f"\nDataset yang dimuat:")
                tampilkan_semua_dataset(db)
            input("\nTekan Enter untuk kembali ke menu...")

        # ── 7. KELUAR ─────────────────────────────────────────────────────
        elif pilihan == '7':
            simpan_otomatis = input("\nSimpan data sebelum keluar? (y/n): ").strip().lower()
            if simpan_otomatis == 'y':
                simpan_ke_file(db)
            print("\nKeluar dari sistem. Sampai jumpa!")
            break


if __name__ == "__main__":
    main()
