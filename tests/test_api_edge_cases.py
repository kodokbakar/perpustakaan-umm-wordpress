#!/usr/bin/env python3
"""
Integration and edge-case tests for UMM Library Core REST API,
theme assets, and WordPress setup.
"""

import os
import subprocess
import json
import unittest
import urllib.parse
import urllib.request
import urllib.error
from bs4 import BeautifulSoup

BASE_URL = os.environ.get("WP_URL", "http://localhost:48823")


class TestApiEmptyResults(unittest.TestCase):
    """Edge cases for empty search results."""

    def test_search_nonexistent_query_returns_empty(self):
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?q=nonexistent_token_xyz_9999"
        req = urllib.request.urlopen(url)
        self.assertEqual(req.getcode(), 200)
        data = json.loads(req.read().decode("utf-8"))
        self.assertEqual(data["total"], 0)
        self.assertEqual(data["results"], [])
        self.assertEqual(data["total_pages"], 1)

    def test_search_invalid_type_returns_empty(self):
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?type=invalid_type_abc"
        req = urllib.request.urlopen(url)
        self.assertEqual(req.getcode(), 200)
        data = json.loads(req.read().decode("utf-8"))
        self.assertEqual(data["total"], 0)
        self.assertEqual(data["results"], [])

    def test_search_mismatched_keyword_and_type_returns_empty(self):
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?q=Metodologi&type=journal"
        req = urllib.request.urlopen(url)
        self.assertEqual(req.getcode(), 200)
        data = json.loads(req.read().decode("utf-8"))
        self.assertEqual(data["total"], 0)
        self.assertEqual(data["results"], [])

    def test_search_extreme_length_query_returns_empty(self):
        long_q = "a" * 500
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?q={long_q}"
        req = urllib.request.urlopen(url)
        self.assertEqual(req.getcode(), 200)
        data = json.loads(req.read().decode("utf-8"))
        self.assertEqual(data["total"], 0)
        self.assertEqual(data["results"], [])

    def test_empty_query_returns_all_items(self):
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?q="
        req = urllib.request.urlopen(url)
        self.assertEqual(req.getcode(), 200)
        data = json.loads(req.read().decode("utf-8"))
        self.assertEqual(data["total"], 15)
        self.assertEqual(len(data["results"]), 10)

    def test_search_special_characters_handling(self):
        url_quotes = f"{BASE_URL}/wp-json/umm-lib/v1/search?q=%22Metodologi%22"
        req = urllib.request.urlopen(url_quotes)
        self.assertEqual(req.getcode(), 200)
        data = json.loads(req.read().decode("utf-8"))
        self.assertEqual(data["total"], 0)
        self.assertEqual(data["results"], [])

        url_symbols = f"{BASE_URL}/wp-json/umm-lib/v1/search?q=%26%23%40%24"
        req = urllib.request.urlopen(url_symbols)
        self.assertEqual(req.getcode(), 200)
        data = json.loads(req.read().decode("utf-8"))
        self.assertEqual(data["total"], 0)
    def test_api_unknown_parameters_ignored(self):
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?q=Metodologi&custom_param=123"
        req = urllib.request.urlopen(url)
        self.assertEqual(req.getcode(), 200)
        data = json.loads(req.read().decode("utf-8"))
        self.assertGreaterEqual(data["total"], 1)

    def test_api_content_type_header_is_json(self):
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?q=test"
        req = urllib.request.urlopen(url)
        self.assertEqual(req.getcode(), 200)
        content_type = req.headers.get("Content-Type", "")
        self.assertIn("application/json", content_type)

class TestApiTypeFilter(unittest.TestCase):
    """Edge cases for filtering by type."""

    def test_filter_type_book(self):
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?type=book"
        req = urllib.request.urlopen(url)
        self.assertEqual(req.getcode(), 200)
        data = json.loads(req.read().decode("utf-8"))
        self.assertEqual(data["total"], 5)
        self.assertEqual(len(data["results"]), 5)
        for item in data["results"]:
            self.assertEqual(item["type"], "book")

    def test_filter_type_repository(self):
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?type=repository"
        req = urllib.request.urlopen(url)
        self.assertEqual(req.getcode(), 200)
        data = json.loads(req.read().decode("utf-8"))
        self.assertEqual(data["total"], 5)
        self.assertEqual(len(data["results"]), 5)
        for item in data["results"]:
            self.assertEqual(item["type"], "repository")

    def test_filter_type_journal(self):
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?type=journal"
        req = urllib.request.urlopen(url)
        self.assertEqual(req.getcode(), 200)
        data = json.loads(req.read().decode("utf-8"))
        self.assertEqual(data["total"], 5)
        self.assertEqual(len(data["results"]), 5)
        for item in data["results"]:
            self.assertEqual(item["type"], "journal")

    def test_filter_type_all(self):
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?type=all"
        req = urllib.request.urlopen(url)
        self.assertEqual(req.getcode(), 200)
        data = json.loads(req.read().decode("utf-8"))
        self.assertEqual(data["total"], 15)
        types = set(item["type"] for item in data["results"])
        self.assertIn("book", types)
        self.assertIn("repository", types)

    def test_filter_empty_type_defaults_to_all(self):
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?type="
        req = urllib.request.urlopen(url)
        self.assertEqual(req.getcode(), 200)
        data = json.loads(req.read().decode("utf-8"))
        self.assertEqual(data["total"], 15)


class TestApiPagination(unittest.TestCase):
    """Edge cases for pagination and per_page clamping."""

    def test_pagination_page_1_and_page_2(self):
        url1 = f"{BASE_URL}/wp-json/umm-lib/v1/search?page=1&per_page=5"
        data1 = json.loads(urllib.request.urlopen(url1).read().decode("utf-8"))
        url2 = f"{BASE_URL}/wp-json/umm-lib/v1/search?page=2&per_page=5"
        data2 = json.loads(urllib.request.urlopen(url2).read().decode("utf-8"))

        self.assertEqual(data1["page"], 1)
        self.assertEqual(len(data1["results"]), 5)
        self.assertEqual(data2["page"], 2)
        self.assertEqual(len(data2["results"]), 5)

        ids1 = set(item["id"] for item in data1["results"])
        ids2 = set(item["id"] for item in data2["results"])
        self.assertTrue(ids1.isdisjoint(ids2))

    def test_pagination_page_3(self):
        url3 = f"{BASE_URL}/wp-json/umm-lib/v1/search?page=3&per_page=5"
        data3 = json.loads(urllib.request.urlopen(url3).read().decode("utf-8"))
        self.assertEqual(data3["page"], 3)
        self.assertEqual(len(data3["results"]), 5)

    def test_pagination_out_of_range(self):
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?page=10&per_page=5"
        data = json.loads(urllib.request.urlopen(url).read().decode("utf-8"))
        self.assertEqual(data["page"], 10)
        self.assertEqual(data["results"], [])
        self.assertEqual(data["total"], 15)
        self.assertEqual(data["total_pages"], 3)

    def test_per_page_max_clamp(self):
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?per_page=100"
        data = json.loads(urllib.request.urlopen(url).read().decode("utf-8"))
        self.assertEqual(data["per_page"], 50)
        self.assertEqual(len(data["results"]), 15)

    def test_per_page_min_clamp(self):
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?per_page=0"
        data = json.loads(urllib.request.urlopen(url).read().decode("utf-8"))
        self.assertEqual(data["per_page"], 1)
        self.assertEqual(len(data["results"]), 1)

    def test_page_min_clamp(self):
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?page=0"
        data = json.loads(urllib.request.urlopen(url).read().decode("utf-8"))
        self.assertEqual(data["page"], 1)

    def test_page_negative_absint_conversion(self):
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?page=-5"
        data = json.loads(urllib.request.urlopen(url).read().decode("utf-8"))
        self.assertEqual(data["page"], 5)

    def test_page_non_numeric_defaults_to_one(self):
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?page=invalid"
        data = json.loads(urllib.request.urlopen(url).read().decode("utf-8"))
        self.assertEqual(data["page"], 1)

    def test_per_page_negative_absint_conversion(self):
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?per_page=-10"
        data = json.loads(urllib.request.urlopen(url).read().decode("utf-8"))
        self.assertEqual(data["per_page"], 10)

    def test_per_page_non_numeric_clamps_to_one(self):
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?per_page=abc"
        data = json.loads(urllib.request.urlopen(url).read().decode("utf-8"))
        self.assertEqual(data["per_page"], 1)

class TestAssetAccessibility(unittest.TestCase):
    """Accessibility of theme and plugin assets over HTTP."""

    def test_plugin_search_widget_css(self):
        url = f"{BASE_URL}/wp-content/plugins/umm-library-core/assets/css/search-widget.css"
        res = urllib.request.urlopen(url)
        self.assertEqual(res.getcode(), 200)
        self.assertIn("text/css", res.headers.get("Content-Type", ""))
        content = res.read().decode("utf-8")
        self.assertIn(".umm-search-box", content)

    def test_plugin_search_widget_js(self):
        url = f"{BASE_URL}/wp-content/plugins/umm-library-core/assets/js/search-widget.js"
        res = urllib.request.urlopen(url)
        self.assertEqual(res.getcode(), 200)
        self.assertTrue(
            any(ct in res.headers.get("Content-Type", "") for ct in ["javascript", "text/plain"])
        )
        content = res.read().decode("utf-8")
        self.assertIn("umm-lib/v1/search", content)

    def test_theme_umm_tokens_css(self):
        url = f"{BASE_URL}/wp-content/themes/hello-elementor-child/assets/css/umm-tokens.css"
        res = urllib.request.urlopen(url)
        self.assertEqual(res.getcode(), 200)
        self.assertIn("text/css", res.headers.get("Content-Type", ""))
        content = res.read().decode("utf-8")
        self.assertIn("--umm-primary: #C8102E;", content)
        self.assertIn(".umm-bg-red", content)

    def test_theme_style_css(self):
        url = f"{BASE_URL}/wp-content/themes/hello-elementor-child/style.css"
        res = urllib.request.urlopen(url)
        self.assertEqual(res.getcode(), 200)
        self.assertIn("text/css", res.headers.get("Content-Type", ""))
        content = res.read().decode("utf-8")
        self.assertIn("Theme Name: Hello Elementor Child", content)

    def test_theme_asset_logo_umm_svg(self):
        url = f"{BASE_URL}/wp-content/themes/hello-elementor-child/assets/images/logo-umm.svg"
        res = urllib.request.urlopen(url)
        self.assertEqual(res.getcode(), 200)
        self.assertIn("image/svg+xml", res.headers.get("Content-Type", ""))
        content = res.read()
        self.assertTrue(len(content) > 0)
        self.assertIn(b"<svg", content)

    def test_theme_asset_perpus_front_jpg(self):
        url = f"{BASE_URL}/wp-content/themes/hello-elementor-child/assets/images/perpus-front.jpg"
        res = urllib.request.urlopen(url)
        self.assertEqual(res.getcode(), 200)
        self.assertIn("image/jpeg", res.headers.get("Content-Type", ""))
        content = res.read()
        self.assertTrue(len(content) > 0)

    def test_root_asset_logo_umm_svg(self):
        url = f"{BASE_URL}/assets/logo-umm.svg"
        res = urllib.request.urlopen(url)
        self.assertEqual(res.getcode(), 200)
        self.assertIn("image/svg+xml", res.headers.get("Content-Type", ""))
        content = res.read()
        self.assertTrue(len(content) > 0)
        self.assertIn(b"<svg", content)

    def test_root_asset_perpus_front_jpg(self):
        url = f"{BASE_URL}/assets/perpus-front.jpg"
        res = urllib.request.urlopen(url)
        self.assertEqual(res.getcode(), 200)
        self.assertIn("image/jpeg", res.headers.get("Content-Type", ""))
        content = res.read()
        self.assertTrue(len(content) > 0)

    def test_news_thumbnail_placeholders_accessibility(self):
        svg_files = [
            "news-thumb-workshop.svg",
            "news-thumb-pengumuman.svg",
            "news-thumb-agenda.svg",
            "news-thumb-artikel.svg",
            "news-placeholder.svg",
        ]
        for fn in svg_files:
            theme_url = f"{BASE_URL}/wp-content/themes/hello-elementor-child/assets/images/{fn}"
            res_theme = urllib.request.urlopen(theme_url)
            self.assertEqual(res_theme.getcode(), 200, f"Failed accessing {theme_url}")
            self.assertIn("image/svg+xml", res_theme.headers.get("Content-Type", ""))
            self.assertIn(b"<svg", res_theme.read())

            root_url = f"{BASE_URL}/assets/images/{fn}"
            res_root = urllib.request.urlopen(root_url)
            self.assertEqual(res_root.getcode(), 200, f"Failed accessing {root_url}")
            self.assertIn("image/svg+xml", res_root.headers.get("Content-Type", ""))
            self.assertIn(b"<svg", res_root.read())

class TestSearchQueryMatching(unittest.TestCase):
    """Search query matching accuracy and normalization."""

    def test_search_by_title_case_insensitive(self):
        url_lower = f"{BASE_URL}/wp-json/umm-lib/v1/search?q=metodologi"
        url_upper = f"{BASE_URL}/wp-json/umm-lib/v1/search?q=METODOLOGI"
        data_lower = json.loads(urllib.request.urlopen(url_lower).read().decode("utf-8"))
        data_upper = json.loads(urllib.request.urlopen(url_upper).read().decode("utf-8"))
        self.assertEqual(data_lower["total"], 1)
        self.assertEqual(data_upper["total"], 1)
        self.assertEqual(data_lower["results"][0]["id"], data_upper["results"][0]["id"])

    def test_search_by_author(self):
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?q=Sugiyono"
        data = json.loads(urllib.request.urlopen(url).read().decode("utf-8"))
        self.assertGreaterEqual(data["total"], 1)
        self.assertIn("Sugiyono", data["results"][0]["author"])

    def test_search_by_call_number(self):
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?q=SKR-INF"
        data = json.loads(urllib.request.urlopen(url).read().decode("utf-8"))
        self.assertGreaterEqual(data["total"], 1)
        self.assertTrue(any("SKR-INF" in item["call_number"] for item in data["results"]))

    def test_search_query_with_whitespace(self):
        q = urllib.parse.quote("  Metodologi  ")
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?q={q}"
        data = json.loads(urllib.request.urlopen(url).read().decode("utf-8"))
        self.assertEqual(data["query"], "metodologi")
        self.assertEqual(data["total"], 1)

    def test_search_item_schema(self):
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?q=Metodologi"
        data = json.loads(urllib.request.urlopen(url).read().decode("utf-8"))
        self.assertGreaterEqual(len(data["results"]), 1)
        item = data["results"][0]
        expected_fields = [
            "id",
            "title",
            "author",
            "type",
            "year",
            "call_number",
            "availability",
            "location",
            "link",
        ]
        for field in expected_fields:
            self.assertIn(field, item)


class TestAgentsMdVerification(unittest.TestCase):
    """Direct verification of AGENTS.md §1 check commands."""

    def test_homepage_http_200(self):
        res = urllib.request.urlopen(f"{BASE_URL}/")
        self.assertEqual(res.getcode(), 200)

    def test_single_test_endpoint_http_200(self):
        res = urllib.request.urlopen(f"{BASE_URL}/wp-json/umm-lib/v1/search?q=test")
        self.assertEqual(res.getcode(), 200)
        data = json.loads(res.read().decode("utf-8"))
        self.assertIn("results", data)


class TestMethodBElementorHomepage(unittest.TestCase):
    """Verification of Method B Elementor-editable front page and Stitch components."""

    @classmethod
    def setUpClass(cls):
        res = urllib.request.urlopen(f"{BASE_URL}/")
        cls.html = res.read().decode("utf-8")

    def test_front_page_renders_all_stitch_sections(self):
        expected_sections = [
            'data-purpose="navigation-header"',
            'data-purpose="hero-search"',
            'data-purpose="quick-access-bar"',
            'data-purpose="key-statistics"',
            'data-purpose="library-services"',
            'data-purpose="featured-collections"',
            'data-purpose="ai-and-research-support"',
            'data-purpose="news-and-agenda"',
            'data-purpose="site-footer"',
        ]
        for sec in expected_sections:
            self.assertIn(sec, self.html, f"Missing section in front-page: {sec}")

    def test_front_page_all_nine_stitch_section_comments(self):
        expected_comments = [
            "<!-- BEGIN: MainHeader -->",
            "<!-- BEGIN: HeroSection -->",
            "<!-- BEGIN: FloatingQuickAccess -->",
            "<!-- BEGIN: StatsStrip -->",
            "<!-- BEGIN: LibraryServices -->",
            "<!-- BEGIN: FeaturedCollections -->",
            "<!-- BEGIN: AIAndResearchHub -->",
            "<!-- BEGIN: NewsAndAgenda -->",
            "<!-- BEGIN: MainFooter -->",
        ]
        for comment in expected_comments:
            self.assertIn(comment, self.html, f"Missing section comment in front-page: {comment}")

    def test_hero_search_widget_elements(self):
        self.assertIn("umm-search-box", self.html)
        self.assertIn("umm-search-input", self.html)
        self.assertIn("umm-search-submit", self.html)
        self.assertIn("umm-search-tabs", self.html)
        self.assertIn("umm-search-results", self.html)
        self.assertIn("Pencarian populer:", self.html)
        for kw in ["Manajemen", "Teknologi", "Pendidikan", "Kesehatan", "Hukum"]:
            self.assertIn(kw, self.html, f"Missing popular keyword: {kw}")

    def test_header_brand_logo_svg(self):
        soup = BeautifulSoup(self.html, "html.parser")
        brand_a = soup.find("a", {"title": "UMM Library Home"})
        self.assertIsNotNone(brand_a, "Brand link not found")
        logo_img = brand_a.find("img")
        self.assertIsNotNone(logo_img, "Brand logo img tag not found")
        self.assertIn("logo-umm.svg", logo_img.get("src", ""))

    def test_hero_background_image(self):
        soup = BeautifulSoup(self.html, "html.parser")
        hero_section = soup.find("section", {"data-purpose": "hero-search"})
        self.assertIsNotNone(hero_section, "Hero search section not found")
        hero_img = hero_section.find("img")
        self.assertIsNotNone(hero_img, "Hero background img tag not found")
        self.assertIn("perpus-front.jpg", hero_img.get("src", ""))

    def test_quick_access_items(self):
        expected_items = [
            "OPAC",
            "Repository",
            "e-Thesis",
            "e-Resources",
            "AI Library",
            "Ask Librarian",
            "Booking Room",
            "Turnitin",
        ]
        for item in expected_items:
            self.assertIn(item, self.html, f"Missing quick access item: {item}")

    def test_stats_strip_items(self):
        expected_stats = [
            ("200.000+", "Judul Koleksi"),
            ("5.000+", "e-Book"),
            ("70+", "Database"),
            ("25.000+", "Tugas Akhir"),
            ("120.000+", "Pengunjung / Tahun"),
            ("98%", "Kepuasan Pengguna"),
        ]
        for count, label in expected_stats:
            self.assertIn(count, self.html, f"Missing stat count: {count}")
            self.assertIn(label, self.html, f"Missing stat label: {label}")

    def test_library_services_items(self):
        services = [
            "Peminjaman",
            "Pengembalian",
            "Bebas Pustaka",
            "Turnitin",
            "Literasi Informasi",
            "Research Support",
            "Konsultasi",
            "DOI &amp; ORCID",
            "Bibliometrik",
            "Interlibrary Loan",
        ]
        for s in services:
            self.assertIn(s, self.html, f"Missing library service: {s}")

    def test_ai_and_research_hub_items(self):
        self.assertIn("AI Library", self.html)
        self.assertIn("BARU", self.html)
        self.assertIn("Chat dengan AI", self.html)
        self.assertIn("Research Support", self.html)
        databases = ["Scopus", "SINTA", "Mendeley", "Zotero", "EndNote", "ORCID", "Scholar", "Finder", "Publish"]
        for db in databases:
            self.assertIn(db, self.html, f"Missing research database/tool badge: {db}")

    def test_ai_and_research_hub_cta_links(self):
        soup = BeautifulSoup(self.html, "html.parser")
        hub = soup.find("section", {"data-purpose": "ai-and-research-support"})
        self.assertIsNotNone(hub, "AI and Research Support section not found")

        chat_btn = None
        research_link = None
        for a in hub.find_all("a"):
            text = a.get_text()
            if "Chat dengan AI" in text:
                chat_btn = a
            if "Jelajahi Panduan Riset" in text:
                research_link = a

        self.assertIsNotNone(chat_btn, "Button 'Chat dengan AI' not found")
        chat_href = chat_btn.get("href", "")
        self.assertNotEqual(chat_href, "#")
        self.assertTrue(chat_href.endswith("/ai-library/"), f"Expected chat button href to end with /ai-library/, got {chat_href}")

        self.assertIsNotNone(research_link, "Link 'Jelajahi Panduan Riset' not found")
        research_href = research_link.get("href", "")
        self.assertNotEqual(research_href, "#")
        self.assertTrue(research_href.endswith("/research-support/"), f"Expected research guide href to end with /research-support/, got {research_href}")

    def test_news_and_agenda_items(self):
        self.assertIn("Berita Terbaru", self.html)
        self.assertIn("Agenda Mendatang", self.html)
        self.assertTrue(
            'data-purpose="agenda-empty-state"' in self.html or 'data-purpose="agenda-item"' in self.html,
            "Expected either agenda-empty-state or agenda-item in homepage Agenda Mendatang"
        )
    def test_search_widget_client_script_contract(self):
        url = f"{BASE_URL}/wp-content/plugins/umm-library-core/assets/js/search-widget.js"
        res = urllib.request.urlopen(url)
        self.assertEqual(res.getcode(), 200)
        content = res.read().decode("utf-8")
        self.assertIn("/wp-json/umm-lib/v1/search", content)
        self.assertIn("executeSearch", content)
        self.assertIn("escapeHtml", content)


class TestElementorWidgetRegistrationAndMetadata(unittest.TestCase):
    """Deep verification of Elementor widget registration, categories, controls, and front page metadata."""

    state = None

    @classmethod
    def setUpClass(cls):
        root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        php_code = (
            "$cat = \\Elementor\\Plugin::instance()->elements_manager->get_categories();"
            "$wm = \\Elementor\\Plugin::instance()->widgets_manager;"
            "$front_id = get_option('page_on_front');"
            "$meta = get_post_meta($front_id);"
            "$elementor_data = json_decode($meta['_elementor_data'][0] ?? '[]', true);"
            "$widgets_in_front_page = [];"
            "foreach ($elementor_data as $sec) {"
            "    foreach ($sec['elements'] ?? [] as $col) {"
            "        foreach ($col['elements'] ?? [] as $w) {"
            "            $widgets_in_front_page[] = $w['widgetType'] ?? $w['elType'];"
            "        }"
            "    }"
            "}"
            "$widget_details = [];"
            "$slugs = ["
            "    'umm_search_hero', 'umm_quick_access', 'umm_stats_strip',"
            "    'umm_library_services', 'umm_featured_collections', 'umm_ai_research', 'umm_news_agenda'"
            "];"
            "foreach ($slugs as $slug) {"
            "    $instance = $wm->get_widget_types($slug);"
            "    $widget_details[$slug] = ["
            "        'registered' => !empty($instance),"
            "        'title' => $instance ? $instance->get_title() : null,"
            "        'categories' => $instance ? $instance->get_categories() : [],"
            "        'controls' => $instance ? array_keys($instance->get_controls()) : [],"
            "    ];"
            "}"
            "echo json_encode(["
            "    'category_registered' => isset($cat['umm-library-widgets']),"
            "    'front_page_id' => (int)$front_id,"
            "    'show_on_front' => get_option('show_on_front'),"
            "    'elementor_edit_mode' => $meta['_elementor_edit_mode'][0] ?? null,"
            "    'elementor_template_type' => $meta['_elementor_template_type'][0] ?? null,"
            "    'widgets_in_front_page' => $widgets_in_front_page,"
            "    'widgets' => $widget_details,"
            "]);"
        )
        cmd = ["docker", "compose", "run", "--rm", "--no-deps", "wpcli", "wp", "eval", php_code]
        compose_env = os.environ.copy()
        compose_env.setdefault("COMPOSE_PROJECT_NAME", "perpustakaan-umm")
        raw_output = subprocess.check_output(cmd, cwd=root_dir, env=compose_env).decode("utf-8")
        last_line = raw_output.strip().splitlines()[-1]
        cls.state = json.loads(last_line)

    def test_umm_library_widgets_category_registered(self):
        self.assertTrue(self.state.get("category_registered"), "umm-library-widgets category not registered in Elementor")

    def test_front_page_is_configured_as_elementor_builder_page(self):
        self.assertEqual(self.state.get("show_on_front"), "page")
        self.assertGreater(self.state.get("front_page_id"), 0)
        self.assertEqual(self.state.get("elementor_edit_mode"), "builder")
        self.assertEqual(self.state.get("elementor_template_type"), "wp-page")

    def test_front_page_contains_all_seven_widgets_in_order(self):
        expected_widgets = [
            "umm_search_hero",
            "umm_quick_access",
            "umm_stats_strip",
            "umm_library_services",
            "umm_featured_collections",
            "umm_ai_research",
            "umm_news_agenda",
        ]
        self.assertEqual(self.state.get("widgets_in_front_page"), expected_widgets)

    def test_all_seven_widgets_registered_with_proper_categories(self):
        widgets = self.state.get("widgets", {})
        expected_slugs = [
            "umm_search_hero",
            "umm_quick_access",
            "umm_stats_strip",
            "umm_library_services",
            "umm_featured_collections",
            "umm_ai_research",
            "umm_news_agenda",
        ]
        for slug in expected_slugs:
            self.assertIn(slug, widgets, f"Missing widget {slug}")
            w = widgets[slug]
            self.assertTrue(w.get("registered"), f"Widget {slug} not registered")
            self.assertTrue(bool(w.get("title")), f"Widget {slug} missing title")
            self.assertIn("umm-library-widgets", w.get("categories", []))
            self.assertIn("general", w.get("categories", []))

    def test_search_hero_widget_controls(self):
        controls = self.state["widgets"]["umm_search_hero"]["controls"]
        for ctrl in ["hero_title", "hero_subtitle", "bg_image_url", "placeholder_text", "popular_keywords"]:
            self.assertIn(ctrl, controls, f"Missing control {ctrl} in umm_search_hero")

    def test_quick_access_widget_controls(self):
        controls = self.state["widgets"]["umm_quick_access"]["controls"]
        self.assertIn("items", controls, "Missing items repeater in umm_quick_access")

    def test_stats_strip_widget_controls(self):
        controls = self.state["widgets"]["umm_stats_strip"]["controls"]
        self.assertIn("stats", controls, "Missing stats repeater in umm_stats_strip")

    def test_library_services_widget_controls(self):
        controls = self.state["widgets"]["umm_library_services"]["controls"]
        for ctrl in ["title", "subtitle", "services"]:
            self.assertIn(ctrl, controls, f"Missing control {ctrl} in umm_library_services")

    def test_featured_collections_widget_controls(self):
        controls = self.state["widgets"]["umm_featured_collections"]["controls"]
        for ctrl in ["title", "button_text", "button_link", "collections"]:
            self.assertIn(ctrl, controls, f"Missing control {ctrl} in umm_featured_collections")

    def test_ai_research_widget_controls(self):
        controls = self.state["widgets"]["umm_ai_research"]["controls"]
        for ctrl in ["ai_title", "ai_badge", "ai_desc", "ai_btn_text", "ai_btn_link", "research_title", "research_desc", "research_link_text", "research_link_url"]:
            self.assertIn(ctrl, controls, f"Missing control {ctrl} in umm_ai_research")

    def test_news_agenda_widget_controls(self):
        controls = self.state["widgets"]["umm_news_agenda"]["controls"]
        for ctrl in ["news_title", "news_btn_text", "news_btn_link", "agenda_title", "agenda_btn_text", "agenda_btn_link", "agenda_items"]:
            self.assertIn(ctrl, controls, f"Missing control {ctrl} in umm_news_agenda")


class TestSearchBordersAndOutlines(unittest.TestCase):
    """Verify borders and outlines are removed from header search button and hero search input."""

    @classmethod
    def setUpClass(cls):
        req = urllib.request.urlopen(f"{BASE_URL}/")
        cls.homepage_html = req.read().decode("utf-8")

        tokens_req = urllib.request.urlopen(
            f"{BASE_URL}/wp-content/themes/hello-elementor-child/assets/css/umm-tokens.css"
        )
        cls.tokens_css = tokens_req.read().decode("utf-8")

        widget_req = urllib.request.urlopen(
            f"{BASE_URL}/wp-content/plugins/umm-library-core/assets/css/search-widget.css"
        )
        cls.widget_css = widget_req.read().decode("utf-8")

    def test_header_search_button_css_in_umm_tokens(self):
        self.assertIn("button.p-2.text-slate-500", self.tokens_css)
        self.assertIn("border: none !important;", self.tokens_css)
        self.assertIn("outline: none !important;", self.tokens_css)
        self.assertIn("background: transparent !important;", self.tokens_css)
        self.assertIn("box-shadow: none !important;", self.tokens_css)
        self.assertIn("header [data-purpose=\"navigation-header\"] button.p-2.text-slate-500", self.tokens_css)
        self.assertIn("button.p-2.text-slate-500:focus", self.tokens_css)
        self.assertIn("button.p-2.text-slate-500:focus-visible", self.tokens_css)
        self.assertIn("button.p-2.text-slate-500:hover", self.tokens_css)

    def test_header_search_button_css_in_search_widget(self):
        self.assertIn("button.p-2.text-slate-500", self.widget_css)
        self.assertIn("border: none !important;", self.widget_css)
        self.assertIn("outline: none !important;", self.widget_css)
        self.assertIn("background: transparent !important;", self.widget_css)
        self.assertIn("box-shadow: none !important;", self.widget_css)
        self.assertIn("header [data-purpose=\"navigation-header\"] button.p-2.text-slate-500", self.widget_css)
        self.assertIn("button.p-2.text-slate-500:focus", self.widget_css)
        self.assertIn("button.p-2.text-slate-500:focus-visible", self.widget_css)
        self.assertIn("button.p-2.text-slate-500:hover", self.widget_css)

    def test_header_search_button_classes_in_homepage(self):
        self.assertIn('button aria-label="Cari" class="p-2 text-slate-500', self.homepage_html)
        self.assertIn("bg-transparent", self.homepage_html)
        self.assertIn("border-none", self.homepage_html)
        self.assertIn("outline-none", self.homepage_html)
        self.assertIn("focus:outline-none", self.homepage_html)
        self.assertIn("shadow-none", self.homepage_html)


    def test_mobile_menu_toggle_classes_in_homepage(self):
        self.assertIn('button id="mobile-menu-toggle"', self.homepage_html)
        self.assertIn("bg-transparent", self.homepage_html)
        self.assertIn("border-0", self.homepage_html)
        self.assertIn("border-none", self.homepage_html)
        self.assertIn("outline-none", self.homepage_html)
        self.assertIn("focus:outline-none", self.homepage_html)
        self.assertIn("focus:ring-0", self.homepage_html)
        self.assertIn("shadow-none", self.homepage_html)

    def test_mobile_menu_toggle_css_in_umm_tokens(self):
        self.assertIn("#mobile-menu-toggle", self.tokens_css)
        self.assertIn("button#mobile-menu-toggle", self.tokens_css)
        self.assertIn("header #mobile-menu-toggle", self.tokens_css)
        self.assertIn("border: none !important;", self.tokens_css)
        self.assertIn("border-width: 0 !important;", self.tokens_css)
        self.assertIn("outline: none !important;", self.tokens_css)
        self.assertIn("box-shadow: none !important;", self.tokens_css)
        self.assertIn("background: transparent !important;", self.tokens_css)
        self.assertIn("#mobile-menu-toggle:focus", self.tokens_css)
        self.assertIn("#mobile-menu-toggle:focus-visible", self.tokens_css)
        self.assertIn("#mobile-menu-toggle:hover", self.tokens_css)
        self.assertIn("#mobile-menu-toggle:active", self.tokens_css)

    def test_mobile_menu_toggle_css_in_search_widget(self):
        self.assertIn("#mobile-menu-toggle", self.widget_css)
        self.assertIn("button#mobile-menu-toggle", self.widget_css)
        self.assertIn("header #mobile-menu-toggle", self.widget_css)
        self.assertIn("border: none !important;", self.widget_css)
        self.assertIn("border-width: 0 !important;", self.widget_css)
        self.assertIn("outline: none !important;", self.widget_css)
        self.assertIn("box-shadow: none !important;", self.widget_css)
        self.assertIn("background: transparent !important;", self.widget_css)
        self.assertIn("#mobile-menu-toggle:focus", self.widget_css)
        self.assertIn("#mobile-menu-toggle:focus-visible", self.widget_css)
        self.assertIn("#mobile-menu-toggle:hover", self.widget_css)
        self.assertIn("#mobile-menu-toggle:active", self.widget_css)
    def test_hero_search_input_css_in_umm_tokens(self):
        self.assertIn(".umm-search-input", self.tokens_css)
        self.assertIn("input.umm-search-input", self.tokens_css)
        self.assertIn("input.umm-search-input.w-full", self.tokens_css)
        self.assertIn("[data-purpose=\"hero-search\"] input.umm-search-input", self.tokens_css)
        self.assertIn("border: none !important;", self.tokens_css)
        self.assertIn("outline: none !important;", self.tokens_css)
        self.assertIn("box-shadow: none !important;", self.tokens_css)
        self.assertIn("background-color: transparent !important;", self.tokens_css)
        self.assertIn(".umm-search-input:focus", self.tokens_css)
        self.assertIn(".umm-search-input:focus-visible", self.tokens_css)
        self.assertIn("input.umm-search-input.w-full:focus", self.tokens_css)

    def test_hero_search_input_css_in_search_widget(self):
        self.assertIn(".umm-search-input", self.widget_css)
        self.assertIn("input.umm-search-input", self.widget_css)
        self.assertIn("input.umm-search-input.w-full", self.widget_css)
        self.assertIn("[data-purpose=\"hero-search\"] input.umm-search-input", self.widget_css)
        self.assertIn("border: none !important;", self.widget_css)
        self.assertIn("outline: none !important;", self.widget_css)
        self.assertIn("box-shadow: none !important;", self.widget_css)
        self.assertIn("background-color: transparent !important;", self.widget_css)
        self.assertIn(".umm-search-input:focus", self.widget_css)
        self.assertIn(".umm-search-input:focus-visible", self.widget_css)
        self.assertIn("input.umm-search-input.w-full:focus", self.widget_css)

    def test_hero_search_input_classes_in_homepage(self):
        self.assertIn("umm-search-input w-full", self.homepage_html)
        self.assertIn("border-0", self.homepage_html)
        self.assertIn("border-none", self.homepage_html)
        self.assertIn("outline-none", self.homepage_html)
        self.assertIn("focus:outline-none", self.homepage_html)
        self.assertIn("focus:border-none", self.homepage_html)
        self.assertIn("focus:ring-0", self.homepage_html)
        self.assertIn("shadow-none", self.homepage_html)
        self.assertIn("bg-transparent", self.homepage_html)

    def test_hero_overlay_gradient(self):
        self.assertIn(".hero-bg-overlay", self.tokens_css)
        self.assertIn("rgb(88, 4, 13) 40%", self.tokens_css)
        self.assertIn("rgba(20, 20, 20, 0) 100%", self.tokens_css)
        self.assertIn("rgb(88, 4, 13) 40%", self.homepage_html)
        self.assertIn("rgba(20, 20, 20, 0) 100%", self.homepage_html)

    def test_search_page_input_css_in_umm_tokens(self):
        self.assertIn(".umm-search-page-input", self.tokens_css)
        self.assertIn("main#content input[type=\"text\"]", self.tokens_css)
        self.assertIn("form[role=\"search\"] input[type=\"text\"]", self.tokens_css)
        self.assertIn("body main#content input.w-full.py-2\\.5", self.tokens_css)
        self.assertIn("border: none !important;", self.tokens_css)
        self.assertIn("outline: none !important;", self.tokens_css)
        self.assertIn("box-shadow: none !important;", self.tokens_css)
        self.assertIn(".umm-search-page-input:focus", self.tokens_css)
        self.assertIn(".umm-search-page-input:focus-visible", self.tokens_css)
        self.assertIn(".umm-search-page-input:hover", self.tokens_css)

    def test_search_page_input_css_in_search_widget(self):
        self.assertIn(".umm-search-page-input", self.widget_css)
        self.assertIn("main#content input[type=\"text\"]", self.widget_css)
        self.assertIn("form[role=\"search\"] input[type=\"text\"]", self.widget_css)
        self.assertIn("body main#content input.w-full.py-2\\.5", self.widget_css)
        self.assertIn("border: none !important;", self.widget_css)
        self.assertIn("outline: none !important;", self.widget_css)
        self.assertIn("box-shadow: none !important;", self.widget_css)
        self.assertIn(".umm-search-page-input:focus", self.widget_css)
        self.assertIn(".umm-search-page-input:focus-visible", self.widget_css)
        self.assertIn(".umm-search-page-input:hover", self.widget_css)

    def test_search_page_input_borderless_in_search_page(self):
        req = urllib.request.urlopen(f"{BASE_URL}/?s=&post_type=library_collection")
        html = req.read().decode("utf-8")
        soup = BeautifulSoup(html, "html.parser")
        search_input = soup.select_one("main#content form[role=\"search\"] input[name=\"s\"]")
        self.assertIsNotNone(search_input, "Search page input[name='s'] not found")
        classes = search_input.get("class", [])
        self.assertIn("umm-search-page-input", classes)
        self.assertIn("w-full", classes)
        self.assertIn("py-2.5", classes)
        self.assertIn("border-0", classes)
        self.assertIn("border-none", classes)
        self.assertIn("outline-none", classes)
        self.assertIn("focus:outline-none", classes)
        self.assertIn("focus:border-none", classes)
        self.assertIn("focus:ring-0", classes)
        self.assertIn("shadow-none", classes)
        self.assertIn("focus:shadow-none", classes)
        style = search_input.get("style", "")
        self.assertIn("border: none !important", style)
        self.assertIn("outline: none !important", style)
        self.assertIn("box-shadow: none !important", style)
if __name__ == "__main__":
    unittest.main(verbosity=2)
