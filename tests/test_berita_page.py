#!/usr/bin/env python3
"""
Test Suite: Berita Page & Single Post Detail Validation
Verifies the Berita listing page (http://localhost:48823/berita/) and
single post detail view according to FigCraft nodes 1308 and 1548 design and specifications.
"""

import os
import unittest
import subprocess
import urllib.request
import urllib.error
from urllib.parse import quote
from bs4 import BeautifulSoup

BASE_URL = os.environ.get("WORDPRESS_BASE_URL", "http://localhost:48823")
BERITA_URL = f"{BASE_URL}/berita/"
SINGLE_POST_URL = f"{BASE_URL}/workshop-mendeley-karya-ilmiah/"


class TestBeritaRouting(unittest.TestCase):
    """Validation of Berita routes and HTTP response codes."""

    def test_berita_url_returns_http_200(self):
        res = urllib.request.urlopen(BERITA_URL)
        self.assertEqual(res.getcode(), 200, f"Expected 200 from {BERITA_URL}, got {res.getcode()}")
        self.assertIn("text/html", res.headers.get("Content-Type", ""))

    def test_berita_url_without_trailing_slash_resolves(self):
        res = urllib.request.urlopen(f"{BASE_URL}/berita")
        self.assertEqual(res.getcode(), 200, f"Expected 200 from {BASE_URL}/berita, got {res.getcode()}")

    def test_single_post_returns_http_200(self):
        res = urllib.request.urlopen(SINGLE_POST_URL)
        self.assertEqual(res.getcode(), 200, f"Expected 200 from {SINGLE_POST_URL}, got {res.getcode()}")

    def test_berita_page_purpose_marker_present(self):
        html = urllib.request.urlopen(BERITA_URL).read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        main = soup.find('main', {'data-purpose': 'berita-page'})
        self.assertIsNotNone(main, "Main element with data-purpose='berita-page' not found")

    def test_single_berita_page_purpose_marker_present(self):
        html = urllib.request.urlopen(SINGLE_POST_URL).read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        main = soup.find('main', {'data-purpose': 'single-berita-page'})
        self.assertIsNotNone(main, "Main element with data-purpose='single-berita-page' not found")
    def test_berita_paged_route_resolves(self):
        res = urllib.request.urlopen(f"{BERITA_URL}page/1/")
        self.assertEqual(res.getcode(), 200, f"Expected 200 from {BERITA_URL}page/1/, got {res.getcode()}")

    def test_nonexistent_post_returns_404(self):
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(f"{BASE_URL}/nonexistent-post-slug-xyz123/")
        self.assertEqual(ctx.exception.code, 404, f"Expected 404, got {ctx.exception.code}")


class TestBeritaHeaderNav(unittest.TestCase):
    """Validation of header navigation active/inactive states."""

    def setUp(self):
        self.berita_soup = BeautifulSoup(urllib.request.urlopen(BERITA_URL).read().decode('utf-8'), 'html.parser')
        self.single_soup = BeautifulSoup(urllib.request.urlopen(SINGLE_POST_URL).read().decode('utf-8'), 'html.parser')
        self.home_soup = BeautifulSoup(urllib.request.urlopen(f"{BASE_URL}/").read().decode('utf-8'), 'html.parser')
        self.layanan_soup = BeautifulSoup(urllib.request.urlopen(f"{BASE_URL}/layanan/").read().decode('utf-8'), 'html.parser')
        self.koleksi_soup = BeautifulSoup(urllib.request.urlopen(f"{BASE_URL}/koleksi/").read().decode('utf-8'), 'html.parser')

    def test_desktop_nav_berita_active_on_berita_page(self):
        nav = self.berita_soup.find('header', {'data-purpose': 'navigation-header'}).find('nav')
        self.assertIsNotNone(nav, "Header nav not found")

        berita_link = nav.find('a', string=lambda s: s and 'Berita' in s)
        self.assertIsNotNone(berita_link, "Link 'Berita' not found in desktop nav")
        classes = berita_link.get('class', [])
        self.assertIn("text-brand-red", classes)
        self.assertIn("font-bold", classes)
        self.assertIn("border-b-2", classes)
        self.assertIn("border-brand-red", classes)
        self.assertIn("pb-1", classes)

        # Other items must not be active
        for name in ['Beranda', 'Koleksi', 'Layanan']:
            link = nav.find('a', string=lambda s, n=name: s and n in s)
            self.assertIsNotNone(link, f"Link '{name}' not found")
            self.assertNotIn("border-b-2", link.get('class', []))

    def test_mobile_drawer_berita_active_on_berita_page(self):
        mobile_menu = self.berita_soup.find('div', {'id': 'mobile-menu'})
        self.assertIsNotNone(mobile_menu, "Mobile menu #mobile-menu not found")

        berita_link = mobile_menu.find('a', string=lambda s: s and 'Berita' in s)
        self.assertIsNotNone(berita_link, "Mobile link 'Berita' not found")
        classes = berita_link.get('class', [])
        self.assertIn("text-brand-red", classes)
        self.assertIn("font-bold", classes)
        self.assertIn("bg-red-50/70", classes)

        for name in ['Beranda', 'Koleksi', 'Layanan']:
            link = mobile_menu.find('a', string=lambda s, n=name: s and n in s)
            self.assertIsNotNone(link, f"Mobile link '{name}' not found")
            self.assertNotIn("bg-red-50/70", link.get('class', []))

    def test_berita_active_on_single_post(self):
        nav = self.single_soup.find('header', {'data-purpose': 'navigation-header'}).find('nav')
        berita_link = nav.find('a', string=lambda s: s and 'Berita' in s)
        classes = berita_link.get('class', [])
        self.assertIn("text-brand-red", classes)
        self.assertIn("font-bold", classes)
        self.assertIn("border-b-2", classes)

        mobile_menu = self.single_soup.find('div', {'id': 'mobile-menu'})
        mob_berita = mobile_menu.find('a', string=lambda s: s and 'Berita' in s)
        mob_classes = mob_berita.get('class', [])
        self.assertIn("text-brand-red", mob_classes)
        self.assertIn("font-bold", mob_classes)
        self.assertIn("bg-red-50/70", mob_classes)

    def test_berita_inactive_on_other_pages(self):
        # Homepage
        nav_home = self.home_soup.find('header', {'data-purpose': 'navigation-header'}).find('nav')
        link_home_berita = nav_home.find('a', string=lambda s: s and 'Berita' in s)
        self.assertNotIn("border-b-2", link_home_berita.get('class', []))

        # Layanan page
        nav_layanan = self.layanan_soup.find('header', {'data-purpose': 'navigation-header'}).find('nav')
        link_layanan_berita = nav_layanan.find('a', string=lambda s: s and 'Berita' in s)
        self.assertNotIn("border-b-2", link_layanan_berita.get('class', []))

        # Koleksi page
        nav_koleksi = self.koleksi_soup.find('header', {'data-purpose': 'navigation-header'}).find('nav')
        link_koleksi_berita = nav_koleksi.find('a', string=lambda s: s and 'Berita' in s)
        self.assertNotIn("border-b-2", link_koleksi_berita.get('class', []))


class TestBeritaHeroBanner(unittest.TestCase):
    """Validation of Hero Banner matching FigCraft Node 1370."""

    def setUp(self):
        html = urllib.request.urlopen(BERITA_URL).read().decode('utf-8')
        self.soup = BeautifulSoup(html, 'html.parser')
        self.hero = self.soup.find('section', {'data-purpose': 'berita-hero'})

    def test_hero_section_exists(self):
        self.assertIsNotNone(self.hero, "Section with data-purpose='berita-hero' not found")

    def test_hero_title_and_subtitle(self):
        h1 = self.hero.find('h1')
        self.assertIsNotNone(h1, "Hero H1 not found")
        self.assertIn("Berita & Informasi Terkini", h1.get_text())

        p = self.hero.find('p')
        self.assertIsNotNone(p, "Hero paragraph subtitle not found")
        self.assertIn("Pusat warta kegiatan, pengumuman resmi, jadwal agenda pelatihan", p.get_text())

    def test_hero_search_input(self):
        form = self.hero.find('form', {'role': 'search'})
        self.assertIsNotNone(form, "Search form not found in hero")
        s_input = form.find('input', {'name': 's_news'})
        self.assertIsNotNone(s_input, "Search input name='s_news' not found")
        self.assertIn("Cari berita, pengumuman, agenda, artikel...", s_input.get('placeholder', ''))

        submit_btn = form.find('button', {'type': 'submit'})
        self.assertIsNotNone(submit_btn, "Search submit button not found")
        self.assertIn("Cari", submit_btn.get_text())


class TestBeritaCategoryFilter(unittest.TestCase):
    """Validation of Category Filter Bar matching FigCraft Node 1379."""

    def setUp(self):
        html = urllib.request.urlopen(BERITA_URL).read().decode('utf-8')
        self.soup = BeautifulSoup(html, 'html.parser')
        self.filter_bar = self.soup.find('section', {'data-purpose': 'category-filter-bar'})

    def test_filter_bar_exists(self):
        self.assertIsNotNone(self.filter_bar, "Filter bar with data-purpose='category-filter-bar' not found")

    def test_category_pills_presence(self):
        pills = [a.get_text(strip=True) for a in self.filter_bar.find_all('a')]
        expected_categories = ['Semua Kategori', 'Berita', 'Pengumuman', 'Agenda', 'Artikel']
        for cat in expected_categories:
            found = any(cat in p for p in pills)
            self.assertTrue(found, f"Category pill '{cat}' not found in {pills}")

    def test_semua_kategori_active_by_default(self):
        all_pill = next((a for a in self.filter_bar.find_all('a') if 'Semua Kategori' in a.get_text()), None)
        self.assertIsNotNone(all_pill)
        classes = all_pill.get('class', [])
        self.assertIn("bg-[#880816]", classes)
        self.assertIn("text-white", classes)
    def test_category_filter_parameter(self):
        # Filter by Pengumuman
        html = urllib.request.urlopen(f"{BERITA_URL}?kategori=pengumuman").read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        cards = soup.find_all(attrs={"data-purpose": "news-card"})
        self.assertEqual(len(cards), 3, f"Expected 3 pengumuman cards, got {len(cards)}")
        for card in cards:
            badge = card.find("span", class_=lambda x: x and "uppercase" in x)
            self.assertEqual(badge.get_text(strip=True), "PENGUMUMAN")

    def test_category_filter_berita(self):
        html = urllib.request.urlopen(f"{BERITA_URL}?kategori=berita").read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        cards = soup.find_all(attrs={"data-purpose": "news-card"})
        self.assertEqual(len(cards), 3, f"Expected 3 berita cards, got {len(cards)}")
        for card in cards:
            badge = card.find("span", class_=lambda x: x and "uppercase" in x)
            self.assertIn(badge.get_text(strip=True), ["WORKSHOP", "BERITA"])

    def test_category_filter_agenda(self):
        html = urllib.request.urlopen(f"{BERITA_URL}?kategori=agenda").read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        cards = soup.find_all(attrs={"data-purpose": "news-card"})
        self.assertEqual(len(cards), 2, f"Expected 2 agenda cards, got {len(cards)}")
        for card in cards:
            badge = card.find("span", class_=lambda x: x and "uppercase" in x)
            self.assertEqual(badge.get_text(strip=True), "AGENDA")

    def test_category_filter_artikel(self):
        html = urllib.request.urlopen(f"{BERITA_URL}?kategori=artikel").read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        cards = soup.find_all(attrs={"data-purpose": "news-card"})
        self.assertEqual(len(cards), 2, f"Expected 2 artikel cards, got {len(cards)}")
        for card in cards:
            badge = card.find("span", class_=lambda x: x and "uppercase" in x)
            self.assertEqual(badge.get_text(strip=True), "ARTIKEL")

    def test_category_filter_nonexistent_returns_empty_state(self):
        html = urllib.request.urlopen(f"{BERITA_URL}?kategori=nonexistent_xyz").read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        cards = soup.find_all(attrs={"data-purpose": "news-card"})
        self.assertEqual(len(cards), 0, f"Expected 0 cards for nonexistent category, got {len(cards)}")
        self.assertIn("Tidak ada informasi ditemukan", html)
        self.assertIn("Reset Filter", html)

    def test_sort_terlama_order(self):
        html = urllib.request.urlopen(f"{BERITA_URL}?sort=terlama").read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        cards = soup.find_all(attrs={"data-purpose": "news-card"})
        self.assertEqual(len(cards), 10)
        first_title = cards[0].find("h2").get_text(strip=True)
        last_title = cards[-1].find("h2").get_text(strip=True)
        self.assertIn("Tata Cara Bebas Pustaka Online Terintegrasi Wisuda", first_title)
        self.assertIn("Workshop Mendeley", last_title)

    def test_sort_title_az_order(self):
        html = urllib.request.urlopen(f"{BERITA_URL}?sort=title").read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        cards = soup.find_all(attrs={"data-purpose": "news-card"})
        self.assertEqual(len(cards), 10)
        first_title = cards[0].find("h2").get_text(strip=True)
        last_title = cards[-1].find("h2").get_text(strip=True)
        self.assertTrue(first_title.startswith("Bimbingan Teknis"))
        self.assertTrue(last_title.startswith("Workshop Mendeley"))
    def test_search_query_parameter(self):
        # Search for Mendeley
        html = urllib.request.urlopen(f"{BERITA_URL}?s_news=Mendeley").read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        cards = soup.find_all(attrs={"data-purpose": "news-card"})
        self.assertEqual(len(cards), 1, f"Expected 1 search result, got {len(cards)}")
        h2 = cards[0].find("h2")
        self.assertIn("Mendeley", h2.get_text())

    def test_sort_dropdown_present(self):
        select = self.filter_bar.find('select', {'name': 'sort'})
        self.assertIsNotNone(select, "Sort select dropdown not found")
        options = [o.get_text(strip=True) for o in select.find_all('option')]
        self.assertTrue(any('Terbaru' in o for o in options))
        self.assertTrue(any('Terlama' in o for o in options))
        self.assertTrue(any('Judul A-Z' in o for o in options))


class TestBeritaCardsGrid(unittest.TestCase):
    """Validation of 10 News Cards Grid matching FigCraft Node 1392."""

    def setUp(self):
        html = urllib.request.urlopen(BERITA_URL).read().decode('utf-8')
        self.soup = BeautifulSoup(html, 'html.parser')
        self.grid = self.soup.find('section', {'data-purpose': 'news-cards-grid'})
        self.cards = self.soup.find_all(attrs={"data-purpose": "news-card"})

    def test_cards_grid_exists(self):
        self.assertIsNotNone(self.grid, "Cards grid section not found")

    def test_renders_10_cards(self):
        self.assertEqual(len(self.cards), 10, f"Expected exactly 10 cards, found {len(self.cards)}")

    def test_card_structure(self):
        for i, card in enumerate(self.cards, 1):
            # Badge
            badge = card.find("span", class_=lambda x: x and "uppercase" in x)
            self.assertIsNotNone(badge, f"Card {i} missing category badge")
            self.assertTrue(len(badge.get_text(strip=True)) > 0)

            # Title
            h2 = card.find("h2")
            self.assertIsNotNone(h2, f"Card {i} missing H2 title")
            classes_h2 = h2.get('class', [])
            self.assertIn("line-clamp-2", classes_h2, f"Card {i} title missing line-clamp-2")
            link = h2.find("a")
            self.assertIsNotNone(link, f"Card {i} title link missing")

            # Excerpt
            p = card.find("p")
            self.assertIsNotNone(p, f"Card {i} missing excerpt paragraph")
            self.assertIn("line-clamp-2", p.get('class', []), f"Card {i} excerpt missing line-clamp-2")

            # Meta date & author
            meta_span = card.find("span", string=lambda s: s and "📅" in s)
            self.assertIsNotNone(meta_span, f"Card {i} missing meta date/author")
            # Read more permalink
            read_more = next((a for a in card.find_all('a') if 'Baca Selengkapnya' in a.get_text()), None)
            self.assertIsNotNone(read_more, f"Card {i} missing 'Baca Selengkapnya →' link")
    def test_news_cards_render_thumbnails_http_200(self):
        """Verify each of the 10 news cards renders an <img> thumbnail returning HTTP 200."""
        self.assertEqual(len(self.cards), 10)
        for i, card in enumerate(self.cards, 1):
            img = card.find('img')
            self.assertIsNotNone(img, f"Card {i} missing <img> thumbnail element")
            src = img.get('src')
            self.assertTrue(src, f"Card {i} <img> missing src attribute")
            res = urllib.request.urlopen(src)
            self.assertEqual(res.getcode(), 200, f"Card {i} thumbnail {src} returned HTTP {res.getcode()}")
            content_type = res.headers.get("Content-Type", "")
            self.assertTrue(any(t in content_type for t in ["image/svg", "image/png", "image/jpeg", "image/webp"]),
                            f"Card {i} thumbnail {src} unexpected content-type {content_type}")

    def test_news_cards_filtered_by_category_render_thumbnails_http_200(self):
        """Verify news cards render valid thumbnails returning HTTP 200 across all category filters."""
        for cat in ['berita', 'pengumuman', 'agenda', 'artikel']:
            url = f"{BERITA_URL}?kategori={cat}"
            res = urllib.request.urlopen(url)
            self.assertEqual(res.getcode(), 200)
            soup = BeautifulSoup(res.read().decode('utf-8'), 'html.parser')
            cards = soup.find_all('article', {'data-purpose': 'news-card'})
            self.assertGreater(len(cards), 0, f"No news cards found for category {cat}")
            for j, card in enumerate(cards, 1):
                img = card.find('img')
                self.assertIsNotNone(img, f"Category '{cat}' card {j} missing <img>")
                src = img.get('src')
                self.assertTrue(src, f"Category '{cat}' card {j} missing src")
                img_res = urllib.request.urlopen(src)
                self.assertEqual(img_res.getcode(), 200, f"Category '{cat}' card {j} thumb {src} HTTP {img_res.getcode()}")
                ct = img_res.headers.get("Content-Type", "")
                self.assertTrue(any(t in ct for t in ["image/svg", "image/png", "image/jpeg", "image/webp"]),
                                f"Category '{cat}' card {j} thumb {src} unexpected content-type {ct}")

    def test_news_cards_render_october_2026_dates(self):
        """Acceptance Criterion 2: All 10 posts on /berita/ display October 2026 dates and no 2024 dates."""
        self.assertEqual(len(self.cards), 10)
        for i, card in enumerate(self.cards, 1):
            meta_span = card.find("span", string=lambda s: s and "📅" in s)
            self.assertIsNotNone(meta_span, f"Card {i} missing meta date")
            text = meta_span.get_text()
            self.assertIn("Oktober 2026", text, f"Card {i} date '{text}' does not contain 'Oktober 2026'")
            self.assertNotIn("Mei", text, f"Card {i} date '{text}' unexpectedly contains 'Mei'")
            self.assertNotIn("2024", text, f"Card {i} date '{text}' unexpectedly contains '2024'")

class TestBeritaPagination(unittest.TestCase):
    """Validation of Pagination Bar matching FigCraft Node 1508."""

    def setUp(self):
        html = urllib.request.urlopen(BERITA_URL).read().decode('utf-8')
        self.soup = BeautifulSoup(html, 'html.parser')
        self.pagination = self.soup.find('div', {'data-purpose': 'pagination-bar'})

    def test_pagination_bar_exists(self):
        self.assertIsNotNone(self.pagination, "Pagination bar not found")

    def test_pagination_counter_text(self):
        counter = self.pagination.find('p')
        self.assertIsNotNone(counter, "Counter text paragraph not found")
        self.assertIn("Menampilkan", counter.get_text())
        self.assertIn("informasi", counter.get_text())


class TestBeritaSinglePostView(unittest.TestCase):
    """Validation of Single Post Detail View matching FigCraft Node 1548."""

    def setUp(self):
        html = urllib.request.urlopen(SINGLE_POST_URL).read().decode('utf-8')
        self.soup = BeautifulSoup(html, 'html.parser')

    def test_breadcrumbs(self):
        bc = self.soup.find('nav', {'aria-label': 'Breadcrumb'})
        self.assertIsNotNone(bc, "Breadcrumbs nav not found")
        bc_text = bc.get_text()
        self.assertIn("Beranda", bc_text)
        self.assertIn("Berita", bc_text)
        self.assertIn("Workshop Mendeley", bc_text)

        links = [a['href'] for a in bc.find_all('a')]
        self.assertTrue(any(l.endswith('/') for l in links), "Home link missing in breadcrumb")
        self.assertTrue(any(l.endswith('/berita/') for l in links), "Berita link missing in breadcrumb")

    def test_header_banner_elements(self):
        banner = self.soup.find('section', {'data-purpose': 'article-header-banner'})
        self.assertIsNotNone(banner, "Article header banner not found")

        # Category badge
        badge = banner.find('span', class_=lambda c: c and 'uppercase' in c)
        self.assertIsNotNone(badge, "Badge not found in header banner")
        self.assertEqual(badge.get_text(strip=True), "WORKSHOP")

        # H1 Title
        h1 = banner.find('h1')
        self.assertIsNotNone(h1, "H1 post title not found")
        self.assertIn("Workshop Mendeley", h1.get_text())

        # Meta info
        text = banner.get_text()
        self.assertIn("📅", text)
        self.assertIn("20 Oktober 2026", text)
        self.assertIn("👤", text)
        self.assertIn("Humas Perpus", text)
        self.assertIn("Menit Baca", text)

        # Share buttons
        self.assertTrue(banner.find('a', string=lambda s: s and '[WA]' in s) is not None)
        self.assertTrue(banner.find('a', string=lambda s: s and '[X]' in s) is not None)
        self.assertTrue(banner.find('a', string=lambda s: s and '[FB]' in s) is not None)
        self.assertTrue(banner.find('button', id='copy-link-btn') is not None)

    def test_featured_banner_caption(self):
        fb = self.soup.find('div', {'data-purpose': 'featured-banner'})
        self.assertIsNotNone(fb, "Featured banner container not found")
        caption = fb.find('p')
        self.assertIsNotNone(caption, "Caption text inside featured banner not found")
        self.assertIn("Dokumentasi Workshop", caption.get_text())

    def test_featured_banner_img_renders_and_returns_http_200(self):
        """Verify single post featured banner renders <img> and returns HTTP 200."""
        fb = self.soup.find('div', {'data-purpose': 'featured-banner'})
        self.assertIsNotNone(fb, "Featured banner container not found")
        img = fb.find('img')
        self.assertIsNotNone(img, "Featured banner missing <img> element")
        src = img.get('src')
        self.assertTrue(src, "Featured banner <img> missing src")
        res = urllib.request.urlopen(src)
        self.assertEqual(res.getcode(), 200, f"Featured banner image {src} returned HTTP {res.getcode()}")

    def test_all_ten_single_posts_render_featured_banner_img_http_200(self):
        """Verify every single post renders a featured banner <img> that returns HTTP 200."""
        all_slugs = [
            "workshop-mendeley-karya-ilmiah",
            "perpanjangan-akses-database-proquest-ebsco-2024",
            "bimbingan-teknis-pemanfaatan-ai-riset",
            "strategi-menembus-jurnal-scopus",
            "kunjungan-bimtek-mahasiswa-overseas",
            "penyesuaian-jam-layanan-libur-nasional",
            "kelas-literasi-informasi-zotero",
            "etika-penggunaan-ai-skripsi",
            "pustakawan-umm-pemateri-pesmaba",
            "tata-cara-bebas-pustaka-online-wisuda",
        ]
        for slug in all_slugs:
            url = f"{BASE_URL}/{slug}/"
            res = urllib.request.urlopen(url)
            self.assertEqual(res.getcode(), 200, f"Post {slug} returned HTTP {res.getcode()}")
            soup = BeautifulSoup(res.read().decode('utf-8'), 'html.parser')
            fb = soup.find('div', {'data-purpose': 'featured-banner'})
            self.assertIsNotNone(fb, f"Post {slug} missing featured banner container")
            img = fb.find('img')
            self.assertIsNotNone(img, f"Post {slug} missing <img> in featured banner")
            src = img.get('src')
            self.assertTrue(src, f"Post {slug} missing src on featured banner <img>")
            img_res = urllib.request.urlopen(src)
            self.assertEqual(img_res.getcode(), 200, f"Post {slug} banner image {src} returned HTTP {img_res.getcode()}")
            ct = img_res.headers.get("Content-Type", "")
            self.assertTrue(any(t in ct for t in ["image/svg", "image/png", "image/jpeg", "image/webp"]),
                            f"Post {slug} banner image unexpected content-type {ct}")

    def test_all_ten_single_posts_render_october_2026_dates(self):
        """Acceptance Criterion 2: All 10 single post detail views render October 2026 dates and no 2024 dates."""
        all_slugs = [
            "workshop-mendeley-karya-ilmiah",
            "perpanjangan-akses-database-proquest-ebsco-2024",
            "bimbingan-teknis-pemanfaatan-ai-riset",
            "strategi-menembus-jurnal-scopus",
            "kunjungan-bimtek-mahasiswa-overseas",
            "penyesuaian-jam-layanan-libur-nasional",
            "kelas-literasi-informasi-zotero",
            "etika-penggunaan-ai-skripsi",
            "pustakawan-umm-pemateri-pesmaba",
            "tata-cara-bebas-pustaka-online-wisuda",
        ]
        for slug in all_slugs:
            url = f"{BASE_URL}/{slug}/"
            res = urllib.request.urlopen(url)
            self.assertEqual(res.getcode(), 200, f"Post {slug} returned HTTP {res.getcode()}")
            soup = BeautifulSoup(res.read().decode('utf-8'), 'html.parser')
            banner = soup.find('section', {'data-purpose': 'article-header-banner'})
            self.assertIsNotNone(banner, f"Post {slug} missing article header banner")
            text = banner.get_text()
            self.assertIn("Oktober 2026", text, f"Post {slug} missing 'Oktober 2026' in header banner: {text}")
            self.assertNotIn("Mei 2024", text, f"Post {slug} contains stale 'Mei 2024'")
    def test_article_narrative_and_quote_callout(self):
        narrative = self.soup.find('article', {'data-purpose': 'article-narrative'})
        self.assertIsNotNone(narrative, "Article narrative container not found")

        # Quote Callout
        quote = narrative.find('blockquote')
        self.assertIsNotNone(quote, "Quote callout blockquote not found")
        quote_classes = quote.get('class', [])
        self.assertIn("border-l-4", quote_classes)
        self.assertIn("border-[#AB1121]", quote_classes)
        self.assertIn("bg-[#FEF9F9]", quote_classes)
        self.assertIn("Ketepatan sitasi dan integritas akademik", quote.get_text())

        # Tags
        tags = self.soup.find('div', {'data-purpose': 'article-tags'})
        self.assertIsNotNone(tags, "Article tags container not found")
        tag_items = [t.get_text(strip=True) for t in tags.find_all(['a', 'span'])]
        self.assertTrue(any('Mendeley' in t for t in tag_items), f"Tag Mendeley not in {tag_items}")
        self.assertTrue(any('LiterasiInformasi' in t for t in tag_items), f"Tag LiterasiInformasi not in {tag_items}")

    def test_two_card_sidebar(self):
        sidebar = self.soup.find('aside', {'data-purpose': 'berita-sidebar'})
        self.assertIsNotNone(sidebar, "Sidebar container not found")

        # Sidebar Card 1: Kategori Informasi
        cat_card = sidebar.find('div', {'data-purpose': 'sidebar-categories'})
        self.assertIsNotNone(cat_card, "Sidebar categories card not found")
        h3_cat = cat_card.find('h3')
        self.assertIn("Kategori Informasi", h3_cat.get_text())

        cat_links = [a.get_text(strip=True) for a in cat_card.find_all('a')]
        self.assertTrue(any('Berita' in c for c in cat_links))
        self.assertTrue(any('Pengumuman' in c for c in cat_links))
        self.assertTrue(any('Agenda Kegiatan' in c for c in cat_links))
        self.assertTrue(any('Artikel Akademik' in c for c in cat_links))

        # Active category styling
        active_cat_link = cat_card.find('a', class_=lambda c: c and 'bg-[#FAEAEB]' in c)
        self.assertIsNotNone(active_cat_link, "Active category link with bg-[#FAEAEB] not found in sidebar")
        self.assertIn("Berita", active_cat_link.get_text())

        # Sidebar Card 2: Berita Terpopuler
        pop_card = sidebar.find('div', {'data-purpose': 'sidebar-popular'})
        self.assertIsNotNone(pop_card, "Sidebar popular card not found")
        h3_pop = pop_card.find('h3')
        self.assertIn("Berita Terpopuler", h3_pop.get_text())

        popular_titles = [h.get_text(strip=True) for h in pop_card.find_all('h4')]
        self.assertTrue(len(popular_titles) >= 3, f"Expected at least 3 popular articles, got {len(popular_titles)}")

class TestBeritaSearchEdgeCases(unittest.TestCase):
    """Validation of Search input edge cases, sanitization, and empty states."""

    def test_search_no_results_renders_empty_state(self):
        html = urllib.request.urlopen(f"{BERITA_URL}?s_news=xyznonexistentquery999").read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        cards = soup.find_all(attrs={"data-purpose": "news-card"})
        self.assertEqual(len(cards), 0)
        self.assertIn("Tidak ada informasi ditemukan", html)
        reset_link = soup.find('a', string=lambda s: s and 'Reset Filter' in s)
        self.assertIsNotNone(reset_link)
        self.assertTrue(reset_link['href'].endswith('/berita/'))

    def test_search_special_characters_sanitization(self):
        encoded = quote('<script>alert("xss")</script>')
        res = urllib.request.urlopen(f"{BERITA_URL}?s_news={encoded}")
        self.assertEqual(res.getcode(), 200)
        html = res.read().decode('utf-8')
        self.assertNotIn('<script>alert("xss")</script>', html)

    def test_search_combined_category_and_keyword(self):
        # Mendeley in agenda -> 0 results
        html_empty = urllib.request.urlopen(f"{BERITA_URL}?s_news=Mendeley&kategori=agenda").read().decode('utf-8')
        soup_empty = BeautifulSoup(html_empty, 'html.parser')
        cards_empty = soup_empty.find_all(attrs={"data-purpose": "news-card"})
        self.assertEqual(len(cards_empty), 0)

        # Mendeley in berita -> 1 result
        html_found = urllib.request.urlopen(f"{BERITA_URL}?s_news=Mendeley&kategori=berita").read().decode('utf-8')
        soup_found = BeautifulSoup(html_found, 'html.parser')
        cards_found = soup_found.find_all(attrs={"data-purpose": "news-card"})
        self.assertEqual(len(cards_found), 1)
        self.assertIn("Mendeley", cards_found[0].find("h2").get_text())


class TestBeritaSinglePostEdgeCases(unittest.TestCase):
    """Validation of Single Post Detail View across different categories and share buttons."""

    def test_single_post_pengumuman_category(self):
        url = f"{BASE_URL}/perpanjangan-akses-database-proquest-ebsco-2024/"
        res = urllib.request.urlopen(url)
        self.assertEqual(res.getcode(), 200)
        soup = BeautifulSoup(res.read().decode('utf-8'), 'html.parser')

        # Category badge
        badge = soup.find('section', {'data-purpose': 'article-header-banner'}).find('span', class_=lambda c: c and 'uppercase' in c)
        self.assertEqual(badge.get_text(strip=True), "PENGUMUMAN")

        # Breadcrumb
        bc = soup.find('nav', {'aria-label': 'Breadcrumb'}).get_text()
        self.assertIn("Perpanjangan Akses Database Internasional ProQuest & EBSCO 2024", bc)

        # Sidebar active category
        sidebar = soup.find('aside', {'data-purpose': 'berita-sidebar'})
        cat_card = sidebar.find('div', {'data-purpose': 'sidebar-categories'})
        active_link = cat_card.find('a', class_=lambda c: c and 'bg-[#FAEAEB]' in c)
        self.assertIsNotNone(active_link)
        self.assertIn("Pengumuman", active_link.get_text())

        # Sidebar popular articles should NOT include this post
        pop_card = sidebar.find('div', {'data-purpose': 'sidebar-popular'})
        pop_titles = [h.get_text(strip=True) for h in pop_card.find_all('h4')]
        self.assertFalse(any("Perpanjangan Akses Database Internasional ProQuest & EBSCO 2024" in t for t in pop_titles),
                         "Current post should be excluded from popular posts in sidebar")

    def test_social_share_links_and_copy_button(self):
        soup = BeautifulSoup(urllib.request.urlopen(SINGLE_POST_URL).read().decode('utf-8'), 'html.parser')
        banner = soup.find('section', {'data-purpose': 'article-header-banner'})

        # WA link
        wa_a = banner.find('a', title='Bagikan ke WhatsApp')
        self.assertIsNotNone(wa_a)
        self.assertTrue(wa_a['href'].startswith('https://api.whatsapp.com/send?text='))

        # X link
        x_a = banner.find('a', title='Bagikan ke X')
        self.assertIsNotNone(x_a)
        self.assertTrue(x_a['href'].startswith('https://twitter.com/intent/tweet?text='))

        # FB link
        fb_a = banner.find('a', title='Bagikan ke Facebook')
        self.assertIsNotNone(fb_a)
        self.assertTrue(fb_a['href'].startswith('https://www.facebook.com/sharer/sharer.php?u='))

        # Copy link button
        btn = banner.find('button', id='copy-link-btn')
        self.assertIsNotNone(btn)
        self.assertIn("navigator.clipboard.writeText", btn.get('onclick', ''))

class TestBeritaRegressions(unittest.TestCase):
    """Ensure existing pages and features remain intact."""

    def test_home_page_status_and_markers(self):
        res = urllib.request.urlopen(f"{BASE_URL}/")
        self.assertEqual(res.getcode(), 200)
        html = res.read().decode('utf-8')
        self.assertIn('data-purpose="navigation-header"', html)
        self.assertIn('data-purpose="site-footer"', html)

    def test_koleksi_page_status_and_markers(self):
        res = urllib.request.urlopen(f"{BASE_URL}/koleksi/")
        self.assertEqual(res.getcode(), 200)
        html = res.read().decode('utf-8')
        self.assertIn('data-purpose="koleksi-page"', html)

    def test_layanan_page_status_and_markers(self):
        res = urllib.request.urlopen(f"{BASE_URL}/layanan/")
        self.assertEqual(res.getcode(), 200)
        html = res.read().decode('utf-8')
        self.assertIn('data-purpose="layanan-page"', html)


class TestHomepageNewsAndAgenda(unittest.TestCase):
    """Validation of Homepage News & Agenda widget updates (thumbnails, links, and real permalinks)."""

    def setUp(self):
        html = urllib.request.urlopen(f"{BASE_URL}/").read().decode('utf-8')
        self.soup = BeautifulSoup(html, 'html.parser')
        self.section = self.soup.find('section', {'data-purpose': 'news-and-agenda'})

    def test_news_agenda_section_present(self):
        self.assertIsNotNone(self.section, "Homepage section data-purpose='news-and-agenda' not found")

    def test_lihat_semua_buttons_link_correctly(self):
        buttons = self.section.find_all('a', string=lambda s: s and 'Lihat Semua' in s)
        self.assertGreaterEqual(len(buttons), 2, "Expected at least 2 'Lihat Semua' buttons")
        hrefs = [b.get('href', '') for b in buttons]
        self.assertTrue(any(h.endswith('/berita/') or h.endswith('/berita') for h in hrefs),
                        f"Expected button linking to /berita/, found: {hrefs}")
        self.assertTrue(any('/berita/?kategori=agenda' in h or '/berita?kategori=agenda' in h for h in hrefs),
                        f"Expected button linking to /berita/?kategori=agenda, found: {hrefs}")

    def test_homepage_news_cards_render_thumbnails_http_200(self):
        articles = self.section.find_all('article')
        self.assertGreaterEqual(len(articles), 4, f"Expected at least 4 news articles on homepage, got {len(articles)}")
        for i, art in enumerate(articles, 1):
            img = art.find('img')
            self.assertIsNotNone(img, f"Homepage news article {i} missing <img>")
            src = img.get('src')
            self.assertTrue(src, f"Homepage news article {i} <img> missing src")
            res = urllib.request.urlopen(src)
            self.assertEqual(res.getcode(), 200, f"Homepage news article {i} image {src} returned HTTP {res.getcode()}")

    def test_homepage_news_cards_link_to_real_posts(self):
        articles = self.section.find_all('article')
        for i, art in enumerate(articles, 1):
            h4 = art.find('h4')
            self.assertIsNotNone(h4, f"Article {i} missing h4")
            a = h4.find('a')
            self.assertIsNotNone(a, f"Article {i} title missing <a> link")
            href = a.get('href')
            self.assertNotEqual(href, '#', f"Article {i} has placeholder link '#'")
            res = urllib.request.urlopen(href)
            self.assertEqual(res.getcode(), 200, f"Article {i} link {href} returned HTTP {res.getcode()}")

    def test_homepage_news_cards_img_attributes(self):
        """Verify homepage news card images have non-empty alt and valid class/attributes."""
        articles = self.section.find_all('article')
        for i, art in enumerate(articles, 1):
            img = art.find('img')
            self.assertIsNotNone(img, f"Homepage article {i} missing <img>")
            alt = img.get('alt', '')
            self.assertTrue(len(alt.strip()) > 0, f"Homepage article {i} missing alt text")
            self.assertIn("object-cover", img.get('class', []))

    def test_past_agenda_posts_hidden_and_empty_state_shown(self):
        """Verify past agenda posts (October 2026 < today) are hidden on homepage and empty state is shown."""
        agenda_list = self.section.find('div', {'data-purpose': 'agenda-list'})
        self.assertIsNotNone(agenda_list, "Container data-purpose='agenda-list' not found")
        agenda_items = agenda_list.find_all('a', {'data-purpose': 'agenda-item'})
        self.assertEqual(len(agenda_items), 0, f"Expected 0 upcoming agenda items when all are in October 2026, got {len(agenda_items)}")

        empty_state = agenda_list.find('div', {'data-purpose': 'agenda-empty-state'})
        self.assertIsNotNone(empty_state, "Expected data-purpose='agenda-empty-state' when no upcoming agendas exist")
        self.assertIn("Tidak ada jadwal agenda mendatang saat ini.", empty_state.get_text())
        self.assertIn("Silakan cek kembali secara berkala", empty_state.get_text())

        # Past October 2026 agendas must not appear in Agenda Mendatang
        agenda_text = agenda_list.get_text()
        self.assertNotIn("Bimbingan Teknis Pemanfaatan AI", agenda_text)
        self.assertNotIn("Kelas Literasi Informasi", agenda_text)
        self.assertNotIn("Workshop AI untuk Penelitian", agenda_text)

    def test_single_past_agenda_post_renders_schedule_metadata(self):
        """Verify single agenda post displays schedule metadata and 'Telah Berlangsung' status."""
        res = urllib.request.urlopen(f"{BASE_URL}/bimbingan-teknis-pemanfaatan-ai-riset/")
        self.assertEqual(res.getcode(), 200)
        soup = BeautifulSoup(res.read().decode('utf-8'), 'html.parser')
        sched = soup.find('div', {'data-purpose': 'single-agenda-schedule'})
        self.assertIsNotNone(sched, "Expected data-purpose='single-agenda-schedule' on agenda single post")
        text = sched.get_text()
        self.assertIn("25 Oktober 2026", text)
        self.assertIn("09.00 - 12.00 WIB", text)
        self.assertIn("Ruang Training Perpustakaan", text)
        self.assertIn("Telah Berlangsung", text)

    def test_dynamic_agenda_sync_and_date_filtering_lifecycle(self):
        """Verify creating a future agenda post displays it on homepage, and moving its date to past hides it."""
        worktree_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
        env = os.environ.copy()
        env['COMPOSE_PROJECT_NAME'] = env.get('COMPOSE_PROJECT_NAME', 'perpustakaan-umm')

        def run_wp_eval(php_code):
            cmd = ['docker', 'compose', 'run', '--rm', 'wpcli', 'wp', 'eval', php_code]
            return subprocess.run(cmd, cwd=worktree_dir, capture_output=True, text=True, env=env, check=True).stdout.strip()

        php_create = '''
        $cat = get_term_by("slug", "agenda", "category");
        $pid = wp_insert_post([
            "post_title"   => "Seminar Nasional Literasi AI 2027",
            "post_name"    => "seminar-nasional-literasi-ai-2027",
            "post_content" => "<p>Agenda mendatang pengujian sinkronisasi otomatis.</p>",
            "post_excerpt" => "Ringkasan agenda mendatang pengujian sinkronisasi.",
            "post_status"  => "publish",
            "post_type"    => "post",
        ]);
        wp_set_post_categories($pid, [$cat->term_id]);
        update_post_meta($pid, "_umm_agenda_date", "2027-08-15");
        update_post_meta($pid, "_umm_agenda_time", "13.00 - 15.30 WIB");
        update_post_meta($pid, "_umm_agenda_location", "Aula BAU Kampus III UMM");
        echo $pid;
        '''
        pid_out = run_wp_eval(php_create)
        pid = int(pid_out.splitlines()[-1].strip())

        try:
            # 1. Verify future agenda appears on homepage Agenda Mendatang
            home_html = urllib.request.urlopen(f"{BASE_URL}/").read().decode('utf-8')
            home_soup = BeautifulSoup(home_html, 'html.parser')
            agenda_list = home_soup.find('div', {'data-purpose': 'agenda-list'})
            self.assertIsNotNone(agenda_list)
            self.assertIsNone(agenda_list.find('div', {'data-purpose': 'agenda-empty-state'}),
                              "Empty state should not appear when an upcoming agenda exists")

            items = agenda_list.find_all('a', {'data-purpose': 'agenda-item'})
            self.assertEqual(len(items), 1, f"Expected 1 upcoming agenda item, got {len(items)}")
            item = items[0]
            day_span = item.find('span', class_=lambda c: c and 'font-black' in c)
            month_span = item.find('span', class_=lambda c: c and 'uppercase' in c)
            self.assertEqual(day_span.get_text(strip=True), "15")
            self.assertEqual(month_span.get_text(strip=True), "AGU")
            self.assertIn("Seminar Nasional Literasi AI 2027", item.get_text())
            self.assertIn("13.00 - 15.30 WIB", item.get_text())
            self.assertIn("Aula BAU Kampus III UMM", item.get_text())

            # Permalink resolves HTTP 200 and shows 'Akan Datang'
            href = item.get('href', '')
            self.assertIn("seminar-nasional-literasi-ai-2027", href)
            single_res = urllib.request.urlopen(href)
            self.assertEqual(single_res.getcode(), 200)
            single_soup = BeautifulSoup(single_res.read().decode('utf-8'), 'html.parser')
            sched = single_soup.find('div', {'data-purpose': 'single-agenda-schedule'})
            self.assertIsNotNone(sched)
            self.assertIn("Akan Datang", sched.get_text())
            self.assertIn("15 Agustus 2027", sched.get_text())

            # 2. Move agenda date to the past -> must disappear from homepage Agenda Mendatang
            run_wp_eval(f'update_post_meta({pid}, "_umm_agenda_date", "2024-01-10");')
            home_past_html = urllib.request.urlopen(f"{BASE_URL}/").read().decode('utf-8')
            home_past_soup = BeautifulSoup(home_past_html, 'html.parser')
            agenda_list_past = home_past_soup.find('div', {'data-purpose': 'agenda-list'})
            self.assertEqual(len(agenda_list_past.find_all('a', {'data-purpose': 'agenda-item'})), 0,
                             "Agenda with past date must not appear in Agenda Mendatang")
            empty_after = agenda_list_past.find('div', {'data-purpose': 'agenda-empty-state'})
            self.assertIsNotNone(empty_after, "Empty state must return when agenda date becomes past")
            self.assertIn("Tidak ada jadwal agenda mendatang saat ini.", empty_after.get_text())
        finally:
            run_wp_eval(f'if (get_post({pid})) {{ wp_delete_post({pid}, true); }}')

    def test_agenda_archive_cards_render_schedule_metadata(self):
        """Verify /berita/?kategori=agenda cards render time, location, and formatted Indonesian date."""
        res = urllib.request.urlopen(f"{BERITA_URL}?kategori=agenda")
        self.assertEqual(res.getcode(), 200)
        soup = BeautifulSoup(res.read().decode('utf-8'), 'html.parser')
        cards = soup.find_all('article', {'data-purpose': 'news-card'})
        self.assertEqual(len(cards), 2, f"Expected 2 agenda cards on /berita/?kategori=agenda, got {len(cards)}")
        card_texts = "\n".join(c.get_text() for c in cards)
        self.assertIn("25 Oktober 2026", card_texts)
        self.assertIn("27 Oktober 2026", card_texts)
        self.assertIn("09.00 - 12.00 WIB", card_texts)
        self.assertIn("Ruang Training Perpustakaan", card_texts)
        self.assertIn("09.00 - 11.00 WIB", card_texts)
        self.assertIn("Ruang Literasi Informasi", card_texts)
        for c in cards:
            meta_block = c.find('div', {'data-purpose': 'card-agenda-meta'})
            self.assertIsNotNone(meta_block, "Agenda card on /berita/?kategori=agenda missing data-purpose='card-agenda-meta'")

    def test_boundary_today_and_yesterday_agenda_filtering(self):
        """Verify boundary condition: _umm_agenda_date == today is included, while yesterday (< today) is excluded."""
        worktree_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
        env = os.environ.copy()
        env['COMPOSE_PROJECT_NAME'] = env.get('COMPOSE_PROJECT_NAME', 'perpustakaan-umm')

        def run_wp_eval(php_code):
            cmd = ['docker', 'compose', 'run', '--rm', 'wpcli', 'wp', 'eval', php_code]
            return subprocess.run(cmd, cwd=worktree_dir, capture_output=True, text=True, env=env, check=True).stdout.strip()

        php_setup = '''
        $cat = get_term_by("slug", "agenda", "category");
        $today = current_time("Y-m-d");
        $yesterday = date("Y-m-d", strtotime($today . " -1 day"));
        $today_month_short = function_exists("umm_get_indonesian_month_short")
            ? umm_get_indonesian_month_short((int) substr($today, 5, 2))
            : "JAN";
        $today_day = substr($today, 8, 2);

        $pid_yesterday = wp_insert_post([
            "post_title"   => "Agenda Kemarin Uji Batas",
            "post_name"    => "agenda-kemarin-uji-batas",
            "post_content" => "<p>Agenda kemarin.</p>",
            "post_excerpt" => "Agenda kemarin.",
            "post_status"  => "publish",
            "post_type"    => "post",
        ]);
        wp_set_post_categories($pid_yesterday, [$cat->term_id]);
        update_post_meta($pid_yesterday, "_umm_agenda_date", $yesterday);
        update_post_meta($pid_yesterday, "_umm_agenda_time", "08.00 - 10.00 WIB");
        update_post_meta($pid_yesterday, "_umm_agenda_location", "Ruang Rapat 1");

        $pid_today = wp_insert_post([
            "post_title"   => "Agenda Hari Ini Uji Batas",
            "post_name"    => "agenda-hari-ini-uji-batas",
            "post_content" => "<p>Agenda tepat hari ini.</p>",
            "post_excerpt" => "Agenda tepat hari ini.",
            "post_status"  => "publish",
            "post_type"    => "post",
        ]);
        wp_set_post_categories($pid_today, [$cat->term_id]);
        update_post_meta($pid_today, "_umm_agenda_date", $today);
        update_post_meta($pid_today, "_umm_agenda_time", "10.00 - 12.00 WIB");
        update_post_meta($pid_today, "_umm_agenda_location", "Ruang Sidang Utama");

        echo json_encode([
            "pid_yesterday" => $pid_yesterday,
            "pid_today"     => $pid_today,
            "today_day"     => $today_day,
            "today_month"   => $today_month_short,
        ]);
        '''
        import json
        out = run_wp_eval(php_setup)
        data = json.loads(out.splitlines()[-1].strip())
        pid_yesterday = int(data["pid_yesterday"])
        pid_today = int(data["pid_today"])

        try:
            home_html = urllib.request.urlopen(f"{BASE_URL}/").read().decode('utf-8')
            home_soup = BeautifulSoup(home_html, 'html.parser')
            agenda_list = home_soup.find('div', {'data-purpose': 'agenda-list'})
            self.assertIsNotNone(agenda_list)

            items = agenda_list.find_all('a', {'data-purpose': 'agenda-item'})
            self.assertEqual(len(items), 1, f"Expected only today's agenda (1 item), got {len(items)}")
            item_text = items[0].get_text()
            self.assertIn("Agenda Hari Ini Uji Batas", item_text)
            self.assertNotIn("Agenda Kemarin Uji Batas", agenda_list.get_text())

            day_span = items[0].find('span', class_=lambda c: c and 'font-black' in c)
            month_span = items[0].find('span', class_=lambda c: c and 'uppercase' in c)
            self.assertEqual(day_span.get_text(strip=True), data["today_day"])
            self.assertEqual(month_span.get_text(strip=True), data["today_month"])

            # Single page for today's agenda shows Akan Datang, yesterday's shows Telah Berlangsung
            today_single = BeautifulSoup(urllib.request.urlopen(f"{BASE_URL}/agenda-hari-ini-uji-batas/").read().decode('utf-8'), 'html.parser')
            self.assertIn("Akan Datang", today_single.find('div', {'data-purpose': 'single-agenda-schedule'}).get_text())

            yesterday_single = BeautifulSoup(urllib.request.urlopen(f"{BASE_URL}/agenda-kemarin-uji-batas/").read().decode('utf-8'), 'html.parser')
            self.assertIn("Telah Berlangsung", yesterday_single.find('div', {'data-purpose': 'single-agenda-schedule'}).get_text())
        finally:
            run_wp_eval(
                f'foreach ([{pid_yesterday}, {pid_today}] as $id) {{ if (get_post($id)) {{ wp_delete_post($id, true); }} }}'
            )

    def test_multiple_future_agendas_asc_sorting_limit_trash_and_category_isolation(self):
        """Verify chronological ASC sorting, max 3 items limit, category isolation, and trash removal."""
        import json
        worktree_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
        env = os.environ.copy()
        env['COMPOSE_PROJECT_NAME'] = env.get('COMPOSE_PROJECT_NAME', 'perpustakaan-umm')

        def run_wp_eval(php_code):
            cmd = ['docker', 'compose', 'run', '--rm', 'wpcli', 'wp', 'eval', php_code]
            return subprocess.run(cmd, cwd=worktree_dir, capture_output=True, text=True, env=env, check=True).stdout.strip()

        php_setup = '''
        $cat_agenda = get_term_by("slug", "agenda", "category");
        $cat_berita = get_term_by("slug", "berita", "category");
        $created = [];

        $specs = [
            ["title" => "Agenda Desember 2027", "slug" => "agenda-des-2027", "date" => "2027-12-05", "cat" => $cat_agenda->term_id],
            ["title" => "Agenda Maret 2027",    "slug" => "agenda-mar-2027", "date" => "2027-03-09", "cat" => $cat_agenda->term_id],
            ["title" => "Agenda Februari 2028", "slug" => "agenda-feb-2028", "date" => "2028-02-14", "cat" => $cat_agenda->term_id],
            ["title" => "Agenda Juni 2027",     "slug" => "agenda-jun-2027", "date" => "2027-06-21", "cat" => $cat_agenda->term_id],
            ["title" => "Berita Bukan Agenda",  "slug" => "berita-bukan-agenda-2027", "date" => "2027-01-15", "cat" => $cat_berita->term_id],
        ];

        foreach ($specs as $sp) {
            $pid = wp_insert_post([
                "post_title"   => $sp["title"],
                "post_name"    => $sp["slug"],
                "post_content" => "<p>Konten pengujian urutan agenda.</p>",
                "post_excerpt" => "Ringkasan pengujian urutan agenda.",
                "post_status"  => "publish",
                "post_type"    => "post",
            ]);
            wp_set_post_categories($pid, [$sp["cat"]]);
            update_post_meta($pid, "_umm_agenda_date", $sp["date"]);
            update_post_meta($pid, "_umm_agenda_time", "09.00 - 11.00 WIB");
            update_post_meta($pid, "_umm_agenda_location", "Gedung Perpustakaan UMM");
            $created[$sp["slug"]] = $pid;
        }
        echo json_encode($created);
        '''
        out = run_wp_eval(php_setup)
        created = json.loads(out.splitlines()[-1].strip())
        pids = [int(v) for v in created.values()]

        try:
            home_html = urllib.request.urlopen(f"{BASE_URL}/").read().decode('utf-8')
            home_soup = BeautifulSoup(home_html, 'html.parser')
            agenda_list = home_soup.find('div', {'data-purpose': 'agenda-list'})
            items = agenda_list.find_all('a', {'data-purpose': 'agenda-item'})

            # Max 3 items displayed
            self.assertEqual(len(items), 3, f"Expected max 3 upcoming agendas, got {len(items)}")

            # Non-agenda category post with future date must NOT appear
            self.assertNotIn("Berita Bukan Agenda", agenda_list.get_text())

            # Must be sorted chronologically ascending: Mar 2027 -> Jun 2027 -> Des 2027 (Feb 2028 is 4th)
            titles = [it.find('h4').get_text(strip=True) for it in items]
            self.assertEqual(titles, [
                "Agenda Maret 2027",
                "Agenda Juni 2027",
                "Agenda Desember 2027",
            ])
            days_months = [
                (
                    it.find('span', class_=lambda c: c and 'font-black' in c).get_text(strip=True),
                    it.find('span', class_=lambda c: c and 'uppercase' in c).get_text(strip=True),
                )
                for it in items
            ]
            self.assertEqual(days_months, [("09", "MAR"), ("21", "JUN"), ("05", "DES")])

            # Trashing the earliest agenda (Maret 2027) removes it and shifts Februari 2028 into 3rd slot
            pid_mar = int(created["agenda-mar-2027"])
            run_wp_eval(f'wp_trash_post({pid_mar});')

            home_html_after = urllib.request.urlopen(f"{BASE_URL}/").read().decode('utf-8')
            home_soup_after = BeautifulSoup(home_html_after, 'html.parser')
            items_after = home_soup_after.find('div', {'data-purpose': 'agenda-list'}).find_all('a', {'data-purpose': 'agenda-item'})
            self.assertEqual(len(items_after), 3)
            titles_after = [it.find('h4').get_text(strip=True) for it in items_after]
            self.assertEqual(titles_after, [
                "Agenda Juni 2027",
                "Agenda Desember 2027",
                "Agenda Februari 2028",
            ])
        finally:
            pids_csv = ", ".join(str(p) for p in pids)
            run_wp_eval(
                f'foreach ([{pids_csv}] as $id) {{ if (get_post($id)) {{ wp_delete_post($id, true); }} }}'
            )

    def test_fallback_news_and_agenda_widget_reflect_october_2026(self):
        """Acceptance Criterion 3: Fallback news and agenda items in class-news-agenda-widget reflect October 2026."""
        widget_file = os.path.join(
            os.path.dirname(__file__),
            "..",
            "wp-content",
            "plugins",
            "umm-library-core",
            "includes",
            "class-news-agenda-widget.php",
        )
        with open(widget_file, "r", encoding="utf-8") as f:
            content = f.read()

        # Month default in controls and get_default_agenda_items
        self.assertIn("'month'    => 'OKT'", content)
        self.assertIn("'default' => 'OKT'", content)
        self.assertNotIn("'month'    => 'MEI'", content)

        # Fallback news dates and titles
        self.assertIn("'date'     => '20 Oktober 2026'", content)
        self.assertIn("'date'     => '18 Oktober 2026'", content)
        self.assertIn("Literasi Informasi untuk Mahasiswa Baru 2026", content)
        self.assertIn("'date'     => '15 Oktober 2026'", content)
        self.assertIn("'date'     => '10 Oktober 2026'", content)

        # Ensure no residual May 2024 dates in fallback
        self.assertNotIn("20 Mei 2024", content)
        self.assertNotIn("18 Mei 2024", content)
        self.assertNotIn("15 Mei 2024", content)
        self.assertNotIn("10 Mei 2024", content)
if __name__ == '__main__':
    unittest.main()
