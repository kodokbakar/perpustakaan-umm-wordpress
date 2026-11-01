#!/usr/bin/env bash
set -e
export COMPOSE_PROJECT_NAME="${COMPOSE_PROJECT_NAME:-perpustakaan-umm}"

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
echo "=== 6. Validasi Elementor Page Beranda, Front Page & 7 Widget Registration ==="
docker compose run --rm wpcli wp eval '
$front_id = get_option("page_on_front");
$show_on_front = get_option("show_on_front");
if ($show_on_front !== "page" || empty($front_id)) {
    echo "FAIL: show_on_front is not page or front_id is empty\n";
    exit(1);
}
$mode = get_post_meta($front_id, "_elementor_edit_mode", true);
if ($mode !== "builder") {
    echo "FAIL: _elementor_edit_mode is not builder\n";
    exit(1);
}
$cat = \Elementor\Plugin::instance()->elements_manager->get_categories();
if (!isset($cat["umm-library-widgets"])) {
    echo "FAIL: Elementor category umm-library-widgets is not registered\n";
    exit(1);
}
$wm = \Elementor\Plugin::instance()->widgets_manager;
$widgets = [
    "umm_search_hero", "umm_quick_access", "umm_stats_strip",
    "umm_library_services", "umm_featured_collections", "umm_ai_research", "umm_news_agenda"
];
foreach ($widgets as $w) {
    if (!$wm->get_widget_types($w)) {
        echo "FAIL: Widget $w is not registered in Elementor\n";
        exit(1);
    }
}
$title = get_the_title($front_id);
echo "PASS: Front page ID $front_id ($title) has _elementor_edit_mode = $mode and all 7 widgets registered\n";
'
echo "✓ Konfigurasi halaman Elementor dan 7 widget valid."

echo "=== 7. Validasi Render Seluruh Komponen Stitch pada Homepage ==="
python3 -c "
import urllib.request
res = urllib.request.urlopen('http://localhost:48823/')
html = res.read().decode('utf-8')
assert res.getcode() == 200, 'HTTP not 200'

sections = [
    'data-purpose=\"navigation-header\"',
    'data-purpose=\"hero-search\"',
    'data-purpose=\"quick-access-bar\"',
    'data-purpose=\"key-statistics\"',
    'data-purpose=\"library-services\"',
    'data-purpose=\"featured-collections\"',
    'data-purpose=\"ai-and-research-support\"',
    'data-purpose=\"news-and-agenda\"',
    'data-purpose=\"site-footer\"',
]
for s in sections:
    assert s in html, f'Missing section marker: {s}'

comments = [
    '<!-- BEGIN: MainHeader -->',
    '<!-- BEGIN: HeroSection -->',
    '<!-- BEGIN: FloatingQuickAccess -->',
    '<!-- BEGIN: StatsStrip -->',
    '<!-- BEGIN: LibraryServices -->',
    '<!-- BEGIN: FeaturedCollections -->',
    '<!-- BEGIN: AIAndResearchHub -->',
    '<!-- BEGIN: NewsAndAgenda -->',
    '<!-- BEGIN: MainFooter -->',
]
for c in comments:
    assert c in html, f'Missing comment marker: {c}'

print('PASS: Seluruh marker dan komentar Stitch terverifikasi.')
"
echo "✓ Seluruh marker dan section Stitch ter-render dengan benar."

echo "=== 8. Validasi CPT library_collection, Taxonomy collection_type & Seeder ==="
docker compose run --rm wpcli wp eval '
$cpt = get_post_type_object("library_collection");
if (!$cpt || !$cpt->show_in_rest || !$cpt->show_in_menu) {
    echo "FAIL: CPT library_collection not registered properly\n";
    exit(1);
}
$tax = get_taxonomy("collection_type");
if (!$tax || !$tax->show_in_rest || !$tax->hierarchical) {
    echo "FAIL: Taxonomy collection_type not registered properly\n";
    exit(1);
}
$counts = (array) wp_count_posts("library_collection");
$total = (int)($counts["publish"] ?? 0);
if ($total < 15) {
    echo "FAIL: Seeder expected at least 15 items, got $total\n";
    exit(1);
}
$meta_keys = get_registered_meta_keys("post", "library_collection");
$expected_meta = ["_umm_author", "_umm_year", "_umm_call_number", "_umm_availability", "_umm_location", "_umm_link"];
foreach ($expected_meta as $mk) {
    if (!isset($meta_keys[$mk]) || empty($meta_keys[$mk]["show_in_rest"])) {
        echo "FAIL: Meta key $mk not registered with show_in_rest\n";
        exit(1);
    }
}
echo "PASS: CPT library_collection, Taxonomy collection_type, 6 meta keys & Seeder verified ($total items)\n";
'
echo "✓ CPT library_collection, Taxonomy collection_type, dan Seeder valid."

echo "=== Seluruh acceptance criteria terpenuhi dengan sukses! ==="
