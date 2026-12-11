class Kegiatan:
    def __init__(self, kode, nama, tanggal, lokasi, kuota):
        self.kode = kode
        self.nama = nama
        self.tanggal = tanggal
        self.lokasi = lokasi
        self.kuota = kuota

    def tampilkan_info(self):
        return (
            f"Kode Kegiatan: {self.kode}\n"
            f"Nama Kegiatan: {self.nama}\n"
            f"Tanggal: {self.tanggal}\n"
            f"Lokasi: {self.lokasi}\n"
            f"Kuota: {self.kuota}\n"
        )

    def __str__(self):
        return self.tampilkan_info()


class Peserta:
    def __init__(self, id_peserta, nama, kode_kegiatan):
        self.id_peserta = id_peserta
        self.nama = nama
        self.kode_kegiatan = kode_kegiatan

    def tampilkan_info(self):
        return (
            f"ID Peserta: {self.id_peserta}\n"
            f"Nama: {self.nama}\n"
            f"Kode Kegiatan: {self.kode_kegiatan}\n"
        )

    def __str__(self):
        return self.tampilkan_info()