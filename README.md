# m00ve – Sistem Pengelolaan dan Penggunaan Ruang Kelas FMIPA UNRAM

**m00ve** merupakan aplikasi berbasis web untuk mengelola penggunaan dan peminjaman ruang kelas di Fakultas Matematika dan Ilmu Pengetahuan Alam (FMIPA), Universitas Mataram. Aplikasi ini dikembangkan sebagai contoh praktikum menggunakan HTML, CSS, Python Flask, dan MySQL.

## Fitur Aplikasi

### 1. Mahasiswa
- Login menggunakan NIM.
- Mencari ruang kelas yang tersedia berdasarkan tanggal dan jam.
- Mengajukan reservasi ruang kelas.
- Melihat status pengajuan reservasi.

### 2. Admin
- Login menggunakan email.
- Mengakses dashboard pengelolaan.
- Mengelola data ruang kelas (tambah, maintenance, dan hapus).
- Mengelola jadwal perkuliahan.
- Menyetujui atau menolak pengajuan reservasi mahasiswa.

### 3. Ketentuan Ketersediaan Ruang

Ruang kelas dinyatakan tersedia apabila memenuhi seluruh ketentuan berikut:
- Tidak sedang dalam status maintenance.
- Tidak memiliki jadwal perkuliahan pada waktu yang dipilih.
- Tidak memiliki reservasi lain dengan status **Disetujui** pada waktu yang sama.

**Catatan:** Fitur registrasi mahasiswa, edit data ruang dan jadwal, perlindungan CSRF, serta foto ruang belum diimplementasikan agar contoh praktikum tetap sederhana.

---

## Instalasi dan Konfigurasi

### 1. Membuat Database MySQL

1. Buka **MySQL Workbench** dan hubungkan ke MySQL Server.
2. Pilih **File → Open SQL Script**.
3. Buka file `database/db_moove.sql`.
4. Klik ikon petir (**Execute**) untuk menjalankan SQL Script.
5. Refresh panel **Schemas** dan pastikan database `db_moove` sudah muncul.
6. Uji database menggunakan query berikut:

```sql
USE db_moove;
SELECT * FROM ruang;
```

**Penting:** Database tetap tersimpan di MySQL Server. Python tidak mengimpor database, melainkan membuat koneksi ke MySQL dan menjalankan query SQL untuk mengakses serta mengelola data.

### 2. Menyiapkan Python

Buka folder proyek menggunakan **Visual Studio Code**, kemudian buka terminal pada direktori utama proyek.

Jalankan perintah berikut untuk membuat dan mengaktifkan virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

Selanjutnya, instal seluruh dependency yang dibutuhkan:

```bash
pip install -r requirements.txt
```

**Catatan:** Jika perintah `python` tidak dikenali oleh terminal, gunakan `py` sebagai penggantinya.

### 3. Mengatur Koneksi Database

Salin file `.env.example`, kemudian buat file baru bernama `.env` pada direktori utama proyek.

Sesuaikan konfigurasi berikut dengan akun MySQL lokal:

```text
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=G1F02510041andayu!
DB_NAME=db_moove
SECRET_KEY=ganti-dengan-kunci-acak-lokal
```

Keterangan:
- `DB_HOST`: Alamat server MySQL.
- `DB_PORT`: Port MySQL yang digunakan.
- `DB_USER`: Username MySQL.
- `DB_PASSWORD`: Password akun MySQL.
- `DB_NAME`: Nama database yang digunakan.
- `SECRET_KEY`: Kunci rahasia untuk konfigurasi keamanan Flask.

**Penting:** Jangan membagikan file `.env` atau mengunggahnya ke repositori publik karena berisi informasi konfigurasi pribadi.

### 4. Menjalankan Aplikasi

Pastikan MySQL Server dalam keadaan aktif dan virtual environment sudah diaktifkan.

Jalankan aplikasi menggunakan perintah:

```bash
python app.py
```

Jika aplikasi berhasil dijalankan, buka browser dan akses alamat berikut:

**http://127.0.0.1:5000/**

### 5. Menguji Aplikasi

Lakukan pengujian untuk memastikan aplikasi terhubung dengan database MySQL.

1. Buka website dan periksa data contoh yang ditampilkan.
2. Tambahkan transaksi atau reservasi melalui formulir website.
3. Buka MySQL Workbench dan jalankan query berikut:

```sql
SELECT * FROM db_moove.reservasi;
```

4. Periksa apakah data reservasi berhasil tersimpan.
5. Hapus salah satu data melalui website.
6. Jalankan kembali query tersebut untuk memastikan perubahan data berhasil diterapkan pada database.

---

## Struktur Folder

Berikut merupakan struktur direktori proyek m00ve:

```text
m00ve/
├── app.py
├── seed.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
│
├── database/
│   └── db_moove.sql
│
├── templates/
│   ├── base.html
│   ├── dashboard.html
│   ├── jadwal.html
│   ├── login.html
│   ├── reservasi.html
│   └── ruang.html
│
└── static/
    └── css/
        └── style.css
```

**Catatan:** Folder `venv` dan file `.env` dibuat secara mandiri saat proses instalasi dan konfigurasi proyek.