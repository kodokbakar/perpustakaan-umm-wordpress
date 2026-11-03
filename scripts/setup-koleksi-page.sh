#!/usr/bin/env bash
export COMPOSE_PROJECT_NAME="${COMPOSE_PROJECT_NAME:-perpustakaan-umm}"

# Resolve script directory to repository/worktree root
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
cd "$ROOT_DIR"

echo "=== Menyiapkan Halaman Koleksi Perpustakaan UMM ==="

# Pastikan container berjalan
docker compose up -d wordpress db

# Pastikan plugin & child theme aktif
docker compose run --rm wpcli wp theme activate hello-elementor-child || true
docker compose run --rm wpcli wp plugin activate elementor umm-library-core || true

# Pastikan koleksi ter-seeding minimal 8 entri
docker compose run --rm wpcli wp eval '
if (class_exists("UMM_CPT_Collections")) {
    $count = UMM_CPT_Collections::get_collection_count();
    if ($count < 8) {
        UMM_CPT_Collections::seed(true);
        echo "CPT library_collection di-seed ulang.\n";
    } else {
        echo "CPT library_collection sudah memiliki $count data.\n";
    }
}
'

# Flush rewrite rules WordPress
docker compose run --rm wpcli wp rewrite flush --hard || true

# Verifikasi respons HTTP 200 pada /koleksi/
echo "=== Verifikasi Halaman Koleksi HTTP Status ==="
HTTP_CODE=$(python3 -c "import urllib.request; print(urllib.request.urlopen('http://localhost:48823/koleksi/').getcode())")
if [ "$HTTP_CODE" = "200" ]; then
    echo "✓ Halaman Koleksi (http://localhost:48823/koleksi/) merespons HTTP 200 OK."
else
    echo "✗ Gagal: Halaman Koleksi merespons HTTP $HTTP_CODE"
    exit 1
fi

echo "=== Setup Halaman Koleksi Selesai! ==="
