#!/usr/bin/env python3
"""
Test Suite: Layanan Page & Navigation Validation
Verifies the Layanan page (http://localhost:48823/layanan/) implementation
according to FigCraft node 896 design and specification.
"""

import os
import unittest
import urllib.request
from bs4 import BeautifulSoup

BASE_URL = os.environ.get("WORDPRESS_BASE_URL", "http://localhost:48823")
LAYANAN_URL = f"{BASE_URL}/layanan/"
KOLEKSI_URL = f"{BASE_URL}/koleksi/"


class TestLayananPageRouting(unittest.TestCase):
    """Validation of routing and HTTP response status."""

    def test_layanan_url_returns_http_200(self):
        res = urllib.request.urlopen(LAYANAN_URL)
        self.assertEqual(res.getcode(), 200, f"Expected 200 from {LAYANAN_URL}, got {res.getcode()}")
        self.assertIn("text/html", res.headers.get("Content-Type", ""))

    def test_layanan_url_without_trailing_slash_resolves(self):
        res = urllib.request.urlopen(f"{BASE_URL}/layanan")
        self.assertEqual(res.getcode(), 200, f"Expected 200 from {BASE_URL}/layanan, got {res.getcode()}")
        self.assertTrue(res.geturl().endswith('/layanan/'), f"Expected redirect to /layanan/, got {res.geturl()}")

    def test_layanan_page_purpose_marker_present(self):
        html = urllib.request.urlopen(LAYANAN_URL).read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        main = soup.find('main', {'data-purpose': 'layanan-page'})
        self.assertIsNotNone(main, "Main element with data-purpose='layanan-page' not found")


class TestHeaderNavigationState(unittest.TestCase):
    """Validation of active/inactive menu states on /layanan/, /koleksi/, and homepage /."""

    def setUp(self):
        self.layanan_html = urllib.request.urlopen(LAYANAN_URL).read().decode('utf-8')
        self.layanan_soup = BeautifulSoup(self.layanan_html, 'html.parser')

        self.home_html = urllib.request.urlopen(BASE_URL + '/').read().decode('utf-8')
        self.home_soup = BeautifulSoup(self.home_html, 'html.parser')

        self.koleksi_html = urllib.request.urlopen(KOLEKSI_URL).read().decode('utf-8')
        self.koleksi_soup = BeautifulSoup(self.koleksi_html, 'html.parser')

    def test_layanan_menu_active_on_layanan_page(self):
        nav = self.layanan_soup.find('header', {'data-purpose': 'navigation-header'}).find('nav')
        self.assertIsNotNone(nav, "Navigation element not found in header")

        layanan_link = nav.find('a', string=lambda s: s and 'Layanan' in s)
        self.assertIsNotNone(layanan_link, "Menu link 'Layanan' not found")
        classes = layanan_link.get('class', [])
        self.assertIn("text-brand-red", classes)
        self.assertIn("font-bold", classes)
        self.assertIn("border-b-2", classes)
        self.assertIn("border-brand-red", classes)
        self.assertIn("pb-1", classes)
        self.assertTrue(layanan_link['href'].endswith('/layanan/'))

        # Beranda & Koleksi should NOT be active
        beranda_link = nav.find('a', string=lambda s: s and 'Beranda' in s)
        self.assertIsNotNone(beranda_link, "Menu link 'Beranda' not found")
        self.assertNotIn("border-b-2", beranda_link.get('class', []))

        koleksi_link = nav.find('a', string=lambda s: s and 'Koleksi' in s)
        self.assertIsNotNone(koleksi_link, "Menu link 'Koleksi' not found")
        self.assertNotIn("border-b-2", koleksi_link.get('class', []))

    def test_mobile_menu_layanan_active_on_layanan_page(self):
        mobile_menu = self.layanan_soup.find('div', {'id': 'mobile-menu'})
        self.assertIsNotNone(mobile_menu, "Mobile menu element #mobile-menu not found")

        layanan_link = mobile_menu.find('a', string=lambda s: s and 'Layanan' in s)
        self.assertIsNotNone(layanan_link, "Mobile link 'Layanan' not found")
        classes = layanan_link.get('class', [])
        self.assertIn("text-brand-red", classes)
        self.assertIn("font-bold", classes)
        self.assertIn("bg-red-50/70", classes)
        self.assertTrue(layanan_link['href'].endswith('/layanan/'))

    def test_layanan_menu_inactive_on_homepage(self):
        nav = self.home_soup.find('header', {'data-purpose': 'navigation-header'}).find('nav')
        self.assertIsNotNone(nav, "Navigation element not found in header")

        beranda_link = nav.find('a', string=lambda s: s and 'Beranda' in s)
        self.assertIn("border-b-2", beranda_link.get('class', []))

        layanan_link = nav.find('a', string=lambda s: s and 'Layanan' in s)
        self.assertNotIn("border-b-2", layanan_link.get('class', []))
        self.assertTrue(layanan_link['href'].endswith('/layanan/'))

    def test_layanan_menu_inactive_on_koleksi_page(self):
        nav = self.koleksi_soup.find('header', {'data-purpose': 'navigation-header'}).find('nav')
        self.assertIsNotNone(nav, "Navigation element not found in header")

        koleksi_link = nav.find('a', string=lambda s: s and 'Koleksi' in s)
        self.assertIn("border-b-2", koleksi_link.get('class', []))

        layanan_link = nav.find('a', string=lambda s: s and 'Layanan' in s)
        self.assertNotIn("border-b-2", layanan_link.get('class', []))

    def test_layanan_menu_active_with_query_params(self):
        query_url = f"{LAYANAN_URL}?filter=riset"
        html = urllib.request.urlopen(query_url).read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        nav = soup.find('header', {'data-purpose': 'navigation-header'}).find('nav')
        layanan_link = nav.find('a', string=lambda s: s and 'Layanan' in s)
        self.assertIn("border-b-2", layanan_link.get('class', []))
        self.assertIn("text-brand-red", layanan_link.get('class', []))

        beranda_link = nav.find('a', string=lambda s: s and 'Beranda' in s)
        self.assertNotIn("border-b-2", beranda_link.get('class', []))

    def test_mobile_menu_inactive_on_homepage(self):
        mobile_menu = self.home_soup.find('div', {'id': 'mobile-menu'})
        self.assertIsNotNone(mobile_menu)
        layanan_link = mobile_menu.find('a', string=lambda s: s and 'Layanan' in s)
        self.assertIsNotNone(layanan_link)
        self.assertNotIn("bg-red-50/70", layanan_link.get('class', []))

        beranda_link = mobile_menu.find('a', string=lambda s: s and 'Beranda' in s)
        self.assertIn("bg-red-50/70", beranda_link.get('class', []))

    def test_mobile_menu_inactive_on_koleksi_page(self):
        mobile_menu = self.koleksi_soup.find('div', {'id': 'mobile-menu'})
        self.assertIsNotNone(mobile_menu)
        layanan_link = mobile_menu.find('a', string=lambda s: s and 'Layanan' in s)
        self.assertIsNotNone(layanan_link)
        self.assertNotIn("bg-red-50/70", layanan_link.get('class', []))

        koleksi_link = mobile_menu.find('a', string=lambda s: s and 'Koleksi' in s)
        self.assertIn("bg-red-50/70", koleksi_link.get('class', []))


class TestLayananHeroBanner(unittest.TestCase):
    """Validation of Hero Banner (Node 928) Title, Subtitle, and 3 Status Badges."""

    def setUp(self):
        html = urllib.request.urlopen(LAYANAN_URL).read().decode('utf-8')
        self.soup = BeautifulSoup(html, 'html.parser')
        self.hero = self.soup.find('section', {'data-purpose': 'layanan-hero'})

    def test_hero_section_exists(self):
        self.assertIsNotNone(self.hero, "Hero section not found")

    def test_hero_title_and_subtitle(self):
        title = self.hero.find('h1')
        self.assertIsNotNone(title, "Hero title h1 not found")
        self.assertIn("Layanan Perpustakaan UMM", title.text)

        p = self.hero.find('p')
        self.assertIsNotNone(p, "Hero subtitle p not found")
        self.assertIn("Portal layanan informasi terintegrasi", p.text)

    def test_hero_three_status_badges(self):
        badges_container = self.hero.find('div', {'data-purpose': 'hero-status-badges'})
        self.assertIsNotNone(badges_container, "Hero status badges container not found")
        badges = [b.text.strip() for b in badges_container.find_all('span')]
        self.assertEqual(len(badges), 3, f"Expected 3 status badges, got {len(badges)}: {badges}")

        self.assertTrue(any("Layanan Sirkulasi Buka" in b for b in badges), "Missing 'Layanan Sirkulasi Buka' badge")
        self.assertTrue(any("Akses Digital & E-Resources 24/7" in b or "Akses Digital &amp; E-Resources 24/7" in b for b in badges), "Missing 'Akses Digital & E-Resources 24/7' badge")
        self.assertTrue(any("Helpdesk & Konsultasi Online" in b or "Helpdesk &amp; Konsultasi Online" in b for b in badges), "Missing 'Helpdesk & Konsultasi Online' badge")


class TestFilterTabsBar(unittest.TestCase):
    """Validation of Filter Tabs Bar (Node 939) 5 tabs and default active state."""

    def setUp(self):
        html = urllib.request.urlopen(LAYANAN_URL).read().decode('utf-8')
        self.soup = BeautifulSoup(html, 'html.parser')
        self.tabs_section = self.soup.find('section', {'data-purpose': 'filter-tabs-section'})

    def test_tabs_section_exists(self):
        self.assertIsNotNone(self.tabs_section, "Filter tabs section not found")

    def test_five_filter_tabs_exist(self):
        buttons = self.tabs_section.find_all('button', {'class': lambda c: c and 'tab-filter-btn' in c})
        self.assertEqual(len(buttons), 5, f"Expected 5 filter tabs, got {len(buttons)}")

        expected_tabs = [
            ("all", "Semua Layanan"),
            ("sirkulasi", "Sirkulasi & Peminjaman"),
            ("riset", "Dukungan Riset & Turnitin"),
            ("bebas-pustaka", "Bebas Pustaka"),
            ("fasilitas", "Fasilitas & Ruang Belajar"),
        ]

        for expected_filter, expected_label in expected_tabs:
            matching = [b for b in buttons if b.get('data-filter') == expected_filter]
            self.assertEqual(len(matching), 1, f"Missing tab for filter '{expected_filter}'")
            self.assertIn(expected_label, matching[0].text)

    def test_semua_layanan_default_active(self):
        btn_all = self.tabs_section.find('button', {'data-filter': 'all'})
        self.assertIsNotNone(btn_all)
        self.assertEqual(btn_all.get('aria-selected'), 'true')
        classes = btn_all.get('class', [])
        self.assertIn("bg-[#880816]", classes)
        self.assertIn("text-white", classes)

    def test_filter_tabs_accessibility_attributes(self):
        tablist = self.tabs_section.find('div', {'role': 'tablist'})
        self.assertIsNotNone(tablist, "Element with role='tablist' not found")
        self.assertTrue(tablist.has_attr('aria-label'))

        buttons = tablist.find_all('button', {'role': 'tab'})
        self.assertEqual(len(buttons), 5, "Expected 5 buttons with role='tab'")

        for btn in buttons:
            self.assertEqual(btn.get('type'), 'button')
            self.assertIn(btn.get('aria-selected'), ['true', 'false'])
            self.assertTrue(btn.has_attr('data-filter'))


class TestServicesDirectoryGrid(unittest.TestCase):
    """Validation of Services Directory Grid (Node 950) 8 service cards."""

    def setUp(self):
        html = urllib.request.urlopen(LAYANAN_URL).read().decode('utf-8')
        self.soup = BeautifulSoup(html, 'html.parser')
        self.grid_section = self.soup.find('section', {'data-purpose': 'services-directory'})
        self.cards = self.soup.find_all('article', {'class': lambda c: c and 'service-card' in c})

    def test_directory_grid_exists(self):
        self.assertIsNotNone(self.grid_section, "Services directory grid section not found")

    def test_exact_eight_service_cards(self):
        self.assertEqual(len(self.cards), 8, f"Expected exactly 8 service cards, got {len(self.cards)}")

    def test_all_eight_cards_details(self):
        expected_cards = [
            {
                'id': 'sirkulasi',
                'category': 'sirkulasi',
                'title': 'Layanan Sirkulasi & Peminjaman',
                'tags': ['Lantai 2 Sirkulasi', 'Mandiri / Counter'],
                'cta': 'Panduan Peminjaman',
            },
            {
                'id': 'bebas-pustaka',
                'category': 'bebas-pustaka',
                'title': 'Layanan Bebas Pustaka Online',
                'tags': ['Online 100%', 'Syarat Wisuda'],
                'cta': 'Ajukan Bebas Pustaka',
            },
            {
                'id': 'turnitin',
                'category': 'riset',
                'title': 'Uji Kemiripan Naskah (Turnitin)',
                'tags': ['Hasil Cepat', 'Standar Kampus'],
                'cta': 'Kirim Naskah Cek',
            },
            {
                'id': 'bimtek',
                'category': 'riset',
                'title': 'Literasi Informasi & Bimtek',
                'tags': ['Reguler & Khusus', 'Gratis Sivitas'],
                'cta': 'Jadwal & Daftar Kelas',
            },
            {
                'id': 'ask-librarian',
                'category': 'riset',
                'title': 'Konsultasi Riset (Ask Librarian)',
                'tags': ['WhatsApp Hotline', 'Konsultasi 1-on-1'],
                'cta': 'Hubungi Pustakawan',
            },
            {
                'id': 'publikasi',
                'category': 'riset',
                'title': 'Dukungan Publikasi, DOI & ORCID',
                'tags': ['Dosen & Mahasiswa', 'Riset Unggul'],
                'cta': 'Panduan Registrasi',
            },
            {
                'id': 'reservasi',
                'category': 'fasilitas',
                'title': 'Reservasi Ruang & Fasilitas Belajar',
                'tags': ['Gedung Perpus', 'Booking Online'],
                'cta': 'Reservasi Ruangan',
            },
            {
                'id': 'ill',
                'category': 'sirkulasi',
                'title': 'Silang Layan Antarperpustakaan (ILL)',
                'tags': ['Jejaring Nasional', 'Koleksi Eksternal'],
                'cta': 'Ajukan Permohonan',
            },
        ]

        for exp in expected_cards:
            matching = [c for c in self.cards if c.get('data-card-id') == exp['id']]
            self.assertEqual(len(matching), 1, f"Card '{exp['id']}' not found")
            card = matching[0]

            self.assertEqual(card.get('data-category'), exp['category'], f"Category mismatch for {exp['id']}")
            h2 = card.find('h2')
            self.assertIsNotNone(h2)
            self.assertIn(exp['title'], h2.text)

            card_tags = [t.text.strip() for t in card.find_all('span', {'class': lambda c: c and 'rounded' in c and 'text-[10px]' in c})]
            for expected_tag in exp['tags']:
                self.assertIn(expected_tag, card_tags, f"Tag '{expected_tag}' missing from card {exp['id']}")

            cta_a = card.find('a')
            self.assertIsNotNone(cta_a)
            self.assertIn(exp['cta'], cta_a.text)

            desc = card.find('p')
            self.assertIsNotNone(desc)
            self.assertTrue(len(desc.text.strip()) > 30, f"Description too short for card {exp['id']}")

    def test_services_category_distribution(self):
        cat_counts = {}
        for card in self.cards:
            cat = card.get('data-category')
            cat_counts[cat] = cat_counts.get(cat, 0) + 1

        self.assertEqual(cat_counts.get('sirkulasi'), 2)
        self.assertEqual(cat_counts.get('riset'), 4)
        self.assertEqual(cat_counts.get('bebas-pustaka'), 1)
        self.assertEqual(cat_counts.get('fasilitas'), 1)
        self.assertEqual(sum(cat_counts.values()), 8)

    def test_service_cards_icon_styling(self):
        for card in self.cards:
            icon_container = card.find('div', {'class': lambda c: c and 'rounded-full' in c and 'bg-[#FAEAEB]' in c})
            self.assertIsNotNone(icon_container, f"Icon container with #FAEAEB missing in card {card.get('data-card-id')}")
            icon = icon_container.find('i')
            self.assertIsNotNone(icon, f"FontAwesome icon <i> missing in card {card.get('data-card-id')}")
            classes = icon.get('class', [])
            self.assertTrue(any('fa-' in c for c in classes), f"FontAwesome class missing in card {card.get('data-card-id')}")

    def test_service_cards_cta_buttons(self):
        for card in self.cards:
            cta = card.find('a')
            self.assertIsNotNone(cta, f"CTA link <a> missing in card {card.get('data-card-id')}")
            classes = cta.get('class', [])
            self.assertIn("bg-[#FAEAEB]", classes)
            self.assertIn("text-[#880816]", classes)
            arrow = cta.find('i', {'class': lambda c: c and 'fa-arrow-right' in c})
            self.assertIsNotNone(arrow, f"Arrow icon missing in CTA for card {card.get('data-card-id')}")

        ask_card = [c for c in self.cards if c.get('data-card-id') == 'ask-librarian'][0]
        ask_cta = ask_card.find('a')
        self.assertEqual(ask_cta['href'], 'https://wa.me/6282143777735')

    def test_service_cards_canonical_ids_and_scroll_margin(self):
        """Verify all 8 service cards have id equal to canonical slug and scroll-mt-24."""
        canonical_ids = [
            'sirkulasi',
            'bebas-pustaka',
            'turnitin',
            'bimtek',
            'ask-librarian',
            'publikasi',
            'reservasi',
            'ill',
        ]
        for expected_id in canonical_ids:
            card = self.soup.find('article', {'id': expected_id})
            self.assertIsNotNone(card, f"Service card with id='{expected_id}' not found")
            self.assertEqual(card.get('data-card-id'), expected_id)
            classes = card.get('class', [])
            self.assertIn('scroll-mt-24', classes, f"Card '{expected_id}' missing 'scroll-mt-24' class")
            self.assertIn('sm:scroll-mt-28', classes, f"Card '{expected_id}' missing 'sm:scroll-mt-28' class")
            self.assertIn('relative', classes, f"Card '{expected_id}' missing 'relative' class")

    def test_service_cards_alias_spans_exist(self):
        """Verify all 6 alias spans exist in the DOM with their IDs and scroll-mt-24."""
        expected_aliases = {
            'panduan-peminjaman': 'sirkulasi',
            'ajukan-bebas-pustaka': 'bebas-pustaka',
            'jadwal-bimtek': 'bimtek',
            'panduan-registrasi': 'publikasi',
            'reservasi-ruangan': 'reservasi',
            'ajukan-ill': 'ill',
        }
        for alias_id, parent_card_id in expected_aliases.items():
            span = self.soup.find('span', {'id': alias_id})
            self.assertIsNotNone(span, f"Alias span with id='{alias_id}' not found")
            classes = span.get('class', [])
            self.assertIn('scroll-mt-24', classes, f"Span '{alias_id}' missing 'scroll-mt-24' class")
            self.assertIn('sm:scroll-mt-28', classes, f"Span '{alias_id}' missing 'sm:scroll-mt-28' class")
            self.assertEqual(span.get('aria-hidden'), 'true')
            parent_card = span.find_parent('article')
            self.assertIsNotNone(parent_card, f"Span '{alias_id}' is not inside an article card")
            self.assertEqual(parent_card.get('id'), parent_card_id, f"Span '{alias_id}' parent id mismatch")


class TestHelpdeskHoursSection(unittest.TestCase):
    """Validation of Helpdesk & Hours Section (Node 1083)."""

    def setUp(self):
        html = urllib.request.urlopen(LAYANAN_URL).read().decode('utf-8')
        self.soup = BeautifulSoup(html, 'html.parser')
        self.section = self.soup.find('section', {'data-purpose': 'helpdesk-hours-section'})

    def test_helpdesk_section_exists(self):
        self.assertIsNotNone(self.section, "Helpdesk & hours section not found")

    def test_jam_layanan_column(self):
        h3 = self.section.find('h3', string=lambda s: s and 'Jam Layanan' in s)
        self.assertIsNotNone(h3, "Jam Layanan heading not found")
        text = self.section.get_text()
        self.assertIn("08.00 – 18.00 WIB", text)
        self.assertIn("08.00 – 12.00 WIB", text)
        self.assertIn("Minggu & Hari Libur Nasional : Tutup", text)

    def test_prosedur_akses_mandiri_column(self):
        h3 = self.section.find('h3', string=lambda s: s and 'Prosedur Akses' in s)
        self.assertIsNotNone(h3, "Prosedur Akses Mandiri heading not found")
        ol = self.section.find('ol')
        self.assertIsNotNone(ol, "Numbered list ol not found")
        items = [li.text.strip() for li in ol.find_all('li')]
        self.assertEqual(len(items), 3, f"Expected 3 procedure steps, got {len(items)}")
        self.assertIn("Siapkan KTM", items[0])
        self.assertIn("anjungan mandiri", items[1])
        self.assertIn("meja referensi", items[2])

    def test_hotline_whatsapp_column(self):
        h4 = self.section.find('h4', string=lambda s: s and 'Butuh Bantuan' in s)
        self.assertIsNotNone(h4, "Butuh Bantuan heading not found")
        wa_link = self.section.find('a', href=lambda h: h and 'wa.me/6282143777735' in h)
        self.assertIsNotNone(wa_link, "WhatsApp button link not found")
        self.assertIn("+62 821 4377 7735", wa_link.text)

    def test_whatsapp_button_attributes(self):
        wa_link = self.section.find('a', href=lambda h: h and 'wa.me/6282143777735' in h)
        self.assertIsNotNone(wa_link, "WhatsApp button link not found")
        self.assertEqual(wa_link.get('target'), '_blank')
        self.assertIn('noopener', wa_link.get('rel', []))
        self.assertIn('noreferrer', wa_link.get('rel', []))
        self.assertIsNotNone(wa_link.find('i', {'class': lambda c: c and 'fa-whatsapp' in c}))

    def test_helpdesk_hours_styling_and_classes(self):
        inner_card = self.section.find('div', {'class': lambda c: c and 'bg-slate-50' in c and 'rounded-2xl' in c})
        self.assertIsNotNone(inner_card, "Helpdesk inner card container not found")


class TestClientSideFilterScript(unittest.TestCase):
    """Validation of Client-Side Filter Script."""

    def test_script_tag_present(self):
        html = urllib.request.urlopen(LAYANAN_URL).read().decode('utf-8')
        self.assertIn("tab-filter-btn", html)
        self.assertIn("filterServices", html)
        self.assertIn("data-category", html)

    def test_anchor_scroll_and_filter_sync_script_present(self):
        """Verify script contains hashchange, highlightClasses, serviceMap, and scrollIntoView."""
        html = urllib.request.urlopen(LAYANAN_URL).read().decode('utf-8')
        self.assertIn("hashchange", html, "Script missing 'hashchange' event listener")
        self.assertIn("highlightClasses", html, "Script missing 'highlightClasses' definition")
        self.assertIn("serviceMap", html, "Script missing 'serviceMap' definition")
        self.assertIn("scrollIntoView", html, "Script missing 'scrollIntoView' navigation call")
        self.assertIn("ring-2", html, "Script missing highlight class 'ring-2'")
        self.assertIn("bg-red-50/40", html, "Script missing highlight class 'bg-red-50/40'")


class TestFooterIntegration(unittest.TestCase):
    """Validation of Site Footer on Layanan Page."""

    def test_footer_present(self):
        html = urllib.request.urlopen(LAYANAN_URL).read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        footer = soup.find('footer', {'data-purpose': 'site-footer'})
        self.assertIsNotNone(footer, "Site footer not found on Layanan page")


class TestLayananPageTokensAndMetadata(unittest.TestCase):
    """Validation of design tokens and structural layout matching FigCraft Node 896."""

    def setUp(self):
        html = urllib.request.urlopen(LAYANAN_URL).read().decode('utf-8')
        self.soup = BeautifulSoup(html, 'html.parser')

    def test_page_canvas_background(self):
        main = self.soup.find('main', {'data-purpose': 'layanan-page'})
        self.assertIsNotNone(main)
        self.assertIn("bg-[#fcfdfd]", main.get('class', []))

    def test_hero_gradient_tokens(self):
        hero = self.soup.find('section', {'data-purpose': 'layanan-hero'})
        self.assertIsNotNone(hero)
        classes = hero.get('class', [])
        self.assertIn("bg-gradient-to-r", classes)
        self.assertIn("from-[#58040d]", classes)
        self.assertIn("via-[#880816]", classes)
        self.assertIn("to-[#58040d]", classes)

    def test_services_grid_responsive_classes(self):
        grid = self.soup.find('div', {'id': 'services-grid'})
        self.assertIsNotNone(grid)
        classes = grid.get('class', [])
        self.assertIn("grid", classes)
        self.assertIn("grid-cols-1", classes)
        self.assertIn("md:grid-cols-2", classes)
        self.assertIn("gap-5", classes)


if __name__ == "__main__":
    unittest.main()
