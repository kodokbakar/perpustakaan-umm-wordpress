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

echo "=== 9. Validasi Seeder Idempotency ==="
docker compose run --rm wpcli wp eval '
$initial = UMM_CPT_Collections::get_collection_count();
for ($i = 0; $i < 5; $i++) {
    UMM_CPT_Collections::maybe_seed();
}
$after = UMM_CPT_Collections::get_collection_count();
if ($after !== 15 || $initial !== 15) {
    echo "FAIL: Expected collection count to stay 15, got initial=$initial, after=$after\n";
    exit(1);
}
echo "PASS: Seeder idempotency verified ($after items unchanged)\n";
'
echo "✓ Seeder idempotency valid."

echo "=== 10. Validasi Dynamic Lifecycle (Create, Update Metadata, Trash, Delete) ==="
python3 -c "
import subprocess, os, json, urllib.request

BASE_URL = 'http://localhost:48823'
WORKTREE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')) if '__file__' in locals() else os.getcwd()

def run_eval(php):
    cmd = ['docker', 'compose', 'run', '--rm', 'wpcli', 'wp', 'eval', php]
    env = os.environ.copy()
    env['COMPOSE_PROJECT_NAME'] = 'perpustakaan-umm'
    return subprocess.run(cmd, cwd=WORKTREE, capture_output=True, text=True, env=env, check=True).stdout.strip()

token = 'ACCLIFE_999'
php_create = f'''
\$pid = wp_insert_post([
    \"post_title\"   => \"Koleksi Lifecycle {token}\",
    \"post_status\"  => \"publish\",
    \"post_type\"    => \"library_collection\",
]);
wp_set_object_terms(\$pid, \"journal\", \"collection_type\");
update_post_meta(\$pid, \"_umm_author\", \"Prof. Lifecycle {token}\");
update_post_meta(\$pid, \"_umm_year\", 2026);
update_post_meta(\$pid, \"_umm_call_number\", \"JRN-{token}\");
update_post_meta(\$pid, \"_umm_availability\", \"Tersedia (Rak J)\");
update_post_meta(\$pid, \"_umm_location\", \"Lantai 2 - Jurnal\");
update_post_meta(\$pid, \"_umm_link\", \"https://ejournal.umm.ac.id/life\");
echo \$pid;
'''
pid = int(run_eval(php_create))

try:
    # 1. Immediate search presence
    url = f\"{BASE_URL}/wp-json/umm-lib/v1/search?q={token}\"
    data = json.loads(urllib.request.urlopen(url).read().decode('utf-8'))
    assert data['total'] == 1, 'New post not found in search'
    item = data['results'][0]
    assert item['type'] == 'journal'
    assert item['availability'] == 'Tersedia (Rak J)'
    assert item['location'] == 'Lantai 2 - Jurnal'

    # 2. Immediate metadata update
    php_update = f'''
    update_post_meta({pid}, \"_umm_availability\", \"Dipinjam Dosen\");
    update_post_meta({pid}, \"_umm_location\", \"Lantai 1 - Meja Pinjam\");
    '''
    run_eval(php_update)
    data_up = json.loads(urllib.request.urlopen(url).read().decode('utf-8'))
    assert data_up['results'][0]['availability'] == 'Dipinjam Dosen'
    assert data_up['results'][0]['location'] == 'Lantai 1 - Meja Pinjam'

    # 3. Trashing removes immediately from search
    run_eval(f'wp_trash_post({pid});')
    data_trash = json.loads(urllib.request.urlopen(url).read().decode('utf-8'))
    assert data_trash['total'] == 0, 'Trashed post still in search'

    # 4. Permanent delete
    run_eval(f'wp_delete_post({pid}, true);')
    data_del = json.loads(urllib.request.urlopen(url).read().decode('utf-8'))
    assert data_del['total'] == 0, 'Deleted post still in search'

    print('PASS: Dynamic lifecycle verified (create, update metadata, trash, delete)')
finally:
    run_eval(f'if (get_post({pid})) {{ wp_delete_post({pid}, true); }}')
"
echo "✓ Dynamic lifecycle valid."

echo "=== 11. Validasi Logo UMM dan Background Hero Image ==="
python3 -c "
import urllib.request
from bs4 import BeautifulSoup

res = urllib.request.urlopen('http://localhost:48823/')
html = res.read().decode('utf-8')
soup = BeautifulSoup(html, 'html.parser')

header_a = soup.find('a', {'title': 'UMM Library Home'})
assert header_a is not None, 'Brand anchor not found'
logo_img = header_a.find('img')
assert logo_img is not None, 'Header logo img not found'
assert 'logo-umm.svg' in logo_img['src'], 'logo-umm.svg not in header logo src'
logo_res = urllib.request.urlopen(logo_img['src'])
assert logo_res.getcode() == 200, 'Header logo URL did not return 200'
assert 'image/svg+xml' in logo_res.headers.get('Content-Type', ''), 'Header logo Content-Type is not image/svg+xml'
hero_section = soup.find('section', {'data-purpose': 'hero-search'})
assert hero_section is not None, 'Hero section not found'
hero_img = hero_section.find('img')
assert hero_img is not None, 'Hero img not found'
assert 'perpus-front.jpg' in hero_img['src'], 'perpus-front.jpg not in hero background src'
hero_res = urllib.request.urlopen(hero_img['src'])
assert hero_res.getcode() == 200, 'Hero background URL did not return 200'
assert 'image/jpeg' in hero_res.headers.get('Content-Type', ''), 'Hero background Content-Type is not image/jpeg'
# Root asset URLs
root_logo_res = urllib.request.urlopen('http://localhost:48823/assets/logo-umm.svg')
assert root_logo_res.getcode() == 200
assert 'image/svg+xml' in root_logo_res.headers.get('Content-Type', '')
root_hero_res = urllib.request.urlopen('http://localhost:48823/assets/perpus-front.jpg')
assert root_hero_res.getcode() == 200
assert 'image/jpeg' in root_hero_res.headers.get('Content-Type', '')

print('PASS: logo-umm.svg dan perpus-front.jpg ter-render di homepage dan mengembalikan HTTP 200.')
"
echo "✓ Logo UMM dan background hero image valid."

echo "=== 12. Validasi Hero Overlay Gradient & Search Page Borderless Input ==="
python3 -c "
import urllib.request
from bs4 import BeautifulSoup

# Homepage Hero Gradient
home_html = urllib.request.urlopen('http://localhost:48823/').read().decode('utf-8')
soup_home = BeautifulSoup(home_html, 'html.parser')
overlay = soup_home.select_one('.hero-bg-overlay')
assert overlay is not None, 'Hero overlay element .hero-bg-overlay not found'
assert 'rgb(88, 4, 13) 40%' in overlay.get('style', ''), 'Hero overlay does not have 40% red coverage'
assert 'rgba(20, 20, 20, 0) 100%' in overlay.get('style', ''), 'Hero overlay does not fade to transparent at 100%'

# CSS Tokens Gradient
tokens_css = urllib.request.urlopen('http://localhost:48823/wp-content/themes/hello-elementor-child/assets/css/umm-tokens.css').read().decode('utf-8')
assert 'rgb(88, 4, 13) 40%' in tokens_css, 'umm-tokens.css missing 40% red hero gradient'
assert 'rgba(20, 20, 20, 0) 100%' in tokens_css, 'umm-tokens.css missing transparent end stop'

# Search Page Input Borderless Check
search_html = urllib.request.urlopen('http://localhost:48823/?s=&post_type=library_collection').read().decode('utf-8')
soup_search = BeautifulSoup(search_html, 'html.parser')
s_input = soup_search.select_one('main#content form[role=\"search\"] input[name=\"s\"]')
assert s_input is not None, 'Search page input not found'
classes = s_input.get('class', [])
assert 'umm-search-page-input' in classes, 'Missing umm-search-page-input class'
assert 'border-none' in classes or 'border-0' in classes, 'Missing border-none/border-0 class'
assert 'border: none !important' in s_input.get('style', ''), 'Missing border: none !important inline style'

# High specificity resets in tokens & widget css
assert 'main#content input[type=\"text\"]' in tokens_css, 'Missing main#content reset in umm-tokens.css'
assert 'form[role=\"search\"] input[type=\"text\"]' in tokens_css, 'Missing form reset in umm-tokens.css'

print('PASS: Hero overlay gradient (40% red) dan search page input borderless verified.')
"
echo "✓ Hero overlay gradient dan search page input borderless valid."

echo "=== 13. Validasi Footer Revisions (Logo, Jam Layanan, WhatsApp, Maps) ==="
python3 -c "
import urllib.request
from bs4 import BeautifulSoup

for path in ['/', '/?s=&post_type=library_collection']:
    html = urllib.request.urlopen(f'http://localhost:48823{path}').read().decode('utf-8')
    soup = BeautifulSoup(html, 'html.parser')
    footer = soup.find('footer', {'data-purpose': 'site-footer'})
    assert footer is not None, f'Footer missing on {path}'

    # 1. Logo UMM svg in footer
    logo_img = footer.find('img')
    assert logo_img is not None, f'Footer logo img missing on {path}'
    assert 'logo-umm.svg' in logo_img['src'], f'logo-umm.svg missing in footer src on {path}'
    assert not footer.find('i', class_=lambda c: c and 'fa-sun' in c), f'fa-sun still in footer on {path}'

    # 2. Jam Layanan
    text = footer.get_text()
    assert '08.00 – 18.00' in text, f'Senin-Jumat hours missing on {path}'
    assert '08.00 – 12.00' in text, f'Sabtu hours missing on {path}'
    assert 'Minggu & Hari Libur Nasional' in text, f'Minggu label missing on {path}'
    assert 'Tutup' in text, f'Tutup missing on {path}'

    # 3. WhatsApp contact
    wa_link = footer.find('a', href='https://wa.me/6282143777735')
    assert wa_link is not None, f'WhatsApp link missing on {path}'
    assert '+62 821 4377 7735' in wa_link.get_text(), f'WhatsApp phone text missing on {path}'

    # 4. Google Maps embed iframe & link
    iframe = footer.find('iframe')
    assert iframe is not None, f'Google Maps iframe missing on {path}'
    expected_embed_url = 'https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3951.7547493208476!2d112.5970919!3d-7.920666199999999!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x2e7881f52488b62f%3A0x8497ab01269f607b!2sPerpustakaan%20Pusat%20UMM!5e0!3m2!1sid!2sid!4v1793623818597!5m2!1sid!2sid'
    assert iframe.get('src') == expected_embed_url, f'Google Maps embed src mismatch on {path}: {iframe.get(\"src\")}'
    assert iframe.get('width') == '100%', f'Google Maps iframe width mismatch on {path}'
    assert iframe.get('height') == '120', f'Google Maps iframe height mismatch on {path}'
    classes = iframe.get('class', [])
    if isinstance(classes, str):
        classes = classes.split()
    assert 'w-full' in classes, f'w-full missing in iframe classes on {path}'
    assert 'h-28' in classes, f'h-28 missing in iframe classes on {path}'
    assert 'sm:h-32' in classes, f'sm:h-32 missing in iframe classes on {path}'
    assert 'rounded' in classes, f'rounded missing in iframe classes on {path}'
    assert 'border-0' in classes, f'border-0 missing in iframe classes on {path}'
    assert 'border:0' in iframe.get('style', '').replace(' ', ''), f'style border:0 missing on iframe on {path}'
    assert iframe.has_attr('allowfullscreen'), f'allowfullscreen attribute missing on iframe on {path}'
    assert iframe.get('loading') == 'lazy', f'lazy loading missing on iframe on {path}'
    assert iframe.get('referrerpolicy') == 'strict-origin-when-cross-origin', f'referrerpolicy missing on {path}'
    assert iframe.get('title') == 'Peta Lokasi Perpustakaan Pusat UMM', f'iframe title mismatch on {path}'
    assert iframe.parent.find('i') is None, f'unexpected icon in map box on {path}'
    assert 'e5e3df' not in str(footer), f'legacy map placeholder styles found on {path}'

    maps_link = footer.find('a', href='https://share.google/SJ0TMT4hWGZQZVL6m')
    assert maps_link is not None, f'Google Maps link missing on {path}'
    assert maps_link.get('target') == '_blank', f'target=_blank missing on maps link on {path}'
    assert 'noopener' in maps_link.get('rel', []), f'noopener missing on maps link on {path}'
    assert 'noreferrer' in maps_link.get('rel', []), f'noreferrer missing on maps link on {path}'

print('PASS: Footer revisions verified (Logo UMM SVG, Jam Layanan, WhatsApp contact, Google Maps embed & link).')
"
echo "✓ Footer revisions valid."
echo "=== 14. Validasi Halaman Koleksi (Routing, Header State, Hero, 4 Kategori, 8 Kurasi, 3 Panduan) ==="
python3 "$SCRIPT_DIR/test_koleksi_page.py"
echo "✓ Halaman Koleksi dan seluruh komponennya valid."

echo "=== 15. Validasi Mobile Menu Toggle Borderless Styling ==="
python3 -c "
import urllib.request
from bs4 import BeautifulSoup

for path in ['/', '/koleksi/', '/layanan/', '/research-support/', '/ai-library/', '/berita/', '/tentang-kami/', '/?s=&post_type=library_collection']:
    html = urllib.request.urlopen(f'http://localhost:48823{path}').read().decode('utf-8')
    soup = BeautifulSoup(html, 'html.parser')
    btn = soup.find('button', {'id': 'mobile-menu-toggle'})
    assert btn is not None, f'mobile-menu-toggle button missing on {path}'
    classes = btn.get('class', [])
    for expected in ['bg-transparent', 'border-0', 'border-none', 'outline-none', 'focus:outline-none', 'focus:ring-0', 'shadow-none']:
        assert expected in classes, f'{expected} class missing on mobile-menu-toggle on {path}'

tokens_css = urllib.request.urlopen('http://localhost:48823/wp-content/themes/hello-elementor-child/assets/css/umm-tokens.css').read().decode('utf-8')
widget_css = urllib.request.urlopen('http://localhost:48823/wp-content/plugins/umm-library-core/assets/css/search-widget.css').read().decode('utf-8')

for css, name in [(tokens_css, 'umm-tokens.css'), (widget_css, 'search-widget.css')]:
    assert '#mobile-menu-toggle' in css, f'#mobile-menu-toggle missing in {name}'
    assert 'border: none !important' in css, f'border: none !important missing in {name}'
    assert 'border-width: 0 !important' in css, f'border-width: 0 !important missing in {name}'
    assert 'outline: none !important' in css, f'outline: none !important missing in {name}'
    assert 'box-shadow: none !important' in css, f'box-shadow: none !important missing in {name}'
    assert 'background: transparent !important' in css, f'background: transparent !important missing in {name}'
    assert '#mobile-menu-toggle:focus' in css, f':focus state missing in {name}'
    assert '#mobile-menu-toggle:focus-visible' in css, f':focus-visible state missing in {name}'
    assert '#mobile-menu-toggle:hover' in css, f':hover state missing in {name}'
    assert '#mobile-menu-toggle:active' in css, f':active state missing in {name}'

print('PASS: Mobile Menu Toggle borderless classes and CSS resets verified.')
"
echo "✓ Mobile Menu Toggle borderless styling valid."

echo "=== 16. Validasi Halaman Layanan (Routing HTTP 200 & Suite Test) ==="
HTTP_CODE=$(python3 -c "import urllib.request; print(urllib.request.urlopen('http://localhost:48823/layanan/').getcode())")
if [ "$HTTP_CODE" != "200" ]; then
    echo "FAIL: Expected 200 from http://localhost:48823/layanan/, got $HTTP_CODE"
    exit 1
fi
python3 "$SCRIPT_DIR/test_layanan_page.py"
echo "✓ Halaman Layanan dan seluruh komponennya valid."

echo "=== 17. Validasi Halaman Berita & Single Post (Routing HTTP 200 & Suite Test) ==="
HTTP_CODE=$(python3 -c "import urllib.request; print(urllib.request.urlopen('http://localhost:48823/berita/').getcode())")
if [ "$HTTP_CODE" != "200" ]; then
    echo "FAIL: Expected 200 from http://localhost:48823/berita/, got $HTTP_CODE"
    exit 1
fi
python3 "$SCRIPT_DIR/test_berita_page.py"
echo "✓ Halaman Berita & Single Post dan seluruh komponennya valid."

echo "=== 18. Validasi News Thumbnails & Homepage News & Agenda ==="
python3 -c "
import urllib.request
from bs4 import BeautifulSoup

# 1. Check Berita page cards thumbnails
res = urllib.request.urlopen('http://localhost:48823/berita/')
soup = BeautifulSoup(res.read().decode('utf-8'), 'html.parser')
cards = soup.find_all(attrs={'data-purpose': 'news-card'})
assert len(cards) == 10, f'Expected 10 news cards, found {len(cards)}'
for idx, card in enumerate(cards, 1):
    img = card.find('img')
    assert img is not None, f'Card {idx} missing <img> thumbnail'
    src = img.get('src')
    assert src, f'Card {idx} missing src'
    img_res = urllib.request.urlopen(src)
    assert img_res.getcode() == 200, f'Card {idx} image {src} HTTP {img_res.getcode()}'

# 2. Check Single Post featured banner
res_single = urllib.request.urlopen('http://localhost:48823/workshop-mendeley-karya-ilmiah/')
soup_single = BeautifulSoup(res_single.read().decode('utf-8'), 'html.parser')
fb = soup_single.find('div', {'data-purpose': 'featured-banner'})
assert fb is not None, 'Featured banner not found'
img_fb = fb.find('img')
assert img_fb is not None, 'Featured banner missing <img>'
src_fb = img_fb.get('src')
assert src_fb, 'Featured banner missing src'
assert urllib.request.urlopen(src_fb).getcode() == 200, f'Banner image {src_fb} failed'

# 3. Check Homepage News & Agenda
res_home = urllib.request.urlopen('http://localhost:48823/')
soup_home = BeautifulSoup(res_home.read().decode('utf-8'), 'html.parser')
na = soup_home.find('section', {'data-purpose': 'news-and-agenda'})
assert na is not None, 'Section news-and-agenda not found'

# Check Lihat Semua buttons
buttons = na.find_all('a', string=lambda s: s and 'Lihat Semua' in s)
assert len(buttons) >= 2, 'Expected 2 Lihat Semua buttons'
hrefs = [b.get('href', '') for b in buttons]
assert any(h.endswith('/berita/') or h.endswith('/berita') for h in hrefs), 'Lihat Semua berita link missing'
assert any('/berita/?kategori=agenda' in h or '/berita?kategori=agenda' in h for h in hrefs), 'Lihat Semua agenda link missing'

# Check homepage news cards thumbnails
articles = na.find_all('article')
assert len(articles) >= 4, 'Expected at least 4 homepage news cards'
for idx, art in enumerate(articles, 1):
    art_img = art.find('img')
    assert art_img is not None, f'Homepage article {idx} missing <img>'
    src_art = art_img.get('src')
    assert src_art, f'Homepage article {idx} missing src'
    assert urllib.request.urlopen(src_art).getcode() == 200, f'Homepage article {idx} image {src_art} failed'


# Check Agenda Mendatang date filtering (past October 2026 agendas hidden, empty state shown)
agenda_list = na.find('div', {'data-purpose': 'agenda-list'})
assert agenda_list is not None, 'Container data-purpose=agenda-list missing'
empty_agenda = agenda_list.find('div', {'data-purpose': 'agenda-empty-state'})
assert empty_agenda is not None, 'Expected agenda-empty-state when all agendas are in the past'
assert 'Tidak ada jadwal agenda mendatang saat ini.' in empty_agenda.get_text(), 'Empty state message mismatch'
print('PASS: News thumbnails on /berita/, single post featured banner, and homepage verified with HTTP 200.')
"
echo "✓ News thumbnails & Homepage News & Agenda valid."

echo "=== 19. Validasi Halaman Tentang Kami (Routing HTTP 200, Official Data & Suite Test) ==="
HTTP_CODE=$(python3 -c "import urllib.request; print(urllib.request.urlopen('http://localhost:48823/tentang-kami/').getcode())")
if [ "$HTTP_CODE" != "200" ]; then
    echo "FAIL: Expected 200 from http://localhost:48823/tentang-kami/, got $HTTP_CODE"
    exit 1
fi
python3 -c "
import html as html_module
import urllib.request
raw_html = urllib.request.urlopen('http://localhost:48823/tentang-kami/').read().decode('utf-8')
page_text = html_module.unescape(raw_html)
official_snippets = [
    '5.586,72 m²',
    '0011 O/LAP.PT/XI.2019',
    'Juara Favorit East Java Academic Librarian Awards 2020',
    '1964',
    '1986',
    '1993',
    '2002–sekarang',
    'MDLRG',
    'myUMM Library',
    'American Corner & EducationUSA',
    'Asykaria Purwaningsih, S.IIP',
    'Dian Puspitasari, S.AP',
    'Melati Purba Bestari, S.Sos',
    'Moh. Zawawi, A.Md, S.I.Pust',
    'Retno Widiyastuti Ika Wijaya, M.IP',
    'Nurhadin, A.Md',
    'Arif Yuni Ismanto, ST',
    'Fachrina Aprilia, S.AP',
    'Agung Shofiyulloh Salya, S.Si',
    'Lucky Rais Irawan, S.IP',
    'Syahruly Nizar Albigaeri, S.IP',
    'Moch. Afifi',
    'DNA Iftinan, S.A.P., M.A.',
    'Umi Chasanah, S.Sos',
    'Rafikasari Sri Widya Warsa',
    'Deni Siswanto',
    'Didik Hariyanto',
]
for snip in official_snippets:
    assert snip in page_text, f'Official data point missing: {snip}'
print('PASS: Seluruh data resmi Tentang Kami (luas gedung, sertifikat, milestones, direktori staf) terverifikasi.')
"
python3 "$SCRIPT_DIR/test_tentang_kami_page.py"
echo "✓ Halaman Tentang Kami dan seluruh komponennya valid."

echo "=== 20. Validasi Halaman Kontak (Routing HTTP 200, FigCraft Node 2077 & Suite Test) ==="
HTTP_CODE=$(python3 -c "import urllib.request; print(urllib.request.urlopen('http://localhost:48823/kontak/').getcode())")
if [ "$HTTP_CODE" != "200" ]; then
    echo "FAIL: Expected 200 from http://localhost:48823/kontak/, got $HTTP_CODE"
    exit 1
fi
python3 "$SCRIPT_DIR/test_kontak_page.py"
echo "✓ Halaman Kontak dan seluruh komponennya valid."

echo "=== 21. Validasi Halaman AI Library UMM (Routing HTTP 200, FigCraft Node 2699 & Suite Test) ==="
HTTP_CODE=$(python3 -c "import urllib.request; print(urllib.request.urlopen('http://localhost:48823/ai-library/').getcode())")
if [ "$HTTP_CODE" != "200" ]; then
    echo "FAIL: Expected 200 from http://localhost:48823/ai-library/, got $HTTP_CODE"
    exit 1
fi
python3 "$SCRIPT_DIR/test_ai_library_page.py"
echo "✓ Halaman AI Library dan seluruh komponennya valid."

echo "=== 22. Validasi Halaman AI Library Chat Assistant (Routing HTTP 200, FigCraft Node 2700 & Suite Test) ==="
HTTP_CODE=$(python3 -c "import urllib.request; print(urllib.request.urlopen('http://localhost:48823/ai-library/chat/').getcode())")
if [ "$HTTP_CODE" != "200" ]; then
    echo "FAIL: Expected 200 from http://localhost:48823/ai-library/chat/, got $HTTP_CODE"
    exit 1
fi
python3 "$SCRIPT_DIR/test_ai_library_chat_page.py"
echo "✓ Halaman AI Library Chat Assistant dan seluruh komponennya valid."

echo "=== Seluruh acceptance criteria terpenuhi dengan sukses! ==="
