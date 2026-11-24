#!/usr/bin/env python3
"""
Test Suite: Koleksi Page & Navigation Validation
Verifies the Koleksi page (http://localhost:48823/koleksi/) implementation
according to FigCraft node 674 design and specification.
"""

import os
import unittest
import urllib.request
from bs4 import BeautifulSoup

BASE_URL = os.environ.get("WORDPRESS_BASE_URL", "http://localhost:48823")
KOLEKSI_URL = f"{BASE_URL}/koleksi/"


class TestKoleksiPageRouting(unittest.TestCase):
    """Validation of routing and HTTP response status."""

    def test_koleksi_url_returns_http_200(self):
        res = urllib.request.urlopen(KOLEKSI_URL)
        self.assertEqual(res.getcode(), 200, f"Expected 200 from {KOLEKSI_URL}, got {res.getcode()}")
        self.assertIn("text/html", res.headers.get("Content-Type", ""))

    def test_koleksi_url_without_trailing_slash_resolves(self):
        res = urllib.request.urlopen(f"{BASE_URL}/koleksi")
        self.assertEqual(res.getcode(), 200, f"Expected 200 from {BASE_URL}/koleksi, got {res.getcode()}")
        self.assertTrue(res.geturl().endswith('/koleksi/'), f"Expected redirect to /koleksi/, got {res.geturl()}")

    def test_library_collection_cpt_archive_url_resolves(self):
        res = urllib.request.urlopen(f"{BASE_URL}/?post_type=library_collection")
        self.assertEqual(res.getcode(), 200, f"Expected 200 from archive URL, got {res.getcode()}")
        html = res.read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        self.assertIsNotNone(soup.find('main', {'data-purpose': 'koleksi-page'}))

    def test_archive_url_header_navigation_active(self):
        html = urllib.request.urlopen(f"{BASE_URL}/?post_type=library_collection").read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        nav = soup.find('header', {'data-purpose': 'navigation-header'}).find('nav')
        koleksi_link = nav.find('a', string=lambda s: s and 'Koleksi' in s)
        self.assertIn("text-brand-red", koleksi_link.get('class', []))
        self.assertIn("border-b-2", koleksi_link.get('class', []))
        self.assertIn("border-brand-red", koleksi_link.get('class', []))
        beranda_link = nav.find('a', string=lambda s: s and 'Beranda' in s)
        self.assertNotIn("border-b-2", beranda_link.get('class', []))


class TestHeaderNavigationState(unittest.TestCase):
    """Validation of active/inactive menu states on both /koleksi/ and homepage /."""

    def setUp(self):
        self.koleksi_html = urllib.request.urlopen(KOLEKSI_URL).read().decode('utf-8')
        self.koleksi_soup = BeautifulSoup(self.koleksi_html, 'html.parser')

        self.home_html = urllib.request.urlopen(BASE_URL + '/').read().decode('utf-8')
        self.home_soup = BeautifulSoup(self.home_html, 'html.parser')

    def test_koleksi_menu_active_on_koleksi_page(self):
        nav = self.koleksi_soup.find('header', {'data-purpose': 'navigation-header'}).find('nav')
        self.assertIsNotNone(nav, "Navigation element not found in header")

        koleksi_link = nav.find('a', string=lambda s: s and 'Koleksi' in s)
        self.assertIsNotNone(koleksi_link, "Menu link 'Koleksi' not found")
        classes = koleksi_link.get('class', [])
        self.assertIn("text-brand-red", classes)
        self.assertIn("font-bold", classes)
        self.assertIn("border-b-2", classes)
        self.assertIn("border-brand-red", classes)
        self.assertIn("pb-1", classes)
        self.assertTrue(koleksi_link['href'].endswith('/koleksi/'))

        beranda_link = nav.find('a', string=lambda s: s and 'Beranda' in s)
        self.assertIsNotNone(beranda_link, "Menu link 'Beranda' not found")
        b_classes = beranda_link.get('class', [])
        self.assertNotIn("border-b-2", b_classes)
        self.assertIn("hover:text-brand-red", b_classes)

    def test_beranda_menu_active_on_homepage(self):
        nav = self.home_soup.find('header', {'data-purpose': 'navigation-header'}).find('nav')
        self.assertIsNotNone(nav, "Navigation element not found in header")

        beranda_link = nav.find('a', string=lambda s: s and 'Beranda' in s)
        self.assertIsNotNone(beranda_link, "Menu link 'Beranda' not found")
        b_classes = beranda_link.get('class', [])
        self.assertIn("text-brand-red", b_classes)
        self.assertIn("font-bold", b_classes)
        self.assertIn("border-b-2", b_classes)
        self.assertIn("border-brand-red", b_classes)

        koleksi_link = nav.find('a', string=lambda s: s and 'Koleksi' in s)
        self.assertIsNotNone(koleksi_link, "Menu link 'Koleksi' not found")
        k_classes = koleksi_link.get('class', [])
        self.assertNotIn("border-b-2", k_classes)
        self.assertIn("hover:text-brand-red", k_classes)
        self.assertTrue(koleksi_link['href'].endswith('/koleksi/'))


class TestKoleksiHeroSection(unittest.TestCase):
    """Validation of Hero Banner on /koleksi/."""

    def setUp(self):
        html = urllib.request.urlopen(KOLEKSI_URL).read().decode('utf-8')
        self.soup = BeautifulSoup(html, 'html.parser')
        self.hero = self.soup.find('section', {'data-purpose': 'koleksi-hero'})

    def test_hero_marker_and_headings(self):
        self.assertIsNotNone(self.hero, "Hero section with data-purpose='koleksi-hero' not found")
        title = self.hero.find('h1')
        self.assertIsNotNone(title, "Hero h1 title not found")
        self.assertIn("Koleksi & Sumber Daya Perpustakaan", title.get_text())

        subtitle = self.hero.find('p')
        self.assertIsNotNone(subtitle, "Hero subtitle not found")
        self.assertIn("Jelajahi lebih dari 200.000 judul buku, karya ilmiah repository, e-journal, dan database internasional.", subtitle.get_text())

    def test_hero_search_box(self):
        form = self.hero.find('form', {'role': 'search'})
        self.assertIsNotNone(form, "Search form not found in hero")
        self.assertEqual(form.get('method', '').lower(), 'get')
        self.assertTrue(form.get('action', '').startswith(BASE_URL))

        hidden = form.find('input', {'name': 'post_type'})
        self.assertIsNotNone(hidden, "Hidden input 'post_type' not found")
        self.assertEqual(hidden.get('value'), 'library_collection')

        s_input = form.find('input', {'name': 's'})
        self.assertIsNotNone(s_input, "Search text input 's' not found")
        self.assertIn("Cari judul buku, topik karya ilmiah, jurnal...", s_input.get('placeholder', ''))

        submit_btn = form.find('button', {'type': 'submit'})
        self.assertIsNotNone(submit_btn, "Submit button not found")
        self.assertIn("Cari", submit_btn.get_text())

    def test_hero_search_submission_finds_results(self):
        search_url = f"{BASE_URL}/?s=Metodologi&post_type=library_collection"
        res = urllib.request.urlopen(search_url)
        self.assertEqual(res.getcode(), 200)
        html = res.read().decode('utf-8')
        self.assertIn("Metodologi Penelitian", html)

    def test_hero_search_empty_query(self):
        search_url = f"{BASE_URL}/?s=&post_type=library_collection"
        res = urllib.request.urlopen(search_url)
        self.assertEqual(res.getcode(), 200)


class TestMajorCategoriesSection(unittest.TestCase):
    """Validation of Major Categories 4-card grid."""

    def setUp(self):
        html = urllib.request.urlopen(KOLEKSI_URL).read().decode('utf-8')
        self.soup = BeautifulSoup(html, 'html.parser')
        self.sec = self.soup.find('section', {'data-purpose': 'major-categories'})

    def test_major_categories_cards_count_and_content(self):
        self.assertIsNotNone(self.sec, "Major categories section not found")
        cards = self.sec.find_all(class_='category-card')
        self.assertEqual(len(cards), 4, f"Expected 4 category cards, got {len(cards)}")

        expected_cards = [
            {
                "title": "Koleksi Buku & Cetak",
                "badge": "150.000+ Judul",
                "desc": "Buku teks, referensi umum, dan tandon di perpustakaan fisik.",
                "cta": "Buka OPAC",
                "icon": "fa-book-open",
            },
            {
                "title": "UMM Repository",
                "badge": "25.000+ Karya",
                "desc": "Skripsi, tesis, disertasi, dan laporan penelitian dosen & mahasiswa.",
                "cta": "Buka Repository",
                "icon": "fa-file-lines",
            },
            {
                "title": "E-Journal & Database",
                "badge": "70+ Database",
                "desc": "Jurnal terakreditasi SINTA, Scopus, dan database langganan resmi.",
                "cta": "Akses E-Resources",
                "icon": "fa-globe",
            },
            {
                "title": "e-Thesis & Tugas Akhir",
                "badge": "Fulltext Digital",
                "desc": "Katalog tugas akhir dan naskah publikasi program diploma hingga doktor.",
                "cta": "Cari e-Thesis",
                "icon": "fa-graduation-cap",
            },
        ]

        for idx, exp in enumerate(expected_cards):
            card = cards[idx]
            card_text = card.get_text()
            self.assertIn(exp["title"], card_text, f"Card {idx} title mismatch")
            self.assertIn(exp["badge"], card_text, f"Card {idx} badge mismatch")
            self.assertIn(exp["desc"], card_text, f"Card {idx} description mismatch")
            self.assertIn(exp["cta"], card_text, f"Card {idx} CTA mismatch")

            icon = card.find('i', class_=lambda c: c and exp["icon"] in c)
            self.assertIsNotNone(icon, f"Card {idx} missing icon {exp['icon']}")

            cta_a = card.find('a')
            self.assertIsNotNone(cta_a, f"Card {idx} missing CTA link")
            self.assertIn("post_type=library_collection", cta_a['href'])


    def test_major_categories_cta_links_resolve_http_200(self):
        types = ['book', 'repository', 'journal', 'thesis']
        for ctype in types:
            url = f"{BASE_URL}/?s=&post_type=library_collection&collection_type={ctype}"
            res = urllib.request.urlopen(url)
            self.assertEqual(res.getcode(), 200, f"CTA for {ctype} failed to return 200")

    def test_major_categories_layout_and_card_structure(self):
        grid = self.sec.find('div', class_=lambda c: c and 'grid' in c)
        self.assertIsNotNone(grid, "Grid container not found in major categories")
        classes = grid.get('class', [])
        self.assertIn('lg:grid-cols-4', classes)
        for card in self.sec.find_all(class_='category-card'):
            self.assertIn('rounded-2xl', card.get('class', []))
            self.assertIn('border-slate-200', card.get('class', []))

class TestCuratedCollectionsSection(unittest.TestCase):
    """Validation of Curated Collections section with filter pills and 8 CPT cards."""

    def setUp(self):
        html = urllib.request.urlopen(KOLEKSI_URL).read().decode('utf-8')
        self.soup = BeautifulSoup(html, 'html.parser')
        self.sec = self.soup.find('section', {'data-purpose': 'curated-collections'})

    def test_curated_header_and_filter_pills(self):
        self.assertIsNotNone(self.sec, "Curated collections section not found")
        h2 = self.sec.find('h2')
        self.assertIsNotNone(h2, "Section h2 heading not found")
        self.assertIn("Koleksi Terpopuler & Terbaru", h2.get_text())

        pills = self.sec.find_all(class_='curated-filter-pill')
        self.assertEqual(len(pills), 4, f"Expected 4 filter pills, got {len(pills)}")

        pills_dict = {p.get('data-filter'): p.get_text().strip() for p in pills}
        self.assertIn('all', pills_dict)
        self.assertEqual(pills_dict['all'], 'Semua')
        self.assertIn('book', pills_dict)
        self.assertEqual(pills_dict['book'], 'Buku Teks')
        self.assertIn('repository', pills_dict)
        self.assertEqual(pills_dict['repository'], 'Repository')
        self.assertIn('journal', pills_dict)
        self.assertEqual(pills_dict['journal'], 'E-Journal')

    def test_curated_cards_count_and_cpt_data(self):
        cards = self.sec.find_all(class_='curated-collection-card')
        self.assertEqual(len(cards), 8, f"Expected exactly 8 curated cards, got {len(cards)}")

        for idx, card in enumerate(cards):
            title_el = card.find('h3')
            self.assertIsNotNone(title_el, f"Card {idx} missing h3 title")
            self.assertTrue(len(title_el.get_text().strip()) > 3, f"Card {idx} title is too short")

            badge = card.find(class_='collection-badge')
            self.assertIsNotNone(badge, f"Card {idx} missing collection-badge")
            self.assertTrue(len(badge.get_text().strip()) > 0, f"Card {idx} empty badge")

            author_span = card.find('span', {'title': True})
            self.assertIsNotNone(author_span, f"Card {idx} missing author span")
            self.assertTrue(len(author_span.get_text().strip()) > 0, f"Card {idx} empty author")

            avail_span = card.find(class_=lambda c: c and 'text-emerald-700' in c)
            self.assertIsNotNone(avail_span, f"Card {idx} missing availability span")
            self.assertTrue(len(avail_span.get_text().strip()) > 0, f"Card {idx} empty availability")

    def test_curated_cards_cover_styling_and_links(self):
        cards = self.sec.find_all(class_='curated-collection-card')
        for idx, card in enumerate(cards):
            cover = card.find('div', class_=lambda c: c and 'h-[90px]' in c)
            self.assertIsNotNone(cover, f"Card {idx} missing 90px cover container")
            self.assertIn("bg-gradient-to-br", cover.get('class', []))

            h3 = card.find('h3')
            link = h3.find('a')
            self.assertIsNotNone(link, f"Card {idx} missing title anchor")
            self.assertTrue(len(link.get('href', '').strip()) > 0, f"Card {idx} has empty href")

    def test_curated_cards_have_valid_data_type_slugs(self):
        cards = self.sec.find_all(class_='curated-collection-card')
        for idx, card in enumerate(cards):
            dtype = card.get('data-type')
            self.assertIsNotNone(dtype, f"Card {idx} missing data-type")
            self.assertTrue(len(dtype.strip()) > 0, f"Card {idx} has empty data-type")

    def test_curated_filter_client_script_present(self):
        scripts = [s.get_text() for s in self.soup.find_all('script') if s.get_text()]
        filter_scripts = [s for s in scripts if 'curated-filter-pill' in s]
        self.assertTrue(len(filter_scripts) > 0, "Curated collections filtering script not found")
        script_text = filter_scripts[0]
        self.assertIn("curated-collection-card", script_text)
        self.assertIn("data-filter", script_text)


class TestAccessGuidesSection(unittest.TestCase):
    """Validation of Access Guides section with 3 cards."""

    def setUp(self):
        html = urllib.request.urlopen(KOLEKSI_URL).read().decode('utf-8')
        self.soup = BeautifulSoup(html, 'html.parser')
        self.sec = self.soup.find('section', {'data-purpose': 'access-guides'})

    def test_access_guides_cards(self):
        self.assertIsNotNone(self.sec, "Access guides section not found")
        cards = self.sec.find_all(class_='guide-card')
        self.assertEqual(len(cards), 3, f"Expected 3 guide cards, got {len(cards)}")

        expected_guides = [
            {
                "title": "Peminjaman Mandiri",
                "desc": "Layanan sirkulasi lantai 2 dengan kuota hingga 5 buku dan masa pinjam 14 hari kerja.",
                "icon": "fa-bookmark",
            },
            {
                "title": "Akses E-Resources Remote",
                "desc": "Gunakan autentikasi SSO MyUMM atau konfigurasi proxy kampus untuk akses luar jaringan.",
                "icon": "fa-shield-halved",
            },
            {
                "title": "Unggah Mandiri Karya Ilmiah",
                "desc": "Prosedur serah simpan digital skripsi/tesis untuk keperluan bebas pustaka dan wisuda.",
                "icon": "fa-cloud-arrow-up",
            },
        ]

        for idx, exp in enumerate(expected_guides):
            card = cards[idx]
            card_text = card.get_text()
            self.assertIn(exp["title"], card_text, f"Guide {idx} title mismatch")
            self.assertIn(exp["desc"], card_text, f"Guide {idx} description mismatch")

            icon = card.find('i', class_=lambda c: c and exp["icon"] in c)
            self.assertIsNotNone(icon, f"Guide {idx} missing icon {exp['icon']}")


    def test_access_guides_layout_tokens(self):
        grid = self.sec.find('div', class_=lambda c: c and 'grid' in c)
        self.assertIsNotNone(grid, "Grid container not found in access guides")
        self.assertIn('md:grid-cols-3', grid.get('class', []))
        for card in self.sec.find_all(class_='guide-card'):
            self.assertIn('rounded-2xl', card.get('class', []))
            self.assertIn('bg-slate-50', card.get('class', []))

class TestFooterIntegration(unittest.TestCase):
    """Validation of standard footer integration on /koleksi/."""

    def setUp(self):
        html = urllib.request.urlopen(KOLEKSI_URL).read().decode('utf-8')
        self.soup = BeautifulSoup(html, 'html.parser')
        self.footer = self.soup.find('footer', {'data-purpose': 'site-footer'})

    def test_footer_present_and_complete(self):
        self.assertIsNotNone(self.footer, "Site footer with data-purpose='site-footer' not found")
        footer_text = self.footer.get_text()
        self.assertIn("08.00 – 18.00", footer_text)
        self.assertIn("+62 821 4377 7735", footer_text)
        self.assertIsNotNone(self.footer.find('iframe'), "Maps iframe missing in footer")

    def test_footer_logo_svg_and_links(self):
        logo_img = self.footer.find('img')
        self.assertIsNotNone(logo_img, "Footer logo image missing")
        self.assertIn("logo-umm.svg", logo_img.get('src', ''))

        wa_link = self.footer.find('a', href='https://wa.me/6282143777735')
        self.assertIsNotNone(wa_link, "WhatsApp link missing in footer")

        maps_link = self.footer.find('a', href='https://share.google/SJ0TMT4hWGZQZVL6m')
        self.assertIsNotNone(maps_link, "Google Maps link missing in footer")


class TestKoleksiHeroFullWidth(unittest.TestCase):
    """Validation of full-width reset for /koleksi/ and Hello Elementor .site-main."""

    def test_umm_tokens_css_contains_full_width_resets(self):
        css_url = f"{BASE_URL}/wp-content/themes/hello-elementor-child/assets/css/umm-tokens.css"
        css = urllib.request.urlopen(css_url).read().decode('utf-8')
        self.assertIn('body:not([class*="elementor-page-"]) .site-main', css)
        self.assertIn("max-width: 100% !important;", css)
        self.assertIn("width: 100% !important;", css)
        self.assertIn('section[data-purpose="koleksi-hero"]', css)

    def test_koleksi_page_html_full_width_structure(self):
        html = urllib.request.urlopen(KOLEKSI_URL).read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        main = soup.find('main', {'data-purpose': 'koleksi-page'})
        self.assertIsNotNone(main)
        self.assertIn("site-main", main.get('class', []))
        self.assertIn("w-full", main.get('class', []))

        hero = main.find('section', {'data-purpose': 'koleksi-hero'})
        self.assertIsNotNone(hero)
        self.assertIn("w-full", hero.get('class', []))

    def test_koleksi_hero_inner_container_centering(self):
        html = urllib.request.urlopen(KOLEKSI_URL).read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        hero = soup.find('section', {'data-purpose': 'koleksi-hero'})
        self.assertIsNotNone(hero)
        inner = hero.find('div', class_=lambda c: c and 'max-w-4xl' in c and 'mx-auto' in c)
        self.assertIsNotNone(inner, "Inner container in koleksi-hero must be max-w-4xl mx-auto for centered content")
        h1 = inner.find('h1')
        self.assertIsNotNone(h1)
        self.assertIn('Koleksi & Sumber Daya Perpustakaan', h1.get_text())

    def test_koleksi_tokens_css_specific_selectors(self):
        css_url = f"{BASE_URL}/wp-content/themes/hello-elementor-child/assets/css/umm-tokens.css"
        css = urllib.request.urlopen(css_url).read().decode('utf-8')
        selectors = [
            'body:not([class*="elementor-page-"]) .site-main',
            'body.post-type-archive-library_collection .site-main',
            'body.page-template-page-koleksi .site-main',
            'main.site-main[data-purpose="koleksi-page"]',
            'main#content[data-purpose="koleksi-page"]',
        ]
        for sel in selectors:
            self.assertIn(sel, css, f"Selector {sel} missing in umm-tokens.css")
        self.assertIn("padding-left: 0 !important;", css)
        self.assertIn("margin-left: 0 !important;", css)


class TestHeaderNavigationAndMobileMenu(unittest.TestCase):
    """Validation of synchronized navbar links and mobile hamburger menu."""

    def setUp(self):
        self.html = urllib.request.urlopen(BASE_URL + '/').read().decode('utf-8')
        self.soup = BeautifulSoup(self.html, 'html.parser')
        self.header = self.soup.find('header', {'data-purpose': 'navigation-header'})

    def test_desktop_nav_synchronized_links(self):
        nav = self.header.find('nav', class_=lambda c: c and 'lg:flex' in c)
        self.assertIsNotNone(nav, "Desktop nav not found")

        expected_links = {
            'Beranda': '/',
            'Koleksi': '/koleksi/',
            'Layanan': ('/layanan/', '/#layanan'),
            'Research Support': ('/research-support/', '/#research-support'),
            'AI Library': ('/ai-library/', '/#ai-library'),
            'Berita': ('/berita/', '/#berita'),
            'Tentang Kami': ('/tentang-kami/', '/#tentang-kami'),
            'Kontak': ('/kontak/', '/#kontak'),
        }

        for text, path in expected_links.items():
            link = nav.find('a', string=lambda s: s and text in s)
            self.assertIsNotNone(link, f"Desktop link for '{text}' not found")
            if isinstance(path, tuple):
                self.assertTrue(any(link.get('href', '').endswith(p) for p in path), f"Link '{text}' href mismatch: {link.get('href')}")
            else:
                self.assertTrue(link.get('href', '').endswith(path), f"Link '{text}' href mismatch: {link.get('href')}")

    def test_mobile_menu_toggle_button(self):
        btn = self.header.find('button', id='mobile-menu-toggle')
        self.assertIsNotNone(btn, "Button #mobile-menu-toggle not found in header")
        classes = btn.get('class', [])
        self.assertIn('lg:hidden', classes)
        self.assertEqual(btn.get('aria-controls'), 'mobile-menu')
        self.assertEqual(btn.get('aria-expanded'), 'false')

        icon = btn.find('i', id='mobile-menu-icon')
        self.assertIsNotNone(icon, "Icon #mobile-menu-icon not found in toggle button")
        self.assertIn('fa-bars', icon.get('class', []))

    def test_mobile_menu_drawer_and_links(self):
        drawer = self.soup.find('div', id='mobile-menu')
        self.assertIsNotNone(drawer, "Mobile menu #mobile-menu not found")
        classes = drawer.get('class', [])
        self.assertIn('hidden', classes)
        self.assertIn('lg:hidden', classes)

        nav = drawer.find('nav')
        self.assertIsNotNone(nav, "Nav element inside mobile-menu not found")

        expected_links = {
            'Beranda': '/',
            'Koleksi': '/koleksi/',
            'Layanan': ('/layanan/', '/#layanan'),
            'Research Support': ('/research-support/', '/#research-support'),
            'AI Library': ('/ai-library/', '/#ai-library'),
            'Berita': ('/berita/', '/#berita'),
            'Tentang Kami': ('/tentang-kami/', '/#tentang-kami'),
            'Kontak': ('/kontak/', '/#kontak'),
        }

        for text, path in expected_links.items():
            link = nav.find('a', string=lambda s: s and text in s)
            self.assertIsNotNone(link, f"Mobile menu link for '{text}' not found")
            if isinstance(path, tuple):
                self.assertTrue(any(link.get('href', '').endswith(p) for p in path), f"Mobile link '{text}' href mismatch: {link.get('href')}")
            else:
                self.assertTrue(link.get('href', '').endswith(path), f"Mobile link '{text}' href mismatch: {link.get('href')}")

    def test_login_links_point_to_wp_login(self):
        login_links = self.soup.find_all('a', string=lambda s: s and 'Login' in s)
        self.assertGreaterEqual(len(login_links), 1, "At least one Login link expected in header")
        for link in login_links:
            self.assertIn('wp-login.php', link.get('href', ''), f"Login link should point to wp_login_url, got: {link.get('href')}")

    def test_mobile_menu_toggle_script_present(self):
        self.assertIn("mobile-menu-toggle", self.html)
        self.assertIn("mobile-menu-icon", self.html)
        self.assertIn("fa-xmark", self.html)
        self.assertIn("fa-bars", self.html)

    def test_koleksi_page_desktop_and_mobile_links_synchronized(self):
        html = urllib.request.urlopen(KOLEKSI_URL).read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        header = soup.find('header', {'data-purpose': 'navigation-header'})
        nav = header.find('nav', class_=lambda c: c and 'lg:flex' in c)
        self.assertIsNotNone(nav)

        expected_links = {
            'Beranda': '/',
            'Koleksi': '/koleksi/',
            'Layanan': ('/layanan/', '/#layanan'),
            'Research Support': ('/research-support/', '/#research-support'),
            'AI Library': ('/ai-library/', '/#ai-library'),
            'Berita': ('/berita/', '/#berita'),
            'Tentang Kami': ('/tentang-kami/', '/#tentang-kami'),
            'Kontak': ('/kontak/', '/#kontak'),
        }

        for text, path in expected_links.items():
            link = nav.find('a', string=lambda s: s and text in s)
            self.assertIsNotNone(link, f"Desktop link for '{text}' on /koleksi/ not found")
            if isinstance(path, tuple):
                self.assertTrue(any(link.get('href', '').endswith(p) for p in path), f"Desktop link '{text}' on /koleksi/ href mismatch: {link.get('href')}")
            else:
                self.assertTrue(link.get('href', '').endswith(path), f"Desktop link '{text}' on /koleksi/ href mismatch: {link.get('href')}")

        drawer = soup.find('div', id='mobile-menu')
        self.assertIsNotNone(drawer)
        mobile_nav = drawer.find('nav')
        for text, path in expected_links.items():
            link = mobile_nav.find('a', string=lambda s: s and text in s)
            self.assertIsNotNone(link, f"Mobile link for '{text}' on /koleksi/ not found")
            if isinstance(path, tuple):
                self.assertTrue(any(link.get('href', '').endswith(p) for p in path), f"Mobile link '{text}' on /koleksi/ href mismatch: {link.get('href')}")
            else:
                self.assertTrue(link.get('href', '').endswith(path), f"Mobile link '{text}' on /koleksi/ href mismatch: {link.get('href')}")

    def test_brand_logo_links_to_homepage(self):
        for url in [BASE_URL + '/', KOLEKSI_URL]:
            html = urllib.request.urlopen(url).read().decode('utf-8')
            soup = BeautifulSoup(html, 'html.parser')
            header = soup.find('header', {'data-purpose': 'navigation-header'})
            brand_link = header.find('a', class_=lambda c: c and 'group' in c)
            self.assertIsNotNone(brand_link, f"Brand link not found at {url}")
            self.assertEqual(brand_link.get('href'), f"{BASE_URL}/")
            logo_img = brand_link.find('img')
            self.assertIsNotNone(logo_img, f"Logo image not found in brand link at {url}")
            self.assertTrue(logo_img.get('src', '').endswith('logo-umm.svg'))

    def test_mobile_menu_script_interaction_rules(self):
        self.assertIn("e.stopPropagation()", self.html)
        self.assertIn("!menu.contains(e.target)", self.html)
        self.assertIn("e.key === 'Escape'", self.html)
        self.assertIn("closeMenu()", self.html)
        self.assertIn("openMenu()", self.html)


class TestHomepageSectionAnchorsAndWidgets(unittest.TestCase):
    """Validation of section anchor IDs and synchronized widget links on homepage."""

    def setUp(self):
        self.html = urllib.request.urlopen(BASE_URL + '/').read().decode('utf-8')
        self.soup = BeautifulSoup(self.html, 'html.parser')

    def test_homepage_section_anchor_ids(self):
        # 1. id="layanan" on LibraryServices section
        sec_layanan = self.soup.find(id='layanan')
        self.assertIsNotNone(sec_layanan, "Section id='layanan' not found")
        self.assertEqual(sec_layanan.get('data-purpose'), 'library-services')

        # 2. id="research-support" on AI & Research section
        sec_research = self.soup.find(id='research-support')
        self.assertIsNotNone(sec_research, "Section id='research-support' not found")
        self.assertEqual(sec_research.get('data-purpose'), 'ai-and-research-support')

        # 3. id="ai-library" on AI card
        card_ai = self.soup.find(id='ai-library')
        self.assertIsNotNone(card_ai, "Element id='ai-library' not found")

        # 4. id="berita" on News & Agenda section
        sec_berita = self.soup.find(id='berita')
        self.assertIsNotNone(sec_berita, "Section id='berita' not found")
        self.assertEqual(sec_berita.get('data-purpose'), 'news-and-agenda')

        # 5. id="tentang-kami" in footer column 1
        col_tentang = self.soup.find(id='tentang-kami')
        self.assertIsNotNone(col_tentang, "Element id='tentang-kami' not found in footer")

        # 6. id="kontak" in footer column 4
        col_kontak = self.soup.find(id='kontak')
        self.assertIsNotNone(col_kontak, "Element id='kontak' not found in footer")

    def test_quick_access_widget_links(self):
        bar = self.soup.find('div', {'data-purpose': 'quick-access-bar'})
        self.assertIsNotNone(bar, "Quick access bar not found")

        expected_quick_links = {
            'OPAC': 'collection_type=book',
            'Repository': 'collection_type=repository',
            'e-Thesis': 'collection_type=thesis',
            'e-Resources': 'collection_type=journal',
            'AI Library': '#ai-library',
            'Ask Librarian': 'wa.me/6282143777735',
            'Booking Room': '#layanan',
            'Turnitin': 'wa.me/6282143777735',
        }

        for title_text, substr in expected_quick_links.items():
            card = None
            for a in bar.find_all('a'):
                title_span = a.find(class_='font-bold')
                if title_span and title_text in title_span.get_text():
                    card = a
                    break
            self.assertIsNotNone(card, f"Quick access card for '{title_text}' not found")
            self.assertIn(substr, card.get('href', ''), f"Quick access card '{title_text}' href mismatch: {card.get('href')}")

    def test_featured_collections_widget_links(self):
        fc = self.soup.find('section', {'data-purpose': 'featured-collections'})
        self.assertIsNotNone(fc, "Featured collections section not found")

        lihat_semua = fc.find('a', string=lambda s: s and 'Lihat Semua' in s)
        self.assertIsNotNone(lihat_semua, "Button 'Lihat Semua' not found in featured collections")
        self.assertTrue(lihat_semua.get('href', '').endswith('/koleksi/'), f"Lihat Semua should point to /koleksi/, got: {lihat_semua.get('href')}")

        # Controls: fc-carousel-prev and fc-carousel-next with proper aria-labels
        prev_btn = fc.find('button', class_=lambda c: c and 'fc-carousel-prev' in c)
        self.assertIsNotNone(prev_btn, "Button .fc-carousel-prev not found")
        self.assertEqual(prev_btn.get('aria-label'), 'Previous', "Prev button missing aria-label='Previous'")

        next_btn = fc.find('button', class_=lambda c: c and 'fc-carousel-next' in c)
        self.assertIsNotNone(next_btn, "Button .fc-carousel-next not found")
        self.assertEqual(next_btn.get('aria-label'), 'Next', "Next button missing aria-label='Next'")

        # Track: data-purpose="featured-collections-track"
        track = fc.find('div', {'data-purpose': 'featured-collections-track'})
        self.assertIsNotNone(track, "Track with data-purpose='featured-collections-track' not found")
        track_classes = track.get('class', [])
        self.assertIn('overflow-x-auto', track_classes)
        self.assertIn('no-scrollbar', track_classes)

        # Zero googleusercontent.com URLs in rendered output
        fc_html = str(fc)
        self.assertNotIn('googleusercontent.com', fc_html, "Found external googleusercontent URL in featured collections")

        # Cards have border-l-[3px] and fa-chevron-right
        cards = track.find_all('a', class_=lambda c: c and 'group' in c)
        self.assertGreaterEqual(len(cards), 5, "Expected at least 5 collection cards")
        for card in cards:
            href = card.get('href', '')
            self.assertNotEqual(href, '#', f"Card href must not be '#': {card.get_text(strip=True)}")
            self.assertTrue(href.startswith(BASE_URL), f"Card href should point to local collection URL, got: {href}")

            # Border-l-[3px] on cover container
            cover = card.find('div', class_=lambda c: c and 'border-l-[3px]' in c)
            self.assertIsNotNone(cover, f"Card '{card.get_text(strip=True)}' missing border-l-[3px] cover styling")

            # fa-chevron-right icon
            chevron = card.find('i', class_=lambda c: c and 'fa-chevron-right' in c)
            self.assertIsNotNone(chevron, f"Card '{card.get_text(strip=True)}' missing fa-chevron-right icon")

    def test_quick_access_local_links_http_200(self):
        bar = self.soup.find('div', {'data-purpose': 'quick-access-bar'})
        self.assertIsNotNone(bar)
        checked_count = 0
        for a in bar.find_all('a'):
            href = a.get('href', '')
            if href.startswith(BASE_URL):
                req = urllib.request.Request(href, headers={'User-Agent': 'Mozilla/5.0'})
                resp = urllib.request.urlopen(req)
                self.assertEqual(resp.getcode(), 200, f"Quick access link {href} failed")
                checked_count += 1
        self.assertGreaterEqual(checked_count, 6, "Expected at least 6 local quick access links to return 200")

    def test_featured_collections_card_links_http_200(self):
        fc = self.soup.find('section', {'data-purpose': 'featured-collections'})
        self.assertIsNotNone(fc)
        cards = fc.find_all('a', class_=lambda c: c and 'group' in c)
        self.assertGreaterEqual(len(cards), 5)
        for card in cards:
            href = card.get('href', '')
            if href.startswith(BASE_URL):
                req = urllib.request.Request(href, headers={'User-Agent': 'Mozilla/5.0'})
                resp = urllib.request.urlopen(req)
                self.assertEqual(resp.getcode(), 200, f"Featured collection card {href} failed")


if __name__ == "__main__":
    unittest.main()
