from model import Kegiatan, Peserta
 
 
class Menu:
    def __init__(self, manajemen):
        self.manajemen = manajemen
 
    def input_angka(self, teks):
        while True:
            try:
                return int(input(teks))
            except ValueError:
                print("Input harus berupa angka")
 
    def tambah_kegiatan(self):
        kode = input("Kode kegiatan: ")
        nama = input("Nama kegiatan: ")
        tanggal = input("Tanggal: ")
        lokasi = input("Lokasi: ")
        kuota = self.input_angka("Kuota: ")
        kegiatan = Kegiatan(kode, nama, tanggal, lokasi, kuota)
        if kuota <= 0:
            print("Kuota harus lebih dari 0")
        elif self.manajemen.tambah(kegiatan):
            print("Kegiatan berhasil ditambahkan")
        else:
            print("Kode kegiatan sudah ada")
 
    def tampilkan_kegiatan(self):
        daftar = self.manajemen.tampilkan()
        if not daftar:
            print("Belum ada kegiatan")
        for kegiatan in daftar:
            print(kegiatan.tampilkan_info())
 
    def ubah_kegiatan(self):
        kode = input("Kode kegiatan yang diubah: ")
        nama = input("Nama baru: ")
        tanggal = input("Tanggal baru: ")
        lokasi = input("Lokasi baru: ")
        kuota = self.input_angka("Kuota baru: ")
        if self.manajemen.ubah(kode, nama, tanggal, lokasi, kuota):
            print("Kegiatan berhasil diubah")
        else:
            print("Gagal: kode salah atau kuota terlalu kecil")
 
    def hapus_kegiatan(self):
        kode = input("Kode kegiatan yang dihapus: ")
        if self.manajemen.hapus(kode):
            print("Kegiatan berhasil dihapus")
        else:
            print("Kegiatan tidak ditemukan")
 
    def kelola_kegiatan(self):
        while True:
            print("--- KELOLA KEGIATAN ---")
            print("1. Tambah Kegiatan")
            print("2. Tampilkan Kegiatan")
            print("3. Ubah Kegiatan")
            print("4. Hapus Kegiatan")
            print("0. Kembali")
            pilihan = input("Pilih: ")
            if pilihan == "1":
                self.tambah_kegiatan()
            elif pilihan == "2":
                self.tampilkan_kegiatan()
            elif pilihan == "3":
                self.ubah_kegiatan()
            elif pilihan == "4":
                self.hapus_kegiatan()
            elif pilihan == "0":
                break
            else:
                print("Pilihan tidak valid")
 
    def daftar_peserta(self):
        id_peserta = input("ID peserta: ")
        nama = input("Nama peserta: ")
        kode = input("Kode kegiatan: ")
        peserta = Peserta(id_peserta, nama, kode)
        print(self.manajemen.daftar_peserta(peserta))
 
    def cari_kegiatan(self):
        kata = input("Kode atau nama kegiatan: ")
        hasil = self.manajemen.cari(kata)
        if not hasil:
            print("Kegiatan tidak ditemukan")
        for kegiatan in hasil:
            print(kegiatan.tampilkan_info())
 
    def lihat_peserta(self):
        kode = input("Kode kegiatan: ")
        hasil = self.manajemen.lihat_peserta(kode)
        if not hasil:
            print("Belum ada peserta")
        for peserta in hasil:
            print(peserta.tampilkan_info())
 
    def jalankan(self):
        while True:
            print("=== APLIKASI SEMINAR DAN WORKSHOP ===")
            print("1. Kelola Kegiatan")
            print("2. Daftar Peserta")
            print("3. Cari Kegiatan")
            print("4. Lihat Peserta")
            print("0. Keluar")
            pilihan = input("Pilih menu: ")
            if pilihan == "1":
                self.kelola_kegiatan()
            elif pilihan == "2":
                self.daftar_peserta()
            elif pilihan == "3":
                self.cari_kegiatan()
            elif pilihan == "4":
                self.lihat_peserta()
            elif pilihan == "0":
                print("Program selesai")
                break
            else:
                print("Pilihan tidak valid")
