#!/usr/bin/env python3
"""
Integration and edge-case tests for UMM Library Core REST API,
theme assets, and WordPress setup.
"""

import os
import json
import unittest
import urllib.parse
import urllib.request
import urllib.error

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


if __name__ == "__main__":
    unittest.main(verbosity=2)
