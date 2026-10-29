# Perancangan Arsitektur Website Perpustakaan UMM (WordPress & Elementor)

- **Tanggal**: 2026-10-29
- **Status**: Disetujui (Draft Arsitektur Siap Implementasi)
- **Lingkungan**: Lokal (Docker Compose)
- **Teknologi Utama**: WordPress 6.x, MariaDB 10.11, Elementor Free, Hello Elementor, Custom Plugin `umm-library-core`

---

## 1. Latar Belakang & Tujuan

Proyek ini bertujuan menginisiasi pengembangan website Perpustakaan Universitas Muhammadiyah Malang (UMM) secara lokal dengan arsitektur berbasis WordPress dan Elementor (Free). Website dirancang sebagai Portal Layanan Informasi Terintegrasi dengan pendekatan *search-first*, menghubungkan pencarian katalog buku, repositori digital, dan layanan perpustakaan secara modern dan selaras dengan identitas visual UMM (UMM Red `#C8102E`).

Struktur visual berpatokan pada proposal awal dan bersifat adaptif: tata letak dasar akan disesuaikan secara presisi saat aset/ekspor desain dari Google Stitch telah disediakan oleh pengguna. Fitur AI Library ditangguhkan untuk tahap awal sesuai prinsip efisiensi (YAGNI).

---

## 2. Arsitektur Lingkungan Lokal (Docker Compose)

### 2.1 Konfigurasi Port & Jaringan
- **Port Web Host**: `48823` (menggunakan 5 angka acak dan jarang digunakan sesuai permintaan untuk menghindari tabrakan dengan port 4 digit atau port lokal lainnya).
- **Port Database**: Port 3306 host sudah aktif digunakan di komputer lokal, sehingga container database hanya berkomunikasi di dalam jaringan internal Docker (`umm-lib-net`) tanpa mapping port host.
- **URL Akses Lokal**: `http://localhost:48823`

### 2.2 Komponen Container
1. **`wordpress` (`wordpress:php8.2-apache`)**:
   - Volume: `./wp-content:/var/www/html/wp-content` (bind-mount lokal untuk sinkronisasi tema, plugin, dan media secara langsung).
   - Environment: Menghubungkan ke service DB internal.
2. **`db` (`mariadb:10.11`)**:
   - Named volume: `umm_db_data:/var/lib/mysql` untuk persistensi data database lokal.
3. **`wpcli` (`wordpress:cli`)**:
   - Container satu kali jalan (helper) untuk automasi setup awal: instalasi WordPress, aktivasi tema Hello Elementor, dan instalasi plugin Elementor Free.

### 2.3 Struktur Direktori Workspace
```text
perpustakaan-umm/
├── docker-compose.yml
├── .env.example
├── .gitignore
├── docs/
│   └── superpowers/
│       └── specs/
│           └── 2026-10-29-perpustakaan-umm-wordpress-design.md
├── wp-content/
│   ├── plugins/
│   │   └── umm-library-core/
│   │       ├── umm-library-core.php
│   │       ├── includes/
│   │       │   ├── class-api-controller.php
│   │       │   └── class-elementor-widget.php
│   │       └── assets/
│   │           ├── data/mock-library.json
│   │           ├── css/search-widget.css
│   │           └── js/search-widget.js
│   └── themes/
│       └── hello-elementor-child/
│           ├── style.css
│           └── functions.php
└── Proposal_Pengembangan_Website_Perpustakaan_UMM.md
```

---

## 3. Desain Komponen & Plugin `umm-library-core`

Plugin `umm-library-core` memisahkan logika data dan integrasi API dari tema presentasi, memastikan alur *clean cutover* saat sistem produksi UMM siap dihubungkan.

### 3.1 Endpoint Mock REST API
- **Route**: `GET /wp-json/umm-lib/v1/search`
- **Query Parameters**:
  - `q` (string, opsional): Kata kunci pencarian (judul, pengarang, subjek).
  - `type` (string, default: `all`): Filter tipe (`all`, `book`, `journal`, `repository`, `thesis`).
  - `page` (integer, default: 1): Nomor halaman.
  - `per_page` (integer, default: 10): Jumlah item per halaman.
- **Struktur Respons JSON**:
  ```json
  {
    "query": "kecerdasan buatan",
    "type": "book",
    "total": 3,
    "page": 1,
    "total_pages": 1,
    "results": [
      {
        "id": "mock-bk-01",
        "title": "Kecerdasan Buatan dan Penerapannya",
        "author": "Dr. Ir. Ahmad Sudrajat, M.T.",
        "type": "book",
        "year": 2022,
        "call_number": "006.3 AHM k",
        "availability": "Tersedia (2 Eksemplar)",
        "location": "Lantai 2 - Koleksi Sirkulasi",
        "link": "#"
      }
    ]
  }
  ```
- **Koleksi Data Awal (`mock-library.json`)**:
  Menyediakan data uji realistis berisi minimal 15 entri representatif (buku fisik OPAC, repositori skripsi/tesis UMM, dan e-journal).

### 3.2 Transisi ke API Riil (*Clean Cutover Strategy*)
Di dalam `class-api-controller.php`, implementasi menggunakan switch arsitektural:
- Mode `mock`: Membaca dan memfilter data dari file `mock-library.json`.
- Mode `live`: Memanggil remote endpoint perpustakaan UMM via `wp_remote_get` dengan mapping data seragam. Penggantian mode cukup via konstanta konfigurasi `UMM_LIBRARY_API_MODE = 'live'` dan setting URL endpoint tanpa mengubah frontend widget.

### 3.3 Custom Elementor Widget (`UMM Search Hero`)
- **Pendaftaran**: Menggunakan hook resmi `elementor/widgets/register`.
- **Kompatibilitas**: Berjalan 100% pada Elementor Free tanpa ketergantungan Elementor Pro.
- **Elemen Tampilan**:
  - Baris tab navigasi tipe koleksi: *Semua*, *Buku (OPAC)*, *Repository*, *E-Journal*, *Tesis*.
  - Input teks pencarian dengan placeholder dinamis sesuai tab aktif.
  - Tombol Submit dengan palet UMM Red (`#C8102E`).
  - Dropdown/Modal hasil pencarian instan via asynchronous `fetch` ke endpoint `/wp-json/umm-lib/v1/search`.

---

## 4. Konversi Desain & Tata Letak Halaman

### 4.1 Identitas Visual & Tema
- **Tema Dasar**: `Hello Elementor` (official blank canvas).
- **Child Theme**: `hello-elementor-child` bertugas mendaftarkan token CSS global (`--umm-red: #C8102E`, `--umm-dark: #1A1A1A`, `--umm-light: #F8F9FA`, `--umm-white: #FFFFFF`).
- **Prinsip Adaptif Google Stitch**:
  Struktur section berikut merupakan baseline fungsional awal. Ketika file export HTML/CSS dari Google Stitch diberikan, hierarki container dan styling visual akan disesuaikan mengikuti hasil export tersebut.

### 4.2 Struktur Section Halaman Utama (Homepage)
1. **Header & Bar Navigasi**: Logo Perpustakaan UMM, menu informasi utama, link masuk portal MyUMM.
2. **Hero & Search Portal**: Banner foto gedung Perpustakaan UMM, judul portal, dan widget `UMM Search Hero`.
3. **Quick Access**: Grid kartu pintasan layanan (Katalog OPAC, Repositori Ilmiah, e-Resources, Ask Librarian, Booking Ruang Diskusi).
4. **Layanan Perpustakaan**: Grid layanan sirkulasi, bebas pustaka, cek plagiasi/Turnitin, konsultasi riset.
5. **Koleksi Terpopuler & Baru**: Kartu daftar buku/publikasi unggulan.
6. **Research Support**: Dukungan publikasi akademik, panduan sitasi, dan database jurnal internasional.
7. **Berita & Agenda**: 2 kolom terpisah untuk berita terbaru dan agenda kegiatan/pelatihan.
8. **Footer**: Jam operasional perpustakaan, alamat lantai/gedung Kampus III UMM, kontak pengelola, dan tautan jejaring universitas.

---

## 5. Penanganan Error & Keandalan

1. **Kegagalan Panggilan API**:
   - Jika endpoint REST API mengembalikan error atau jaringan gagal, widget menampilkan pesan ramah: *"Layanan pencarian sedang dalam pemeliharaan. Silakan coba beberapa saat lagi."*
2. **Hasil Pencarian Kosong**:
   - Menampilkan status *"Koleksi tidak ditemukan"* disertai saran pencarian alternatif atau tautan bantuan pustakawan (Ask Librarian).
3. **Pemisahan Port Lokal**:
   - Penggunaan port host `48823` menjamin tidak ada tabrakan dengan service web lain yang sedang berjalan di mesin developer.

---

## 6. Rencana Pengujian (Testing Strategy)

1. **Pengujian Infrastruktur Docker**:
   - Verifikasi container `wordpress` dan `db` berjalan sehat via `docker compose ps`.
   - Verifikasi akses web di `http://localhost:48823` merespons HTTP 200.
2. **Pengujian REST API Mock**:
   - Curl endpoint `/wp-json/umm-lib/v1/search?q=penelitian` dan pastikan payload JSON valid dengan status 200.
   - Uji filter parameter `type=book` dan `type=repository`.
3. **Pengujian Widget Elementor**:
   - Verifikasi widget `UMM Search Hero` muncul di daftar panel Elementor Editor.
   - Uji interaksi tab dan pengiriman query pencarian serta penampilan hasil pada frontend.
