**Aplikasi Pendataan Kegiatan dan Pendaftaran Peserta**

Program Aplikasi berbasis terminal dari Kelompok 5 Kelas B PTIK

Aplikasi console berbasis Python (OOP) untuk mencatat kegiatan program studi, seperti seminar, workshop, dan pelatihan, serta mendaftarkan pesertanya. Project ini dibuat oleh Kelompok 5 sebagai UAS Project Kelompok: Pengembangan Aplikasi Python Berbasis OOP secara Kolaboratif Menggunakan Git & GitHub.

**Tujuan**
1. Membantu panitia mencatat dan mengelola data kegiatan prodi dengan lebih terstruktur.
2. Mencatat pendaftaran peserta dan menjaga agar jumlah peserta tidak melebihi kuota.
3. Memastikan pendataan setiap kegiatan dan peserta dapat terorganisir dengan baik.

**Fitur**
1. Tambah kegiatan: kode kegiatan, nama, tanggal, lokasi, dan kuota.
2. Tampilkan kegiatan: daftar seluruh kegiatan beserta sisa kuota.
3. Cari kegiatan: berdasarkan kode atau nama kegiatan.
4. Ubah kegiatan: mengubah informasi dan kuota kegiatan.
5. Hapus kegiatan: menghapus data kegiatan.
6. Daftar peserta: mendaftarkan peserta (ID peserta, nama, kode kegiatan). Pendaftaran ditolak jika kuota sudah penuh.
7. Lihat peserta: menampilkan peserta yang terdaftar pada suatu kegiatan.
8. Validasi input: input kosong, kuota tidak valid, kode ganda, dan kode kegiatan yang tidak ditemukan akan ditolak dengan pesan yang jelas.

Data disimpan di dictionary Python selama program berjalan. Seluruh data yang dipakai hanya data contoh (dummy).

**Struktur File**

Aplikasi-pendataan-kegiatan/

├── README.md

├── main.py

├── model.py

├── manajemen_data.py

└── menu.py

1. main.py: Membuat objek dan menjalankan menu utama
2. model.py: Class Kegiatan dan Peserta
3. manajemen_data.py: Class ManajemenKegiatan (tambah, tampil, cari, ubah, hapus, daftar peserta, lihat peserta)
4. menu.py: Class Menu untuk tampilan console dan pilihan pengguna
5. README.md: Dokumentasi project

**Cara Menjalankan**
1. Pastikan Python sudah terpasang.
2. Clone repository: git clone (https://github.com/RahmaniaNurulA/Aplikasi-pendataan-kegiatan-dan-pendaftaran-peserta) -> cd Aplikasi-pendataan-kegiatan-dan-pendaftaran-peserta
3. Jalankan aplikasi:
python main.py
4. Pilih menu sesuai angka yang tampil: Kelola Kegiatan, Daftar Peserta, Cari Kegiatan, Lihat Peserta, atau Keluar.

Tidak ada library tambahan yang perlu diinstal.

**Anggota dan Peran**
1. Rahmania Nurul Apriliani - Developer 1 - main.py, pengelolaan repository, code review, merge, README
2. Daffares Putra Ridanta - Developer 2 - model.py
3. Zafri Raziq Firmansyah - Developer 3 - manajemen_data.py
4. Alissya Nurul Hidayah - Developer 4 - menu.py

**Ringkasan Pengujian**
1. Tambah kegiatan baru	- Kegiatan tersimpan dan tampil di daftar	[Berhasil/Gagal]
2. Tambah kegiatan dengan kode yang sudah ada - Ditolak, muncul pesan kode sudah dipakai	[Berhasil/Gagal]
3. Cari kegiatan yang ada - Data kegiatan ditampilkan	[Berhasil/Gagal]
4. Cari kegiatan yang tidak ada	- Muncul pesan data tidak ditemukan	[Berhasil/Gagal]
5. Daftar peserta saat kuota tersedia	- Peserta terdaftar, sisa kuota berkurang	[Berhasil/Gagal]
6. Daftar peserta saat kuota penuh - Pendaftaran ditolak, muncul pesan kuota penuh	[Berhasil/Gagal]
7. Daftar peserta ke kegiatan yang tidak ada - Ditolak, muncul pesan kegiatan tidak ditemukan	[Berhasil/Gagal]
8. Ubah informasi dan kuota kegiatan - Data berubah sesuai input	[Berhasil/Gagal]
9. Input tidak valid (kuota huruf atau negatif) - Ditolak, pengguna diminta mengulang input	[Berhasil/Gagal]
10. Hapus kegiatan - Kegiatan hilang dari daftar	[Berhasil/Gagal]
