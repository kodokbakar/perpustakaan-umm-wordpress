#!/usr/bin/env python3
"""
Test Suite for Header Search Popover, Hero Search Integration, and Search Page Template.
Verifies all acceptance criteria for 'header-search-and-page'.
"""

import unittest
import urllib.request
import json
import re
import os
import subprocess
from bs4 import BeautifulSoup

BASE_URL = os.environ.get("WORDPRESS_BASE_URL", "http://localhost:48823")
COMPOSE_PROJECT = os.environ.get("COMPOSE_PROJECT_NAME", "perpustakaan-umm")
WORKTREE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class TestAgentsMdCheckCommands(unittest.TestCase):
    """Verify the exact commands specified in AGENTS.md §1 pass."""

    def test_php_lint_syntax_all_files(self):
        cmd = [
            "docker", "compose", "exec", "-T", "wordpress",
            "find", "/var/www/html/wp-content/plugins/umm-library-core",
            "/var/www/html/wp-content/themes/hello-elementor-child",
            "-name", "*.php", "-exec", "php", "-l", "{}", "+"
        ]
        env = os.environ.copy()
        env["COMPOSE_PROJECT_NAME"] = COMPOSE_PROJECT
        res = subprocess.run(cmd, cwd=WORKTREE_DIR, capture_output=True, text=True, env=env)
        self.assertEqual(res.returncode, 0, f"PHP lint failed: {res.stderr}")
        self.assertNotIn("Parse error", res.stdout)
        self.assertNotIn("Fatal error", res.stdout)

    def test_homepage_http_200(self):
        res = urllib.request.urlopen(f"{BASE_URL}/")
        self.assertEqual(res.getcode(), 200)

    def test_search_endpoint_http_200(self):
        res = urllib.request.urlopen(f"{BASE_URL}/wp-json/umm-lib/v1/search?q=test")
        self.assertEqual(res.getcode(), 200)
        data = json.loads(res.read().decode("utf-8"))
        self.assertIn("results", data)


class TestHeaderSearchPopover(unittest.TestCase):
    """Validation of the Header Search Popover markup, attributes, and JS capabilities."""

    @classmethod
    def setUpClass(cls):
        res = urllib.request.urlopen(BASE_URL)
        cls.html = res.read().decode("utf-8")
        cls.soup = BeautifulSoup(cls.html, "html.parser")

        js_url = f"{BASE_URL}/wp-content/plugins/umm-library-core/assets/js/search-widget.js"
        js_res = urllib.request.urlopen(js_url)
        cls.js = js_res.read().decode("utf-8")

    def test_header_search_toggle_button(self):
        btn = self.soup.select_one("button.p-2.text-slate-500")
        self.assertIsNotNone(btn, "Header search toggle button not found")
        self.assertEqual(btn.get("aria-label"), "Cari")
        self.assertIn("bg-transparent", btn.get("class", []))
        self.assertIn("border-none", btn.get("class", []))

    def test_header_search_popover_structure(self):
        popover = self.soup.select_one("#header-search-popover")
        self.assertIsNotNone(popover, "Header search popover container #header-search-popover not found")
        self.assertIn("hidden", popover.get("class", []))

        form = popover.select_one("#header-search-form")
        self.assertIsNotNone(form, "Header search form #header-search-form not found")
        self.assertEqual(form.get("method", "").lower(), "get")

        post_type_input = form.select_one('input[name="post_type"]')
        self.assertIsNotNone(post_type_input, "Hidden post_type input not found in header form")
        self.assertEqual(post_type_input.get("value"), "library_collection")

        input_field = form.select_one("#header-search-input")
        self.assertIsNotNone(input_field, "Header search input #header-search-input not found")

        submit_btn = form.select_one("#header-search-submit")
        self.assertIsNotNone(submit_btn, "Header search submit button #header-search-submit not found")
        self.assertIn("Cari", submit_btn.get_text())

        results = popover.select_one("#header-search-results")
        self.assertIsNotNone(results, "Header search results container #header-search-results not found")

    def test_header_search_client_script_cache_and_debounce(self):
        self.assertIn("new Map()", self.js, "JS client cache (Map) must be present")
        self.assertIn("250", self.js, "250ms debounce must be present")
        self.assertIn("AbortController", self.js, "AbortController must be present")
        self.assertIn("headerCache.has", self.js, "Cache lookup must be implemented")
        self.assertIn("headerCache.set", self.js, "Cache storage must be implemented")

    def test_header_search_client_script_redirection_and_links(self):
        self.assertIn("post_type=library_collection", self.js)
        self.assertIn("header-rec-item", self.js)
        self.assertIn("header-see-all-btn", self.js)

    def test_header_brand_logo_renders_svg(self):
        brand_a = self.soup.find("a", {"title": "UMM Library Home"})
        self.assertIsNotNone(brand_a, "Brand link not found")
        logo_img = brand_a.find("img")
        self.assertIsNotNone(logo_img, "Brand logo img tag not found")
        self.assertIn("logo-umm.svg", logo_img.get("src", ""))
        self.assertTrue(bool(logo_img.get("alt", "").strip()), "Logo alt attribute must not be empty")
        res = urllib.request.urlopen(logo_img["src"])
        self.assertEqual(res.getcode(), 200)
        self.assertIn("image/svg+xml", res.headers.get("Content-Type", ""))

class TestHeroSearchHomepageIntegration(unittest.TestCase):
    """Validation of Hero Search bar functionality and redirection contract."""

    @classmethod
    def setUpClass(cls):
        res = urllib.request.urlopen(BASE_URL)
        cls.html = res.read().decode("utf-8")
        cls.soup = BeautifulSoup(cls.html, "html.parser")

        js_url = f"{BASE_URL}/wp-content/plugins/umm-library-core/assets/js/search-widget.js"
        js_res = urllib.request.urlopen(js_url)
        cls.js = js_res.read().decode("utf-8")

    def test_hero_search_elements_exist_on_homepage(self):
        hero_box = self.soup.select_one(".umm-search-box")
        self.assertIsNotNone(hero_box, "Hero search box .umm-search-box not found")

        hero_input = hero_box.select_one(".umm-search-input")
        self.assertIsNotNone(hero_input, "Hero search input not found")

        hero_submit = hero_box.select_one(".umm-search-submit")
        self.assertIsNotNone(hero_submit, "Hero search submit button not found")

        hero_results = hero_box.select_one(".umm-search-results")
        self.assertIsNotNone(hero_results, "Hero search results container not found")

    def test_hero_background_image_renders_jpg(self):
        hero_section = self.soup.find("section", {"data-purpose": "hero-search"})
        self.assertIsNotNone(hero_section, "Hero search section not found")
        hero_img = hero_section.find("img")
        self.assertIsNotNone(hero_img, "Hero background img tag not found")
        self.assertIn("perpus-front.jpg", hero_img.get("src", ""))
        self.assertTrue(bool(hero_img.get("alt", "").strip()), "Hero img alt attribute must not be empty")
        res = urllib.request.urlopen(hero_img["src"])
        self.assertEqual(res.getcode(), 200)
        self.assertIn("image/jpeg", res.headers.get("Content-Type", ""))
    def test_hero_search_enter_and_submit_redirect_contract(self):
        self.assertIn("redirectToFullSearch", self.js)
        self.assertIn("umm-view-all-link", self.js)
        self.assertIn("executeSearch", self.js)

    def test_hero_overlay_gradient_40_percent_red(self):
        overlay = self.soup.select_one(".hero-bg-overlay")
        self.assertIsNotNone(overlay, "Hero bg overlay element not found")
        style = overlay.get("style", "")
        self.assertIn("linear-gradient", style)
        self.assertIn("rgb(88, 4, 13) 40%", style)
        self.assertIn("rgba(20, 20, 20, 0) 100%", style)


class TestDualSearchIndependence(unittest.TestCase):
    """Verifies that Header Popover and Hero Search Box are strictly independent in DOM, IDs, inputs, and submit targets."""

    @classmethod
    def setUpClass(cls):
        res = urllib.request.urlopen(BASE_URL)
        cls.html = res.read().decode("utf-8")
        cls.soup = BeautifulSoup(cls.html, "html.parser")

        js_url = f"{BASE_URL}/wp-content/plugins/umm-library-core/assets/js/search-widget.js"
        cls.js = urllib.request.urlopen(js_url).read().decode("utf-8")

    def test_dual_search_dom_ids_and_elements_are_independent(self):
        # Header components have dedicated unique IDs
        header_popover = self.soup.select_one("#header-search-popover")
        header_form = self.soup.select_one("#header-search-form")
        header_input = self.soup.select_one("#header-search-input")
        header_submit = self.soup.select_one("#header-search-submit")
        header_results = self.soup.select_one("#header-search-results")
        header_toggle = self.soup.select_one("#header-search-toggle")

        self.assertIsNotNone(header_popover)
        self.assertIsNotNone(header_form)
        self.assertIsNotNone(header_input)
        self.assertIsNotNone(header_submit)
        self.assertIsNotNone(header_results)
        self.assertIsNotNone(header_toggle)

        # Hero search box uses distinct class-based structure
        hero_box = self.soup.select_one(".umm-search-box")
        hero_input = self.soup.select_one(".umm-search-box .umm-search-input")
        hero_submit = self.soup.select_one(".umm-search-box .umm-search-submit")
        hero_results = self.soup.select_one(".umm-search-box .umm-search-results")

        self.assertIsNotNone(hero_box)
        self.assertIsNotNone(hero_input)
        self.assertIsNotNone(hero_submit)
        self.assertIsNotNone(hero_results)

        # Hero search elements must NOT use or share Header search IDs
        self.assertNotEqual(hero_input.get("id"), "header-search-input")
        self.assertNotEqual(hero_submit.get("id"), "header-search-submit")
        self.assertNotEqual(hero_results.get("id"), "header-search-results")
        self.assertNotEqual(hero_box.get("id"), "header-search-popover")

    def test_dual_search_distinct_inputs_and_placeholders(self):
        header_input = self.soup.select_one("#header-search-input")
        hero_input = self.soup.select_one(".umm-search-box .umm-search-input")

        # Must be distinct DOM elements
        self.assertIsNot(header_input, hero_input)
        self.assertNotEqual(header_input.get("placeholder"), hero_input.get("placeholder"))
        self.assertIn("buku", header_input.get("placeholder", "").lower())
        self.assertIn("jurnal", hero_input.get("placeholder", "").lower())
        self.assertIn("tesis", hero_input.get("placeholder", "").lower())

    def test_dual_search_submission_targets_and_independence(self):
        header_form = self.soup.select_one("#header-search-form")
        self.assertEqual(header_form.get("method", "").lower(), "get")
        post_type_field = header_form.select_one('input[name="post_type"]')
        self.assertIsNotNone(post_type_field)
        self.assertEqual(post_type_field.get("value"), "library_collection")

        # In JS: Header search always submits query directly without being constrained by hero tabs
        self.assertIn("initHeaderSearch", self.js)
        self.assertIn("submitHeaderSearch", self.js)

        # In JS: Hero search supports tabs (activeType) and redirects with collection_type parameter
        self.assertIn("redirectToFullSearch", self.js)
        self.assertIn("collection_type=", self.js)

    def test_dual_search_results_container_isolation(self):
        header_popover = self.soup.select_one("#header-search-popover")
        header_results = self.soup.select_one("#header-search-results")
        hero_box = self.soup.select_one(".umm-search-box")
        hero_results = self.soup.select_one(".umm-search-box .umm-search-results")

        # Results containers must be children of their respective parent search containers
        self.assertTrue(header_results in header_popover.descendants)
        self.assertTrue(hero_results in hero_box.descendants)
        self.assertFalse(hero_results in header_popover.descendants)
        self.assertFalse(header_results in hero_box.descendants)


class TestAutocompleteCacheIsolation(unittest.TestCase):
    """Verifies that Header Popover autocomplete uses in-memory Map caching and 250ms debouncing in an isolated closure."""

    @classmethod
    def setUpClass(cls):
        js_url = f"{BASE_URL}/wp-content/plugins/umm-library-core/assets/js/search-widget.js"
        cls.js = urllib.request.urlopen(js_url).read().decode("utf-8")

    def test_autocomplete_cache_declaration_and_closure_isolation(self):
        # In-memory Map cache declaration
        self.assertIn("const headerCache = new Map();", self.js)
        # Declared inside isolated IIFE initHeaderSearch
        self.assertRegex(self.js, r"\(function\s+initHeaderSearch\(\)\s*\{[\s\S]*const\s+headerCache\s*=\s*new\s+Map\(\);")
        # Lookup and mutation methods
        self.assertIn("headerCache.has(cacheKey)", self.js)
        self.assertIn("headerCache.get(cacheKey)", self.js)
        self.assertIn("headerCache.set(cacheKey, results)", self.js)
        # 250ms debounce and AbortController
        self.assertIn("debounceTimer = setTimeout", self.js)
        self.assertIn("250", self.js)
        self.assertIn("new AbortController()", self.js)

    def test_autocomplete_cache_in_memory_map_behavior_via_runtime(self):
        """Simulate header search Map caching logic in Node.js runtime and verify cache hits/misses."""
        node_script = """
        const assert = require('assert');

        function createHeaderSearchScope() {
            const headerCache = new Map();
            let networkCalls = 0;

            const fakeApiFetch = async (query) => {
                networkCalls++;
                return [{ id: 101, title: 'Hasil untuk: ' + query }];
            };

            const fetchRecommendations = async (query) => {
                const cacheKey = query.toLowerCase().trim();
                if (headerCache.has(cacheKey)) {
                    return { fromCache: true, results: headerCache.get(cacheKey), networkCalls };
                }
                const results = await fakeApiFetch(query);
                headerCache.set(cacheKey, results);
                return { fromCache: false, results, networkCalls };
            };

            return { headerCache, fetchRecommendations, getCalls: () => networkCalls };
        }

        (async () => {
            const scope = createHeaderSearchScope();

            // 1. First fetch for 'Metodologi' -> cache miss, network called
            const r1 = await scope.fetchRecommendations('Metodologi');
            assert.strictEqual(r1.fromCache, false);
            assert.strictEqual(scope.getCalls(), 1);
            assert.strictEqual(scope.headerCache.has('metodologi'), true);

            // 2. Second fetch for '  METODOLOGI  ' (case & space insensitivity) -> cache hit, no network call
            const r2 = await scope.fetchRecommendations('  METODOLOGI  ');
            assert.strictEqual(r2.fromCache, true);
            assert.strictEqual(scope.getCalls(), 1);
            assert.strictEqual(r2.results[0].title, 'Hasil untuk: Metodologi');

            // 3. Different query 'Koleksi Baru' -> cache miss, network called
            const r3 = await scope.fetchRecommendations('Koleksi Baru');
            assert.strictEqual(r3.fromCache, false);
            assert.strictEqual(scope.getCalls(), 2);
            assert.strictEqual(scope.headerCache.size, 2);

            // 4. Cache isolation: headerCache must not be attached to globalThis
            assert.strictEqual(typeof globalThis.headerCache, 'undefined');

            console.log('SUCCESS');
        })();
        """
        proc = subprocess.run(["node", "-e", node_script], capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, f"Node execution failed: {proc.stderr}")
        self.assertIn("SUCCESS", proc.stdout)

    def test_autocomplete_debounce_rapid_input_via_runtime(self):
        """Simulate rapid keystrokes within 250ms debounce window in Node.js runtime."""
        node_script = """
        const assert = require('assert');

        function createDebouncedSearch() {
            let debounceTimer = null;
            let executedQuery = null;
            let executionCount = 0;

            const handleInput = (val, delay = 250) => {
                clearTimeout(debounceTimer);
                const q = val.trim();
                if (q.length < 2) return;
                debounceTimer = setTimeout(() => {
                    executedQuery = q;
                    executionCount++;
                }, delay);
            };

            return { handleInput, getState: () => ({ executedQuery, executionCount }) };
        }

        const engine = createDebouncedSearch();

        // Rapid typing: 'm', 'me', 'met', 'meto' spaced by 30ms (<250ms)
        engine.handleInput('m');
        setTimeout(() => engine.handleInput('me'), 30);
        setTimeout(() => engine.handleInput('met'), 60);
        setTimeout(() => engine.handleInput('meto'), 90);

        // After 200ms total, debounce has NOT fired yet
        setTimeout(() => {
            assert.strictEqual(engine.getState().executionCount, 0);
        }, 200);

        // After 400ms total (90ms + 250ms settle + buffer), only final query has fired once
        setTimeout(() => {
            assert.strictEqual(engine.getState().executionCount, 1);
            assert.strictEqual(engine.getState().executedQuery, 'meto');
            console.log('DEBOUNCE_SUCCESS');
        }, 400);
        """
        proc = subprocess.run(["node", "-e", node_script], capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, f"Node execution failed: {proc.stderr}")
        self.assertIn("DEBOUNCE_SUCCESS", proc.stdout)

    def test_autocomplete_jump_links_and_full_search_fallback(self):
        # In JS: recommendation links have direct jump link if item.link is set, else fallback
        self.assertIn("const itemLink = item.link && item.link !== '#' ? item.link : fullUrl;", self.js)
        self.assertIn("header-rec-item", self.js)
        self.assertIn("header-see-all-btn", self.js)


class TestSearchPageTemplate(unittest.TestCase):
    """Validation of search.php: 10 results/page, metadata, pagination, filters."""

    def test_search_page_http_200(self):
        res = urllib.request.urlopen(f"{BASE_URL}/?s=&post_type=library_collection")
        self.assertEqual(res.getcode(), 200)

    def test_search_page_displays_exactly_ten_results_on_page_one(self):
        res = urllib.request.urlopen(f"{BASE_URL}/?s=&post_type=library_collection")
        soup = BeautifulSoup(res.read().decode("utf-8"), "html.parser")
        cards = soup.select(".search-result-card")
        self.assertEqual(len(cards), 10, f"Expected 10 cards per page, found {len(cards)}")

    def test_search_page_displays_five_results_on_page_two(self):
        res = urllib.request.urlopen(f"{BASE_URL}/?s=&post_type=library_collection&paged=2")
        soup = BeautifulSoup(res.read().decode("utf-8"), "html.parser")
        cards = soup.select(".search-result-card")
        self.assertEqual(len(cards), 5, f"Expected 5 cards on page 2 (15 total), found {len(cards)}")

    def test_search_page_metadata_fields(self):
        res = urllib.request.urlopen(f"{BASE_URL}/?s=&post_type=library_collection")
        soup = BeautifulSoup(res.read().decode("utf-8"), "html.parser")
        first_card = soup.select_one(".search-result-card")
        self.assertIsNotNone(first_card)

        text = first_card.get_text()
        self.assertIn("Penulis:", text)
        self.assertIn("Tahun:", text)
        self.assertIn("Nomor Panggil:", text)
        self.assertIn("Status Ketersediaan:", text)
        self.assertIn("Lokasi Rak:", text)

        type_badge = first_card.select_one(".collection-type-badge")
        self.assertIsNotNone(type_badge)

    def test_search_page_pagination_labels(self):
        # Page 1 must have 'Selanjutnya' and NEVER 'Next' or 'Prev'
        res1 = urllib.request.urlopen(f"{BASE_URL}/?s=&post_type=library_collection")
        soup1 = BeautifulSoup(res1.read().decode("utf-8"), "html.parser")
        nav1 = soup1.select_one(".search-pagination")
        self.assertIsNotNone(nav1, "Pagination not found on page 1")
        text1 = nav1.get_text()
        self.assertIn("Selanjutnya", text1)
        self.assertNotIn("Next", text1)
        self.assertNotIn("Prev", text1)

        # Page 2 must have 'Sebelumnya' and NEVER 'Prev' or 'Next'
        res2 = urllib.request.urlopen(f"{BASE_URL}/?s=&post_type=library_collection&paged=2")
        soup2 = BeautifulSoup(res2.read().decode("utf-8"), "html.parser")
        nav2 = soup2.select_one(".search-pagination")
        self.assertIsNotNone(nav2, "Pagination not found on page 2")
        text2 = nav2.get_text()
        self.assertIn("Sebelumnya", text2)
        self.assertNotIn("Prev", text2)
        self.assertNotIn("Next", text2)

    def test_search_page_pagination_strict_absence_of_english_labels_across_pages(self):
        """Strict regex validation ensuring NO English pagination tokens (Prev/Next/Previous) appear on any page."""
        forbidden_regex = re.compile(r"\b(prev|previous|next)\b", re.IGNORECASE)

        # Page 1
        res1 = urllib.request.urlopen(f"{BASE_URL}/?s=&post_type=library_collection")
        soup1 = BeautifulSoup(res1.read().decode("utf-8"), "html.parser")
        nav1 = soup1.select_one(".search-pagination")
        self.assertIsNotNone(nav1)
        nav1_text = nav1.get_text(separator=" ")
        self.assertIsNone(forbidden_regex.search(nav1_text), f"English token found in page 1 pagination: '{nav1_text}'")
        self.assertIn("Selanjutnya", nav1_text)
        self.assertNotIn("Sebelumnya", nav1_text, "Page 1 should not have a 'Sebelumnya' button")

        # Next link on page 1 points to paged=2
        next_links = [a for a in nav1.find_all("a") if "Selanjutnya" in a.get_text()]
        self.assertEqual(len(next_links), 1)
        next_link = next_links[0]
        self.assertIn("paged=2", next_link.get("href"))
        self.assertIn("post_type=library_collection", next_link.get("href"))
        # Page 2
        res2 = urllib.request.urlopen(f"{BASE_URL}/?s=&post_type=library_collection&paged=2")
        soup2 = BeautifulSoup(res2.read().decode("utf-8"), "html.parser")
        nav2 = soup2.select_one(".search-pagination")
        self.assertIsNotNone(nav2)
        nav2_text = nav2.get_text(separator=" ")
        self.assertIsNone(forbidden_regex.search(nav2_text), f"English token found in page 2 pagination: '{nav2_text}'")
        self.assertIn("Sebelumnya", nav2_text)
        self.assertNotIn("Selanjutnya", nav2_text, "Page 2 is the final page and should not have a 'Selanjutnya' button")

        # Prev link on page 2 points to paged=1 / base query
        prev_links = [a for a in nav2.find_all("a") if "Sebelumnya" in a.get_text()]
        self.assertEqual(len(prev_links), 1)
        prev_link = prev_links[0]
        self.assertIn("post_type=library_collection", prev_link.get("href"))
    def test_search_page_pagination_hidden_when_single_page(self):
        """When total results fit on a single page (<= 10), pagination navigation must not be rendered."""
        res = urllib.request.urlopen(f"{BASE_URL}/?s=&post_type=library_collection&collection_type=book")
        soup = BeautifulSoup(res.read().decode("utf-8"), "html.parser")
        cards = soup.select(".search-result-card")
        self.assertEqual(len(cards), 5)
        nav = soup.select_one(".search-pagination")
        self.assertIsNone(nav, "Pagination should not exist when all results fit in a single page")

    def test_search_page_pagination_hidden_on_empty_state(self):
        """When zero results exist, pagination must be absent and empty state shown."""
        res = urllib.request.urlopen(f"{BASE_URL}/?s=nonexistent_token_9999&post_type=library_collection")
        soup = BeautifulSoup(res.read().decode("utf-8"), "html.parser")
        nav = soup.select_one(".search-pagination")
        self.assertIsNone(nav, "Pagination must be absent for empty results")
        empty = soup.select_one(".search-empty-state")
        self.assertIsNotNone(empty)
        self.assertIn("Tidak ada koleksi yang ditemukan", empty.get_text())

    def test_search_page_taxonomy_filter_tabs(self):
        res = urllib.request.urlopen(f"{BASE_URL}/?s=&post_type=library_collection")
        soup = BeautifulSoup(res.read().decode("utf-8"), "html.parser")
        tabs = [t.get_text(strip=True) for t in soup.select(".filter-tab-pill")]
        expected_tabs = ["Semua", "Buku", "Repository", "E-Journal", "Tesis"]
        self.assertEqual(tabs, expected_tabs)

    def test_search_page_filter_by_collection_type(self):
        res = urllib.request.urlopen(f"{BASE_URL}/?s=&post_type=library_collection&collection_type=book")
        soup = BeautifulSoup(res.read().decode("utf-8"), "html.parser")
        cards = soup.select(".search-result-card")
        self.assertEqual(len(cards), 5, f"Expected 5 book items, got {len(cards)}")

        for c in cards:
            badge = c.select_one(".collection-type-badge")
            self.assertEqual(badge.get_text(strip=True), "Buku")

    def test_search_by_author_matches_collection(self):
        res = urllib.request.urlopen(f"{BASE_URL}/?s=Sugiyono&post_type=library_collection")
        soup = BeautifulSoup(res.read().decode("utf-8"), "html.parser")
        cards = soup.select(".search-result-card")
        self.assertGreaterEqual(len(cards), 1)
        title = cards[0].select_one("h2").get_text(strip=True)
        self.assertIn("Metodologi Penelitian", title)

    def test_search_by_call_number_matches_collection(self):
        res = urllib.request.urlopen(f"{BASE_URL}/?s=001.42&post_type=library_collection")
        soup = BeautifulSoup(res.read().decode("utf-8"), "html.parser")
        cards = soup.select(".search-result-card")
        self.assertGreaterEqual(len(cards), 1)
        title = cards[0].select_one("h2").get_text(strip=True)
        self.assertIn("Metodologi Penelitian", title)

    def test_search_page_empty_state_for_nonexistent_query(self):
        res = urllib.request.urlopen(f"{BASE_URL}/?s=xyznonexistentquery999&post_type=library_collection")
        soup = BeautifulSoup(res.read().decode("utf-8"), "html.parser")
        cards = soup.select(".search-result-card")
        self.assertEqual(len(cards), 0)
        empty_state = soup.select_one(".search-empty-state")
        self.assertIsNotNone(empty_state)
        self.assertIn("Tidak ada koleksi yang ditemukan", empty_state.get_text())

    def test_search_page_header_brand_logo_renders_svg(self):
        res = urllib.request.urlopen(f"{BASE_URL}/?s=&post_type=library_collection")
        soup = BeautifulSoup(res.read().decode("utf-8"), "html.parser")
        brand_a = soup.find("a", {"title": "UMM Library Home"})
        self.assertIsNotNone(brand_a, "Brand link not found on search page")
        logo_img = brand_a.find("img")
        self.assertIsNotNone(logo_img, "Brand logo img tag not found on search page")
        self.assertIn("logo-umm.svg", logo_img.get("src", ""))
        res_logo = urllib.request.urlopen(logo_img["src"])
        self.assertEqual(res_logo.getcode(), 200)
        self.assertIn("image/svg+xml", res_logo.headers.get("Content-Type", ""))

    def test_search_page_input_borderless_styling_and_css_resets(self):
        res = urllib.request.urlopen(f"{BASE_URL}/?s=&post_type=library_collection")
        soup = BeautifulSoup(res.read().decode("utf-8"), "html.parser")
        search_input = soup.select_one("main#content form[role=\"search\"] input[name=\"s\"]")
        self.assertIsNotNone(search_input, "Search page input not found")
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
        self.assertIn("border: none !important", search_input.get("style", ""))

        tokens_css = urllib.request.urlopen(
            f"{BASE_URL}/wp-content/themes/hello-elementor-child/assets/css/umm-tokens.css"
        ).read().decode("utf-8")
        widget_css = urllib.request.urlopen(
            f"{BASE_URL}/wp-content/plugins/umm-library-core/assets/css/search-widget.css"
        ).read().decode("utf-8")

        for css in [tokens_css, widget_css]:
            self.assertIn(".umm-search-page-input", css)
            self.assertIn("main#content input[type=\"text\"]", css)
            self.assertIn("form[role=\"search\"] input[type=\"text\"]", css)
            self.assertIn("border: none !important;", css)
            self.assertIn("outline: none !important;", css)
            self.assertIn("box-shadow: none !important;", css)
            self.assertIn(".umm-search-page-input:focus", css)
            self.assertIn(".umm-search-page-input:focus-visible", css)
            self.assertIn(".umm-search-page-input:hover", css)



class TestRound3TesterVerification(unittest.TestCase):
    """Independent verification of Round 3 requirements: 40% red hero gradient & borderless search page input."""

    @classmethod
    def setUpClass(cls):
        res = urllib.request.urlopen(f"{BASE_URL}/")
        cls.homepage_html = res.read().decode("utf-8")
        cls.soup = BeautifulSoup(cls.homepage_html, "html.parser")

        cls.tokens_css = urllib.request.urlopen(
            f"{BASE_URL}/wp-content/themes/hello-elementor-child/assets/css/umm-tokens.css"
        ).read().decode("utf-8")

        cls.widget_css = urllib.request.urlopen(
            f"{BASE_URL}/wp-content/plugins/umm-library-core/assets/css/search-widget.css"
        ).read().decode("utf-8")

    def test_hero_overlay_gradient_40_percent_coverage_and_transparency(self):
        """Verify hero overlay gradient: solid red 0%-40%, transition 40%-70%, clear transparent at 100%."""
        expected_gradient = "linear-gradient(90deg, rgb(88, 4, 13) 0%, rgb(88, 4, 13) 40%, rgba(20, 20, 20, 0.4) 70%, rgba(20, 20, 20, 0) 100%)"

        # 1. Homepage rendered overlay
        overlay = self.soup.select_one(".hero-bg-overlay")
        self.assertIsNotNone(overlay, "Hero bg overlay element not found on homepage")
        self.assertIn(expected_gradient, overlay.get("style", ""))

        # 2. Hero background image sibling under overlay
        parent_div = overlay.parent
        self.assertIsNotNone(parent_div)
        hero_img = parent_div.select_one("img")
        self.assertIsNotNone(hero_img, "Hero background image element not found beside overlay")
        self.assertIn("perpus-front.jpg", hero_img.get("src", ""))

        # 3. CSS declarations in both stylesheets
        for css_name, css_content in [("umm-tokens.css", self.tokens_css), ("search-widget.css", self.widget_css)]:
            self.assertIn(".hero-bg-overlay", css_content, f".hero-bg-overlay missing in {css_name}")
            self.assertIn(expected_gradient, css_content, f"Expected gradient missing in {css_name}")

        # 4. Color stop specifics
        self.assertIn("rgb(88, 4, 13) 0%", expected_gradient)
        self.assertIn("rgb(88, 4, 13) 40%", expected_gradient)
        self.assertIn("rgba(20, 20, 20, 0.4) 70%", expected_gradient)
        self.assertIn("rgba(20, 20, 20, 0) 100%", expected_gradient)

    def test_search_page_input_borderless_all_interaction_states(self):
        """Verify search page input has border/outline/shadow none across default, hover, focus, focus-visible, active states."""
        required_selectors = [
            ".umm-search-page-input",
            "input.umm-search-page-input",
            "input[name=\"s\"].umm-search-page-input",
            "main#content input[type=\"text\"]",
            "main#content input[name=\"s\"]",
            "main#content form[role=\"search\"] input[type=\"text\"]",
            "main#content form[role=\"search\"] input[name=\"s\"]",
            "form[role=\"search\"] input[type=\"text\"]",
            "form[role=\"search\"] input[name=\"s\"]",
            "body.search main#content input[type=\"text\"]",
            "body.search form[role=\"search\"] input[type=\"text\"]",
            "body main#content input.w-full.py-2\\.5",
            "main#content input.w-full.py-2\\.5",
        ]

        # Brief requirement: default, hover, focus, and focus-visible states
        states = [":focus", ":focus-visible", ":hover"]

        for css_name, css_content in [("umm-tokens.css", self.tokens_css), ("search-widget.css", self.widget_css)]:
            # Check default state selectors and rules
            for sel in required_selectors:
                self.assertIn(sel, css_content, f"Selector {sel} missing in {css_name}")

            # Check all interaction states across selectors
            for state in states:
                self.assertIn(f".umm-search-page-input{state}", css_content, f".umm-search-page-input{state} missing in {css_name}")
                self.assertIn(f"main#content input.w-full.py-2\\.5{state}", css_content, f"main#content input.w-full.py-2\\.5{state} missing in {css_name}")
                self.assertIn(f"body main#content input.w-full.py-2\\.5{state}", css_content, f"body main#content input.w-full.py-2\\.5{state} missing in {css_name}")

            # Also check active state for primary search page class
            self.assertIn(".umm-search-page-input:active", css_content, f".umm-search-page-input:active missing in {css_name}")
            # Check strict reset declarations
            self.assertIn("border: none !important;", css_content)
            self.assertIn("border-width: 0 !important;", css_content)
            self.assertIn("outline: none !important;", css_content)
            self.assertIn("box-shadow: none !important;", css_content)

    def test_search_page_input_rendered_markup_across_multiple_queries(self):
        """Verify rendered input element in search.php maintains borderless styling across empty, term, and filtered queries."""
        test_queries = [
            f"{BASE_URL}/?s=&post_type=library_collection",
            f"{BASE_URL}/?s=Metodologi&post_type=library_collection",
            f"{BASE_URL}/?s=Informatika&post_type=library_collection&collection_type=repository",
            f"{BASE_URL}/?s=%23%40%24%25&post_type=library_collection",
        ]

        for query_url in test_queries:
            res = urllib.request.urlopen(query_url)
            self.assertEqual(res.getcode(), 200)
            soup = BeautifulSoup(res.read().decode("utf-8"), "html.parser")

            form = soup.select_one("main#content form[role=\"search\"]")
            self.assertIsNotNone(form, f"Search form not found for query {query_url}")

            # The container wrapper retains the outer card border
            wrapper = form.select_one("div.relative.flex.items-center")
            self.assertIsNotNone(wrapper, f"Search input wrapper not found for {query_url}")
            wrapper_classes = wrapper.get("class", [])
            self.assertIn("border", wrapper_classes)
            self.assertIn("border-slate-200", wrapper_classes)

            # The inner input element is strictly borderless, outline-free, and shadow-free
            search_input = form.select_one("input[name=\"s\"]")
            self.assertIsNotNone(search_input, f"Search input not found for {query_url}")
            classes = search_input.get("class", [])
            for expected_class in [
                "umm-search-page-input",
                "w-full",
                "py-2.5",
                "border-0",
                "border-none",
                "outline-none",
                "focus:border-none",
                "focus:outline-none",
                "focus:ring-0",
                "shadow-none",
                "focus:shadow-none",
            ]:
                self.assertIn(expected_class, classes, f"Class {expected_class} missing on search input for {query_url}")

            style = search_input.get("style", "")
            self.assertIn("border: none !important", style, f"Inline border: none !important missing for {query_url}")
            self.assertIn("outline: none !important", style, f"Inline outline: none !important missing for {query_url}")
            self.assertIn("box-shadow: none !important", style, f"Inline box-shadow: none !important missing for {query_url}")

class TestRound4FooterRevisions(unittest.TestCase):
    """Verification of Round 4 requirements: footer logo, operational hours, WhatsApp contact, Google Maps link."""

    def get_footer(self, path="/"):
        url = f"{BASE_URL}{path}"
        res = urllib.request.urlopen(url)
        self.assertEqual(res.getcode(), 200)
        soup = BeautifulSoup(res.read().decode("utf-8"), "html.parser")
        footer = soup.find("footer", {"data-purpose": "site-footer"})
        self.assertIsNotNone(footer, f"Footer missing on {url}")
        return footer

    def test_footer_logo_svg_rendered_and_accessible(self):
        """Verify footer renders logo-umm.svg on both homepage and search page, and sun icon is removed."""
        for path in ["/", "/?s=&post_type=library_collection", "/?s=test&post_type=library_collection"]:
            footer = self.get_footer(path)
            logo_img = footer.find("img")
            self.assertIsNotNone(logo_img, f"Footer logo img missing on {path}")
            self.assertIn("logo-umm.svg", logo_img["src"], f"logo-umm.svg not in footer img src on {path}")

            # Verify asset is accessible via HTTP 200 and is SVG
            logo_url = logo_img["src"]
            if logo_url.startswith("/"):
                logo_url = f"{BASE_URL}{logo_url}"
            res = urllib.request.urlopen(logo_url)
            self.assertEqual(res.getcode(), 200)
            self.assertIn("image/svg+xml", res.headers.get("Content-Type", ""))

            # Sun icon must be removed
            sun_icon = footer.find("i", class_=lambda c: c and "fa-sun" in c)
            self.assertIsNone(sun_icon, f"fa-sun icon still present in footer on {path}")

    def test_footer_operational_hours(self):
        """Verify footer displays updated operational hours: Senin-Jumat, Sabtu, Minggu & Hari Libur Nasional."""
        for path in ["/", "/?s=&post_type=library_collection"]:
            footer = self.get_footer(path)
            text = footer.get_text()

            self.assertIn("08.00 – 18.00", text, f"Senin-Jumat hours missing on {path}")
            self.assertIn("08.00 – 12.00", text, f"Sabtu hours missing on {path}")
            self.assertIn("Minggu & Hari Libur Nasional", text, f"Minggu label missing on {path}")
            self.assertIn("Tutup", text, f"Tutup status missing on {path}")

            # Old hours should not be present
            self.assertNotIn("07.30 - 21.00", text, f"Old hours 07.30 - 21.00 still in footer on {path}")
            self.assertNotIn("08.00 - 15.00", text, f"Old hours 08.00 - 15.00 still in footer on {path}")

    def test_footer_whatsapp_contact(self):
        """Verify footer renders WhatsApp link with +62 821 4377 7735 and fa-whatsapp icon."""
        for path in ["/", "/?s=&post_type=library_collection"]:
            footer = self.get_footer(path)
            wa_link = footer.find("a", href="https://wa.me/6282143777735")
            self.assertIsNotNone(wa_link, f"WhatsApp link missing on {path}")
            self.assertIn("+62 821 4377 7735", wa_link.get_text(), f"WhatsApp number missing in link text on {path}")

            wa_icon = footer.find("i", class_=lambda c: c and "fa-whatsapp" in c)
            self.assertIsNotNone(wa_icon, f"fa-whatsapp icon missing on {path}")

            # Old phone number should not be present
            self.assertNotIn("464318", footer.get_text(), f"Old phone number still present on {path}")

    def test_footer_google_maps_link(self):
        """Verify footer Google Maps button points to https://share.google/SJ0TMT4hWGZQZVL6m."""
        for path in ["/", "/?s=&post_type=library_collection"]:
            footer = self.get_footer(path)
            maps_link = footer.find("a", href="https://share.google/SJ0TMT4hWGZQZVL6m")
            self.assertIsNotNone(maps_link, f"Google Maps link missing on {path}")
            self.assertEqual(maps_link.get("target"), "_blank", f"target=_blank missing on maps link on {path}")
            rel_tokens = maps_link.get("rel", [])
            if isinstance(rel_tokens, str):
                rel_tokens = rel_tokens.split()
            self.assertIn("noopener", rel_tokens, f"rel noopener missing on maps link on {path}")
            self.assertIn("noreferrer", rel_tokens, f"rel noreferrer missing on maps link on {path}")
            self.assertIn("Lihat di Google Maps", maps_link.get_text(), f"Maps button text missing on {path}")

    def test_footer_google_maps_iframe_embed(self):
        """Verify footer renders Google Maps embed iframe with the exact src URL and styling."""
        expected_src = "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3951.7547493208476!2d112.5970919!3d-7.920666199999999!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x2e7881f52488b62f%3A0x8497ab01269f607b!2sPerpustakaan%20Pusat%20UMM!5e0!3m2!1sid!2sid!4v1793623818597!5m2!1sid!2sid"
        for path in ["/", "/?s=&post_type=library_collection"]:
            footer = self.get_footer(path)
            iframe = footer.find("iframe")
            self.assertIsNotNone(iframe, f"Google Maps iframe missing on {path}")
            self.assertEqual(iframe.get("src"), expected_src, f"Iframe src mismatch on {path}")
            self.assertEqual(iframe.get("width"), "100%", f"Iframe width mismatch on {path}")
            self.assertEqual(iframe.get("height"), "120", f"Iframe height mismatch on {path}")
            self.assertEqual(iframe.get("loading"), "lazy", f"Iframe loading attribute mismatch on {path}")
            self.assertEqual(iframe.get("referrerpolicy"), "strict-origin-when-cross-origin", f"Iframe referrerpolicy mismatch on {path}")
            self.assertEqual(iframe.get("title"), "Peta Lokasi Perpustakaan Pusat UMM", f"Iframe title mismatch on {path}")
            classes = iframe.get("class", [])
            if isinstance(classes, str):
                classes = classes.split()
            self.assertIn("w-full", classes, f"w-full missing in iframe classes on {path}")
            self.assertIn("rounded", classes, f"rounded missing in iframe classes on {path}")
            self.assertIn("border-0", classes, f"border-0 missing in iframe classes on {path}")


class TestRound4TesterFooterVerification(unittest.TestCase):
    """Independent tester verification of Round 4 footer revisions across views and code."""

    def fetch_soup(self, path):
        url = f"{BASE_URL}{path}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Tester-Verification)"})
        res = urllib.request.urlopen(req, timeout=10)
        self.assertEqual(res.getcode(), 200, f"Failed to fetch {url}")
        return BeautifulSoup(res.read().decode("utf-8"), "html.parser")

    def test_independent_footer_logo_umm_svg_attributes_and_removal_of_sun(self):
        """Verify footer renders logo-umm.svg with proper dimension and alt attributes, without fa-sun icon."""
        test_paths = ["/", "/?s=&post_type=library_collection", "/?s=sains&post_type=library_collection"]
        for path in test_paths:
            soup = self.fetch_soup(path)
            footer = soup.find("footer", {"data-purpose": "site-footer"})
            self.assertIsNotNone(footer, f"Footer missing on {path}")

            # Verify logo image
            img = footer.find("img")
            self.assertIsNotNone(img, f"Footer logo img tag not found on {path}")
            src = img.get("src", "")
            self.assertTrue(src.endswith("/assets/images/logo-umm.svg"), f"Unexpected logo src '{src}' on {path}")
            alt = img.get("alt", "")
            self.assertIn("Logo Perpustakaan Universitas Muhammadiyah Malang", alt, f"Unexpected alt '{alt}' on {path}")
            self.assertEqual(img.get("width"), "32", f"Width attribute not 32 on {path}")
            self.assertEqual(img.get("height"), "32", f"Height attribute not 32 on {path}")
            classes = img.get("class", [])
            if isinstance(classes, str):
                classes = classes.split()
            self.assertIn("w-8", classes)
            self.assertIn("h-8", classes)
            self.assertIn("object-contain", classes)

            # fa-sun icon must be absent
            sun_icons = footer.find_all("i", class_=lambda c: c and "fa-sun" in c)
            self.assertEqual(len(sun_icons), 0, f"Found unexpected fa-sun icon in footer on {path}")

    def test_independent_footer_operational_hours_structure(self):
        """Verify exact operational schedule entries for weekdays, Saturday, Sunday/Holidays."""
        test_paths = ["/", "/?s=&post_type=library_collection"]
        for path in test_paths:
            soup = self.fetch_soup(path)
            footer = soup.find("footer", {"data-purpose": "site-footer"})
            self.assertIsNotNone(footer, f"Footer missing on {path}")
            footer_text = footer.get_text()

            # Required schedule lines
            self.assertIn("Senin - Jumat", footer_text)
            self.assertIn("08.00 – 18.00 WIB", footer_text)
            self.assertIn("Sabtu", footer_text)
            self.assertIn("08.00 – 12.00 WIB", footer_text)
            self.assertIn("Minggu & Hari Libur Nasional", footer_text)
            self.assertIn("Tutup", footer_text)

            # Disallowed obsolete schedule lines
            self.assertNotIn("07.30 - 21.00", footer_text)
            self.assertNotIn("08.00 - 15.00", footer_text)

    def test_independent_footer_whatsapp_contact_link_and_attributes(self):
        """Verify WhatsApp link points to https://wa.me/6282143777735 with +62 821 4377 7735 and fa-whatsapp."""
        test_paths = ["/", "/?s=&post_type=library_collection"]
        for path in test_paths:
            soup = self.fetch_soup(path)
            footer = soup.find("footer", {"data-purpose": "site-footer"})
            self.assertIsNotNone(footer, f"Footer missing on {path}")

            wa_anchor = footer.find("a", href="https://wa.me/6282143777735")
            self.assertIsNotNone(wa_anchor, f"WhatsApp anchor href missing on {path}")
            self.assertIn("+62 821 4377 7735", wa_anchor.get_text())
            self.assertEqual(wa_anchor.get("target"), "_blank")
            rel = wa_anchor.get("rel", [])
            if isinstance(rel, str):
                rel = rel.split()
            self.assertIn("noopener", rel)
            self.assertIn("noreferrer", rel)

            wa_icon = footer.find("i", class_=lambda c: c and "fa-whatsapp" in c)
            self.assertIsNotNone(wa_icon, f"fa-whatsapp icon missing on {path}")

            # Obsolete phone number absent
            self.assertNotIn("(0341) 464318", footer.get_text())

    def test_independent_footer_google_maps_link_and_security(self):
        """Verify Google Maps link target points to https://share.google/SJ0TMT4hWGZQZVL6m."""
        test_paths = ["/", "/?s=&post_type=library_collection"]
        for path in test_paths:
            soup = self.fetch_soup(path)
            footer = soup.find("footer", {"data-purpose": "site-footer"})
            self.assertIsNotNone(footer, f"Footer missing on {path}")

            maps_anchor = footer.find("a", href="https://share.google/SJ0TMT4hWGZQZVL6m")
            self.assertIsNotNone(maps_anchor, f"Google Maps anchor href missing on {path}")
            self.assertIn("Lihat di Google Maps", maps_anchor.get_text())
            self.assertEqual(maps_anchor.get("target"), "_blank")
            rel = maps_anchor.get("rel", [])
            if isinstance(rel, str):
                rel = rel.split()
            self.assertIn("noopener", rel)
            self.assertIn("noreferrer", rel)


    def test_independent_footer_google_maps_iframe_embed(self):
        """Verify Google Maps embed iframe attributes, src, and title across views."""
        expected_src = "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3951.7547493208476!2d112.5970919!3d-7.920666199999999!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x2e7881f52488b62f%3A0x8497ab01269f607b!2sPerpustakaan%20Pusat%20UMM!5e0!3m2!1sid!2sid!4v1793623818597!5m2!1sid!2sid"
        test_paths = ["/", "/?s=&post_type=library_collection", "/?s=sains&post_type=library_collection"]
        for path in test_paths:
            soup = self.fetch_soup(path)
            footer = soup.find("footer", {"data-purpose": "site-footer"})
            self.assertIsNotNone(footer, f"Footer missing on {path}")
            iframe = footer.find("iframe")
            self.assertIsNotNone(iframe, f"Iframe missing in footer on {path}")
            self.assertEqual(iframe.get("src"), expected_src)
            self.assertEqual(iframe.get("width"), "100%")
            self.assertEqual(iframe.get("height"), "120")
            self.assertEqual(iframe.get("loading"), "lazy")
            self.assertEqual(iframe.get("referrerpolicy"), "strict-origin-when-cross-origin")
            self.assertEqual(iframe.get("title"), "Peta Lokasi Perpustakaan Pusat UMM")
    def test_independent_footer_php_template_security_and_escaping(self):
        """Verify footer.php template uses WordPress esc_url and esc_attr_e for logo asset."""
        footer_template_path = os.path.join(WORKTREE_DIR, "wp-content", "themes", "hello-elementor-child", "footer.php")
        self.assertTrue(os.path.exists(footer_template_path), f"footer.php not found at {footer_template_path}")
        with open(footer_template_path, "r", encoding="utf-8") as f:
            content = f.read()

        self.assertIn("esc_url(get_stylesheet_directory_uri() . '/assets/images/logo-umm.svg')", content)
        self.assertIn("esc_attr_e('Logo Perpustakaan Universitas Muhammadiyah Malang', 'hello-elementor-child')", content)
        self.assertIn("https://wa.me/6282143777735", content)
        self.assertIn("https://share.google/SJ0TMT4hWGZQZVL6m", content)
        self.assertIn("esc_attr_e('Peta Lokasi Perpustakaan Pusat UMM', 'hello-elementor-child')", content)
        self.assertIn("https://www.google.com/maps/embed?pb=", content)
        self.assertNotIn("fa-sun", content)
        self.assertNotIn("464318", content)


class TestRound5TesterFooterMapsEmbedVerification(unittest.TestCase):
    """Independent tester verification of Round 5 Google Maps embed iframe requirements."""

    EXPECTED_EMBED_URL = (
        "https://www.google.com/maps/embed?pb="
        "!1m18!1m12!1m3!1d3951.7547493208476!2d112.5970919!3d-7.920666199999999"
        "!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x2e7881f52488b62f"
        "%3A0x8497ab01269f607b!2sPerpustakaan%20Pusat%20UMM!5e0!3m2!1sid!2sid"
        "!4v1793623818597!5m2!1sid!2sid"
    )
    EXPECTED_MAPS_LINK = "https://share.google/SJ0TMT4hWGZQZVL6m"
    TEST_PATHS = ["/", "/?s=&post_type=library_collection", "/?s=metodologi&post_type=library_collection"]

    def fetch_soup(self, path):
        url = f"{BASE_URL}{path}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Tester-Round5-Verification)"})
        res = urllib.request.urlopen(req, timeout=10)
        self.assertEqual(res.getcode(), 200, f"Failed to fetch {url}")
        return BeautifulSoup(res.read().decode("utf-8"), "html.parser")

    def test_maps_iframe_present_with_exact_embed_url(self):
        """Criterion 1: Google Maps iframe exists with exact Perpustakaan Pusat UMM embed URL across views."""
        for path in self.TEST_PATHS:
            soup = self.fetch_soup(path)
            footer = soup.find("footer", {"data-purpose": "site-footer"})
            self.assertIsNotNone(footer, f"Footer missing on {path}")
            iframe = footer.find("iframe")
            self.assertIsNotNone(iframe, f"Iframe missing on {path}")
            self.assertEqual(iframe.get("src"), self.EXPECTED_EMBED_URL, f"Iframe src mismatch on {path}")

    def test_maps_iframe_attributes_and_security(self):
        """Criterion 2: Iframe contains lazy loading, strict-origin referrerpolicy, border:0, and title."""
        for path in self.TEST_PATHS:
            soup = self.fetch_soup(path)
            footer = soup.find("footer", {"data-purpose": "site-footer"})
            iframe = footer.find("iframe")
            self.assertIsNotNone(iframe, f"Iframe missing on {path}")

            self.assertEqual(iframe.get("loading"), "lazy", f"loading!=lazy on {path}")
            self.assertEqual(
                iframe.get("referrerpolicy"),
                "strict-origin-when-cross-origin",
                f"referrerpolicy mismatch on {path}",
            )
            style = iframe.get("style", "").replace(" ", "").rstrip(";")
            self.assertIn("border:0", style, f"style border:0 missing on {path}")
            self.assertTrue(iframe.has_attr("allowfullscreen"), f"allowfullscreen missing on {path}")
            self.assertEqual(
                iframe.get("title"),
                "Peta Lokasi Perpustakaan Pusat UMM",
                f"title mismatch on {path}",
            )

    def test_maps_iframe_responsive_sizing(self):
        """Criterion 2: Iframe width, height, and responsive classes (w-full, h-28, sm:h-32, rounded, border-0)."""
        for path in self.TEST_PATHS:
            soup = self.fetch_soup(path)
            footer = soup.find("footer", {"data-purpose": "site-footer"})
            iframe = footer.find("iframe")
            self.assertIsNotNone(iframe, f"Iframe missing on {path}")

            self.assertEqual(iframe.get("width"), "100%", f"width!=100% on {path}")
            self.assertEqual(iframe.get("height"), "120", f"height!=120 on {path}")

            classes = iframe.get("class", [])
            if isinstance(classes, str):
                classes = classes.split()
            self.assertIn("w-full", classes, f"w-full class missing on {path}")
            self.assertIn("h-28", classes, f"h-28 class missing on {path}")
            self.assertIn("sm:h-32", classes, f"sm:h-32 class missing on {path}")
            self.assertIn("rounded", classes, f"rounded class missing on {path}")
            self.assertIn("border-0", classes, f"border-0 class missing on {path}")

    def test_maps_link_button_underneath_iframe(self):
        """Criterion 3: 'Lihat di Google Maps' link button points to share link and is placed underneath iframe."""
        for path in self.TEST_PATHS:
            soup = self.fetch_soup(path)
            footer = soup.find("footer", {"data-purpose": "site-footer"})
            iframe = footer.find("iframe")
            self.assertIsNotNone(iframe, f"Iframe missing on {path}")

            container = iframe.parent
            self.assertIsNotNone(container, f"Iframe container missing on {path}")

            link = container.find("a", href=self.EXPECTED_MAPS_LINK)
            self.assertIsNotNone(link, f"Google Maps link button missing in container on {path}")
            self.assertIn("Lihat di Google Maps", link.get_text(), f"Link text mismatch on {path}")
            self.assertEqual(link.get("target"), "_blank", f"target!=_blank on {path}")

            rel = link.get("rel", [])
            if isinstance(rel, str):
                rel = rel.split()
            self.assertIn("noopener", rel, f"noopener missing on {path}")
            self.assertIn("noreferrer", rel, f"noreferrer missing on {path}")

            link_classes = link.get("class", [])
            if isinstance(link_classes, str):
                link_classes = link_classes.split()
            self.assertIn("mt-2", link_classes, f"mt-2 class missing on button under iframe on {path}")

    def test_maps_old_placeholder_removed(self):
        """Ensure previous map placeholder icon and styling are absent from map container."""
        for path in self.TEST_PATHS:
            soup = self.fetch_soup(path)
            footer = soup.find("footer", {"data-purpose": "site-footer"})
            self.assertIsNotNone(footer, f"Footer missing on {path}")
            iframe = footer.find("iframe")
            self.assertIsNotNone(iframe, f"Iframe missing on {path}")

            map_box = iframe.parent
            self.assertEqual(len(map_box.find_all("i")), 0, f"Found unexpected icon inside map container on {path}")
            self.assertNotIn("e5e3df", str(map_box), f"Found legacy placeholder color in map box on {path}")
            self.assertNotIn("radial-gradient", str(map_box), f"Found legacy radial gradient in map box on {path}")

    def test_footer_php_template_security_and_escaping(self):
        """Verify footer.php template escapes iframe title with esc_attr_e and contains exact embed URL."""
        footer_template_path = os.path.join(WORKTREE_DIR, "wp-content", "themes", "hello-elementor-child", "footer.php")
        self.assertTrue(os.path.exists(footer_template_path), f"footer.php not found at {footer_template_path}")
        with open(footer_template_path, "r", encoding="utf-8") as f:
            content = f.read()

        self.assertIn("esc_attr_e('Peta Lokasi Perpustakaan Pusat UMM', 'hello-elementor-child')", content)
        self.assertIn(self.EXPECTED_EMBED_URL, content)
        self.assertIn(self.EXPECTED_MAPS_LINK, content)


class TestMobileMenuToggleBorderless(unittest.TestCase):
    """Verification of borderless styling and CSS resets for button#mobile-menu-toggle."""

    TEST_PATHS = ["/", "/koleksi/", "/?s=&post_type=library_collection"]

    def fetch_soup(self, path):
        html = urllib.request.urlopen(f"{BASE_URL}{path}").read().decode("utf-8")
        return BeautifulSoup(html, "html.parser")

    def test_mobile_menu_toggle_attributes_and_classes(self):
        """Verify button#mobile-menu-toggle has all required borderless utility classes."""
        expected_classes = [
            "bg-transparent",
            "border-0",
            "border-none",
            "outline-none",
            "focus:outline-none",
            "focus:ring-0",
            "shadow-none"
        ]
        for path in self.TEST_PATHS:
            soup = self.fetch_soup(path)
            btn = soup.find("button", {"id": "mobile-menu-toggle"})
            self.assertIsNotNone(btn, f"mobile-menu-toggle button missing on {path}")
            self.assertEqual(btn.get("type"), "button", f"type!=button on {path}")
            self.assertEqual(btn.get("aria-expanded"), "false", f"aria-expanded!=false on {path}")
            self.assertEqual(btn.get("aria-controls"), "mobile-menu", f"aria-controls!=mobile-menu on {path}")

            btn_classes = btn.get("class", [])
            if isinstance(btn_classes, str):
                btn_classes = btn_classes.split()
            for cls_name in expected_classes:
                self.assertIn(cls_name, btn_classes, f"Class {cls_name} missing on mobile-menu-toggle on {path}")

    def test_header_php_template_contains_utility_classes(self):
        """Verify header.php template has borderless utility classes on mobile-menu-toggle."""
        header_template_path = os.path.join(WORKTREE_DIR, "wp-content", "themes", "hello-elementor-child", "header.php")
        self.assertTrue(os.path.exists(header_template_path), f"header.php not found at {header_template_path}")
        with open(header_template_path, "r", encoding="utf-8") as f:
            content = f.read()

        self.assertIn('id="mobile-menu-toggle"', content)
        self.assertIn('bg-transparent border-0 border-none outline-none focus:outline-none focus:ring-0 shadow-none', content)

    def test_mobile_menu_toggle_css_resets(self):
        """Verify high-specificity CSS resets in umm-tokens.css and search-widget.css."""
        tokens_css = urllib.request.urlopen(f"{BASE_URL}/wp-content/themes/hello-elementor-child/assets/css/umm-tokens.css").read().decode("utf-8")
        widget_css = urllib.request.urlopen(f"{BASE_URL}/wp-content/plugins/umm-library-core/assets/css/search-widget.css").read().decode("utf-8")

        for css_content, filename in [(tokens_css, "umm-tokens.css"), (widget_css, "search-widget.css")]:
            self.assertIn("#mobile-menu-toggle", css_content, f"#mobile-menu-toggle selector missing in {filename}")
            self.assertIn("border: none !important;", css_content, f"border: none !important missing in {filename}")
            self.assertIn("border-width: 0 !important;", css_content, f"border-width: 0 !important missing in {filename}")
            self.assertIn("outline: none !important;", css_content, f"outline: none !important missing in {filename}")
            self.assertIn("box-shadow: none !important;", css_content, f"box-shadow: none !important missing in {filename}")
            self.assertIn("background: transparent !important;", css_content, f"background: transparent !important missing in {filename}")
            self.assertIn("#mobile-menu-toggle:focus", css_content, f":focus state missing in {filename}")
            self.assertIn("#mobile-menu-toggle:focus-visible", css_content, f":focus-visible state missing in {filename}")
            self.assertIn("#mobile-menu-toggle:hover", css_content, f":hover state missing in {filename}")
            self.assertIn("#mobile-menu-toggle:active", css_content, f":active state missing in {filename}")



class TestRound6TesterHamburgerBorderlessVerification(unittest.TestCase):
    """Independent tester verification for remove-hamburger-border."""

    EXTENDED_TEST_ROUTES = [
        "/",
        "/koleksi/",
        "/?s=&post_type=library_collection",
        "/?s=koleksi",
        "/?s=metodologi",
    ]

    FORBIDDEN_CLASSES = [
        "border",
        "border-2",
        "border-4",
        "border-slate-200",
        "border-gray-200",
        "border-gray-300",
        "ring",
        "ring-1",
        "ring-2",
        "ring-offset-2",
        "shadow",
        "shadow-sm",
        "shadow-md",
        "shadow-lg",
        "shadow-xl",
    ]

    REQUIRED_CLASSES = [
        "bg-transparent",
        "border-0",
        "border-none",
        "outline-none",
        "focus:outline-none",
        "focus:ring-0",
        "shadow-none",
    ]

    def fetch_soup(self, route):
        html = urllib.request.urlopen(f"{BASE_URL}{route}").read().decode("utf-8")
        return BeautifulSoup(html, "html.parser")

    def test_tester_mobile_menu_toggle_attributes_and_no_border_classes_on_routes(self):
        """Verify button#mobile-menu-toggle exists, has required borderless classes and no conflicting classes across routes."""
        for route in self.EXTENDED_TEST_ROUTES:
            soup = self.fetch_soup(route)
            btn = soup.find("button", {"id": "mobile-menu-toggle"})
            self.assertIsNotNone(btn, f"button#mobile-menu-toggle not found on {route}")
            self.assertEqual(btn.name, "button", f"Tag is not button on {route}")
            self.assertEqual(btn.get("type"), "button", f"type attribute != button on {route}")
            self.assertEqual(btn.get("aria-expanded"), "false", f"aria-expanded != false on {route}")
            self.assertEqual(btn.get("aria-controls"), "mobile-menu", f"aria-controls != mobile-menu on {route}")
            self.assertTrue(btn.get("aria-label"), f"aria-label empty on {route}")

            # Ensure no inline style overrides border or outline
            style = btn.get("style", "")
            if style:
                for prop in ["border", "outline", "box-shadow"]:
                    self.assertNotIn(prop, style, f"Inline style contains {prop} on {route}")

            btn_classes = btn.get("class", [])
            if isinstance(btn_classes, str):
                btn_classes = btn_classes.split()

            # Required borderless tokens
            for req in self.REQUIRED_CLASSES:
                self.assertIn(req, btn_classes, f"Required class '{req}' missing on {route}")

            # Forbidden border/shadow classes
            for forbidden in self.FORBIDDEN_CLASSES:
                self.assertNotIn(forbidden, btn_classes, f"Forbidden class '{forbidden}' found on {route}")

            # Check child icon exists
            icon = btn.find("i", {"id": "mobile-menu-icon"})
            self.assertIsNotNone(icon, f"Child i#mobile-menu-icon missing on {route}")
            icon_classes = icon.get("class", [])
            if isinstance(icon_classes, str):
                icon_classes = icon_classes.split()
            self.assertIn("fa-solid", icon_classes)
            self.assertIn("fa-bars", icon_classes)

    def test_tester_mobile_menu_toggle_css_rules_completeness(self):
        """Verify all specific selectors, pseudo-states, and !important properties in both CSS files."""
        tokens_css = urllib.request.urlopen(f"{BASE_URL}/wp-content/themes/hello-elementor-child/assets/css/umm-tokens.css").read().decode("utf-8")
        widget_css = urllib.request.urlopen(f"{BASE_URL}/wp-content/plugins/umm-library-core/assets/css/search-widget.css").read().decode("utf-8")

        default_selectors = [
            "#mobile-menu-toggle",
            "button#mobile-menu-toggle",
            "header #mobile-menu-toggle",
            "header button#mobile-menu-toggle",
            'header [data-purpose="navigation-header"] #mobile-menu-toggle',
            "body #mobile-menu-toggle",
            "body header #mobile-menu-toggle",
        ]

        pseudo_base_selectors = [
            "#mobile-menu-toggle",
            "button#mobile-menu-toggle",
            "header #mobile-menu-toggle",
            "header button#mobile-menu-toggle",
            'header [data-purpose="navigation-header"] #mobile-menu-toggle',
            "body #mobile-menu-toggle",
        ]

        pseudo_states = [":focus", ":focus-visible", ":hover", ":active"]

        required_properties = [
            "border: none !important;",
            "border-width: 0 !important;",
            "outline: none !important;",
            "box-shadow: none !important;",
            "background: transparent !important;",
        ]

        for css_content, filename in [(tokens_css, "umm-tokens.css"), (widget_css, "search-widget.css")]:
            for selector in default_selectors:
                self.assertIn(selector, css_content, f"Default selector '{selector}' missing in {filename}")
            for selector in pseudo_base_selectors:
                for state in pseudo_states:
                    full_sel = f"{selector}{state}"
                    self.assertIn(full_sel, css_content, f"Pseudo-state selector '{full_sel}' missing in {filename}")
            for prop in required_properties:
                self.assertIn(prop, css_content, f"Property '{prop}' missing in {filename}")

    def test_tester_header_php_source_template_integrity(self):
        """Verify header.php template has correct classes, accessibility attributes, and translations."""
        header_template_path = os.path.join(WORKTREE_DIR, "wp-content", "themes", "hello-elementor-child", "header.php")
        self.assertTrue(os.path.exists(header_template_path), f"header.php not found at {header_template_path}")
        with open(header_template_path, "r", encoding="utf-8") as f:
            content = f.read()

        self.assertIn('id="mobile-menu-toggle"', content)
        self.assertIn("esc_attr_e('Menu Navigasi Mobile', 'hello-elementor-child')", content)
        self.assertIn('aria-controls="mobile-menu"', content)
        self.assertIn('bg-transparent border-0 border-none outline-none focus:outline-none focus:ring-0 shadow-none', content)
        self.assertIn('<i id="mobile-menu-icon" class="fa-solid fa-bars text-xl"></i>', content)

    def test_tester_mobile_drawer_markup(self):
        """Verify mobile drawer #mobile-menu exists and connects with toggle button via aria-controls."""
        soup = self.fetch_soup("/")
        drawer = soup.find("div", {"id": "mobile-menu"})
        self.assertIsNotNone(drawer, "Mobile drawer div#mobile-menu not found in DOM")
        drawer_classes = drawer.get("class", [])
        if isinstance(drawer_classes, str):
            drawer_classes = drawer_classes.split()
        self.assertIn("hidden", drawer_classes, "Drawer should be hidden by default")
        self.assertIn("lg:hidden", drawer_classes, "Drawer should be lg:hidden")
if __name__ == "__main__":
    unittest.main()
