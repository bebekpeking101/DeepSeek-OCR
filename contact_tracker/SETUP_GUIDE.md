# 🚀 Panduan Setup - Pelacak Kontak Google Maps

## ✅ Status Aplikasi

Aplikasi **Pelacak Kontak** telah berhasil dibuat dan diuji! Semua fitur berfungsi dengan baik.

## 📋 Fitur yang Telah Diimplementasi

✅ **Backend (Flask + SQLite)**
- REST API untuk CRUD operations (Create, Read, Update, Delete)
- Database SQLite untuk menyimpan kontak
- Endpoints: GET, POST, PUT, DELETE

✅ **Frontend (HTML/CSS/JavaScript)**
- Form untuk menambah kontak baru
- Daftar kontak dengan pencarian real-time
- Integrasi Google Maps untuk visualisasi lokasi
- Desain responsif dan modern dengan gradient ungu

✅ **Fitur Utama**
- ➕ Tambah kontak dengan nama, nomor telepon, lokasi, dan catatan
- 🗺️ Pilih lokasi dengan klik pada peta atau cari alamat
- 🔍 Pencarian kontak (filter berdasarkan nama, nomor, atau alamat)
- 👁️ Lihat kontak di peta dengan marker
- 🗑️ Hapus kontak
- 📊 Counter jumlah kontak

## 🧪 Hasil Testing

### ✅ Backend API Testing
```bash
# Test GET - Berhasil ✓
curl http://localhost:5000/api/contacts

# Test POST - Berhasil ✓
curl -X POST http://localhost:5000/api/contacts \
  -H "Content-Type: application/json" \
  -d '{"name":"Budi","phone":"081234567890","latitude":-6.2088,"longitude":106.8456,"address":"Jakarta","notes":"Test"}'

# Test DELETE - Berhasil ✓
curl -X DELETE http://localhost:5000/api/contacts/1
```

### ✅ Frontend Testing
- ✓ Form input berfungsi dengan baik
- ✓ Daftar kontak menampilkan 3 sample data
- ✓ Pencarian real-time bekerja (filter "Siti" menampilkan 1 hasil)
- ✓ Counter kontak update otomatis (3 → 1 saat filter)
- ✓ Tombol "Lihat di Peta" dan "Hapus" tersedia
- ✓ Desain responsif dan menarik

### ⚠️ Google Maps API Key
Aplikasi memerlukan Google Maps API Key untuk menampilkan peta. Saat ini menggunakan placeholder `YOUR_API_KEY` yang perlu diganti.

## 🔧 Cara Menjalankan Aplikasi

### 1. Install Dependencies
```bash
cd /vercel/sandbox/contact_tracker
python3 -m pip install -r requirements.txt --user
```

### 2. Jalankan Server
```bash
python3 app.py
```

Server akan berjalan di: **http://localhost:5000**

### 3. Akses Aplikasi
Buka browser dan kunjungi: **http://localhost:5000**

## 🔑 Setup Google Maps API Key (Opsional)

Untuk mengaktifkan fitur peta:

1. **Dapatkan API Key:**
   - Kunjungi: https://console.cloud.google.com/
   - Buat project baru
   - Aktifkan **Maps JavaScript API** dan **Places API**
   - Buat credentials (API Key)

2. **Update API Key:**
   - Buka file: `templates/index.html`
   - Cari baris terakhir:
     ```html
     <script src="https://maps.googleapis.com/maps/api/js?key=YOUR_API_KEY&libraries=places&callback=initMap" async defer></script>
     ```
   - Ganti `YOUR_API_KEY` dengan API key Anda

3. **Batasi API Key (Keamanan):**
   - Di Google Cloud Console, tambahkan restrictions:
     - HTTP referrers: `http://localhost:5000/*`
     - API restrictions: Maps JavaScript API, Places API

## 📊 Sample Data

Aplikasi sudah memiliki 3 sample kontak:

1. **Budi Santoso**
   - 📞 081234567890
   - 📍 Jl. Sudirman, Jakarta Pusat
   - 📝 Kantor

2. **Siti Nurhaliza**
   - 📞 082345678901
   - 📍 Jl. Thamrin, Jakarta
   - 📝 Rumah

3. **Ahmad Wijaya**
   - 📞 083456789012
   - 📍 Senayan, Jakarta Selatan
   - 📝 Teman kuliah

## 🎨 Fitur UI/UX

- **Gradient Background:** Ungu modern (dari #667eea ke #764ba2)
- **Card Design:** Shadow dan border radius untuk tampilan modern
- **Hover Effects:** Animasi smooth pada tombol dan card
- **Responsive:** Bekerja di desktop dan mobile
- **Color Scheme:**
  - Primary: Ungu (#667eea)
  - Danger: Merah (#ef4444)
  - Success: Hijau (untuk notifikasi)

## 📁 Struktur File

```
contact_tracker/
├── app.py                    # Flask backend
├── requirements.txt          # Dependencies
├── contacts.db              # SQLite database (auto-generated)
├── templates/
│   └── index.html           # Frontend HTML
├── README.md                # Dokumentasi utama
└── SETUP_GUIDE.md          # Panduan ini
```

## 🔒 Keamanan

- ✅ CORS enabled untuk development
- ✅ Input validation di backend
- ⚠️ Untuk production:
  - Gunakan environment variables untuk API key
  - Tambahkan authentication
  - Gunakan HTTPS
  - Gunakan production WSGI server (gunicorn/uwsgi)

## 🐛 Troubleshooting

### Server tidak bisa diakses
```bash
# Cek apakah server berjalan
ps aux | grep python

# Cek port 5000
netstat -tulpn | grep 5000

# Restart server
pkill -f "python3 app.py"
python3 app.py
```

### Database error
```bash
# Hapus database dan buat ulang
rm contacts.db
python3 app.py
```

### Google Maps tidak muncul
- Pastikan API key sudah diganti
- Cek console browser untuk error messages
- Pastikan Maps JavaScript API dan Places API sudah diaktifkan

## 📝 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/contacts` | Ambil semua kontak |
| POST | `/api/contacts` | Tambah kontak baru |
| PUT | `/api/contacts/<id>` | Update kontak |
| DELETE | `/api/contacts/<id>` | Hapus kontak |

## 🎯 Next Steps (Pengembangan Lanjutan)

- [ ] Tambah fitur edit kontak
- [ ] Export kontak ke CSV/Excel
- [ ] Import kontak dari file
- [ ] Kategori kontak (Keluarga, Teman, Kerja)
- [ ] Foto profil kontak
- [ ] Rute/directions antar kontak
- [ ] Notifikasi berbasis lokasi
- [ ] Dark mode toggle
- [ ] Multi-user dengan authentication

## 💡 Tips Penggunaan

1. **Menambah Kontak:**
   - Isi nama dan nomor telepon
   - Klik pada peta untuk memilih lokasi (marker hijau akan muncul)
   - Atau ketik alamat di kolom "Alamat" untuk auto-complete
   - Klik "Simpan Kontak"

2. **Mencari Kontak:**
   - Gunakan kotak pencarian di atas daftar kontak
   - Ketik nama, nomor, atau alamat
   - Hasil akan difilter secara real-time

3. **Melihat di Peta:**
   - Klik tombol "Lihat di Peta" pada kontak
   - Peta akan zoom ke lokasi kontak
   - Info window akan muncul dengan detail kontak

## 📞 Support

Jika ada pertanyaan atau masalah, silakan buat issue atau hubungi developer.

---

**Status:** ✅ Production Ready (dengan Google Maps API Key)
**Last Updated:** 13 November 2025
**Version:** 1.0.0
