# PixelBeat WA — Bot WhatsApp & AI CS untuk UMKM

PixelBeat WA membantu toko dan grup menjawab chat WhatsApp 24 jam:
AI CS Toko (katalog, harga, stok, order), AI CS Grup (jadwal,
pengumuman, FAQ wali murid/komunitas), Web Promosi, dan pembayaran
QRIS otomatis.

Cara termudah: pakai layanan cloud-nya, demo gratis 3 hari, tanpa
instal apa pun:

**https://pixelbeat.my.id**

## Paket self-hosted (demo)

Repo ini berisi launcher lisensi untuk instalasi self-hosted.
Paket program demo (zip) dibagikan lewat halaman resmi di atas;
pembeli source menerima tautan unduhan setelah pembayaran.

### Instalasi singkat (Windows, XAMPP)

1. Pasang XAMPP (Apache + MySQL) dan Node.js 18+.
2. Ekstrak paket program ke `htdocs/pixelbeat`, buat database
   `pixelbeat` di phpMyAdmin, salin `api/config.example.php`
   menjadi `api/config.php` lalu sesuaikan bila perlu.
3. Di folder `backend/wa-engine`, jalankan `npm install`, salin
   `.env.example` menjadi `.env`.
4. Taruh `PixelBeatWA.exe` (atau `pixelbeat_launcher.py`) di folder
   program, lalu jalankan. Instalasi pertama otomatis mendaftarkan
   token demo 3 hari ke server lisensi dan menampilkan kontak admin
   untuk pembelian/langganan. Token tersimpan di `licence.json` —
   jangan dibagikan.
5. Dashboard lokal terbuka di browser; daftar akun pertama, lalu
   hubungkan nomor WhatsApp toko dari menu Hubungkan WA.

Token nonaktif/kedaluwarsa membuat launcher menolak menjalankan
program. Pembelian modul di https://pixelbeat.my.id yang terhubung
ke akunmu mengaktifkan modul token secara otomatis.

### Membangun PixelBeatWA.exe

Di Windows dengan Python 3.9+:

```
cd launcher
build-windows.bat
```

Hasilnya `launcher/dist/PixelBeatWA.exe`.

## Kontak

- Website & demo gratis 3 hari: https://pixelbeat.my.id
- Email: support@pixelbeat.my.id
