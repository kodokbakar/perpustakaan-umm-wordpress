#!/usr/bin/env python3
"""
Test Suite: Research Support Page Validation
Verifies the Research Support & Publikasi Ilmiah page (http://localhost:48823/research-support/)
according to FigCraft node 2484 ("Research Support - Desktop") design and specifications.
"""

import os
import unittest
import urllib.request
import urllib.error
from urllib.parse import urlparse
from bs4 import BeautifulSoup

BASE_URL = os.environ.get("WORDPRESS_BASE_URL", "http://localhost:48823")
RESEARCH_URL = f"{BASE_URL}/research-support/"


class TestResearchSupportRouting(unittest.TestCase):
    """Validation of routing and HTTP response status."""

    def test_research_support_url_returns_http_200(self):
        res = urllib.request.urlopen(RESEARCH_URL)
        self.assertEqual(res.getcode(), 200, f"Expected 200 from {RESEARCH_URL}, got {res.getcode()}")
        self.assertIn("text/html", res.headers.get("Content-Type", ""))

    def test_research_support_url_without_trailing_slash_resolves(self):
        res = urllib.request.urlopen(f"{BASE_URL}/research-support")
        self.assertEqual(res.getcode(), 200, f"Expected 200 from {BASE_URL}/research-support, got {res.getcode()}")
        self.assertTrue(res.geturl().endswith('/research-support/'), f"Expected redirect to /research-support/, got {res.geturl()}")

    def test_non_existent_page_returns_404(self):
        try:
            urllib.request.urlopen(f"{BASE_URL}/non-existent-page-qa-test-404/")
            self.fail("Expected 404 for completely non-existent page")
        except urllib.error.HTTPError as e:
            self.assertEqual(e.code, 404, f"Expected 404, got {e.code}")

    def test_research_support_subpath_fallback_resolves(self):
        res = urllib.request.urlopen(f"{BASE_URL}/research-support/subpath-test/")
        self.assertEqual(res.getcode(), 200)
        html = res.read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        self.assertIsNotNone(soup.find('main', {'data-purpose': 'research-support-page'}))

    def test_query_parameters_safe_handling(self):
        for param in ["?category=database", "?category=turnitin", "?category=invalid_category", "?s=sitasi"]:
            res = urllib.request.urlopen(f"{RESEARCH_URL}{param}")
            self.assertEqual(res.getcode(), 200, f"Expected 200 with param {param}")
            self.assertIn("text/html", res.headers.get("Content-Type", ""))

    def test_xss_query_param_sanitization(self):
        url = f"{RESEARCH_URL}?category=%3Cscript%3Ealert(1)%3C/script%3E"
        res = urllib.request.urlopen(url)
        self.assertEqual(res.getcode(), 200)
        html = res.read().decode('utf-8')
        self.assertNotIn("<script>alert(1)</script>", html, "Raw script tags must not be reflected in HTML")


class TestSemanticLandmarks(unittest.TestCase):
    """Validation of semantic landmarks and document structure."""

    @classmethod
    def setUpClass(cls):
        html = urllib.request.urlopen(RESEARCH_URL).read().decode('utf-8')
        cls.soup = BeautifulSoup(html, 'html.parser')

    def test_main_element_presence_and_attributes(self):
        main = self.soup.find('main', {'data-purpose': 'research-support-page'})
        self.assertIsNotNone(main, "Main element with data-purpose='research-support-page' not found")
        self.assertEqual(main.get('role'), 'main')
        self.assertEqual(main.get('id'), 'content')

    def test_research_hero_landmark(self):
        hero = self.soup.find('section', {'data-purpose': 'research-hero'})
        self.assertIsNotNone(hero, "Hero section with data-purpose='research-hero' not found")

    def test_filter_tabs_landmark(self):
        filter_tabs = self.soup.find('section', {'data-purpose': 'filter-tabs-section'})
        self.assertIsNotNone(filter_tabs, "Filter tabs section with data-purpose='filter-tabs-section' not found")

    def test_services_directory_landmark(self):
        directory = self.soup.find('section', {'data-purpose': 'services-directory'})
        self.assertIsNotNone(directory, "Services directory section with data-purpose='services-directory' not found")

    def test_academic_databases_strip_landmark(self):
        strip = self.soup.find('section', {'data-purpose': 'academic-databases-strip'})
        self.assertIsNotNone(strip, "Academic databases strip with data-purpose='academic-databases-strip' not found")
        self.assertEqual(strip.get('id'), 'academic-databases')

    def test_consultation_cta_banner_landmark(self):
        cta = self.soup.find('section', {'data-purpose': 'consultation-cta-banner'})
        self.assertIsNotNone(cta, "Consultation CTA banner with data-purpose='consultation-cta-banner' not found")

    def test_header_and_footer_presence(self):
        header = self.soup.find('header', {'data-purpose': 'navigation-header'})
        self.assertIsNotNone(header, "Header with data-purpose='navigation-header' not found")
        footer = self.soup.find('footer', {'data-purpose': 'site-footer'})
        self.assertIsNotNone(footer, "Footer with data-purpose='site-footer' not found")


class TestHeroSectionContent(unittest.TestCase):
    """Validation of the Hero section: breadcrumb, title, subtitle, and status badges."""

    @classmethod
    def setUpClass(cls):
        html = urllib.request.urlopen(RESEARCH_URL).read().decode('utf-8')
        cls.soup = BeautifulSoup(html, 'html.parser')
        cls.hero = cls.soup.find('section', {'data-purpose': 'research-hero'})

    def test_breadcrumb_links_and_hierarchy(self):
        nav = self.hero.find('nav', {'aria-label': lambda a: a and 'breadcrumb' in a.lower()})
        self.assertIsNotNone(nav, "Breadcrumb navigation element not found")

        links = nav.find_all('a')
        self.assertGreaterEqual(len(links), 2, "Breadcrumbs must have at least 2 link ancestors")

        beranda_link = nav.find('a', string=lambda s: s and 'Beranda' in s)
        self.assertIsNotNone(beranda_link, "Breadcrumb link 'Beranda' not found")
        self.assertTrue(beranda_link['href'].endswith('/'), f"Beranda href mismatch: {beranda_link['href']}")

        layanan_link = nav.find('a', string=lambda s: s and 'Layanan' in s)
        self.assertIsNotNone(layanan_link, "Breadcrumb link 'Layanan' not found")
        self.assertTrue(layanan_link['href'].endswith('/layanan/'), f"Layanan href mismatch: {layanan_link['href']}")

        current_span = nav.find('span', {'aria-current': 'page'})
        self.assertIsNotNone(current_span, "Current page span with aria-current='page' not found")
        self.assertIn("Research Support", current_span.get_text())

    def test_hero_title_and_subtitle(self):
        h1 = self.hero.find('h1')
        self.assertIsNotNone(h1, "H1 element not found in Hero")
        self.assertIn("Research Support & Publikasi Ilmiah", h1.get_text())

        subtitle = self.hero.find('p')
        self.assertIsNotNone(subtitle, "Subtitle paragraph not found in Hero")
        sub_text = subtitle.get_text()
        self.assertIn("Layanan pendampingan riset terpadu", sub_text)
        self.assertIn("Universitas Muhammadiyah Malang", sub_text)

    def test_hero_status_badges(self):
        badges_container = self.hero.find('div', {'data-purpose': 'hero-status-badges'})
        self.assertIsNotNone(badges_container, "Hero status badges container not found")

        text = badges_container.get_text()
        self.assertIn("Akses Database Scopus & E-Journal 24/7", text)
        self.assertIn("Cek Turnitin & Plagiarisme Resmi UMM", text)
        self.assertIn("Konsultasi 1-on-1 Pustakawan Riset", text)


class TestFilterTabs(unittest.TestCase):
    """Validation of Filter Tabs bar and tab buttons."""

    @classmethod
    def setUpClass(cls):
        html = urllib.request.urlopen(RESEARCH_URL).read().decode('utf-8')
        cls.soup = BeautifulSoup(html, 'html.parser')
        cls.section = cls.soup.find('section', {'data-purpose': 'filter-tabs-section'})

    def test_tablist_attributes(self):
        tablist = self.section.find('div', {'role': 'tablist'})
        self.assertIsNotNone(tablist, "Div with role='tablist' not found")
        self.assertEqual(tablist.get('aria-label'), "Filter Layanan Riset")

    def test_filter_tab_buttons_count_and_keys(self):
        buttons = self.section.find_all('button', {'role': 'tab'})
        self.assertEqual(len(buttons), 6, f"Expected 6 tab buttons, found {len(buttons)}")

        expected_filters = ['all', 'database', 'reference', 'turnitin', 'manuskrip', 'profiling']
        actual_filters = [b.get('data-filter') for b in buttons]
        self.assertEqual(actual_filters, expected_filters, "Mismatch in filter tab data-filter values")

    def test_default_active_filter_tab(self):
        all_btn = self.section.find('button', {'data-filter': 'all'})
        self.assertIsNotNone(all_btn)
        self.assertEqual(all_btn.get('aria-selected'), 'true')
        classes = all_btn.get('class', [])
        self.assertIn('bg-[#AB1121]', classes)
        self.assertIn('text-white', classes)

        other_buttons = [b for b in self.section.find_all('button', {'role': 'tab'}) if b.get('data-filter') != 'all']
        for btn in other_buttons:
            self.assertEqual(btn.get('aria-selected'), 'false')
            b_classes = btn.get('class', [])
            self.assertIn('bg-[#F8FAFC]', b_classes)
            self.assertIn('text-slate-600', b_classes)


class TestResearchServicesDirectory(unittest.TestCase):
    """Validation of the 6 Research Service cards."""

    @classmethod
    def setUpClass(cls):
        html = urllib.request.urlopen(RESEARCH_URL).read().decode('utf-8')
        cls.soup = BeautifulSoup(html, 'html.parser')
        cls.section = cls.soup.find('section', {'data-purpose': 'services-directory'})

    def test_grid_container_exists(self):
        grid = self.section.find('div', {'id': 'research-services-grid'})
        self.assertIsNotNone(grid, "Grid container #research-services-grid not found")

    def test_services_card_count(self):
        cards = self.section.find_all('article', class_=lambda c: c and 'research-service-card' in c)
        self.assertEqual(len(cards), 6, f"Expected exactly 6 service cards, found {len(cards)}")

    def test_service_card_database(self):
        card = self.section.find('article', {'data-card-id': 'database'})
        self.assertIsNotNone(card, "Card with data-card-id='database' not found")
        self.assertEqual(card.get('data-category'), 'database')

        h2 = card.find('h2')
        self.assertEqual(h2.get_text(strip=True), "Akses E-Journal & Database Internasional")

        icon = card.find('i', class_=lambda c: c and 'fa-database' in c)
        self.assertIsNotNone(icon, "Icon fa-database not found")

        tags_text = card.get_text()
        self.assertIn("Scopus & ScienceDirect", tags_text)
        self.assertIn("Akses Kampus & Remote (VPN)", tags_text)

        cta = card.find('a')
        self.assertIsNotNone(cta)
        self.assertIn("Lihat Daftar Database E-Journal", cta.get_text())
        self.assertEqual(cta.get('href'), "#academic-databases")
        self.assertIsNone(cta.get('target'))

    def test_service_card_turnitin(self):
        card = self.section.find('article', {'data-card-id': 'turnitin'})
        self.assertIsNotNone(card, "Card with data-card-id='turnitin' not found")
        self.assertEqual(card.get('data-category'), 'turnitin')

        h2 = card.find('h2')
        self.assertEqual(h2.get_text(strip=True), "Pemeriksaan Similaritas (Turnitin)")

        icon = card.find('i', class_=lambda c: c and 'fa-shield-halved' in c)
        self.assertIsNotNone(icon, "Icon fa-shield-halved not found")

        tags_text = card.get_text()
        self.assertIn("Hasil Cepat < 24 Jam", tags_text)
        self.assertIn("Bebas Biaya Mahasiswa", tags_text)

        cta = card.find('a')
        self.assertIsNotNone(cta)
        self.assertIn("Kirim Berkas untuk Uji Kemiripan", cta.get_text())
        self.assertTrue(cta.get('href').endswith('/layanan/#turnitin'))

    def test_service_card_reference(self):
        card = self.section.find('article', {'data-card-id': 'reference'})
        self.assertIsNotNone(card, "Card with data-card-id='reference' not found")
        self.assertEqual(card.get('data-category'), 'reference')

        h2 = card.find('h2')
        self.assertEqual(h2.get_text(strip=True), "Bimbingan Reference Manager")

        icon = card.find('i', class_=lambda c: c and 'fa-book-open' in c)
        self.assertIsNotNone(icon, "Icon fa-book-open not found")

        tags_text = card.get_text()
        self.assertIn("Mendeley / Zotero / EndNote", tags_text)
        self.assertIn("Gaya Sitasi APA & IEEE", tags_text)

        cta = card.find('a')
        self.assertIsNotNone(cta)
        self.assertIn("Unduh Panduan & Ikuti Bimbingan", cta.get_text())
        self.assertTrue(cta.get('href').endswith('/layanan/#jadwal-bimtek'))

    def test_service_card_manuskrip(self):
        card = self.section.find('article', {'data-card-id': 'manuskrip'})
        self.assertIsNotNone(card, "Card with data-card-id='manuskrip' not found")
        self.assertEqual(card.get('data-category'), 'manuskrip')

        h2 = card.find('h2')
        self.assertEqual(h2.get_text(strip=True), "Klinik Manuskrip & Konsultasi Jurnal")

        icon = card.find('i', class_=lambda c: c and 'fa-file-lines' in c)
        self.assertIsNotNone(icon, "Icon fa-file-lines not found")

        tags_text = card.get_text()
        self.assertIn("Konsultasi 1-on-1", tags_text)
        self.assertIn("Journal Finder Support", tags_text)

        cta = card.find('a')
        self.assertIsNotNone(cta)
        self.assertIn("Jadwalkan Konsultasi Manuskrip", cta.get_text())
        self.assertTrue(cta.get('href').startswith("https://wa.me/6282143777735"))
        self.assertEqual(cta.get('target'), "_blank")
        self.assertIn("noopener", cta.get('rel', []))
        self.assertIn("noreferrer", cta.get('rel', []))

    def test_service_card_profiling(self):
        card = self.section.find('article', {'data-card-id': 'profiling'})
        self.assertIsNotNone(card, "Card with data-card-id='profiling' not found")
        self.assertEqual(card.get('data-category'), 'profiling')

        h2 = card.find('h2')
        self.assertEqual(h2.get_text(strip=True), "Author Profiling & Sinkronisasi SINTA")

        icon = card.find('i', class_=lambda c: c and 'fa-award' in c)
        self.assertIsNotNone(icon, "Icon fa-award not found")

        tags_text = card.get_text()
        self.assertIn("Dosen & Peneliti UMM", tags_text)
        self.assertIn("Sinkronisasi ORCID & Scopus", tags_text)

        cta = card.find('a')
        self.assertIsNotNone(cta)
        self.assertIn("Panduan & Bantuan Sinkronisasi", cta.get_text())
        self.assertTrue(cta.get('href').endswith('/layanan/#panduan-registrasi'))

    def test_service_card_theses(self):
        card = self.section.find('article', {'data-card-id': 'theses'})
        self.assertIsNotNone(card, "Card with data-card-id='theses' not found")
        self.assertEqual(card.get('data-category'), 'database')

        h2 = card.find('h2')
        self.assertEqual(h2.get_text(strip=True), "Repositori Institusi & UMM E-Theses")

        icon = card.find('i', class_=lambda c: c and 'fa-graduation-cap' in c)
        self.assertIsNotNone(icon, "Icon fa-graduation-cap not found")

        tags_text = card.get_text()
        self.assertIn("Open Access", tags_text)
        self.assertIn("Arsip Karya Ilmiah UMM", tags_text)

        cta = card.find('a')
        self.assertIsNotNone(cta)
        self.assertIn("Jelajahi Repositori Institusi", cta.get_text())
        self.assertEqual(cta.get('href'), "https://eprints.umm.ac.id")
        self.assertEqual(cta.get('target'), "_blank")
        self.assertIn("noopener", cta.get('rel', []))
        self.assertIn("noreferrer", cta.get('rel', []))


class TestAcademicDatabasesStrip(unittest.TestCase):
    """Validation of the 7 Academic Databases strip and external links."""

    @classmethod
    def setUpClass(cls):
        html = urllib.request.urlopen(RESEARCH_URL).read().decode('utf-8')
        cls.soup = BeautifulSoup(html, 'html.parser')
        cls.section = cls.soup.find('section', {'data-purpose': 'academic-databases-strip'})

    def test_academic_databases_strip_content(self):
        h3 = self.section.find('h3')
        self.assertIsNotNone(h3)
        self.assertIn("Database Riset & E-Journal Internasional Terlanggan UMM", h3.get_text())

        p = self.section.find('p')
        self.assertIsNotNone(p)
        self.assertIn("Single Sign-On (SSO) & VPN Perpustakaan", p.get_text())

    def test_all_seven_databases_rendered(self):
        links = self.section.find_all('a')
        self.assertEqual(len(links), 7, f"Expected 7 database links, found {len(links)}")

        expected_dbs = {
            'Scopus': 'https://www.scopus.com',
            'ScienceDirect': 'https://www.sciencedirect.com',
            'IEEE Xplore': 'https://ieeexplore.ieee.org',
            'SINTA Kemdikbud': 'https://sinta.kemdikbud.go.id',
            'SpringerLink': 'https://link.springer.com',
            'Wiley Online': 'https://onlinelibrary.wiley.com',
            'Emerald Insight': 'https://www.emerald.com/insight',
        }

        for name, expected_url in expected_dbs.items():
            matching = [a for a in links if name in a.get_text()]
            self.assertTrue(len(matching) >= 1, f"Database link for '{name}' not found")
            link = matching[0]
            self.assertEqual(link.get('href'), expected_url, f"URL mismatch for {name}")
            self.assertEqual(link.get('target'), "_blank", f"Expected target='_blank' for {name}")
            rel_val = link.get('rel', [])
            self.assertIn("noopener", rel_val, f"Expected rel to contain 'noopener' for {name}")
            self.assertIn("noreferrer", rel_val, f"Expected rel to contain 'noreferrer' for {name}")
            icon = link.find('i', class_=lambda c: c and 'fa-arrow-up-right-from-square' in c)
            self.assertIsNotNone(icon, f"External link icon not found for {name}")


class TestConsultationCtaBanner(unittest.TestCase):
    """Validation of Consultation CTA Banner and actions."""

    @classmethod
    def setUpClass(cls):
        html = urllib.request.urlopen(RESEARCH_URL).read().decode('utf-8')
        cls.soup = BeautifulSoup(html, 'html.parser')
        cls.section = cls.soup.find('section', {'data-purpose': 'consultation-cta-banner'})

    def test_consultation_cta_heading_and_description(self):
        h3 = self.section.find('h3')
        self.assertIsNotNone(h3)
        self.assertIn("Butuh Bimbingan Riset Personal atau Bantuan Sitasi Khusus?", h3.get_text())

        p = self.section.find('p')
        self.assertIsNotNone(p)
        self.assertIn("Ruang Referensi Lt. 2", p.get_text())

    def test_consultation_whatsapp_action_button(self):
        wa_link = self.section.find('a', href=lambda h: h and 'wa.me' in h)
        self.assertIsNotNone(wa_link, "WhatsApp CTA link not found")
        self.assertTrue(wa_link.get('href').startswith("https://wa.me/6282143777735"))
        self.assertIn("Hubungi Pustakawan Riset", wa_link.get_text())
        self.assertEqual(wa_link.get('target'), "_blank")
        self.assertIn("noopener", wa_link.get('rel', []))
        self.assertIn("noreferrer", wa_link.get('rel', []))
        icon = wa_link.find('i', class_=lambda c: c and 'fa-whatsapp' in c)
        self.assertIsNotNone(icon, "WhatsApp icon not found")

    def test_consultation_workshop_action_button(self):
        workshop_link = self.section.find('a', href=lambda h: h and 'layanan/#jadwal-bimtek' in h)
        self.assertIsNotNone(workshop_link, "Workshop CTA link not found")
        self.assertIn("Jadwal Workshop & Pelatihan", workshop_link.get_text())
        self.assertTrue(workshop_link.get('href').endswith('/layanan/#jadwal-bimtek'))
        icon = workshop_link.find('i', class_=lambda c: c and 'fa-calendar-check' in c)
        self.assertIsNotNone(icon, "Calendar icon not found")


class TestNavigationActiveStates(unittest.TestCase):
    """Validation of header navigation active states on Research Support, Home, Koleksi, and Layanan."""

    @classmethod
    def setUpClass(cls):
        cls.research_html = urllib.request.urlopen(RESEARCH_URL).read().decode('utf-8')
        cls.research_soup = BeautifulSoup(cls.research_html, 'html.parser')

        cls.home_html = urllib.request.urlopen(f"{BASE_URL}/").read().decode('utf-8')
        cls.home_soup = BeautifulSoup(cls.home_html, 'html.parser')

        cls.koleksi_html = urllib.request.urlopen(f"{BASE_URL}/koleksi/").read().decode('utf-8')
        cls.koleksi_soup = BeautifulSoup(cls.koleksi_html, 'html.parser')

        cls.layanan_html = urllib.request.urlopen(f"{BASE_URL}/layanan/").read().decode('utf-8')
        cls.layanan_soup = BeautifulSoup(cls.layanan_html, 'html.parser')

    def test_research_support_menu_active_on_research_support_page(self):
        nav = self.research_soup.find('header', {'data-purpose': 'navigation-header'}).find('nav', class_=lambda c: c and 'lg:flex' in c)
        self.assertIsNotNone(nav, "Desktop nav element not found in header")

        rs_link = nav.find('a', string=lambda s: s and 'Research Support' in s)
        self.assertIsNotNone(rs_link, "Menu link 'Research Support' not found")
        classes = rs_link.get('class', [])
        self.assertIn("text-brand-red", classes)
        self.assertIn("font-bold", classes)
        self.assertIn("border-b-2", classes)
        self.assertIn("border-brand-red", classes)
        self.assertIn("pb-1", classes)
        self.assertTrue(rs_link['href'].endswith('/research-support/'))

        # Verify other links are NOT active
        for name in ['Beranda', 'Koleksi', 'Layanan', 'Berita', 'Tentang Kami', 'Kontak']:
            link = nav.find('a', string=lambda s, n=name: s and n in s)
            self.assertIsNotNone(link, f"Nav link '{name}' not found")
            self.assertNotIn("border-b-2", link.get('class', []))

    def test_mobile_drawer_research_support_active_on_page(self):
        drawer = self.research_soup.find('div', id='mobile-menu')
        self.assertIsNotNone(drawer, "Mobile menu drawer #mobile-menu not found")
        nav = drawer.find('nav')
        self.assertIsNotNone(nav)

        rs_link = nav.find('a', string=lambda s: s and 'Research Support' in s)
        self.assertIsNotNone(rs_link, "Mobile link 'Research Support' not found")
        classes = rs_link.get('class', [])
        self.assertIn("text-brand-red", classes)
        self.assertIn("font-bold", classes)
        self.assertIn("bg-red-50/70", classes)
        self.assertTrue(rs_link['href'].endswith('/research-support/'))

        # Verify other mobile links are NOT active
        for name in ['Beranda', 'Koleksi', 'Layanan', 'Berita', 'Tentang Kami', 'Kontak']:
            link = nav.find('a', string=lambda s, n=name: s and n in s)
            self.assertIsNotNone(link, f"Mobile nav link '{name}' not found")
            self.assertNotIn("bg-red-50/70", link.get('class', []))

    def test_research_support_menu_inactive_on_homepage(self):
        nav = self.home_soup.find('header', {'data-purpose': 'navigation-header'}).find('nav', class_=lambda c: c and 'lg:flex' in c)
        rs_link = nav.find('a', string=lambda s: s and 'Research Support' in s)
        self.assertIsNotNone(rs_link)
        self.assertNotIn("border-b-2", rs_link.get('class', []))

        # Beranda should be active on homepage
        beranda_link = nav.find('a', string=lambda s: s and 'Beranda' in s)
        self.assertIn("border-b-2", beranda_link.get('class', []))

    def test_research_support_menu_inactive_on_koleksi_page(self):
        nav = self.koleksi_soup.find('header', {'data-purpose': 'navigation-header'}).find('nav', class_=lambda c: c and 'lg:flex' in c)
        rs_link = nav.find('a', string=lambda s: s and 'Research Support' in s)
        self.assertIsNotNone(rs_link)
        self.assertNotIn("border-b-2", rs_link.get('class', []))

        # Koleksi should be active on /koleksi/
        koleksi_link = nav.find('a', string=lambda s: s and 'Koleksi' in s)
        self.assertIn("border-b-2", koleksi_link.get('class', []))

    def test_research_support_menu_inactive_on_layanan_page(self):
        nav = self.layanan_soup.find('header', {'data-purpose': 'navigation-header'}).find('nav', class_=lambda c: c and 'lg:flex' in c)
        rs_link = nav.find('a', string=lambda s: s and 'Research Support' in s)
        self.assertIsNotNone(rs_link)
        self.assertNotIn("border-b-2", rs_link.get('class', []))

        # Layanan should be active on /layanan/
        layanan_link = nav.find('a', string=lambda s: s and 'Layanan' in s)
        self.assertIn("border-b-2", layanan_link.get('class', []))


class TestClientSideFilteringScript(unittest.TestCase):
    """Validation of Client-side Vanilla JS Filter Script."""

    @classmethod
    def setUpClass(cls):
        cls.html = urllib.request.urlopen(RESEARCH_URL).read().decode('utf-8')

    def test_vanilla_js_filter_script_is_present(self):
        self.assertIn("DOMContentLoaded", self.html)
        self.assertIn(".tab-filter-btn", self.html)
        self.assertIn(".research-service-card", self.html)
        self.assertIn("data-filter", self.html)
        self.assertIn("data-category", self.html)
        self.assertIn("URLSearchParams", self.html)


if __name__ == '__main__':
    unittest.main()
