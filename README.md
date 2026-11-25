# Portal Layanan Informasi Terintegrasi Perpustakaan UMM

Website resmi dan portal layanan informasi terintegrasi Perpustakaan Universitas Muhammadiyah Malang (UMM). Platform ini menyediakan akses katalog koleksi, repositori karya ilmiah, layanan sirkulasi, riset, asistensi kecerdasan buatan (AI Library), serta berita dan agenda perpustakaan.

---

## 🛠️ Teknologi & Stack

- **Platform**: WordPress 7.1.4 (PHP 8.2)
- **Database**: MariaDB 10.11
- **Orkestrasi Lingkungan**: Docker & Docker Compose
- **Page Builder & Tema**: Elementor (Free) & Hello Elementor Child Theme
- **Core Plugin**: `umm-library-core` (Custom Post Types, Custom Taxonomy, REST API, & Custom Elementor Widgets)

---

## 🚀 Cara Menjalankan (Quick Start - Fresh Clone)

### Prasyarat
- [Docker](https://docs.docker.com/get-docker/)
- [Docker Compose](https://docs.docker.com/compose/)
- Port `48823` tersedia di mesin lokal

### 1. Inisialisasi Lingkungan Lokal
Jalankan skrip otomasi berikut dari direktori root repositori untuk memulai container, konfigurasi database, instalasi WordPress, aktivasi tema dan plugin, serta pembuatan halaman Beranda:

```bash
bash scripts/setup-local.sh
```

Setelah skrip selesai, portal dapat diakses melalui peramban di `http://localhost:48823`.

### 2. Provisioning Halaman Pendukung (Penting untuk Fresh Clone)
Skrip `setup-local.sh` mengonfigurasi halaman Beranda. Untuk meng-generate seluruh halaman pendukung (`/koleksi/`, `/layanan/`, `/ai-library/`, `/research-support/`, `/berita/`, `/tentang-kami/`, dan `/kontak/`), jalankan perintah one-liner berikut:

```bash
for s in scripts/setup-*-page.sh; do bash "$s"; done
```

---

## 🔑 Akses & Kredensial Default

| Komponen | URL | Kredensial |
|---|---|---|
| **Frontend Portal** | [http://localhost:48823/](http://localhost:48823/) | Akses Publik |
| **WP Admin Dashboard** | [http://localhost:48823/wp-admin](http://localhost:48823/wp-admin) | **User:** `admin`<br>**Password:** `password123` |

---

## 🧪 Pengujian & Verifikasi Kualitas

Repositori dilengkapi rangkaian pengujian otomatis mencakup validasi sintaks PHP (`php -l`), baseline acceptance, REST API, CPT & metadata, hingga integrasi halaman.

- **Rangkaian Pengujian Lengkap (Full Test Suite):**
  ```bash
  bash tests/run-all-tests.sh
  ```

- **Validasi Acceptance Baseline:**
  ```bash
  bash tests/test-acceptance.sh
  ```

---

## 📁 Struktur Direktori Utama

```
perpustakaan-umm/
├── assets/                               # Aset statis global (gambar, ikon, logo)
├── docker-compose.yml                    # Konfigurasi container Docker (WordPress, MariaDB, WP-CLI)
├── scripts/                              # Skrip otomasi instalasi lokal & provisioning halaman
│   ├── setup-local.sh                    # Setup awal stack lokal & halaman beranda
│   └── setup-*-page.sh                   # Provisioning konten dan halaman spesifik
├── tests/                                # Rangkaian pengujian unit, API, dan acceptance test suite
│   ├── run-all-tests.sh                  # Runner utama seluruh rangkaian tes
│   └── test-acceptance.sh                # Baseline acceptance test
└── wp-content/
    ├── plugins/
    │   └── umm-library-core/             # Plugin inti: Widget Elementor, CPT, seeder & REST API
    └── themes/
        └── hello-elementor-child/        # Tema anak: Template halaman kustom, hooks, & styling
```
