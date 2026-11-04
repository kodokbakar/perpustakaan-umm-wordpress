#!/usr/bin/env bash
set -e
export COMPOSE_PROJECT_NAME="${COMPOSE_PROJECT_NAME:-perpustakaan-umm}"
export PYTHONDONTWRITEBYTECODE=1

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
cd "$ROOT_DIR"

echo "=========================================="
echo "1. Validasi Sintaks PHP (php -l)"
echo "=========================================="
docker compose exec -T wordpress find /var/www/html/wp-content/plugins/umm-library-core /var/www/html/wp-content/themes/hello-elementor-child -name "*.php" -exec php -l {} +
echo "✓ Seluruh file PHP bebas dari syntax error."
echo ""

echo "=========================================="
echo "2. Validasi Acceptance Baseline"
echo "=========================================="
bash "$SCRIPT_DIR/test-acceptance.sh"
echo ""

echo "=========================================="
echo "3. Validasi Edge Cases & Asset Access"
echo "=========================================="
python3 "$SCRIPT_DIR/test_api_edge_cases.py"
echo ""

echo "=========================================="
echo "4. Validasi CPT, Taxonomy, Metadata & Seeder"
echo "=========================================="
python3 "$SCRIPT_DIR/test_cpt_collections.py"
echo ""

echo "=========================================="
echo "5. Validasi Header Search Popover & Search Page"
echo "=========================================="
python3 "$SCRIPT_DIR/test_search_page_and_header.py"
echo ""
echo "=========================================="
echo "6. Validasi Halaman Koleksi & Navigasi"
echo "=========================================="
python3 "$SCRIPT_DIR/test_koleksi_page.py"
echo ""
echo "=========================================="
echo "7. Validasi Halaman Layanan & Navigasi"
echo "=========================================="
python3 "$SCRIPT_DIR/test_layanan_page.py"
echo ""
echo "=========================================="
echo "8. Validasi Halaman Berita & Single Post"
echo "=========================================="
python3 "$SCRIPT_DIR/test_berita_page.py"
echo ""

echo "=========================================="
echo "✓ Seluruh pengujian berhasil (PASS)!"
echo "=========================================="
