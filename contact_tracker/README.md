# 📍 Pelacak Kontak - Google Maps Contact Tracker

Aplikasi web untuk melacak dan memvisualisasikan kontak yang tersimpan beserta lokasinya di Google Maps.

## ✨ Fitur

- ✅ Tambah kontak dengan nama, nomor telepon, dan lokasi
- 🗺️ Visualisasi semua kontak di Google Maps dengan marker
- 📍 Pilih lokasi dengan klik pada peta atau cari alamat
- 🔍 Cari dan filter kontak
- 👁️ Lihat detail kontak dengan klik marker di peta
- 🗑️ Hapus kontak
- 📱 Desain responsif dan modern
- 💾 Penyimpanan data dengan SQLite

## 🚀 Cara Menjalankan

### 1. Install Dependencies

```bash
cd contact_tracker
pip install -r requirements.txt
```

### 2. Setup Google Maps API Key

Untuk menggunakan Google Maps, Anda perlu API key:

1. Kunjungi [Google Cloud Console](https://console.cloud.google.com/)
2. Buat project baru atau pilih project yang ada
3. Aktifkan **Maps JavaScript API** dan **Places API**
4. Buat credentials (API Key)
5. Buka file `templates/index.html`
6. Ganti `YOUR_API_KEY` dengan API key Anda di baris terakhir:
   ```html
   <script src="https://maps.googleapis.com/maps/api/js?key=YOUR_API_KEY&libraries=places&callback=initMap" async defer></script>
   ```

### 3. Jalankan Aplikasi

```bash
python app.py
```

Aplikasi akan berjalan di `http://localhost:5000`

## 📖 Cara Menggunakan

1. **Tambah Kontak Baru:**
   - Isi nama dan nomor telepon
   - Klik pada peta untuk memilih lokasi, atau ketik alamat di kolom "Alamat"
   - Tambahkan catatan jika diperlukan
   - Klik "Simpan Kontak"

2. **Lihat Kontak di Peta:**
   - Semua kontak akan ditampilkan sebagai marker merah di peta
   - Klik marker untuk melihat detail kontak
   - Atau klik tombol "Lihat di Peta" pada daftar kontak

3. **Cari Kontak:**
   - Gunakan kotak pencarian untuk filter kontak berdasarkan nama, nomor, atau alamat

4. **Hapus Kontak:**
   - Klik tombol "Hapus" pada kontak yang ingin dihapus

## 🛠️ Teknologi

- **Backend:** Flask (Python)
- **Database:** SQLite
- **Frontend:** HTML, CSS, JavaScript
- **Maps:** Google Maps JavaScript API
- **Styling:** Custom CSS dengan gradient modern

## 📁 Struktur Project

```
contact_tracker/
├── app.py                 # Flask application
├── requirements.txt       # Python dependencies
├── contacts.db           # SQLite database (auto-generated)
├── templates/
│   └── index.html        # Frontend HTML
└── README.md             # Documentation
```

## 🔒 Keamanan

- Jangan commit API key ke repository
- Gunakan environment variables untuk production
- Batasi API key dengan restrictions di Google Cloud Console

## 📝 Catatan

- Database SQLite akan dibuat otomatis saat pertama kali menjalankan aplikasi
- Aplikasi menggunakan lokasi default Jakarta, Indonesia
- Browser akan meminta izin untuk mengakses lokasi Anda (opsional)

## 🤝 Kontribusi

Silakan buat issue atau pull request untuk perbaikan dan fitur baru!

## 📄 Lisensi

MIT License
