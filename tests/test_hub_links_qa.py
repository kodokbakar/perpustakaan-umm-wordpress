#!/usr/bin/env python3
"""
QA Test Suite: Homepage AI & Research Support Hub CTA Links
Validates commit 478d49d (hub-links-fix):
1. Live Homepage Hub section rendering and CTA anchor destinations
2. Target route HTTP 200 responses and content integrity for /ai-library/ and /research-support/
3. Elementor widget control registration and default values
4. Widget fallback rendering logic for hash (#), empty, and custom URL inputs
"""

import json
import os
import subprocess
import unittest
import urllib.request
from bs4 import BeautifulSoup

BASE_URL = os.environ.get("WORDPRESS_BASE_URL", "http://localhost:48823").rstrip("/")


class TestHomepageHubLinksLive(unittest.TestCase):
    """Verifies the live homepage AI and Research Hub section and CTA anchors."""

    @classmethod
    def setUpClass(cls):
        req = urllib.request.Request(
            f"{BASE_URL}/",
            headers={"User-Agent": "Mozilla/5.0 (UMM-Library-QA-Tester)"}
        )
        with urllib.request.urlopen(req, timeout=15) as res:
            cls.homepage_html = res.read().decode("utf-8")
        cls.soup = BeautifulSoup(cls.homepage_html, "html.parser")
        cls.hub_section = cls.soup.find("section", {"data-purpose": "ai-and-research-support"})

    def test_hub_section_landmarks_and_stitch_comments(self):
        """Verify section landmark exists and Stitch delimiter comments are present."""
        self.assertIsNotNone(self.hub_section, "Section with data-purpose='ai-and-research-support' must exist")
        self.assertEqual(self.hub_section.get("id"), "research-support")
        self.assertIn("<!-- BEGIN: AIAndResearchHub -->", self.homepage_html)
        self.assertIn("<!-- END: AIAndResearchHub -->", self.homepage_html)

    def test_chat_dengan_ai_cta_button_attributes_and_href(self):
        """Verify 'Chat dengan AI' button links to /ai-library/ and never to '#'."""
        self.assertIsNotNone(self.hub_section)
        chat_btn = None
        for a in self.hub_section.find_all("a"):
            if "Chat dengan AI" in a.get_text():
                chat_btn = a
                break

        self.assertIsNotNone(chat_btn, "CTA anchor with text 'Chat dengan AI' must exist")
        href = chat_btn.get("href", "")
        self.assertNotEqual(href, "#", "CTA button must not link to '#'")
        self.assertNotEqual(href, "", "CTA button href must not be empty")
        self.assertTrue(
            href.endswith("/ai-library/"),
            f"Expected 'Chat dengan AI' href to end with '/ai-library/', got: {href}"
        )
        self.assertEqual(href, f"{BASE_URL}/ai-library/")

    def test_jelajahi_panduan_riset_cta_link_attributes_and_href(self):
        """Verify 'Jelajahi Panduan Riset' link points to /research-support/ and never to '#'."""
        self.assertIsNotNone(self.hub_section)
        research_link = None
        for a in self.hub_section.find_all("a"):
            if "Jelajahi Panduan Riset" in a.get_text():
                research_link = a
                break

        self.assertIsNotNone(research_link, "CTA anchor with text 'Jelajahi Panduan Riset' must exist")
        href = research_link.get("href", "")
        self.assertNotEqual(href, "#", "Research link must not point to '#'")
        self.assertNotEqual(href, "", "Research link href must not be empty")
        self.assertTrue(
            href.endswith("/research-support/"),
            f"Expected 'Jelajahi Panduan Riset' href to end with '/research-support/', got: {href}"
        )
        self.assertEqual(href, f"{BASE_URL}/research-support/")


class TestTargetRoutesResolution(unittest.TestCase):
    """Verifies target destinations of the hub CTA links resolve with HTTP 200."""

    def test_ai_library_route_http_200_and_content(self):
        """Verify /ai-library/ returns HTTP 200 and loads AI Library page content."""
        url = f"{BASE_URL}/ai-library/"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (UMM-Library-QA-Tester)"})
        with urllib.request.urlopen(req, timeout=15) as res:
            self.assertEqual(res.status, 200)
            content_type = res.headers.get("Content-Type", "")
            self.assertIn("text/html", content_type)
            body = res.read().decode("utf-8")
            self.assertIn("AI Library", body)

    def test_research_support_route_http_200_and_content(self):
        """Verify /research-support/ returns HTTP 200 and loads Research Support page content."""
        url = f"{BASE_URL}/research-support/"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (UMM-Library-QA-Tester)"})
        with urllib.request.urlopen(req, timeout=15) as res:
            self.assertEqual(res.status, 200)
            content_type = res.headers.get("Content-Type", "")
            self.assertIn("text/html", content_type)
            body = res.read().decode("utf-8")
            self.assertIn("Research Support", body)


class TestElementorWidgetControlsAndLogic(unittest.TestCase):
    """Verifies Elementor widget controls registration and fallback rendering logic."""

    @classmethod
    def setUpClass(cls):
        php_script = (
            "require_once '/var/www/html/wp-load.php';\n"
            "require_once '/var/www/html/wp-content/plugins/umm-library-core/includes/class-ai-research-widget.php';\n"
            "$widget = null;\n"
            "if (class_exists('\\Elementor\\Plugin')) {\n"
            "    $widget = \\Elementor\\Plugin::$instance->widgets_manager->get_widget_types('umm_ai_research');\n"
            "}\n"
            "$controls = $widget ? $widget->get_controls() : [];\n"
            "\n"
            "$test_cases = [\n"
            "    'hash' => ['ai' => '#', 'res' => '#'],\n"
            "    'empty' => ['ai' => '', 'res' => ''],\n"
            "    'custom' => ['ai' => 'https://custom.org/chat', 'res' => 'https://custom.org/guide'],\n"
            "];\n"
            "$rendered_html = [];\n"
            "foreach ($test_cases as $key => $tc) {\n"
            "    $w = new \\UMM_AI_Research_Widget([\n"
            "        'id' => 'test_' . $key,\n"
            "        'settings' => [\n"
            "            'ai_btn_link' => $tc['ai'],\n"
            "            'research_link_url' => $tc['res'],\n"
            "        ]\n"
            "    ], []);\n"
            "    ob_start();\n"
            "    $w->render_content();\n"
            "    $rendered_html[$key] = ob_get_clean();\n"
            "}\n"
            "\n"
            "echo json_encode([\n"
            "    'registered' => !empty($widget),\n"
            "    'ai_btn_link_default' => $controls['ai_btn_link']['default'] ?? null,\n"
            "    'research_link_url_default' => $controls['research_link_url']['default'] ?? null,\n"
            "    'rendered_html' => $rendered_html,\n"
            "]);\n"
        )
        cmd = ["docker", "exec", "perpustakaan-umm-wordpress-1", "php", "-r", php_script]
        raw_output = subprocess.check_output(cmd).decode("utf-8").strip()
        last_line = raw_output.splitlines()[-1]
        cls.data = json.loads(last_line)

    def _extract_links(self, html):
        soup = BeautifulSoup(html, "html.parser")
        chat_href = None
        res_href = None
        for a in soup.find_all("a"):
            text = a.get_text()
            if "Chat dengan AI" in text:
                chat_href = a.get("href")
            if "Jelajahi Panduan Riset" in text:
                res_href = a.get("href")
        return chat_href, res_href

    def test_elementor_widget_is_registered(self):
        """Verify UMM_AI_Research_Widget is registered in Elementor."""
        self.assertTrue(self.data.get("registered"), "umm_ai_research widget is not registered")

    def test_elementor_control_ai_btn_link_default(self):
        """Verify ai_btn_link control default is home_url('/ai-library/')."""
        default_val = self.data.get("ai_btn_link_default")
        self.assertIsNotNone(default_val)
        self.assertNotEqual(default_val, "#")
        self.assertTrue(
            default_val.endswith("/ai-library/"),
            f"Expected default to end with '/ai-library/', got: {default_val}"
        )

    def test_elementor_control_research_link_url_default(self):
        """Verify research_link_url control default is home_url('/research-support/')."""
        default_val = self.data.get("research_link_url_default")
        self.assertIsNotNone(default_val)
        self.assertNotEqual(default_val, "#")
        self.assertTrue(
            default_val.endswith("/research-support/"),
            f"Expected default to end with '/research-support/', got: {default_val}"
        )

    def test_widget_fallback_when_settings_is_hash(self):
        """Verify widget safely falls back to dedicated URLs when settings contain '#'."""
        html = self.data["rendered_html"]["hash"]
        ai_href, res_href = self._extract_links(html)
        self.assertIsNotNone(ai_href)
        self.assertIsNotNone(res_href)
        self.assertTrue(ai_href.endswith("/ai-library/"))
        self.assertTrue(res_href.endswith("/research-support/"))

    def test_widget_fallback_when_settings_is_empty(self):
        """Verify widget safely falls back to dedicated URLs when settings are empty strings."""
        html = self.data["rendered_html"]["empty"]
        ai_href, res_href = self._extract_links(html)
        self.assertIsNotNone(ai_href)
        self.assertIsNotNone(res_href)
        self.assertTrue(ai_href.endswith("/ai-library/"))
        self.assertTrue(res_href.endswith("/research-support/"))

    def test_widget_preserves_custom_urls(self):
        """Verify widget preserves intentional custom URLs set by site administrators."""
        html = self.data["rendered_html"]["custom"]
        ai_href, res_href = self._extract_links(html)
        self.assertEqual(ai_href, "https://custom.org/chat")
        self.assertEqual(res_href, "https://custom.org/guide")


if __name__ == "__main__":
    unittest.main()
