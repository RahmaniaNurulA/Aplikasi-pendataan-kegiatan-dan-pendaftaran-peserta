class ManajemenKegiatan:
    def __init__(self):
        self.data_kegiatan = {}
        self.data_peserta = {}

    def tambah(self, kegiatan):
        if kegiatan.kode in self.data_kegiatan:
            return False
        self.data_kegiatan[kegiatan.kode] = kegiatan
        return True

    def tampilkan(self):
        return list(self.data_kegiatan.values())

    def cari(self, kata):
        kata = kata.lower()
        hasil = []
        for kegiatan in self.data_kegiatan.values():
            kode = kegiatan.kode.lower()
            nama = kegiatan.nama.lower()
            if kata == kode or kata in nama:
                hasil.append(kegiatan)
        return hasil

    def jumlah_peserta(self, kode):
        jumlah = 0
        for peserta in self.data_peserta.values():
            if peserta.kode_kegiatan == kode:
                jumlah += 1
        return jumlah

    def ubah(self, kode, nama, tanggal, lokasi, kuota):
        kegiatan = self.data_kegiatan.get(kode)
        if kegiatan is None:
            return False
        if kuota < self.jumlah_peserta(kode):
            return False
        kegiatan.nama = nama
        kegiatan.tanggal = tanggal
        kegiatan.lokasi = lokasi
        kegiatan.kuota = kuota
        return True

    def hapus(self, kode):
        if kode not in self.data_kegiatan:
            return False
        del self.data_kegiatan[kode]
        for id_peserta in list(self.data_peserta):
            if self.data_peserta[id_peserta].kode_kegiatan == kode:
                del self.data_peserta[id_peserta]
        return True

    def daftar_peserta(self, peserta):
        if peserta.kode_kegiatan not in self.data_kegiatan:
            return "Kegiatan tidak ditemukan"
        if peserta.id_peserta in self.data_peserta:
            return "ID peserta sudah terdaftar"
        kegiatan = self.data_kegiatan[peserta.kode_kegiatan]
        if self.jumlah_peserta(kegiatan.kode) >= kegiatan.kuota:
            return "Kuota penuh, pendaftaran ditolak"
        self.data_peserta[peserta.id_peserta] = peserta
        return "Pendaftaran berhasil"

    def lihat_peserta(self, kode):
        hasil = []
        for peserta in self.data_peserta.values():
            if peserta.kode_kegiatan == kode:
                hasil.append(peserta)
        return hasil

if __name__ == "__main__":
    from types import SimpleNamespace

    data = ManajemenKegiatan()
    kg = SimpleNamespace(kode="KG01", nama="Seminar AI",
                         tanggal="15-01-2027", lokasi="Aula", kuota=1)
    p1 = SimpleNamespace(id_peserta="P01", nama="Budi",
                         kode_kegiatan="KG01")
    p2 = SimpleNamespace(id_peserta="P02", nama="Sari",
                         kode_kegiatan="KG01")

    print("Tambah:", data.tambah(kg))
    print("Tambah lagi:", data.tambah(kg))
    print("Cari:", len(data.cari("seminar")))
    print("Daftar 1:", data.daftar_peserta(p1))
    print("Daftar 2:", data.daftar_peserta(p2))
    print("Hapus:", data.hapus("KG01"))
