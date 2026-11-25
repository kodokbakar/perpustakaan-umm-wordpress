#!/usr/bin/env python3
"""
QA Test Suite: Layanan Anchor Scroll, Alias Targets, and Filter Synchronization
Verifies:
1. HTTP 200 on /layanan/ and DOM landmark presence.
2. Canonical card IDs (8 cards), categories, data attributes, and scroll margins.
3. Alias target spans (6 aliases), parent-child relationships, accessibility attributes.
4. Uniqueness of all DOM IDs across canonical cards and aliases.
5. Resolution of all codebase /layanan/#... anchor references to valid DOM targets.
6. JS contract: serviceMap mappings, hashchange listener, filter synchronization,
   smooth scrolling, and highlight animations.
"""

import os
import re
import unittest
import urllib.request
from bs4 import BeautifulSoup

BASE_URL = os.environ.get("WORDPRESS_BASE_URL", "http://localhost:48823")
LAYANAN_URL = f"{BASE_URL}/layanan/"


class TestLayananAnchorScrollQA(unittest.TestCase):
    """Deep QA verification for anchor scroll targets and filter sync."""

    @classmethod
    def setUpClass(cls):
        req = urllib.request.Request(
            LAYANAN_URL,
            headers={"User-Agent": "Mozilla/5.0 (UMM-Library-QA-Tester)"}
        )
        with urllib.request.urlopen(req, timeout=15) as res:
            cls.status_code = res.getcode()
            cls.html = res.read().decode("utf-8")
        cls.soup = BeautifulSoup(cls.html, "html.parser")

    def test_http_200_and_directory_section_exists(self):
        """Verify /layanan/ returns HTTP 200 and services directory exists."""
        self.assertEqual(self.status_code, 200)
        section = self.soup.find("section", {"data-purpose": "services-directory"})
        self.assertIsNotNone(section, "Services directory section missing")

    def test_canonical_eight_cards_properties(self):
        """Verify all 8 canonical cards have id, data-card-id, scroll-mt, and correct category."""
        expected_cards = {
            "sirkulasi": "sirkulasi",
            "bebas-pustaka": "bebas-pustaka",
            "turnitin": "riset",
            "bimtek": "riset",
            "ask-librarian": "riset",
            "publikasi": "riset",
            "reservasi": "fasilitas",
            "ill": "sirkulasi",
        }
        for card_id, expected_cat in expected_cards.items():
            card = self.soup.find("article", {"id": card_id})
            self.assertIsNotNone(card, f"Canonical card id='{card_id}' not found in DOM")
            self.assertEqual(card.get("data-card-id"), card_id)
            self.assertEqual(card.get("data-category"), expected_cat)
            classes = card.get("class", [])
            self.assertIn("scroll-mt-24", classes, f"Card '{card_id}' missing 'scroll-mt-24'")
            self.assertIn("sm:scroll-mt-28", classes, f"Card '{card_id}' missing 'sm:scroll-mt-28'")
            self.assertIn("relative", classes, f"Card '{card_id}' missing 'relative'")
            self.assertIn("service-card", classes, f"Card '{card_id}' missing 'service-card'")

    def test_six_alias_spans_properties_and_nesting(self):
        """Verify all 6 alias spans exist, are nested in expected parent card, and hidden from a11y."""
        expected_aliases = {
            "panduan-peminjaman": "sirkulasi",
            "ajukan-bebas-pustaka": "bebas-pustaka",
            "jadwal-bimtek": "bimtek",
            "panduan-registrasi": "publikasi",
            "reservasi-ruangan": "reservasi",
            "ajukan-ill": "ill",
        }
        for alias_id, expected_parent_id in expected_aliases.items():
            span = self.soup.find("span", {"id": alias_id})
            self.assertIsNotNone(span, f"Alias span id='{alias_id}' not found in DOM")
            classes = span.get("class", [])
            self.assertIn("scroll-mt-24", classes, f"Span '{alias_id}' missing 'scroll-mt-24'")
            self.assertIn("sm:scroll-mt-28", classes, f"Span '{alias_id}' missing 'sm:scroll-mt-28'")
            self.assertIn("absolute", classes, f"Span '{alias_id}' missing 'absolute'")
            self.assertIn("left-0", classes, f"Span '{alias_id}' missing 'left-0'")
            self.assertIn("pointer-events-none", classes, f"Span '{alias_id}' missing 'pointer-events-none'")
            self.assertEqual(span.get("aria-hidden"), "true", f"Span '{alias_id}' missing aria-hidden='true'")

            parent = span.find_parent("article")
            self.assertIsNotNone(parent, f"Alias span '{alias_id}' is not inside an <article>")
            self.assertEqual(parent.get("id"), expected_parent_id,
                             f"Alias span '{alias_id}' parent is '{parent.get('id')}', expected '{expected_parent_id}'")

    def test_id_uniqueness_across_cards_and_aliases(self):
        """Verify no duplicate IDs exist among the 8 canonical cards and 6 aliases."""
        all_ids = [
            "sirkulasi", "bebas-pustaka", "turnitin", "bimtek",
            "ask-librarian", "publikasi", "reservasi", "ill",
            "panduan-peminjaman", "ajukan-bebas-pustaka", "jadwal-bimtek",
            "panduan-registrasi", "reservasi-ruangan", "ajukan-ill"
        ]
        self.assertEqual(len(all_ids), 14)
        for element_id in all_ids:
            matches = self.soup.find_all(id=element_id)
            self.assertEqual(len(matches), 1, f"Expected exactly 1 element with id='{element_id}', found {len(matches)}")

    def test_cross_page_anchor_links_validity(self):
        """Verify all internal links to /layanan/#... in the page resolve to valid DOM elements."""
        links = self.soup.find_all("a", href=re.compile(r"/layanan/#"))
        self.assertGreaterEqual(len(links), 6, "Expected at least 6 internal anchor links in page")
        for link in links:
            href = link.get("href")
            anchor = href.split("#")[-1]
            target = self.soup.find(id=anchor)
            self.assertIsNotNone(target, f"Anchor '{anchor}' from href '{href}' does not match any element ID")

    def test_javascript_filter_and_anchor_sync_contract(self):
        """Verify client-side script matches contract for hashchange, serviceMap, and scroll."""
        script_tags = self.soup.find_all("script")
        script_content = "".join([s.string for s in script_tags if s.string])

        self.assertIn("handleHashNavigation", script_content)
        self.assertIn("hashchange", script_content)
        self.assertIn("window.addEventListener('hashchange', handleHashNavigation)", script_content)
        self.assertIn("card.scrollIntoView({ behavior: 'smooth' })", script_content)
        self.assertIn("filterServices(target.category)", script_content)
        self.assertIn("highlightClasses", script_content)
        self.assertIn("ring-2", script_content)
        self.assertIn("ring-[#880816]", script_content)
        self.assertIn("bg-red-50/40", script_content)

        # Verify all 14 serviceMap entries
        expected_keys = [
            "sirkulasi", "panduan-peminjaman", "bebas-pustaka", "ajukan-bebas-pustaka",
            "turnitin", "bimtek", "jadwal-bimtek", "ask-librarian", "publikasi",
            "panduan-registrasi", "reservasi", "reservasi-ruangan", "ill", "ajukan-ill"
        ]
        for key in expected_keys:
            self.assertIn(f"'{key}'", script_content, f"serviceMap missing key '{key}'")


if __name__ == "__main__":
    unittest.main()
