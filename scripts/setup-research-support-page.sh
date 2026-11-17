#!/usr/bin/env bash
set -e
export COMPOSE_PROJECT_NAME="${COMPOSE_PROJECT_NAME:-perpustakaan-umm}"

# Resolve script directory to repository/worktree root
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
cd "$ROOT_DIR"

echo "=== Menyiapkan Halaman Research Support Perpustakaan UMM ==="

# Pastikan container berjalan
docker compose up -d wordpress db

# Pastikan plugin & child theme aktif
docker compose run --rm wpcli wp theme activate hello-elementor-child || true
docker compose run --rm wpcli wp plugin activate elementor umm-library-core || true

# Pastikan halaman Research Support ada dan menggunakan template page-research-support.php
docker compose run --rm wpcli wp eval '
$page = get_page_by_path("research-support");
if (!$page) {
    $id = wp_insert_post([
        "post_title"    => "Research Support & Publikasi Ilmiah",
        "post_name"     => "research-support",
        "post_status"   => "publish",
        "post_type"     => "page",
        "page_template" => "page-research-support.php",
    ]);
    echo "Halaman Research Support berhasil dibuat (ID: $id).\n";
} else {
    update_post_meta($page->ID, "_wp_page_template", "page-research-support.php");
    echo "Halaman Research Support sudah ada (ID: " . $page->ID . "). Template dipastikan page-research-support.php.\n";
}
'

# Flush rewrite rules WordPress
docker compose run --rm wpcli wp rewrite flush --hard || true

# Verifikasi respons HTTP 200 pada /research-support/
echo "=== Verifikasi Halaman Research Support HTTP Status ==="
HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:48823/research-support/)
if [ "$HTTP_CODE" = "200" ]; then
    echo "✓ Halaman Research Support (http://localhost:48823/research-support/) merespons HTTP 200 OK."
else
    echo "✗ Gagal: Halaman Research Support merespons HTTP $HTTP_CODE"
    exit 1
fi

echo "=== Setup Halaman Research Support Selesai! ==="
