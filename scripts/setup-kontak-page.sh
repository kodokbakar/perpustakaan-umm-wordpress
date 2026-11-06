#!/usr/bin/env bash
set -e
export COMPOSE_PROJECT_NAME="${COMPOSE_PROJECT_NAME:-perpustakaan-umm}"

# Resolve script directory to repository/worktree root
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
cd "$ROOT_DIR"

echo "=== Menyiapkan Halaman Kontak Perpustakaan UMM ==="

# Pastikan container berjalan
docker compose up -d wordpress db

# Pastikan plugin & child theme aktif
docker compose run --rm wpcli wp theme activate hello-elementor-child || true
docker compose run --rm wpcli wp plugin activate elementor umm-library-core || true

# Pastikan halaman Kontak ada dan menggunakan template page-kontak.php
docker compose run --rm wpcli wp eval '
$page = get_page_by_path("kontak");
if (!$page) {
    $id = wp_insert_post([
        "post_title"    => "Kontak",
        "post_name"     => "kontak",
        "post_status"   => "publish",
        "post_type"     => "page",
        "page_template" => "page-kontak.php",
    ]);
    echo "Halaman Kontak berhasil dibuat (ID: $id).\n";
} else {
    update_post_meta($page->ID, "_wp_page_template", "page-kontak.php");
    echo "Halaman Kontak sudah ada (ID: " . $page->ID . "). Template dipastikan page-kontak.php.\n";
}
'

# Flush rewrite rules WordPress
docker compose run --rm wpcli wp rewrite flush --hard || true

# Verifikasi respons HTTP 200 pada /kontak/
echo "=== Verifikasi Halaman Kontak HTTP Status ==="
HTTP_CODE=$(python3 -c "import urllib.request; print(urllib.request.urlopen('http://localhost:48823/kontak/').getcode())")
if [ "$HTTP_CODE" = "200" ]; then
    echo "✓ Halaman Kontak (http://localhost:48823/kontak/) merespons HTTP 200 OK."
else
    echo "✗ Gagal: Halaman Kontak merespons HTTP $HTTP_CODE"
    exit 1
fi

echo "=== Setup Halaman Kontak Selesai! ==="
