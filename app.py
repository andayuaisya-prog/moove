import os
from datetime import date
from functools import wraps

import mysql.connector
from dotenv import load_dotenv
from flask import Flask, flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash

load_dotenv()
app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "kunci-lokal-ganti-nanti")
JAM = [f"{h:02d}:00" for h in range(7, 19)]
STATUS = ("Menunggu", "Disetujui", "Ditolak")


def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "db_moove"),
    )


def query(sql, params=(), one=False, commit=False):
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    try:
        cur.execute(sql, params)
        if commit:
            conn.commit()
            return cur.lastrowid
        return cur.fetchone() if one else cur.fetchall()
    finally:
        cur.close()
        conn.close()


@app.template_filter("jam")
def jam(v):
    s = int(v.total_seconds())
    return f"{s // 3600:02d}.{s % 3600 // 60:02d}"


@app.template_filter("tgl")
def tgl(d):
    return d.strftime("%d-%m-%Y")


def login_required(peran=None):
    def deco(f):
        @wraps(f)
        def w(*a, **k):
            if "peran" not in session:
                return redirect(url_for("login"))
            if peran and session["peran"] != peran:
                flash("Halaman ini hanya untuk " + peran + ".", "error")
                return redirect(url_for("dashboard"))
            return f(*a, **k)
        return w
    return deco


def ruang_tersedia(tanggal, mulai, selesai):
    """Ruang tidak Maintenance, tidak bentrok jadwal kuliah maupun reservasi Disetujui."""
    return query("""
        SELECT r.* FROM ruang r WHERE r.status_ruang <> 'Maintenance'
        AND NOT EXISTS (SELECT 1 FROM jadwal_kuliah j WHERE j.id_ruang = r.id_ruang
            AND j.tanggal = %s AND j.jam_mulai < %s AND j.jam_selesai > %s)
        AND NOT EXISTS (SELECT 1 FROM reservasi v WHERE v.id_ruang = r.id_ruang
            AND v.tanggal_penggunaan = %s AND v.status_reservasi = 'Disetujui'
            AND v.jam_mulai < %s AND v.jam_selesai > %s)
        ORDER BY r.gedung, r.nama_ruang
    """, (tanggal, selesai, mulai, tanggal, selesai, mulai))


def daftar_reservasi(status=None, id_user=None, limit=None):
    sql = """SELECT v.*, r.nama_ruang, r.gedung, p.nama AS pemohon, p.nim, s.catatan
        FROM reservasi v JOIN ruang r ON r.id_ruang = v.id_ruang
        JOIN pengguna p ON p.id_user = v.id_user
        LEFT JOIN persetujuan s ON s.id_reservasi = v.id_reservasi WHERE 1=1"""
    par = []
    if status:
        sql += " AND v.status_reservasi = %s"
        par.append(status)
    if id_user:
        sql += " AND v.id_user = %s"
        par.append(id_user)
    sql += " ORDER BY v.tanggal_pengajuan DESC, v.id_reservasi DESC"
    if limit:
        sql += f" LIMIT {int(limit)}"
    return query(sql, tuple(par))


@app.route("/")
def home():
    return redirect(url_for("dashboard"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        peran = request.form.get("peran", "mahasiswa")
        ident = request.form.get("ident", "").strip()
        pw = request.form.get("password", "")
        if peran == "admin":
            u = query("SELECT * FROM pengelola WHERE email = %s", (ident,), one=True)
            kunci = "id_pengelola"
        else:
            peran = "mahasiswa"
            u = query("SELECT * FROM pengguna WHERE nim = %s", (ident,), one=True)
            kunci = "id_user"
        if u and (check_password_hash(u["password"], pw)
                  if u["password"].startswith(("scrypt:", "pbkdf2:"))
                  else u["password"] == pw):
            session.clear()
            session.update(peran=peran, id=u[kunci], nama=u["nama"])
            return redirect(url_for("dashboard"))
        flash("NIM/email atau kata sandi salah.", "error")
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/dashboard")
@login_required()
def dashboard():
    terbaru = None
    if session["peran"] == "admin":
        s = query("""SELECT (SELECT COUNT(*) FROM ruang) AS total,
            (SELECT COUNT(*) FROM ruang WHERE status_ruang = 'Tersedia') AS tersedia,
            (SELECT COUNT(*) FROM reservasi WHERE status_reservasi = 'Menunggu') AS menunggu""", one=True)
        terbaru = daftar_reservasi(limit=3)
    else:
        s = query("""SELECT COUNT(*) AS menunggu FROM reservasi
            WHERE id_user = %s AND status_reservasi = 'Menunggu'""", (session["id"],), one=True)
    return render_template("dashboard.html", s=s, terbaru=terbaru)


@app.route("/ruang")
@login_required()
def ruang():
    if session["peran"] == "admin":
        data = query("SELECT * FROM ruang ORDER BY gedung, nama_ruang")
        return render_template("ruang.html", data=data)
    f = {k: request.args.get(k, "") for k in ("tanggal", "mulai", "selesai")}
    hasil = None
    if f["tanggal"] and f["mulai"] and f["selesai"]:
        if f["mulai"] >= f["selesai"]:
            flash("Jam selesai harus setelah jam mulai.", "error")
        else:
            hasil = ruang_tersedia(f["tanggal"], f["mulai"], f["selesai"])
    return render_template("ruang.html", f=f, hasil=hasil, jam=JAM, today=date.today().isoformat())


@app.post("/ruang/tambah")
@login_required("admin")
def ruang_tambah():
    f = request.form
    nama, gedung = f.get("nama_ruang", "").strip(), f.get("gedung", "").strip()
    try:
        kap = int(f.get("kapasitas", ""))
    except ValueError:
        kap = 0
    if not nama or not gedung or kap <= 0:
        flash("Nama ruang, gedung, dan kapasitas (angka > 0) wajib diisi.", "error")
    else:
        query("""INSERT INTO ruang (nama_ruang, gedung, kapasitas, fasilitas, status_ruang)
            VALUES (%s, %s, %s, %s, 'Tersedia')""",
              (nama, gedung, kap, f.get("fasilitas", "").strip() or "-"), commit=True)
        flash("Ruang berhasil ditambahkan.", "success")
    return redirect(url_for("ruang"))


@app.post("/ruang/<int:id_ruang>/status")
@login_required("admin")
def ruang_status(id_ruang):
    st = request.form.get("status_ruang")
    if st in ("Tersedia", "Maintenance"):
        query("UPDATE ruang SET status_ruang = %s WHERE id_ruang = %s", (st, id_ruang), commit=True)
        flash("Status ruang diperbarui.", "success")
    return redirect(url_for("ruang"))


@app.post("/ruang/<int:id_ruang>/hapus")
@login_required("admin")
def ruang_hapus(id_ruang):
    try:
        query("DELETE FROM ruang WHERE id_ruang = %s", (id_ruang,), commit=True)
        flash("Ruang dihapus.", "success")
    except mysql.connector.Error:
        flash("Ruang tidak bisa dihapus karena masih dipakai jadwal atau reservasi. Ubah statusnya ke Maintenance.", "error")
    return redirect(url_for("ruang"))


@app.route("/reservasi")
@login_required()
def reservasi():
    status = request.args.get("status", "Menunggu")
    if status not in STATUS:
        status = "Menunggu"
    adm = session["peran"] == "admin"
    data = daftar_reservasi(status, None if adm else session["id"])
    form = None
    if not adm:
        form = {k: request.args.get(k, "") for k in ("ruang_id", "tanggal", "mulai", "selesai")}
        form["ruang"] = query("SELECT * FROM ruang WHERE status_ruang <> 'Maintenance' ORDER BY gedung, nama_ruang")
    return render_template("reservasi.html", status=status, statuses=STATUS, data=data,
                           form=form, jam=JAM, today=date.today().isoformat())


@app.post("/reservasi/ajukan")
@login_required("mahasiswa")
def ajukan():
    f = request.form
    try:
        rid, jml = int(f.get("id_ruang", "")), int(f.get("jumlah_peserta", ""))
    except ValueError:
        rid = jml = 0
    tanggal, mulai, selesai = f.get("tanggal", ""), f.get("jam_mulai", ""), f.get("jam_selesai", "")
    perlu = f.get("keperluan", "").strip()
    err = None
    if not (rid and tanggal and mulai and selesai and perlu and jml > 0):
        err = "Semua kolom wajib diisi, jumlah peserta harus lebih dari 0."
    elif mulai >= selesai:
        err = "Jam selesai harus setelah jam mulai."
    elif tanggal < date.today().isoformat():
        err = "Tanggal penggunaan tidak boleh sebelum hari ini."
    else:
        r = query("SELECT * FROM ruang WHERE id_ruang = %s", (rid,), one=True)
        if not r or jml > r["kapasitas"]:
            err = "Ruang tidak valid atau jumlah peserta melebihi kapasitas."
        elif rid not in [x["id_ruang"] for x in ruang_tersedia(tanggal, mulai, selesai)]:
            err = "Ruang sudah dipakai atau tidak tersedia pada waktu tersebut."
    if err:
        flash(err, "error")
        return redirect(url_for("reservasi", ruang_id=rid or "", tanggal=tanggal, mulai=mulai, selesai=selesai))
    query("""INSERT INTO reservasi (id_user, id_ruang, tanggal_penggunaan, jam_mulai, jam_selesai,
        keperluan, jumlah_peserta) VALUES (%s, %s, %s, %s, %s, %s, %s)""",
          (session["id"], rid, tanggal, mulai, selesai, perlu[:150], jml), commit=True)
    flash("Reservasi diajukan. Tunggu persetujuan admin.", "success")
    return redirect(url_for("reservasi"))


@app.post("/reservasi/<int:id_res>/putuskan")
@login_required("admin")
def putuskan(id_res):
    aksi = request.form.get("aksi")
    r = query("SELECT * FROM reservasi WHERE id_reservasi = %s AND status_reservasi = 'Menunggu'",
              (id_res,), one=True)
    if aksi not in ("Disetujui", "Ditolak") or not r:
        flash("Permintaan tidak ditemukan atau sudah diproses.", "error")
        return redirect(url_for("reservasi"))
    if aksi == "Disetujui" and r["id_ruang"] not in [
            x["id_ruang"] for x in ruang_tersedia(r["tanggal_penggunaan"], r["jam_mulai"], r["jam_selesai"])]:
        flash("Tidak bisa disetujui: ruang sudah bentrok dengan jadwal lain.", "error")
        return redirect(url_for("reservasi"))
    query("""INSERT INTO persetujuan (id_reservasi, id_pengelola, status_persetujuan, catatan)
        VALUES (%s, %s, %s, %s)""", (id_res, session["id"], aksi, request.form.get("catatan", "").strip() or None), commit=True)
    query("UPDATE reservasi SET status_reservasi = %s WHERE id_reservasi = %s", (aksi, id_res), commit=True)
    flash("Reservasi " + aksi.lower() + ".", "success")
    return redirect(url_for("reservasi", status=aksi))


@app.route("/jadwal")
@login_required()
def jadwal():
    tanggal = request.args.get("tanggal") or date.today().isoformat()
    kuliah = query("""SELECT j.*, r.nama_ruang FROM jadwal_kuliah j JOIN ruang r ON r.id_ruang = j.id_ruang
        WHERE j.tanggal = %s ORDER BY j.jam_mulai""", (tanggal,))
    res = query("""SELECT v.*, r.nama_ruang, p.nama AS pemohon FROM reservasi v
        JOIN ruang r ON r.id_ruang = v.id_ruang JOIN pengguna p ON p.id_user = v.id_user
        WHERE v.tanggal_penggunaan = %s AND v.status_reservasi = 'Disetujui'
        ORDER BY v.jam_mulai""", (tanggal,))
    daftar_ruang = query("SELECT id_ruang, nama_ruang FROM ruang ORDER BY nama_ruang") if session["peran"] == "admin" else []
    return render_template("jadwal.html", tanggal=tanggal, kuliah=kuliah, res=res, ruang=daftar_ruang, jam=JAM)


@app.post("/jadwal/tambah")
@login_required("admin")
def jadwal_tambah():
    f = request.form
    v = [f.get(k, "").strip() for k in ("id_ruang", "prodi", "kelas", "mata_kuliah", "dosen", "tanggal", "jam_mulai", "jam_selesai")]
    if not all(v) or v[6] >= v[7]:
        flash("Lengkapi semua kolom; jam selesai harus setelah jam mulai.", "error")
    else:
        query("""INSERT INTO jadwal_kuliah (id_ruang, prodi, kelas, mata_kuliah, dosen, tanggal, jam_mulai, jam_selesai)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)""", tuple(v), commit=True)
        flash("Jadwal kuliah ditambahkan.", "success")
    return redirect(url_for("jadwal", tanggal=v[5] or None))


@app.post("/jadwal/<int:id_j>/hapus")
@login_required("admin")
def jadwal_hapus(id_j):
    query("DELETE FROM jadwal_kuliah WHERE id_jadwal_kuliah = %s", (id_j,), commit=True)
    flash("Jadwal kuliah dihapus.", "success")
    return redirect(url_for("jadwal", tanggal=request.form.get("tanggal") or None))


if __name__ == "__main__":
    app.run(debug=True)
