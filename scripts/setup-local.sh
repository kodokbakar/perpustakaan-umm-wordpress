#!/usr/bin/env bash
set -e

# Resolve script directory to repository root
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
cd "$ROOT_DIR"

echo "=== Memulai container WordPress dan MariaDB ==="
docker compose up -d wordpress db

echo "=== Menunggu MariaDB siap ==="
until docker compose exec -T db mariadb-admin ping -h localhost -uroot -p"${MYSQL_ROOT_PASSWORD:-umm_root_secure_pass}" --silent 2>/dev/null; do
    echo "Menunggu koneksi MariaDB..."
    sleep 3
done

echo "=== Menunggu inisialisasi WordPress ==="
until docker compose exec -T wordpress test -f /var/www/html/wp-config.php 2>/dev/null; do
    echo "Menunggu file wp-config.php di-generate..."
    sleep 2
done

echo "=== Mengatur perizinan wp-content ==="
docker compose exec -T -u root wordpress chmod -R 777 /var/www/html/wp-content || true

echo "=== Menginstal WordPress lokal ==="
docker compose run --rm wpcli wp core install \
  --url="http://localhost:48823" \
  --title="Perpustakaan Universitas Muhammadiyah Malang" \
  --admin_user="admin" \
  --admin_password="password123" \
  --admin_email="perpustakaan@umm.ac.id" \
  --skip-email || echo "WordPress sudah terinstal."

echo "=== Mengatur struktur permalink untuk REST API ==="
docker compose run --rm wpcli wp rewrite structure '/%postname%/' --hard || true

echo "=== Mengunduh & mengaktifkan tema Hello Elementor & Child Theme ==="
docker compose run --rm wpcli wp theme install hello-elementor --activate || true
docker compose run --rm wpcli wp theme activate hello-elementor-child || true

echo "=== Mengunduh & mengaktifkan plugin Elementor (Free) & UMM Library Core ==="
docker compose run --rm wpcli wp plugin install elementor --activate || true
docker compose run --rm wpcli wp plugin activate umm-library-core || true

echo "=== Melakukan provisioning Halaman Beranda Elementor (Method B) ==="
bash "$SCRIPT_DIR/setup-elementor-homepage.sh"

echo "=== Memastikan perizinan file wp-content pasca-instalasi ==="
docker compose exec -T -u root wordpress chmod -R 777 /var/www/html/wp-content || true

echo "=== Setup Selesai! ==="
echo "Website dapat diakses di: http://localhost:48823"
