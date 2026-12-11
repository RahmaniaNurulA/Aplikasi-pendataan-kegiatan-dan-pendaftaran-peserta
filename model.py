
class Kegiatan:
    def __init__(self, kode_kegiatan, nama_kegiatan, tanggal, lokasi, kuota):
        self.kode_kegiatan = kode_kegiatan
        self.nama_kegiatan = nama_kegiatan
        self.tanggal = tanggal
        self.lokasi = lokasi
        self.kuota = kuota

    def __str__(self):
        return (
            f"Kode Kegiatan: {self.kode_kegiatan}\n"
            f"Nama Kegiatan: {self.nama_kegiatan}\n"
            f"Tanggal: {self.tanggal}\n"
            f"Lokasi: {self.lokasi}\n"
            f"Kuota: {self.kuota}"
        )


class Peserta:
    def __init__(self, id_peserta, nama, kode_kegiatan):
        self.id_peserta = id_peserta
        self.nama = nama
        self.kode_kegiatan = kode_kegiatan

    def __str__(self):
        return (
            f"ID Peserta: {self.id_peserta}\n"
            f"Nama: {self.nama}\n"
            f"Kode Kegiatan: {self.kode_kegiatan}"
        )
