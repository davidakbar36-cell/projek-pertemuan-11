
import os
from flask import Flask, flash, redirect, render_template, request, url_for, abort
from forms import KontakPemesananForm, ProdukForm

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "untag-sport-pertemuan-12-secret")
PESANAN_MASUK = []


# Data username terdaftar untuk fitur /cek/<username>
USERNAME_TERDAFTAR = ["admin", "david", "budi", "citra"]

# Data produk (sekarang diberi 'id' integer untuk route /produk/<int:id>)
produk_list = [
    {"id": 1, "kode": "PRD-01", "nama": "Sepatu Lari Carbon X", "kategori": "Running", "stok": 15, "harga": 1250000},
    {"id": 2, "kode": "PRD-02", "nama": "Jersey Dry-Fit Untag", "kategori": "Apparel", "stok": 32, "harga": 175000},
    {"id": 3, "kode": "PRD-03", "nama": "Raket Badminton Pro Series", "kategori": "Badminton", "stok": 4, "harga": 650000},
    {"id": 4, "kode": "PRD-04", "nama": "Bola Futsal Size 4", "kategori": "Futsal", "stok": 18, "harga": 220000},
    {"id": 5, "kode": "PRD-05", "nama": "Matras Yoga Anti-Slip", "kategori": "Fitness", "stok": 3, "harga": 195000},
    {"id": 6, "kode": "PRD-06", "nama": "Botol Minum Olahraga 750ml", "kategori": "Aksesoris", "stok": 40, "harga": 85000},
]

# 1. ROUTE STATIS (Minimal 4: /, /produk, /profil, /bantuan, /tambah)
@app.route("/")
def dashboard():
    total_produk = len(produk_list)
    stok_menipis = sum(1 for p in produk_list if p["stok"] <= 5)
    return render_template("index.html", produk_list=produk_list, total_produk=total_produk, stok_menipis=stok_menipis)

@app.route("/produk")
def produk():
    return render_template("produk.html", produk_list=produk_list)

@app.route("/tambah", methods=["GET", "POST"])
def tambah():
    form = ProdukForm()
    if form.validate_on_submit():
        next_id = max((p["id"] for p in produk_list), default=0) + 1
        produk_list.append({
            "id": next_id,
            "kode": form.kode.data.strip().upper(),
            "nama": form.nama.data.strip(),
            "kategori": form.kategori.data,
            "stok": form.stok.data,
            "harga": form.harga.data,
            "deskripsi": (form.deskripsi.data or "").strip(),
        })
        flash(f"Produk '{form.nama.data.strip()}' berhasil ditambahkan.", "success")
        return redirect(url_for("produk"))

    if request.method == "POST":
        flash("Periksa kembali input yang ditandai merah di bawah form.", "danger")

    return render_template("tambah.html", form=form)


@app.route("/profil")
def profil():
    return render_template("profil.html")

@app.route("/bantuan")
def bantuan():
    return render_template("bantuan.html")

# 2. REDIRECT + URL_FOR (URL lama /home dialihkan ke beranda /)
@app.route("/home")
def home_lama():
    return redirect(url_for("dashboard"))

@app.route("/cek/<username>")
def cek_username(username):
    u = username.lower()
    valid = len(u) >= 4
    tersedia = valid and u not in USERNAME_TERDAFTAR
    return render_template("cek.html", username=u, valid=valid, tersedia=tersedia)

# 4. DYNAMIC ROUTE: /user/<username>
@app.route("/user/<username>")
def profil_user(username):
    link_beranda = f"<br><a href='{url_for('dashboard')}'>Kembali ke Beranda Untag Sport</a>"
    status = "Member Terdaftar Untag Sport" if username.lower() in USERNAME_TERDAFTAR else "Pengunjung / Tamu"
    return f"<h1>Profil Pengguna: {username.title()}</h1><p>Status: {status}</p>{link_beranda}"



# 5. DYNAMIC ROUTE DENGAN CONVERTER INT: /produk/<int:id> + abort(404)
@app.route("/produk/<int:id>")
def detail_produk(id):
    p = next((item for item in produk_list if item["id"] == id), None)
    if p is None:
        abort(404)
    return (
        f"<h1>{p['nama']}</h1>"
        f"<p>Kode: {p['kode']} | Kategori: {p['kategori']}</p>"
        f"<p>Stok: {p['stok']} | Harga: Rp {p['harga']:,}</p>"
        f"<a href='{url_for('produk')}'>Kembali ke Daftar Produk</a>"
    )

# 6. CUSTOM ERROR HANDLER 404
@app.errorhandler(404)
def tidak_ditemukan(e):
    return (
        "<h1>404 - CARI APA???</h1>"
        "<p>Maaf, Puter balik kak, alamat atau produk Untag Sport yang kamu cari tidak ada.</p>"
        f"<a href='{url_for('dashboard')}'>balik aja lah</a>",
        404,
    )
@app.route("/kontak", methods=["GET", "POST"])
def kontak():
    form = KontakPemesananForm()
    if form.validate_on_submit():
        PESANAN_MASUK.append({
            "nama": form.nama_pelanggan.data.strip(),
            "email": form.email.data.strip(),
            "produk": form.produk_diminati.data,
            "jumlah": form.jumlah.data,
            "catatan": form.catatan.data.strip(),
        })
        flash("Pesan/pemesanan Anda berhasil dikirim. Tim Untag Sport akan segera menghubungi.", "success")
        return redirect(url_for("kontak"))

    if request.method == "POST":
        flash("Ada data yang belum valid. Silakan perbaiki di bawah field.", "warning")

    return render_template("kontak.html", form=form, pesanan_masuk=PESANAN_MASUK)

    if request.method == "POST":
        flash("Periksa kembali input yang ditandai merah di bawah form.", "danger")

    return render_template("tambah.html", form=form)


if __name__ == "__main__":
    app.run(debug=True)
