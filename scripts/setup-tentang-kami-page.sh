#!/usr/bin/env bash
set -e
export COMPOSE_PROJECT_NAME="${COMPOSE_PROJECT_NAME:-perpustakaan-umm}"

# Resolve script directory to repository/worktree root
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
cd "$ROOT_DIR"

echo "=== Menyiapkan Halaman Tentang Kami Perpustakaan UMM ==="

# Pastikan container berjalan
docker compose up -d wordpress db

# Pastikan plugin & child theme aktif
docker compose run --rm wpcli wp theme activate hello-elementor-child || true
docker compose run --rm wpcli wp plugin activate elementor umm-library-core || true

# Pastikan halaman Tentang Kami ada dan menggunakan template page-tentang-kami.php
docker compose run --rm wpcli wp eval '
$page = get_page_by_path("tentang-kami");
if (!$page) {
    $id = wp_insert_post([
        "post_title"    => "Tentang Kami",
        "post_name"     => "tentang-kami",
        "post_status"   => "publish",
        "post_type"     => "page",
        "page_template" => "page-tentang-kami.php",
    ]);
    echo "Halaman Tentang Kami berhasil dibuat (ID: $id).\n";
} else {
    update_post_meta($page->ID, "_wp_page_template", "page-tentang-kami.php");
    echo "Halaman Tentang Kami sudah ada (ID: " . $page->ID . "). Template dipastikan page-tentang-kami.php.\n";
}
'

# Flush rewrite rules WordPress
docker compose run --rm wpcli wp rewrite flush --hard || true

# Verifikasi respons HTTP 200 pada /tentang-kami/
echo "=== Verifikasi Halaman Tentang Kami HTTP Status ==="
HTTP_CODE=$(python3 -c "import urllib.request; print(urllib.request.urlopen('http://localhost:48823/tentang-kami/').getcode())")
if [ "$HTTP_CODE" = "200" ]; then
    echo "✓ Halaman Tentang Kami (http://localhost:48823/tentang-kami/) merespons HTTP 200 OK."
else
    echo "✗ Gagal: Halaman Tentang Kami merespons HTTP $HTTP_CODE"
    exit 1
fi

echo "=== Setup Halaman Tentang Kami Selesai! ==="
