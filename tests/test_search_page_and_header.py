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
from bs4 import BeautifulSoup

BASE_URL = os.environ.get("WORDPRESS_BASE_URL", "http://localhost:48823")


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

    def test_hero_search_enter_and_submit_redirect_contract(self):
        self.assertIn("redirectToFullSearch", self.js)
        self.assertIn("umm-view-all-link", self.js)
        self.assertIn("executeSearch", self.js)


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
        # Page 1 must have 'Selanjutnya' and NEVER 'Next'
        res1 = urllib.request.urlopen(f"{BASE_URL}/?s=&post_type=library_collection")
        soup1 = BeautifulSoup(res1.read().decode("utf-8"), "html.parser")
        nav1 = soup1.select_one(".search-pagination")
        self.assertIsNotNone(nav1, "Pagination not found on page 1")
        text1 = nav1.get_text()
        self.assertIn("Selanjutnya", text1)
        self.assertNotIn("Next", text1)
        self.assertNotIn("Prev", text1)

        # Page 2 must have 'Sebelumnya' and NEVER 'Prev'
        res2 = urllib.request.urlopen(f"{BASE_URL}/?s=&post_type=library_collection&paged=2")
        soup2 = BeautifulSoup(res2.read().decode("utf-8"), "html.parser")
        nav2 = soup2.select_one(".search-pagination")
        self.assertIsNotNone(nav2, "Pagination not found on page 2")
        text2 = nav2.get_text()
        self.assertIn("Sebelumnya", text2)
        self.assertNotIn("Prev", text2)
        self.assertNotIn("Next", text2)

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


if __name__ == "__main__":
    unittest.main()
