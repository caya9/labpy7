class DataMahasiswa:
    def __init__(self):
        self.data = {}     # menyimpan data mhs: {"nama": nilai}

    # -----------------------------
    def tambah(self, nama, nilai):
        if nama in self.data:
            print(f"Data atas nama {nama} sudah ada!")
        else:
            self.data[nama] = nilai
            print(f"Data {nama} berhasil ditambahkan.")

    # -----------------------------
    def tampilkan(self):
        if not self.data:
            print("Belum ada data mahasiswa.")
        else:
            print("\nDaftar Nilai Mahasiswa:")
            for nama, nilai in self.data.items():
                print(f"- {nama} : {nilai}")

    # -----------------------------
    def hapus(self, nama):
        if nama in self.data:
            del self.data[nama]
            print(f"Data {nama} berhasil dihapus.")
        else:
            print(f"Data {nama} tidak ditemukan.")

    # -----------------------------
    def ubah(self, nama, nilai_baru):
        if nama in self.data:
            self.data[nama] = nilai_baru
            print(f"Data {nama} berhasil diubah.")
        else:
            print(f"Data {nama} tidak ditemukan.")


# =============================
# PROGRAM UTAMA
# =============================
if __name__ == "__main__":
    app = DataMahasiswa()

    while True:
        print("\n=== MENU ===")
        print("1. Tambah Data")
        print("2. Tampilkan Data")
        print("3. Hapus Data")
        print("4. Ubah Data")
        print("5. Keluar")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            nama = input("Masukkan nama: ")
            nilai = input("Masukkan nilai: ")
            app.tambah(nama, nilai)

        elif pilih == "2":
            app.tampilkan()

        elif pilih == "3":
            nama = input("Masukkan nama yang akan dihapus: ")
            app.hapus(nama)

        elif pilih == "4":
            nama = input("Masukkan nama yang akan diubah: ")
            nilai = input("Masukkan nilai baru: ")
            app.ubah(nama, nilai)

        elif pilih == "5":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid!")
