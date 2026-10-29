#!/usr/bin/env bash
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
cd "$ROOT_DIR"

echo "=== 1. Validasi docker compose config ==="
docker compose config > /dev/null
echo "✓ docker compose config valid."

echo "=== 2. Validasi php -l untuk seluruh file PHP yang dibuat ==="
docker compose exec -T wordpress find /var/www/html/wp-content/plugins/umm-library-core /var/www/html/wp-content/themes/hello-elementor-child -name "*.php" -exec php -l {} +
echo "✓ php -l lulus tanpa error sintaks."

echo "=== 3. Validasi status homepage (HTTP 200) ==="
HTTP_CODE=$(python3 -c "import urllib.request; print(urllib.request.urlopen('http://localhost:48823/').getcode())")
if [ "$HTTP_CODE" != "200" ]; then
    echo "✗ Homepage HTTP status code bukan 200: $HTTP_CODE"
    exit 1
fi
echo "✓ Homepage merespons HTTP 200."

echo "=== 4. Validasi endpoint Mock REST API (Metodologi, type=book) ==="
API_URL="http://localhost:48823/wp-json/umm-lib/v1/search?q=Metodologi&type=book"
STATUS_AND_BODY=$(python3 -c "import urllib.request, json; res = urllib.request.urlopen('$API_URL'); data = json.loads(res.read().decode('utf-8')); print(res.getcode()); print(data['results'][0]['title'])")
echo "$STATUS_AND_BODY" | grep -q "200"
echo "$STATUS_AND_BODY" | grep -q "Metodologi Penelitian"
echo "✓ API mengembalikan HTTP 200 dan data hasil pencarian valid."

echo "=== 5. Validasi filter jenis koleksi (repository) ==="
REPO_URL="http://localhost:48823/wp-json/umm-lib/v1/search?q=Informatika&type=repository"
REPO_BODY=$(python3 -c "import urllib.request, json; res = urllib.request.urlopen('$REPO_URL'); data = json.loads(res.read().decode('utf-8')); print(data['results'][0]['call_number'])")
echo "$REPO_BODY" | grep -q "SKR-INF"
echo "✓ API filter repository valid."

echo "=== Seluruh acceptance criteria terpenuhi dengan sukses! ==="
