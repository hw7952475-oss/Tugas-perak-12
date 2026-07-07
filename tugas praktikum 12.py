def tampilkan_menu():
    print("\n=== SISTEM NILAI MAHASISWA ===")
    print("1. Tambah Data")
    print("2. Tampilkan Data")
    print("3. Hapus Data")
    print("4. Keluar")


def tambah_data(data):
    nim = input("Masukkan NIM: ")

    try:
        nilai = float(input("Masukkan Nilai: "))
        data[nim] = nilai
        print("Data berhasil ditambahkan.")
    except ValueError:
        print("Nilai harus berupa angka.")


def tampilkan_data(data):
    if not data:
        print("Data kosong.")
    else:
        print("\nData Mahasiswa")
        for nim, nilai in data.items():
            print(f"{nim} : {nilai}")


def hapus_data(data):
    nim = input("Masukkan NIM yang akan dihapus: ")

    if nim in data:
        del data[nim]
        print("Data berhasil dihapus.")
    else:
        print("NIM tidak ditemukan.")


def main():
    data = {}

    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tambah_data(data)
        elif pilihan == "2":
            tampilkan_data(data)
        elif pilihan == "3":
            hapus_data(data)
        elif pilihan == "4":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid.")


main()