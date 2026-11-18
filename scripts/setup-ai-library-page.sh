#!/usr/bin/env bash
set -e
export COMPOSE_PROJECT_NAME="${COMPOSE_PROJECT_NAME:-perpustakaan-umm}"

# Resolve script directory to repository/worktree root
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
cd "$ROOT_DIR"

echo "=== Menyiapkan Halaman AI Library Perpustakaan UMM ==="

# Pastikan container berjalan
docker compose up -d wordpress db

# Pastikan plugin & child theme aktif
docker compose run --rm wpcli wp theme activate hello-elementor-child || true
docker compose run --rm wpcli wp plugin activate elementor umm-library-core || true

# Pastikan halaman AI Library ada dan menggunakan template page-ai-library.php
docker compose run --rm wpcli wp eval '
$page = get_page_by_path("ai-library");
if (!$page) {
    $id = wp_insert_post([
        "post_title"    => "AI Library UMM",
        "post_name"     => "ai-library",
        "post_status"   => "publish",
        "post_type"     => "page",
        "page_template" => "page-ai-library.php",
    ]);
    echo "Halaman AI Library berhasil dibuat (ID: $id).\n";
} else {
    update_post_meta($page->ID, "_wp_page_template", "page-ai-library.php");
    echo "Halaman AI Library sudah ada (ID: " . $page->ID . "). Template dipastikan page-ai-library.php.\n";
}
'

# Flush rewrite rules WordPress
docker compose run --rm wpcli wp rewrite flush --hard || true

# Verifikasi respons HTTP 200 pada /ai-library/
echo "=== Verifikasi Halaman AI Library HTTP Status ==="
HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:48823/ai-library/)
if [ "$HTTP_CODE" = "200" ]; then
    echo "✓ Halaman AI Library (http://localhost:48823/ai-library/) merespons HTTP 200 OK."
else
    echo "✗ Gagal: Halaman AI Library merespons HTTP $HTTP_CODE"
    exit 1
fi

echo "=== Setup Halaman AI Library Selesai! ==="
