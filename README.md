# 🧮 KalkulatorPro — Tugas 1 Pengantar Pemrograman

> Aplikasi Web Kalkulator Canggih berbasis Python + Flask  
> Semester 2 Tahun Ajaran 2025/2026

---

## 📋 Fitur Aplikasi

### 1. Operasi Aritmatika
| Operasi | Simbol |
|---------|--------|
| Penjumlahan | `+` |
| Pengurangan | `−` |
| Perkalian | `×` |
| Pembagian | `÷` |
| Pangkat | `xʸ` |
| Akar Kuadrat | `√x` |
| Modulus | `mod` |
| Floor Division | `//` |

### 2. Operator Logika
`AND` · `OR` · `NOT` · `XOR` · `NAND` · `NOR`  
Dilengkapi tabel kebenaran referensi.

### 3. Transformasi Bilangan
- **Konversi Basis**: Desimal ↔ Biner ↔ Oktal ↔ Heksadesimal
- **Konversi Suhu**: Celsius ↔ Fahrenheit ↔ Kelvin ↔ Réaumur
- **Konversi Mata Uang**: IDR, USD, EUR, SGD, MYR, JPY, GBP, AUD (kurs statis)
- **Faktorial** (bonus): n! hingga n=20
- **Deret Fibonacci** (bonus): F(n) hingga n=30

### 4. Kualitas UI/UX
- ✅ Desain modern dengan Bootstrap 5
- ✅ Responsif (mobile-friendly)
- ✅ Dark / Light Mode
- ✅ Setiap hasil menampilkan: rumus, langkah-langkah, riwayat

---

## 🛠️ Teknologi

| Layer | Teknologi |
|-------|-----------|
| Backend | Python 3.x + Flask |
| Frontend | HTML5 + CSS3 + JavaScript |
| Template Engine | Jinja2 |
| UI Framework | Bootstrap 5.3 |
| Fonts | Syne, Space Mono (Google Fonts) |

---

## 🚀 Cara Menjalankan Secara Lokal

### Prasyarat
- Python 3.8+
- pip

### Instalasi

```bash
# 1. Clone repository
git clone https://github.com/USERNAME/kalkulator-NAMA.git
cd kalkulator-NAMA

# 2. Install dependensi
pip install -r requirements.txt

# 3. Jalankan aplikasi
python app.py
```

Buka browser dan akses: `http://localhost:5000`

---

## 📁 Struktur Proyek

```
kalkulator/
├── app.py                  # Backend Flask (routes + logika)
├── requirements.txt        # Dependensi Python
├── README.md
├── templates/
│   └── index.html          # Template utama (Jinja2)
└── static/
    ├── css/
    │   └── style.css       # Styling kustom
    └── js/
        └── app.js          # Interaksi frontend + API calls
```

---

## 🌐 Deployment

Aplikasi di-deploy menggunakan domain custom `.my.id`:

- **Live URL**: `https://kalkulator-NAMA.my.id`

### Cara Deploy (VPS + Nginx + Gunicorn)

```bash
# Install gunicorn
pip install gunicorn

# Jalankan dengan gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

Konfigurasi Nginx sebagai reverse proxy ke port 5000.

---

## 📸 Screenshot

> *(Tambahkan screenshot aplikasi di sini)*

---

## 👨‍💻 Author

**Nama**: [Nama Mahasiswa]  
**NIM**: [NIM]  
**Kelas**: [Kelas]  
**Mata Kuliah**: Pengantar Pemrograman  
**Dosen**: [Nama Dosen]

---

## 📄 Lisensi

Dibuat untuk keperluan akademik — Tugas 1 Pengantar Pemrograman 2025/2026.
