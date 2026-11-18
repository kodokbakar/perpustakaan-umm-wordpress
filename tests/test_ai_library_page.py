#!/usr/bin/env python3
"""
Test Suite: AI Library Page Validation
Verifies the AI Library UMM page (http://localhost:48823/ai-library/)
according to FigCraft node 2699 ("AI Library - Desktop") design, specifications,
semantic landmarks, navigation states, and security checks.
"""

import os
import unittest
import urllib.request
import urllib.error
from urllib.parse import urlparse
from bs4 import BeautifulSoup

BASE_URL = os.environ.get("WORDPRESS_BASE_URL", "http://localhost:48823")
AI_LIBRARY_URL = f"{BASE_URL}/ai-library/"


class TestAILibraryRoutingAndSecurity(unittest.TestCase):
    """Validation of HTTP routing, status codes, and security sanitization."""

    def test_ai_library_url_returns_http_200(self):
        res = urllib.request.urlopen(AI_LIBRARY_URL)
        self.assertEqual(res.getcode(), 200, f"Expected 200 from {AI_LIBRARY_URL}, got {res.getcode()}")
        self.assertIn("text/html", res.headers.get("Content-Type", ""))

    def test_ai_library_url_without_trailing_slash_resolves(self):
        res = urllib.request.urlopen(f"{BASE_URL}/ai-library")
        self.assertEqual(res.getcode(), 200, f"Expected 200 from {BASE_URL}/ai-library, got {res.getcode()}")
        self.assertTrue(
            res.geturl().endswith('/ai-library/') or res.geturl().endswith('/ai-library'),
            f"Expected URL to end with /ai-library/ or /ai-library, got {res.geturl()}"
        )

    def test_non_existent_page_returns_404(self):
        try:
            urllib.request.urlopen(f"{BASE_URL}/non-existent-ai-library-qa-404/")
            self.fail("Expected 404 for completely non-existent page")
        except urllib.error.HTTPError as e:
            self.assertEqual(e.code, 404, f"Expected 404, got {e.code}")

    def test_ai_library_subpath_fallback_resolves(self):
        res = urllib.request.urlopen(f"{BASE_URL}/ai-library/subpath-test/")
        self.assertEqual(res.getcode(), 200)
        html = res.read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        self.assertIsNotNone(soup.find('main', {'data-purpose': 'ai-library-page'}))

    def test_query_parameters_safe_handling(self):
        for param in ["?q=machine+learning", "?s=iot", "?category=research", "?prompt=yudisium"]:
            res = urllib.request.urlopen(f"{AI_LIBRARY_URL}{param}")
            self.assertEqual(res.getcode(), 200, f"Expected 200 with param {param}")
            self.assertIn("text/html", res.headers.get("Content-Type", ""))

    def test_xss_query_param_sanitization(self):
        url = f"{AI_LIBRARY_URL}?s=%3Cscript%3Ealert('xss')%3C/script%3E"
        res = urllib.request.urlopen(url)
        self.assertEqual(res.getcode(), 200)
        html = res.read().decode('utf-8')
        self.assertNotIn("<script>alert('xss')</script>", html, "Raw script tags must not be reflected in HTML")

    def test_content_type_and_html_doctype(self):
        res = urllib.request.urlopen(AI_LIBRARY_URL)
        html = res.read().decode('utf-8')
        self.assertTrue(html.strip().startswith('<!doctype html>') or html.strip().startswith('<!DOCTYPE html>'))


class TestAILibrarySemanticLandmarks(unittest.TestCase):
    """Validation of semantic landmarks and document structure."""

    @classmethod
    def setUpClass(cls):
        html = urllib.request.urlopen(AI_LIBRARY_URL).read().decode('utf-8')
        cls.soup = BeautifulSoup(html, 'html.parser')

    def test_main_element_presence_and_attributes(self):
        main = self.soup.find('main', {'data-purpose': 'ai-library-page'})
        self.assertIsNotNone(main, "Main element with data-purpose='ai-library-page' not found")
        self.assertEqual(main.get('role'), 'main')
        self.assertEqual(main.get('id'), 'content')

    def test_hero_landmark_presence(self):
        hero = self.soup.find('section', {'data-purpose': 'ai-hero'})
        self.assertIsNotNone(hero, "Hero section with data-purpose='ai-hero' not found")

    def test_status_badges_landmark_presence(self):
        badges = self.soup.find('div', {'data-purpose': 'ai-status-badges'})
        self.assertIsNotNone(badges, "Status badges container with data-purpose='ai-status-badges' not found")

    def test_demo_notice_landmark_presence(self):
        notice = self.soup.find('div', {'data-purpose': 'ai-demo-notice'})
        self.assertIsNotNone(notice, "Demo notice container with data-purpose='ai-demo-notice' not found")

    def test_quick_prompts_landmark_presence(self):
        section = self.soup.find('section', {'data-purpose': 'ai-quick-prompts'})
        self.assertIsNotNone(section, "Quick prompts section with data-purpose='ai-quick-prompts' not found")

    def test_features_grid_landmark_presence(self):
        grid = self.soup.find('section', {'data-purpose': 'ai-features-grid'})
        self.assertIsNotNone(grid, "Features grid section with data-purpose='ai-features-grid' not found")

    def test_interactive_showcase_landmark_presence(self):
        showcase = self.soup.find('section', {'data-purpose': 'ai-interactive-showcase'})
        self.assertIsNotNone(showcase, "Showcase section with data-purpose='ai-interactive-showcase' not found")
        self.assertEqual(showcase.get('id'), 'interactive-showcase')

    def test_academic_integrity_landmark_presence(self):
        banner = self.soup.find('section', {'data-purpose': 'ai-integrity-banner'})
        self.assertIsNotNone(banner, "Integrity banner section with data-purpose='ai-integrity-banner' not found")
        self.assertEqual(banner.get('id'), 'academic-integrity')

    def test_header_and_footer_presence(self):
        header = self.soup.find('header', {'data-purpose': 'navigation-header'})
        self.assertIsNotNone(header, "Header with data-purpose='navigation-header' not found")
        footer = self.soup.find('footer', {'data-purpose': 'site-footer'})
        self.assertIsNotNone(footer, "Footer with data-purpose='site-footer' not found")


class TestAILibraryHeroAndNoticeContent(unittest.TestCase):
    """Validation of Hero section content and demo notice matching FigCraft Node 2699."""

    @classmethod
    def setUpClass(cls):
        html = urllib.request.urlopen(AI_LIBRARY_URL).read().decode('utf-8')
        cls.soup = BeautifulSoup(html, 'html.parser')
        cls.hero = cls.soup.find('section', {'data-purpose': 'ai-hero'})

    def test_breadcrumbs_structure_and_links(self):
        nav = self.hero.find('nav', {'aria-label': lambda a: a and 'Breadcrumb' in a})
        self.assertIsNotNone(nav, "Breadcrumb nav element not found in hero")
        links = nav.find_all('a')
        self.assertEqual(len(links), 2, "Expected 2 breadcrumb anchor links (Beranda, Layanan)")
        self.assertTrue(links[0].get('href').endswith('/'))
        self.assertIn('Beranda', links[0].get_text())
        self.assertTrue(links[1].get('href').endswith('/layanan/'))
        self.assertIn('Layanan', links[1].get_text())
        current = nav.find('span', {'aria-current': 'page'})
        self.assertIsNotNone(current, "Current breadcrumb span with aria-current='page' not found")
        self.assertIn('AI Library', current.get_text())

    def test_hero_title_and_subtitle(self):
        title = self.hero.find('h1')
        self.assertIsNotNone(title, "H1 title not found in hero")
        self.assertEqual(title.get_text(strip=True), 'AI Library UMM')

        subtitle = self.hero.find('p')
        self.assertIsNotNone(subtitle, "Hero subtitle paragraph not found")
        text = subtitle.get_text()
        self.assertIn('Asisten kecerdasan buatan terpadu', text)
        self.assertIn('Universitas Muhammadiyah Malang', text)

    def test_hero_status_badges_content(self):
        badges_container = self.hero.find('div', {'data-purpose': 'ai-status-badges'})
        self.assertIsNotNone(badges_container, "Status badges container not found")
        badges = badges_container.find_all('span')
        self.assertEqual(len(badges), 3, f"Expected 3 status badges, found {len(badges)}")

        expected_texts = [
            'Integrasi OPAC & Repositori Resmi UMM',
            'Rujukan Terverifikasi & Anti-Halusinasi',
            'Pedoman Etika & Integritas Akademik',
        ]
        for badge, expected in zip(badges, expected_texts):
            self.assertIn(expected, badge.get_text())

    def test_demo_notice_banner_content(self):
        notice = self.hero.find('div', {'data-purpose': 'ai-demo-notice'})
        self.assertIsNotNone(notice, "Demo notice container not found")
        text = notice.get_text()
        self.assertIn('Pratinjau Pengembangan (Simulasi Interaktif):', text)
        self.assertIn('tahap integrasi dengan pangkalan data OPAC & E-Theses UMM', text)


class TestAILibraryQuickPromptBar(unittest.TestCase):
    """Validation of Quick Prompt simulation bar matching FigCraft Node 2766/2774."""

    @classmethod
    def setUpClass(cls):
        html = urllib.request.urlopen(AI_LIBRARY_URL).read().decode('utf-8')
        cls.soup = BeautifulSoup(html, 'html.parser')
        cls.section = cls.soup.find('section', {'data-purpose': 'ai-quick-prompts'})

    def test_quick_input_form_and_attributes(self):
        form = self.section.find('form', id='ai-quick-form')
        self.assertIsNotNone(form, "Form #ai-quick-form not found")
        inp = form.find('input', id='ai-quick-input')
        self.assertIsNotNone(inp, "Input #ai-quick-input not found")
        self.assertEqual(inp.get('type'), 'text')
        self.assertIn('Tanyakan topik riset', inp.get('placeholder', ''))

    def test_quick_submit_button(self):
        btn = self.section.find('button', id='ai-quick-submit')
        self.assertIsNotNone(btn, "Submit button #ai-quick-submit not found")
        self.assertIn('Buka Chat Assistant', btn.get_text())

    def test_recommendation_label(self):
        label = self.section.find(lambda el: el.name == 'span' and 'Rekomendasi Pertanyaan:' in el.get_text())
        self.assertIsNotNone(label, "Recommendation label 'Rekomendasi Pertanyaan:' not found")

    def test_four_predefined_prompt_pills(self):
        pills = self.section.find_all('button', class_='ai-prompt-pill')
        self.assertEqual(len(pills), 4, f"Expected 4 prompt pills, found {len(pills)}")

        expected_prompts = [
            'Cari skripsi IoT pertanian di UMM',
            'Syarat surat bebas perpustakaan yudisium',
            'Panduan format sitasi Mendeley UMM',
            'Jadwal operasional perpus hari ini',
        ]
        for pill, expected in zip(pills, expected_prompts):
            self.assertEqual(pill.get('data-prompt'), expected)
            self.assertEqual(pill.get_text(strip=True), expected)


class TestAILibraryFeaturesDirectory(unittest.TestCase):
    """Validation of 4 Feature Directory Cards matching FigCraft Node 2784."""

    @classmethod
    def setUpClass(cls):
        html = urllib.request.urlopen(AI_LIBRARY_URL).read().decode('utf-8')
        cls.soup = BeautifulSoup(html, 'html.parser')
        cls.grid = cls.soup.find('section', {'data-purpose': 'ai-features-grid'})

    def test_features_directory_heading_and_description(self):
        h2 = self.grid.find('h2')
        self.assertIsNotNone(h2, "H2 heading not found in features grid")
        self.assertIn('Direktori Layanan & Fitur AI Library', h2.get_text())

    def test_four_features_count_and_ids(self):
        cards = self.grid.find_all('article', {'data-feature': True})
        self.assertEqual(len(cards), 4, f"Expected 4 feature cards, found {len(cards)}")
        feature_ids = [c.get('data-feature') for c in cards]
        expected_ids = ['chat-assistant', 'semantic-search', 'literature-synthesizer', 'academic-ethics']
        self.assertEqual(feature_ids, expected_ids)

    def test_chat_assistant_card(self):
        card = self.grid.find('article', {'data-feature': 'chat-assistant'})
        self.assertIsNotNone(card)
        self.assertIn('Tanya Pustakawan AI (Chat Assistant)', card.find('h3').get_text())
        badges = [b.get_text(strip=True) for b in card.find_all('span')]
        self.assertIn('Layanan 24/7', badges)
        self.assertIn('Terhubung OPAC & E-Theses', badges)
        cta = card.find('a')
        self.assertTrue(
            cta.get('href') == '#interactive-showcase' or cta.get('href').endswith('/ai-library/chat/') or cta.get('href').endswith('/ai-library/chat'),
            f"Expected CTA href to link to chat subpage or interactive showcase, got {cta.get('href')}"
        )
        self.assertIn('Buka AI Chat Assistant', cta.get_text())

    def test_semantic_search_card(self):
        card = self.grid.find('article', {'data-feature': 'semantic-search'})
        self.assertIsNotNone(card)
        self.assertIn('Pencarian Semantik Koleksi Ilmiah', card.find('h3').get_text())
        badges = [b.get_text(strip=True) for b in card.find_all('span')]
        self.assertIn('Berbasis Makna Topik', badges)
        self.assertIn('Akurasi Tematik Tinggi', badges)
        cta = card.find('a')
        self.assertTrue(cta.get('href').endswith('/koleksi/'))
        self.assertIn('Eksplorasi Pencarian Semantik', cta.get_text())

    def test_literature_synthesizer_card(self):
        card = self.grid.find('article', {'data-feature': 'literature-synthesizer'})
        self.assertIsNotNone(card)
        self.assertIn('Ringkasan & Ekstraksi Literatur', card.find('h3').get_text())
        badges = [b.get_text(strip=True) for b in card.find_all('span')]
        self.assertIn('Analisis Abstrak Skripsi', badges)
        self.assertIn('Deteksi Research Gap', badges)
        cta = card.find('a')
        self.assertTrue(cta.get('href').endswith('/research-support/'))
        self.assertIn('Pelajari Panduan Ringkasan', cta.get_text())

    def test_academic_ethics_card(self):
        card = self.grid.find('article', {'data-feature': 'academic-ethics'})
        self.assertIsNotNone(card)
        self.assertIn('Etika Penggunaan AI & Integritas UMM', card.find('h3').get_text())
        badges = [b.get_text(strip=True) for b in card.find_all('span')]
        self.assertIn('Pedoman Resmi UMM', badges)
        self.assertIn('Transparansi Sitasi', badges)
        cta = card.find('a')
        self.assertEqual(cta.get('href'), '#academic-integrity')
        self.assertIn('ai-smooth-scroll', cta.get('class', []))
        self.assertIn('Baca Pedoman Etika AI UMM', cta.get_text())


class TestAILibraryInteractiveShowcase(unittest.TestCase):
    """Validation of Interactive Showcase container matching FigCraft Node 2851."""

    @classmethod
    def setUpClass(cls):
        html = urllib.request.urlopen(AI_LIBRARY_URL).read().decode('utf-8')
        cls.soup = BeautifulSoup(html, 'html.parser')
        cls.showcase = cls.soup.find('section', {'data-purpose': 'ai-interactive-showcase'})

    def test_chat_dialog_preview_header_and_badge(self):
        h3 = self.showcase.find(lambda el: el.name == 'h3' and 'Simulasi Tanya Jawab Asisten AI' in el.get_text())
        self.assertIsNotNone(h3, "Title 'Simulasi Tanya Jawab Asisten AI' not found")
        badge = self.showcase.find(lambda el: el.name == 'span' and 'Terverifikasi Pangkalan Data UMM' in el.get_text())
        self.assertIsNotNone(badge, "Badge 'Terverifikasi Pangkalan Data UMM' not found")

    def test_dialog_stream_aria_live(self):
        stream = self.showcase.find('div', id='ai-dialog-stream')
        self.assertIsNotNone(stream, "Dialog stream container #ai-dialog-stream not found")
        self.assertEqual(stream.get('aria-live'), 'polite')

    def test_default_user_message_preview(self):
        user_span = self.showcase.find('span', id='ai-preview-user-text')
        self.assertIsNotNone(user_span, "User message preview span #ai-preview-user-text not found")
        self.assertIn('Machine Learning', user_span.get_text())

    def test_default_ai_message_preview(self):
        ai_div = self.showcase.find('div', id='ai-preview-ai-text')
        self.assertIsNotNone(ai_div, "AI message preview div #ai-preview-ai-text not found")
        self.assertIn('Ditemukan 14 koleksi buku fisik di Perpustakaan Pusat UMM', ai_div.get_text())

    def test_default_sources_chips(self):
        sources = self.showcase.find('div', id='ai-preview-sources')
        self.assertIsNotNone(sources, "Sources chips container #ai-preview-sources not found")
        chips = sources.find_all('span')
        self.assertGreaterEqual(len(chips), 2)
        chip_texts = [c.get_text(strip=True) for c in chips]
        self.assertTrue(any('Katalog OPAC Perpustakaan UMM' in t for t in chip_texts))
        self.assertTrue(any('Klasifikasi DDC: 006.3' in t for t in chip_texts))

    def test_cta_launcher_box_badge_and_title(self):
        badge = self.showcase.find(lambda el: el.name == 'span' and 'AI Library Full Suite' in el.get_text())
        self.assertIsNotNone(badge, "Badge 'AI Library Full Suite' not found")
        title = self.showcase.find(lambda el: el.name == 'h3' and 'Buka Asisten Percakapan AI Penuh' in el.get_text())
        self.assertIsNotNone(title, "Title 'Buka Asisten Percakapan AI Penuh' not found")

    def test_cta_launcher_feature_list(self):
        ul = self.showcase.find('ul')
        self.assertIsNotNone(ul, "Feature list ul not found in launcher box")
        items = [li.get_text(strip=True) for li in ul.find_all('li')]
        self.assertEqual(len(items), 3, "Expected 3 checklist items in launcher box")
        self.assertTrue(any('pencarian naskah repositori instan' in it for it in items))
        self.assertTrue(any('Ekstraksi sitasi' in it for it in items))
        self.assertTrue(any('SSO' in it for it in items))

    def test_cta_launcher_button(self):
        btn = self.showcase.find(lambda el: el.name in ['button', 'a'] and el.get('id') == 'ai-cta-launcher-btn')
        self.assertIsNotNone(btn, "Launcher button/link #ai-cta-launcher-btn not found")
        self.assertIn('Mulai Chat di Asisten AI', btn.get_text())
        if btn.name == 'a':
            self.assertTrue(
                btn.get('href').endswith('/ai-library/chat/') or btn.get('href').endswith('/ai-library/chat'),
                f"Expected launcher link to point to /ai-library/chat/, got {btn.get('href')}"
            )


class TestAILibraryAcademicIntegrityBanner(unittest.TestCase):
    """Validation of Academic Integrity notice banner matching FigCraft Node 2874."""

    @classmethod
    def setUpClass(cls):
        html = urllib.request.urlopen(AI_LIBRARY_URL).read().decode('utf-8')
        cls.soup = BeautifulSoup(html, 'html.parser')
        cls.banner = cls.soup.find('section', {'data-purpose': 'ai-integrity-banner'})

    def test_integrity_banner_heading_and_text(self):
        h3 = self.banner.find('h3')
        self.assertIsNotNone(h3, "H3 heading not found in integrity banner")
        self.assertIn('Prinsip Integritas Akademik & Batasan Layanan AI', h3.get_text())

        p = self.banner.find('p')
        self.assertIsNotNone(p, "Paragraph not found in integrity banner")
        self.assertIn('alat bantu penelusuran rujukan', p.get_text())
        self.assertIn('anti-plagiarisme', p.get_text())

    def test_integrity_banner_cta_link(self):
        link = self.banner.find('a')
        self.assertIsNotNone(link, "CTA link not found in integrity banner")
        self.assertTrue(link.get('href').endswith('/research-support/'))
        self.assertIn('Pelajari Regulasi Penulisan Ilmiah', link.get_text())


class TestAILibraryNavigationActiveStates(unittest.TestCase):
    """Validation of header navigation active states on AI Library page vs other pages."""

    @classmethod
    def setUpClass(cls):
        html_ai = urllib.request.urlopen(AI_LIBRARY_URL).read().decode('utf-8')
        cls.soup_ai = BeautifulSoup(html_ai, 'html.parser')

        html_home = urllib.request.urlopen(f"{BASE_URL}/").read().decode('utf-8')
        cls.soup_home = BeautifulSoup(html_home, 'html.parser')

        html_koleksi = urllib.request.urlopen(f"{BASE_URL}/koleksi/").read().decode('utf-8')
        cls.soup_koleksi = BeautifulSoup(html_koleksi, 'html.parser')

        html_layanan = urllib.request.urlopen(f"{BASE_URL}/layanan/").read().decode('utf-8')
        cls.soup_layanan = BeautifulSoup(html_layanan, 'html.parser')

        html_research = urllib.request.urlopen(f"{BASE_URL}/research-support/").read().decode('utf-8')
        cls.soup_research = BeautifulSoup(html_research, 'html.parser')

    def test_ai_library_desktop_nav_active_on_ai_page(self):
        header = self.soup_ai.find('header', {'data-purpose': 'navigation-header'})
        nav = header.find('nav', class_=lambda c: c and 'lg:flex' in c)
        ai_link = nav.find(lambda el: el.name == 'a' and 'AI Library' in el.get_text())
        self.assertIsNotNone(ai_link)
        classes = ai_link.get('class', [])
        self.assertIn('text-brand-red', classes)
        self.assertIn('font-bold', classes)
        self.assertIn('border-b-2', classes)

    def test_other_desktop_nav_inactive_on_ai_page(self):
        header = self.soup_ai.find('header', {'data-purpose': 'navigation-header'})
        nav = header.find('nav', class_=lambda c: c and 'lg:flex' in c)
        for label in ['Beranda', 'Koleksi', 'Layanan', 'Research Support', 'Berita', 'Tentang Kami', 'Kontak']:
            link = nav.find(lambda el: el.name == 'a' and label in el.get_text())
            self.assertIsNotNone(link, f"Desktop link for {label} not found")
            classes = link.get('class', [])
            self.assertNotIn('border-b-2', classes, f"Link {label} should not have border-b-2 on AI Library page")

    def test_ai_library_mobile_nav_active_on_ai_page(self):
        drawer = self.soup_ai.find('div', id='mobile-menu')
        nav = drawer.find('nav')
        ai_link = nav.find(lambda el: el.name == 'a' and 'AI Library' in el.get_text())
        self.assertIsNotNone(ai_link)
        classes = ai_link.get('class', [])
        self.assertIn('text-brand-red', classes)
        self.assertIn('font-bold', classes)
        self.assertTrue(any('bg-red-50' in c for c in classes))

    def test_other_mobile_nav_inactive_on_ai_page(self):
        drawer = self.soup_ai.find('div', id='mobile-menu')
        nav = drawer.find('nav')
        for label in ['Beranda', 'Koleksi', 'Layanan', 'Research Support', 'Berita', 'Tentang Kami', 'Kontak']:
            link = nav.find(lambda el: el.name == 'a' and label in el.get_text())
            self.assertIsNotNone(link, f"Mobile link for {label} not found")
            classes = link.get('class', [])
            self.assertFalse(any('bg-red-50' in c for c in classes), f"Mobile link {label} should not have bg-red-50 on AI Library page")

    def test_ai_library_desktop_nav_inactive_on_homepage(self):
        header = self.soup_home.find('header', {'data-purpose': 'navigation-header'})
        nav = header.find('nav', class_=lambda c: c and 'lg:flex' in c)
        ai_link = nav.find(lambda el: el.name == 'a' and 'AI Library' in el.get_text())
        self.assertIsNotNone(ai_link)
        self.assertNotIn('border-b-2', ai_link.get('class', []))

    def test_ai_library_mobile_nav_inactive_on_homepage(self):
        drawer = self.soup_home.find('div', id='mobile-menu')
        nav = drawer.find('nav')
        ai_link = nav.find(lambda el: el.name == 'a' and 'AI Library' in el.get_text())
        self.assertIsNotNone(ai_link)
        self.assertFalse(any('bg-red-50' in c for c in ai_link.get('class', [])))

    def test_ai_library_desktop_nav_inactive_on_koleksi_page(self):
        header = self.soup_koleksi.find('header', {'data-purpose': 'navigation-header'})
        nav = header.find('nav', class_=lambda c: c and 'lg:flex' in c)
        ai_link = nav.find(lambda el: el.name == 'a' and 'AI Library' in el.get_text())
        self.assertIsNotNone(ai_link)
        self.assertNotIn('border-b-2', ai_link.get('class', []))

    def test_ai_library_desktop_nav_inactive_on_layanan_page(self):
        header = self.soup_layanan.find('header', {'data-purpose': 'navigation-header'})
        nav = header.find('nav', class_=lambda c: c and 'lg:flex' in c)
        ai_link = nav.find(lambda el: el.name == 'a' and 'AI Library' in el.get_text())
        self.assertIsNotNone(ai_link)
        self.assertNotIn('border-b-2', ai_link.get('class', []))

    def test_ai_library_desktop_nav_inactive_on_research_support_page(self):
        header = self.soup_research.find('header', {'data-purpose': 'navigation-header'})
        nav = header.find('nav', class_=lambda c: c and 'lg:flex' in c)
        ai_link = nav.find(lambda el: el.name == 'a' and 'AI Library' in el.get_text())
        self.assertIsNotNone(ai_link)
        self.assertNotIn('border-b-2', ai_link.get('class', []))


class TestAILibraryClientScript(unittest.TestCase):
    """Validation of inline client script logic for simulation and interactions."""

    @classmethod
    def setUpClass(cls):
        cls.html = urllib.request.urlopen(AI_LIBRARY_URL).read().decode('utf-8')

    def test_mock_data_structure_in_script(self):
        self.assertIn('var mockData =', self.html)
        self.assertIn('iot:', self.html)
        self.assertIn('yudisium:', self.html)
        self.assertIn('mendeley:', self.html)
        self.assertIn('jadwal:', self.html)
        self.assertIn('default:', self.html)

    def test_event_listeners_in_script(self):
        self.assertIn('DOMContentLoaded', self.html)
        self.assertIn('ai-prompt-pill', self.html)
        self.assertIn('ai-quick-form', self.html)
        self.assertIn('ai-smooth-scroll', self.html)
        self.assertIn('ai-cta-launcher-btn', self.html)


if __name__ == '__main__':
    unittest.main(verbosity=2)
