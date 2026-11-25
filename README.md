# Portal Layanan Informasi Terintegrasi Perpustakaan UMM

Dokumentasi teknis portal layanan informasi terintegrasi Perpustakaan Universitas Muhammadiyah Malang (UMM). Platform ini menyediakan akses terpadu untuk katalog koleksi, repositori karya ilmiah, layanan sirkulasi dan riset, asistensi AI Library, serta publikasi berita dan agenda perpustakaan.

---

## Spesifikasi Teknologi

- **Platform**: WordPress 7.1.4 (PHP 8.2)
- **Basis Data**: MariaDB 10.11
- **Orkestrasi Kontainer**: Docker & Docker Compose
- **Tema & Page Builder**: Elementor (Free) & Hello Elementor Child Theme
- **Plugin Inti**: `umm-library-core` (Custom Post Types, Custom Taxonomy, REST API, dan Custom Elementor Widgets)

---

## Panduan Instalasi Lokal

### Prasyarat Sistem
- Docker Engine dan Docker Compose terpasang
- Port `48823` tersedia pada mesin lokal

### 1. Inisialisasi Lingkungan Lokal
Jalankan skrip otomasi berikut dari direktori root repositori untuk memulai kontainer, mengonfigurasi basis data, memasang WordPress, mengaktifkan tema dan plugin inti, serta membuat halaman Beranda:

```bash
bash scripts/setup-local.sh
```

Setelah proses selesai, portal dapat diakses melalui peramban pada alamat `http://localhost:48823`.

### 2. Provisioning Halaman Pendukung
Skrip `setup-local.sh` menyiapkan konfigurasi dasar dan halaman Beranda. Untuk mengenerasi seluruh halaman pendukung (`/koleksi/`, `/layanan/`, `/ai-library/`, `/research-support/`, `/berita/`, `/tentang-kami/`, dan `/kontak/`), jalankan perintah berikut:

```bash
for s in scripts/setup-*-page.sh; do bash "$s"; done
```

---

## Akses dan Kredensial Default

| Komponen | URL | Kredensial |
|---|---|---|
| Frontend Portal | [http://localhost:48823/](http://localhost:48823/) | Akses Publik |
| WP Admin Dashboard | [http://localhost:48823/wp-admin](http://localhost:48823/wp-admin) | Username: `admin`<br>Password: `password123` |

---

## Pengujian Sistem

Repositori menyediakan rangkaian pengujian otomatis untuk memverifikasi integritas sintaks PHP, endpoint REST API, struktur CPT, integrasi halaman, serta acceptance criteria fungsional.

- **Menjalankan Seluruh Pengujian (Full Test Suite):**
  ```bash
  bash tests/run-all-tests.sh
  ```

- **Menjalankan Validasi Acceptance Baseline:**
  ```bash
  bash tests/test-acceptance.sh
  ```

---

## Struktur Direktori

```
perpustakaan-umm/
├── assets/                               # Aset statis global (gambar, ikon, dan logo)
├── docker-compose.yml                    # Konfigurasi layanan kontainer Docker
├── scripts/                              # Skrip otomasi instalasi lokal dan provisioning konten
│   ├── setup-local.sh                    # Inisialisasi lingkungan lokal dan halaman beranda
│   └── setup-*-page.sh                   # Provisioning konten tiap halaman spesifik
├── tests/                                # Rangkaian pengujian unit, integrasi REST API, dan acceptance
│   ├── run-all-tests.sh                  # Runner utama seluruh rangkaian tes
│   └── test-acceptance.sh                # Skrip pengujian acceptance baseline
└── wp-content/
    ├── plugins/
    │   └── umm-library-core/             # Plugin inti: Custom Post Types, REST API, dan widget Elementor
    └── themes/
        └── hello-elementor-child/        # Tema anak: Kustomisasi template, hooks, dan styling
```
