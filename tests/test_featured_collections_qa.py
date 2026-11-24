#!/usr/bin/env python3
"""
QA Test Suite: Featured Collections Carousel & Styling Validation
Verifies the modernized homepage Featured Collections ("Koleksi Unggulan"):
- Landmark, Stitch comments, carousel track & controls
- Zero googleusercontent.com references
- Badge overlays, gradient covers, watermark icons, and chevron right icons
- HTTP 200 for collection links and 'Lihat Semua' button
- CSS no-scrollbar definitions and JS carousel initialization contract
"""

import os
import unittest
import urllib.request
from bs4 import BeautifulSoup

BASE_URL = os.environ.get("WORDPRESS_BASE_URL", "http://localhost:48823")


class TestFeaturedCollectionsQA(unittest.TestCase):
    """Deep QA verification for Featured Collections widget and styling."""

    @classmethod
    def setUpClass(cls):
        req = urllib.request.Request(
            f"{BASE_URL}/",
            headers={"User-Agent": "Mozilla/5.0 (UMM-Library-QA-Tester)"}
        )
        with urllib.request.urlopen(req, timeout=15) as res:
            cls.homepage_html = res.read().decode("utf-8")
        cls.soup = BeautifulSoup(cls.homepage_html, "html.parser")
        cls.fc_section = cls.soup.find("section", {"data-purpose": "featured-collections"})

    def test_section_landmark_and_stitch_comments_exist(self):
        """Verify section landmark exists and Stitch comments delimit it."""
        self.assertIsNotNone(self.fc_section, "Section with data-purpose='featured-collections' must exist")
        self.assertIn("<!-- BEGIN: FeaturedCollections -->", self.homepage_html)
        self.assertIn("<!-- END: FeaturedCollections -->", self.homepage_html)

    def test_zero_googleusercontent_in_homepage(self):
        """Verify no googleusercontent.com URLs exist anywhere on homepage."""
        count = self.homepage_html.count("googleusercontent")
        self.assertEqual(count, 0, f"Found {count} googleusercontent references on homepage")

    def test_carousel_controls_attributes_and_aria_labels(self):
        """Verify prev and next carousel buttons have correct classes and aria-labels."""
        self.assertIsNotNone(self.fc_section)
        prev_btn = self.fc_section.find("button", class_=lambda c: c and "fc-carousel-prev" in c)
        self.assertIsNotNone(prev_btn, "Button with .fc-carousel-prev class must exist")
        self.assertEqual(prev_btn.get("aria-label"), "Previous")
        self.assertIn("disabled:opacity-40", prev_btn.get("class", []))

        next_btn = self.fc_section.find("button", class_=lambda c: c and "fc-carousel-next" in c)
        self.assertIsNotNone(next_btn, "Button with .fc-carousel-next class must exist")
        self.assertEqual(next_btn.get("aria-label"), "Next")
        self.assertIn("disabled:opacity-40", next_btn.get("class", []))

    def test_carousel_track_structure_and_classes(self):
        """Verify track element has scroll/snap classes and no-scrollbar."""
        self.assertIsNotNone(self.fc_section)
        track = self.fc_section.find("div", {"data-purpose": "featured-collections-track"})
        self.assertIsNotNone(track, "Track with data-purpose='featured-collections-track' must exist")
        classes = track.get("class", [])
        self.assertIn("overflow-x-auto", classes)
        self.assertIn("snap-x", classes)
        self.assertIn("snap-mandatory", classes)
        self.assertIn("no-scrollbar", classes)

    def test_five_collection_cards_details(self):
        """Verify 5 collection cards with badges, icons, border-l-[3px], and chevrons."""
        self.assertIsNotNone(self.fc_section)
        track = self.fc_section.find("div", {"data-purpose": "featured-collections-track"})
        self.assertIsNotNone(track)
        cards = track.find_all("a", class_=lambda c: c and "group" in c)
        self.assertEqual(len(cards), 5, f"Expected exactly 5 collection cards, got {len(cards)}")

        expected_badges = ["NEW", "POPULER", "PINJAM", "DIGITAL", "LANGKA"]
        found_badges = []

        for idx, card in enumerate(cards):
            card_text = card.get_text(strip=True)
            # Verify border-l-[3px] styling on cover container
            cover = card.find("div", class_=lambda c: c and "border-l-[3px]" in c)
            self.assertIsNotNone(cover, f"Card {idx} ('{card_text}') missing border-l-[3px]")

            # Verify badge element
            badge_el = cover.find("span")
            self.assertIsNotNone(badge_el, f"Card {idx} ('{card_text}') missing badge overlay")
            found_badges.append(badge_el.get_text(strip=True))

            # Verify watermark icon
            watermark_icon = cover.find("i", class_=lambda c: c and ("fa-book-open" in c or "fa-fire" in c or "fa-award" in c or "fa-laptop-file" in c or "fa-landmark" in c))
            self.assertIsNotNone(watermark_icon, f"Card {idx} ('{card_text}') missing watermark icon")
            self.assertIn("pointer-events-none", watermark_icon.get("class", []))

            # Verify chevron right icon
            chevron = card.find("i", class_=lambda c: c and "fa-chevron-right" in c)
            self.assertIsNotNone(chevron, f"Card {idx} ('{card_text}') missing chevron right icon")

        self.assertEqual(found_badges, expected_badges, f"Badges mismatch: expected {expected_badges}, got {found_badges}")

    def test_all_card_targets_and_view_all_http_200(self):
        """Verify all collection link targets and 'Lihat Semua' button return HTTP 200."""
        self.assertIsNotNone(self.fc_section)
        # Check 'Lihat Semua' button
        view_all = self.fc_section.find("a", string=lambda s: s and "Lihat Semua" in s)
        self.assertIsNotNone(view_all, "'Lihat Semua' link button not found")
        view_all_url = view_all.get("href")
        self.assertTrue(view_all_url.startswith(BASE_URL), f"Lihat Semua URL should be local: {view_all_url}")
        req = urllib.request.Request(view_all_url, headers={"User-Agent": "Mozilla/5.0 (UMM-Library-QA-Tester)"})
        with urllib.request.urlopen(req, timeout=10) as res:
            self.assertEqual(res.getcode(), 200, f"Lihat Semua returned code {res.getcode()}")

        # Check each card link
        track = self.fc_section.find("div", {"data-purpose": "featured-collections-track"})
        cards = track.find_all("a", class_=lambda c: c and "group" in c)
        for card in cards:
            href = card.get("href")
            self.assertIsNotNone(href)
            self.assertNotEqual(href, "#")
            self.assertTrue(href.startswith(BASE_URL), f"Card link should start with {BASE_URL}: {href}")
            req = urllib.request.Request(href, headers={"User-Agent": "Mozilla/5.0 (UMM-Library-QA-Tester)"})
            with urllib.request.urlopen(req, timeout=10) as res:
                self.assertEqual(res.getcode(), 200, f"Card target {href} returned code {res.getcode()}")

    def test_css_no_scrollbar_rules_exist(self):
        """Verify CSS contains .no-scrollbar rules with webkit display none."""
        css_url = f"{BASE_URL}/wp-content/plugins/umm-library-core/assets/css/search-widget.css"
        req = urllib.request.Request(css_url, headers={"User-Agent": "Mozilla/5.0 (UMM-Library-QA-Tester)"})
        with urllib.request.urlopen(req, timeout=10) as res:
            css_content = res.read().decode("utf-8")
        self.assertIn(".no-scrollbar", css_content)
        self.assertIn("scrollbar-width: none", css_content)
        self.assertIn(".no-scrollbar::-webkit-scrollbar", css_content)
        self.assertIn("display: none", css_content)

    def test_js_carousel_initialization_code_exists(self):
        """Verify search-widget.js contains carousel event listeners and elementor hooks."""
        js_url = f"{BASE_URL}/wp-content/plugins/umm-library-core/assets/js/search-widget.js"
        req = urllib.request.Request(js_url, headers={"User-Agent": "Mozilla/5.0 (UMM-Library-QA-Tester)"})
        with urllib.request.urlopen(req, timeout=10) as res:
            js_content = res.read().decode("utf-8")
        self.assertIn("initFeaturedCollectionsCarousel", js_content)
        self.assertIn("fc-carousel-prev", js_content)
        self.assertIn("fc-carousel-next", js_content)
        self.assertIn("featured-collections-track", js_content)
        self.assertIn("elementor/frontend/init", js_content)


if __name__ == "__main__":
    unittest.main()
