"""
================================================================================
Nama Program    : Sistem Integrasi Algoritma - Refactor ke Dictionary (Tugas 9)
Nama Developer  : Gibran
NIM             : 301250011
Tanggal Pembuatan: 10/06/2026
Nama File       : tugas9.py
================================================================================
Deskripsi:
  Refactor dari Tugas 7. Data kini disimpan dalam dictionary untuk memungkinkan
  penyimpanan multi-dataset bernama, serta pencarian yang lebih terstruktur.
================================================================================
"""

import random
import os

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

# --- STRUKTUR DATA DICTIONARY ---
# Format database:
# {
#   "nama_dataset": {
#       "data"     : [list of int],
#       "is_sorted": bool
#   },
#   ...
# }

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
    """Menampilkan semua dataset yang tersimpan di database."""
    if not db:
        print("  (Belum ada dataset)")
        return
    for nama, info in db.items():
        status = "Terurut" if info["is_sorted"] else "Belum Terurut"
        print(f"  [{nama}]  {len(info['data'])} elemen  |  Status: {status}")


# --- MENU ---

def menu(db: dict, aktif: str):
    print("=" * 50)
    print("   SISTEM INTEGRASI ALGORITMA - TUGAS 9   ")
    print("   (Struktur Dictionary)")
    print("=" * 50)
    print(f"  Dataset Aktif : {aktif if aktif else '-'}")
    print("=" * 50)
    print("1. Kelola Dataset (Buat / Pilih / Lihat Semua)")
    print("2. Sorting (Bubble vs Insertion)")
    print("3. Searching (Linear vs Binary)")
    print("4. Tampilkan Data Aktif")
    print("5. Cari Dataset berdasarkan Nama")
    print("6. Keluar")
    print("=" * 50)


def main():
    # Database utama dalam bentuk dictionary
    db = {}

    # Buat dataset default agar program langsung bisa digunakan
    data_default = [random.randint(1, 100) for _ in range(20)]
    buat_dataset_baru(db, "default", data_default)
    dataset_aktif = "default"

    while True:
        clear_screen()
        menu(db, dataset_aktif)
        pilihan = input("Pilih menu (1-6): ").strip()

        # ── 1. KELOLA DATASET ──────────────────────────────────────────────
        if pilihan == '1':
            clear_screen()
            print("--- KELOLA DATASET ---")
            print("1. Buat dataset baru (random 20 angka)")
            print("2. Buat dataset baru (input manual)")
            print("3. Pilih dataset aktif")
            print("4. Lihat semua dataset")
            sub = input("Pilih: ").strip()

            if sub == '1':
                nama = input("Nama dataset baru: ").strip()
                if not nama:
                    print("[ERROR] Nama tidak boleh kosong.")
                else:
                    data_baru = [random.randint(1, 100) for _ in range(20)]
                    buat_dataset_baru(db, nama, data_baru)
                    dataset_aktif = nama
                    print(f"\n[BERHASIL] Dataset '{nama}' dibuat dengan 20 data random.")
                    print(db[nama]["data"])

            elif sub == '2':
                nama = input("Nama dataset baru: ").strip()
                if not nama:
                    print("[ERROR] Nama tidak boleh kosong.")
                else:
                    raw = input("Masukkan angka (pisahkan spasi): ")
                    try:
                        data_baru = [int(x) for x in raw.split()]
                        if len(data_baru) < 20:
                            print(f"[PERINGATAN] Hanya {len(data_baru)} elemen (minimal 20).")
                        buat_dataset_baru(db, nama, data_baru)
                        dataset_aktif = nama
                        print(f"\n[BERHASIL] Dataset '{nama}' disimpan ({len(data_baru)} elemen).")
                    except ValueError:
                        print("[ERROR] Input salah! Gunakan angka saja.")

            elif sub == '3':
                print("\nDataset tersedia:")
                tampilkan_semua_dataset(db)
                nama = input("\nMasukkan nama dataset yang ingin diaktifkan: ").strip()
                if nama in db:
                    dataset_aktif = nama
                    print(f"[BERHASIL] Dataset '{nama}' kini aktif.")
                else:
                    print(f"[ERROR] Dataset '{nama}' tidak ditemukan.")

            elif sub == '4':
                print("\nSemua Dataset:")
                tampilkan_semua_dataset(db)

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

            print(f"Bubble Sort    : {c_bubble} perbandingan  → hasil: {d_bubble}")
            print(f"Insertion Sort : {c_insertion} perbandingan  → hasil: {d_insertion}")

            # Update dictionary dengan hasil pengurutan
            db[dataset_aktif]["data"] = d_insertion
            db[dataset_aktif]["is_sorted"] = True

            print("\n[HASIL] Data berhasil diurutkan dan disimpan ke dataset.")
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

        # ── 5. CARI DATASET BERDASARKAN NAMA ─────────────────────────────
        elif pilihan == '5':
            clear_screen()
            print("--- CARI DATASET ---")
            nama = input("Masukkan nama dataset: ").strip()
            hasil = cari_dataset(db, nama)
            if hasil:
                status = "Terurut" if hasil["is_sorted"] else "Belum Terurut"
                print(f"\n[DITEMUKAN] Dataset '{nama}'")
                print(f"  Jumlah Elemen : {len(hasil['data'])}")
                print(f"  Status        : {status}")
                print(f"  Data          : {hasil['data']}")
            else:
                print(f"\n[TIDAK DITEMUKAN] Dataset '{nama}' tidak ada dalam database.")
            input("\nTekan Enter untuk kembali ke menu...")

        # ── 6. KELUAR ─────────────────────────────────────────────────────
        elif pilihan == '6':
            print("\nKeluar dari sistem. Sampai jumpa!")
            break


if __name__ == "__main__":
    main()
