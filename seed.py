"""Mengisi data awal (admin, mahasiswa, ruang, jadwal). Jalankan sekali: python seed.py"""
from datetime import date
from werkzeug.security import generate_password_hash as h
from app import query

if query("SELECT 1 AS x FROM pengelola LIMIT 1", one=True):
    raise SystemExit("Data awal sudah ada, tidak ada yang diubah.")
query("INSERT INTO pengelola (nama, email, password, no_telp) VALUES (%s,%s,%s,%s)",
      ("Bu Kadek", "admin@moove.test", h("admin123"), "081234567890"), commit=True)
query("INSERT INTO pengguna (nim, nama, prodi, email, password) VALUES (%s,%s,%s,%s,%s)",
      ("220123456", "Lio", "Matematika", "lio@moove.test", h("mahasiswa123")), commit=True)
ids = [query("""INSERT INTO ruang (nama_ruang, gedung, kapasitas, fasilitas, status_ruang)
        VALUES (%s,%s,%s,%s,%s)""", r, commit=True) for r in [
    ("R.101", "Gedung A", 40, "Proyektor, AC, Papan tulis", "Tersedia"),
    ("R.102", "Gedung A", 30, "Proyektor, AC", "Tersedia"),
    ("R.103", "Gedung B", 50, "Proyektor, AC, Sound system", "Tersedia"),
    ("R.104", "Gedung B", 40, "Proyektor", "Maintenance")]]
query("""INSERT INTO jadwal_kuliah (id_ruang, prodi, kelas, mata_kuliah, dosen, tanggal, jam_mulai, jam_selesai)
    VALUES (%s,'Matematika','A','Kalkulus II','Dr. Contoh',%s,'08:00','10:00')""",
      (ids[0], date.today().isoformat()), commit=True)
print("Selesai. Admin: admin@moove.test / admin123 | Mahasiswa: 220123456 / mahasiswa123")
