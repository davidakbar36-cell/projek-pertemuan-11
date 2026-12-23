from flask_wtf import FlaskForm
from wtforms import IntegerField, SelectField, StringField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Email, Length, NumberRange


class ProdukForm(FlaskForm):
    kode = StringField(
        "Kode Produk",
        validators=[
            DataRequired(message="Kode produk wajib diisi."),
            Length(min=3, max=20, message="Kode produk 3–20 karakter."),
        ],
    )
    nama = StringField(
        "Nama Produk",
        validators=[
            DataRequired(message="Nama produk wajib diisi."),
            Length(min=3, max=100, message="Nama produk minimal 3 karakter."),
        ],
    )
    kategori = SelectField(
        "Kategori",
        choices=[
            ("", "-- Pilih Kategori --"),
            ("Running", "Running"),
            ("Apparel", "Apparel"),
            ("Badminton", "Badminton"),
            ("Futsal", "Futsal"),
            ("Fitness", "Fitness"),
            ("Aksesoris", "Aksesoris"),
        ],
        validators=[DataRequired(message="Pilih kategori produk.")],
    )
    stok = IntegerField(
        "Jumlah Stok",
        validators=[
            DataRequired(message="Stok wajib diisi."),
            NumberRange(min=0, max=10000, message="Stok harus antara 0 sampai 10.000."),
        ],
    )
    harga = IntegerField(
        "Harga (Rp)",
        validators=[
            DataRequired(message="Harga wajib diisi."),
            NumberRange(min=1000, message="Harga minimal Rp 1.000."),
        ],
    )
    deskripsi = TextAreaField(
        "Deskripsi Produk",
        validators=[Length(max=300, message="Deskripsi maksimal 300 karakter.")],
    )
    submit = SubmitField("Simpan Produk")


class KontakPemesananForm(FlaskForm):
    nama_pelanggan = StringField(
        "Nama Lengkap",
        validators=[
            DataRequired(message="Nama wajib diisi."),
            Length(min=2, max=80, message="Nama minimal 2 karakter."),
        ],
    )
    email = StringField(
        "Email",
        validators=[
            DataRequired(message="Email wajib diisi."),
            Email(message="Format email tidak valid."),
        ],
    )
    produk_diminati = SelectField(
        "Produk / Keperluan",
        choices=[
            ("", "-- Pilih Produk atau Keperluan --"),
            ("Sepatu Lari Untag Pro", "Sepatu Lari Untag Pro"),
            ("Jersey Latihan Dry-Fit", "Jersey Latihan Dry-Fit"),
            ("Raket Badminton Carbon", "Raket Badminton Carbon"),
            ("Konsultasi / Pesanan Khusus", "Konsultasi / Pesanan Khusus"),
        ],
        validators=[DataRequired(message="Silakan pilih produk atau keperluan.")],
    )
    jumlah = IntegerField(
        "Jumlah Pesanan",
        validators=[
            DataRequired(message="Jumlah wajib diisi."),
            NumberRange(min=1, max=500, message="Jumlah minimal 1 unit."),
        ],
    )
    catatan = TextAreaField(
        "Catatan / Pertanyaan",
        validators=[
            DataRequired(message="Catatan wajib diisi."),
            Length(min=5, max=400, message="Catatan minimal 5 karakter."),
        ],
    )
    submit = SubmitField("Kirim Pesanan / Pertanyaan")
