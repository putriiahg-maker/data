import csv
import os

FILE_CSV = "data_mahasiswa.csv"
FIELDS = ["NIM", "Nama", "Program Studi"]


def baca_data():
    """Membaca seluruh data mahasiswa dari file CSV."""
    if not os.path.exists(FILE_CSV):
        return []
    with open(FILE_CSV, "r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def tulis_data(data):
    """Menulis ulang seluruh data mahasiswa ke file CSV."""
    with open(FILE_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(data)


def cari_index(data, nim):
    for i, mhs in enumerate(data):
        if mhs["NIM"] == nim:
            return i
    return -1


def tampilkan_data():
    data = baca_data()
    if not data:
        print("\nBelum ada data mahasiswa.")
        return
    print("\n" + "=" * 70)
    print(f"{'No':<4}{'NIM':<18}{'Nama':<28}{'Program Studi'}")
    print("=" * 70)
    for i, mhs in enumerate(data, 1):
        print(f"{i:<4}{mhs['NIM']:<18}{mhs['Nama']:<28}{mhs['Program Studi']}")
    print("=" * 70)


def tambah_data():
    data = baca_data()
    nim = input("NIM           : ").strip()
    if not nim:
        print("NIM tidak boleh kosong.")
        return
    if cari_index(data, nim) != -1:
        print("NIM sudah terdaftar!")
        return
    nama = input("Nama          : ").strip()
    prodi = input("Program Studi : ").strip()
    if not nama or not prodi:
        print("Nama dan Program Studi tidak boleh kosong.")
        return
    data.append({"NIM": nim, "Nama": nama, "Program Studi": prodi})
    tulis_data(data)
    print("Data berhasil ditambahkan.")


def ubah_data():
    data = baca_data()
    nim = input("Masukkan NIM yang akan diubah: ").strip()
    idx = cari_index(data, nim)
    if idx == -1:
        print("NIM tidak ditemukan.")
        return
    mhs = data[idx]
    print(f"Data saat ini: {mhs['Nama']} - {mhs['Program Studi']}")
    print("(Kosongkan jika tidak ingin mengubah)")
    nama = input("Nama baru          : ").strip()
    prodi = input("Program Studi baru : ").strip()
    if nama:
        mhs["Nama"] = nama
    if prodi:
        mhs["Program Studi"] = prodi
    tulis_data(data)
    print("Data berhasil diubah.")


def hapus_data():
    data = baca_data()
    nim = input("Masukkan NIM yang akan dihapus: ").strip()
    idx = cari_index(data, nim)
    if idx == -1:
        print("NIM tidak ditemukan.")
        return
    konfirmasi = input(f"Hapus data {data[idx]['Nama']}? (y/n): ").strip().lower()
    if konfirmasi == "y":
        data.pop(idx)
        tulis_data(data)
        print("Data berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")


def main():
    while True:
        print("\n=== PENGELOLAAN DATA MAHASISWA ===")
        print("1. Tampilkan seluruh data mahasiswa")
        print("2. Menambah data mahasiswa")
        print("3. Mengubah data mahasiswa")
        print("4. Menghapus data mahasiswa")
        print("5. Keluar")
        pilihan = input("Pilih menu (1-5): ").strip()

        if pilihan == "1":
            tampilkan_data()
        elif pilihan == "2":
            tambah_data()
        elif pilihan == "3":
            ubah_data()
        elif pilihan == "4":
            hapus_data()
        elif pilihan == "5":
            print("Terima kasih!")
            break
        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    main()