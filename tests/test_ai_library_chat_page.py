#!/usr/bin/env python3
"""
Test Suite: AI Library Chat Assistant Page Validation
Verifies the AI Library Chat subpage (http://localhost:48823/ai-library/chat/)
according to FigCraft Node 2700 ("AI Library Chat Assistant") design, specifications,
semantic landmarks, two-way deep-linking, routing non-hijack, navigation states,
and security sanitization checks.
"""

import os
import unittest
import urllib.request
import urllib.error
from urllib.parse import urlparse
from bs4 import BeautifulSoup

BASE_URL = os.environ.get("WORDPRESS_BASE_URL", "http://localhost:48823")
AI_CHAT_URL = f"{BASE_URL}/ai-library/chat/"
AI_PORTAL_URL = f"{BASE_URL}/ai-library/"


class TestAIChatRoutingAndNonHijack(unittest.TestCase):
    """Validation of HTTP routing, status codes, and routing non-hijack."""

    def test_chat_url_trailing_slash_returns_200(self):
        res = urllib.request.urlopen(AI_CHAT_URL)
        self.assertEqual(res.getcode(), 200, f"Expected 200 from {AI_CHAT_URL}, got {res.getcode()}")
        self.assertIn("text/html", res.headers.get("Content-Type", ""))

    def test_chat_url_without_trailing_slash_resolves(self):
        res = urllib.request.urlopen(f"{BASE_URL}/ai-library/chat")
        self.assertEqual(res.getcode(), 200, f"Expected 200 from {BASE_URL}/ai-library/chat, got {res.getcode()}")
        self.assertTrue(
            res.geturl().endswith('/ai-library/chat/') or res.geturl().endswith('/ai-library/chat'),
            f"Expected URL to end with /ai-library/chat/ or /ai-library/chat, got {res.geturl()}"
        )

    def test_portal_url_returns_200(self):
        res = urllib.request.urlopen(AI_PORTAL_URL)
        self.assertEqual(res.getcode(), 200, f"Expected 200 from {AI_PORTAL_URL}, got {res.getcode()}")

    def test_routing_non_hijack_chat_vs_portal(self):
        """Verify /ai-library/chat/ loads ai-chat-app and /ai-library/ loads ai-library-page."""
        res_chat = urllib.request.urlopen(AI_CHAT_URL)
        soup_chat = BeautifulSoup(res_chat.read().decode('utf-8'), 'html.parser')
        self.assertIsNotNone(
            soup_chat.find('main', {'data-purpose': 'ai-chat-app'}),
            "Expected /ai-library/chat/ to load main with data-purpose='ai-chat-app'"
        )
        self.assertIsNone(
            soup_chat.find('main', {'data-purpose': 'ai-library-page'}),
            "Did not expect /ai-library/chat/ to load ai-library-page"
        )

        res_portal = urllib.request.urlopen(AI_PORTAL_URL)
        soup_portal = BeautifulSoup(res_portal.read().decode('utf-8'), 'html.parser')
        self.assertIsNotNone(
            soup_portal.find('main', {'data-purpose': 'ai-library-page'}),
            "Expected /ai-library/ to load main with data-purpose='ai-library-page'"
        )
        self.assertIsNone(
            soup_portal.find('main', {'data-purpose': 'ai-chat-app'}),
            "Did not expect /ai-library/ to load ai-chat-app"
        )

    def test_other_pages_not_hijacked_by_chat_template(self):
        """Ensure other core pages are unaffected and render their own templates."""
        pages_to_check = [
            (f"{BASE_URL}/koleksi/", "koleksi-page"),
            (f"{BASE_URL}/layanan/", "layanan-page"),
            (f"{BASE_URL}/research-support/", "research-support-page"),
            (f"{BASE_URL}/berita/", "berita-page"),
            (f"{BASE_URL}/tentang-kami/", "tentang-kami-page"),
            (f"{BASE_URL}/kontak/", "kontak-page"),
        ]
        for url, expected_purpose in pages_to_check:
            res = urllib.request.urlopen(url)
            self.assertEqual(res.getcode(), 200, f"Expected 200 from {url}")
            soup = BeautifulSoup(res.read().decode('utf-8'), 'html.parser')
            self.assertIsNotNone(
                soup.find('main', {'data-purpose': expected_purpose}),
                f"Page {url} missing expected landmark {expected_purpose}"
            )
            self.assertIsNone(
                soup.find('main', {'data-purpose': 'ai-chat-app'}),
                f"Page {url} hijacked by ai-chat-app"
            )

    def test_chat_subpath_fallback_resolves(self):
        res = urllib.request.urlopen(f"{BASE_URL}/ai-library/chat/sub-test/")
        self.assertEqual(res.getcode(), 200)
        soup = BeautifulSoup(res.read().decode('utf-8'), 'html.parser')
        self.assertIsNotNone(soup.find('main', {'data-purpose': 'ai-chat-app'}))

    def test_completely_non_existent_page_returns_404(self):
        try:
            urllib.request.urlopen(f"{BASE_URL}/non-existent-ai-chat-page-404/")
            self.fail("Expected 404 for completely non-existent page")
        except urllib.error.HTTPError as e:
            self.assertEqual(e.code, 404, f"Expected 404, got {e.code}")


class TestAIChatSemanticLandmarksAndAttributes(unittest.TestCase):
    """Validation of semantic landmarks and attributes per FigCraft Node 2700."""

    @classmethod
    def setUpClass(cls):
        html = urllib.request.urlopen(AI_CHAT_URL).read().decode('utf-8')
        cls.raw_html = html
        cls.soup = BeautifulSoup(html, 'html.parser')

    def test_main_element_presence_and_attributes(self):
        main = self.soup.find('main', {'data-purpose': 'ai-chat-app'})
        self.assertIsNotNone(main, "Main element with data-purpose='ai-chat-app' not found")
        self.assertEqual(main.get('role'), 'main')
        self.assertEqual(main.get('id'), 'content')

    def test_chat_header_landmark(self):
        header = self.soup.find('header', {'data-purpose': 'ai-chat-header'})
        self.assertIsNotNone(header, "Header element with data-purpose='ai-chat-header' not found")

    def test_back_button_landmark_and_href(self):
        back = self.soup.find('a', {'data-purpose': 'back-to-portal'})
        self.assertIsNotNone(back, "Back link with data-purpose='back-to-portal' not found")
        self.assertTrue(
            back.get('href').endswith('/ai-library/') or back.get('href').endswith('/ai-library'),
            f"Expected back button href to point to /ai-library/, got {back.get('href')}"
        )
        self.assertIn('Kembali ke Portal AI Library', back.get_text())

    def test_chat_status_badge_landmark(self):
        badge = self.soup.find('span', {'data-purpose': 'chat-status-badge'})
        self.assertIsNotNone(badge, "Badge with data-purpose='chat-status-badge' not found")
        self.assertIn('Terhubung ke OPAC & Repositori Resmi UMM', badge.get_text())

    def test_btn_new_session_landmark(self):
        btn = self.soup.find('button', {'data-purpose': 'btn-new-session'})
        self.assertIsNotNone(btn, "Button with data-purpose='btn-new-session' not found")
        self.assertEqual(btn.get('id'), 'btn-new-session')
        self.assertIn('Sesi Baru', btn.get_text())

    def test_workspace_landmark(self):
        ws = self.soup.find('div', {'data-purpose': 'ai-chat-workspace'})
        self.assertIsNotNone(ws, "Workspace container with data-purpose='ai-chat-workspace' not found")

    def test_sidebar_landmark(self):
        sb = self.soup.find('aside', {'data-purpose': 'ai-chat-sidebar'})
        self.assertIsNotNone(sb, "Sidebar aside with data-purpose='ai-chat-sidebar' not found")

    def test_sidebar_sessions_container(self):
        sessions = self.soup.find(attrs={'data-purpose': 'sidebar-sessions'})
        self.assertIsNotNone(sessions, "Sessions container with data-purpose='sidebar-sessions' not found")
        self.assertEqual(sessions.get('id'), 'chat-sessions-list')
        self.assertEqual(sessions.get('role'), 'tablist')

    def test_sidebar_knowledge_base_landmark(self):
        kb = self.soup.find(attrs={'data-purpose': 'sidebar-knowledge-base'})
        self.assertIsNotNone(kb, "Knowledge base container with data-purpose='sidebar-knowledge-base' not found")

    def test_sidebar_privacy_notice_landmark(self):
        notice = self.soup.find(attrs={'data-purpose': 'sidebar-privacy-notice'})
        self.assertIsNotNone(notice, "Privacy notice container with data-purpose='sidebar-privacy-notice' not found")

    def test_chat_window_landmark(self):
        window = self.soup.find('section', {'data-purpose': 'ai-chat-window'})
        self.assertIsNotNone(window, "Window section with data-purpose='ai-chat-window' not found")
        self.assertEqual(window.get('aria-label'), 'Jendela Percakapan Asisten AI')

    def test_chat_messages_thread_landmark(self):
        thread = self.soup.find(attrs={'data-purpose': 'chat-messages-thread'})
        self.assertIsNotNone(thread, "Thread container with data-purpose='chat-messages-thread' not found")
        self.assertEqual(thread.get('id'), 'chat-messages-container')
        self.assertEqual(thread.get('role'), 'log')
        self.assertEqual(thread.get('aria-live'), 'polite')

    def test_chat_suggestions_landmark(self):
        sugg = self.soup.find(attrs={'data-purpose': 'chat-suggestions'})
        self.assertIsNotNone(sugg, "Suggestions container with data-purpose='chat-suggestions' not found")
        self.assertEqual(sugg.get('id'), 'chat-suggestions-container')

    def test_chat_input_console_landmark(self):
        console = self.soup.find(attrs={'data-purpose': 'chat-input-console'})
        self.assertIsNotNone(console, "Input console container with data-purpose='chat-input-console' not found")
        form = console.find('form', id='chat-input-form')
        self.assertIsNotNone(form, "Form #chat-input-form not found in input console")
        inp = form.find('input', id='chat-input-text')
        self.assertIsNotNone(inp, "Input #chat-input-text not found in input console")
        btn = form.find('button', id='chat-send-btn')
        self.assertIsNotNone(btn, "Button #chat-send-btn not found in input console")
        self.assertIn('Kirim', btn.get_text())


class TestAIChatContentAndClientScript(unittest.TestCase):
    """Validation of application copy, 4 sessions, 4 knowledge bases, and JS data contract."""

    @classmethod
    def setUpClass(cls):
        html = urllib.request.urlopen(AI_CHAT_URL).read().decode('utf-8')
        cls.raw_html = html
        cls.soup = BeautifulSoup(html, 'html.parser')

    def test_app_title_and_subtitle(self):
        header = self.soup.find('header', {'data-purpose': 'ai-chat-header'})
        h1 = header.find('h1')
        self.assertIsNotNone(h1)
        self.assertIn('UMM AI Chat Assistant', h1.get_text())
        sub = header.find('span', class_=lambda c: c and 'text-slate-500' in c)
        self.assertIsNotNone(sub)
        self.assertIn('Asisten Dialog Koleksi & Panduan Layanan', sub.get_text())

    def test_four_connected_knowledge_bases(self):
        kb = self.soup.find(attrs={'data-purpose': 'sidebar-knowledge-base'})
        items = [div.get_text(strip=True) for div in kb.find_all('div')]
        expected_kbs = [
            'Katalog OPAC Buku Fisik (Aktif)',
            'Repositori E-Theses UMM (Aktif)',
            'Database Jurnal Terlanggan (Aktif)',
            'Panduan Prosedur Perpus (Aktif)',
        ]
        for expected in expected_kbs:
            self.assertIn(expected, items, f"Expected connected KB '{expected}' not found in sidebar")

    def test_privacy_notice_content(self):
        notice = self.soup.find(attrs={'data-purpose': 'sidebar-privacy-notice'})
        text = notice.get_text(strip=True)
        self.assertIn('Privasi Terlindungi', text)
        self.assertIn('Riwayat dialog sesi tidak dibagikan ke pihak ketiga', text)
        self.assertIn('mematuhi etika akademik UMM', text)

    def test_disclaimer_copy(self):
        console = self.soup.find(attrs={'data-purpose': 'chat-input-console'})
        p = console.find('p')
        self.assertIsNotNone(p)
        text = p.get_text(strip=True)
        self.assertIn('AI Library UMM menyajikan informasi berbasis basis data resmi perpustakaan', text)
        self.assertIn('Verifikasi sumber primer tetap diwajibkan untuk penulisan karya ilmiah', text)

    def test_client_script_predefined_sessions_presence(self):
        """Verify the 4 predefined sessions from FigCraft Node 2700 exist in the client script."""
        script_text = self.raw_html
        self.assertIn('predefinedSessions = [', script_text)
        self.assertIn('Pencarian Skripsi IoT Pertanian', script_text)
        self.assertIn('Syarat Bebas Pustaka Yudisium', script_text)
        self.assertIn('Format Sitasi Mendeley UMM', script_text)
        self.assertIn('Jadwal Ruang Baca Lantai 3', script_text)

    def test_client_script_citation_action_attribute(self):
        """Verify dynamic citation button rendering sets data-purpose='chat-citation-actions'."""
        self.assertIn("citationContainer.setAttribute('data-purpose', 'chat-citation-actions')", self.raw_html)

    def test_client_script_target_deep_links(self):
        """Verify citations in predefined sessions deep link to official portal pages."""
        self.assertIn('/koleksi/', self.raw_html)
        self.assertIn('/layanan/', self.raw_html)
        self.assertIn('/research-support/', self.raw_html)
        self.assertIn('/kontak/', self.raw_html)
        self.assertIn('/tentang-kami/', self.raw_html)


class TestAIChatTwoWayPortalLinking(unittest.TestCase):
    """Validation of bidirectional deep linking between /ai-library/ and /ai-library/chat/."""

    @classmethod
    def setUpClass(cls):
        html_portal = urllib.request.urlopen(AI_PORTAL_URL).read().decode('utf-8')
        cls.soup_portal = BeautifulSoup(html_portal, 'html.parser')

        html_chat = urllib.request.urlopen(AI_CHAT_URL).read().decode('utf-8')
        cls.soup_chat = BeautifulSoup(html_chat, 'html.parser')

    def test_chat_page_links_back_to_portal(self):
        back = self.soup_chat.find('a', {'data-purpose': 'back-to-portal'})
        self.assertIsNotNone(back)
        href = back.get('href')
        self.assertTrue(
            href.endswith('/ai-library/') or href.endswith('/ai-library'),
            f"Expected back button href to point to /ai-library/, got {href}"
        )

    def test_portal_quick_form_submits_to_chat(self):
        form = self.soup_portal.find('form', id='ai-quick-form')
        self.assertIsNotNone(form)
        action = form.get('action')
        self.assertTrue(
            action.endswith('/ai-library/chat/') or action.endswith('/ai-library/chat'),
            f"Expected quick form action to submit to /ai-library/chat/, got {action}"
        )
        inp = form.find('input', id='ai-quick-input')
        self.assertIsNotNone(inp)
        self.assertEqual(inp.get('name'), 'q', "Quick form input must have name='q'")

    def test_portal_cta_launcher_links_to_chat(self):
        launcher = self.soup_portal.find(id='ai-cta-launcher-btn')
        self.assertIsNotNone(launcher)
        href = launcher.get('href')
        self.assertTrue(
            href.endswith('/ai-library/chat/') or href.endswith('/ai-library/chat'),
            f"Expected cta launcher link to point to /ai-library/chat/, got {href}"
        )

    def test_portal_chat_card_links_to_chat(self):
        card = self.soup_portal.find('article', {'data-feature': 'chat-assistant'})
        self.assertIsNotNone(card)
        cta = card.find('a')
        self.assertIsNotNone(cta)
        href = cta.get('href')
        self.assertTrue(
            href.endswith('/ai-library/chat/') or href.endswith('/ai-library/chat'),
            f"Expected feature card CTA to point to /ai-library/chat/, got {href}"
        )


class TestAIChatNavigationActiveStates(unittest.TestCase):
    """Validation of header navigation active states on AI Library Chat page."""

    @classmethod
    def setUpClass(cls):
        html = urllib.request.urlopen(AI_CHAT_URL).read().decode('utf-8')
        cls.soup = BeautifulSoup(html, 'html.parser')

    def test_desktop_ai_library_link_active_on_chat(self):
        header = self.soup.find('header', {'data-purpose': 'navigation-header'})
        self.assertIsNotNone(header)
        nav = header.find('nav', class_=lambda c: c and 'lg:flex' in c)
        self.assertIsNotNone(nav)
        ai_link = nav.find(lambda el: el.name == 'a' and 'AI Library' in el.get_text())
        self.assertIsNotNone(ai_link)
        classes = ai_link.get('class', [])
        self.assertIn('text-brand-red', classes)
        self.assertIn('font-bold', classes)
        self.assertIn('border-b-2', classes)

    def test_desktop_other_links_inactive_on_chat(self):
        header = self.soup.find('header', {'data-purpose': 'navigation-header'})
        nav = header.find('nav', class_=lambda c: c and 'lg:flex' in c)
        for label in ['Beranda', 'Koleksi', 'Layanan', 'Research Support', 'Berita', 'Tentang Kami', 'Kontak']:
            link = nav.find(lambda el: el.name == 'a' and label in el.get_text())
            self.assertIsNotNone(link, f"Desktop link for {label} not found")
            classes = link.get('class', [])
            self.assertNotIn('border-b-2', classes, f"Link {label} should not have border-b-2 on AI Chat page")

    def test_mobile_ai_library_link_active_on_chat(self):
        drawer = self.soup.find('div', id='mobile-menu')
        self.assertIsNotNone(drawer)
        nav = drawer.find('nav')
        ai_link = nav.find(lambda el: el.name == 'a' and 'AI Library' in el.get_text())
        self.assertIsNotNone(ai_link)
        classes = ai_link.get('class', [])
        self.assertIn('text-brand-red', classes)
        self.assertIn('font-bold', classes)
        self.assertTrue(any('bg-red-50' in c for c in classes))

    def test_mobile_other_links_inactive_on_chat(self):
        drawer = self.soup.find('div', id='mobile-menu')
        nav = drawer.find('nav')
        for label in ['Beranda', 'Koleksi', 'Layanan', 'Research Support', 'Berita', 'Tentang Kami', 'Kontak']:
            link = nav.find(lambda el: el.name == 'a' and label in el.get_text())
            self.assertIsNotNone(link, f"Mobile link for {label} not found")
            classes = link.get('class', [])
            self.assertFalse(any('bg-red-50' in c for c in classes), f"Mobile link {label} should not have bg-red-50 on AI Chat page")


class TestAIChatSecurityAndEdgeCases(unittest.TestCase):
    """Validation of security sanitization, boundary inputs, and edge cases."""

    def test_xss_sanitization_in_q_parameter(self):
        url = f"{AI_CHAT_URL}?q=%3Cscript%3Ealert('xss')%3C/script%3E"
        res = urllib.request.urlopen(url)
        self.assertEqual(res.getcode(), 200)
        html = res.read().decode('utf-8')
        self.assertNotIn("<script>alert('xss')</script>", html, "Raw script tag in ?q must not be reflected unescaped")

    def test_xss_sanitization_in_prompt_parameter(self):
        url = f"{AI_CHAT_URL}?prompt=%3Cimg%20src=x%20onerror=alert(1)%3E"
        res = urllib.request.urlopen(url)
        self.assertEqual(res.getcode(), 200)
        html = res.read().decode('utf-8')
        self.assertNotIn("<img src=x onerror=alert(1)>", html, "Raw img onerror in ?prompt must not be reflected unescaped")

    def test_empty_query_param(self):
        res = urllib.request.urlopen(f"{AI_CHAT_URL}?q=")
        self.assertEqual(res.getcode(), 200)
        soup = BeautifulSoup(res.read().decode('utf-8'), 'html.parser')
        self.assertIsNotNone(soup.find('main', {'data-purpose': 'ai-chat-app'}))

    def test_special_characters_query_param(self):
        res = urllib.request.urlopen(f"{AI_CHAT_URL}?q=AI%20%26%20Machine%20Learning%20%28Skripsi%29%20%232026")
        self.assertEqual(res.getcode(), 200)

    def test_very_long_query_param(self):
        long_q = "penelitian" * 200
        res = urllib.request.urlopen(f"{AI_CHAT_URL}?q={long_q}")
        self.assertEqual(res.getcode(), 200)

    def test_html_doctype_and_content_type(self):
        res = urllib.request.urlopen(AI_CHAT_URL)
        html = res.read().decode('utf-8')
        self.assertTrue(html.strip().startswith('<!doctype html>') or html.strip().startswith('<!DOCTYPE html>'))
        self.assertIn("text/html", res.headers.get("Content-Type", ""))


if __name__ == "__main__":
    unittest.main()
