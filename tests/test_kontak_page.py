#!/usr/bin/env python3
"""
Test Suite: Kontak Page Validation
Verifies the Kontak page (http://localhost:48823/kontak/) according to
FigCraft node 2077 ("Kontak - Desktop") design and official data from lib.umm.ac.id/id/contact.
"""

import json
import os
import unittest
import urllib.request
import urllib.error
from bs4 import BeautifulSoup

BASE_URL = os.environ.get("WORDPRESS_BASE_URL", "http://localhost:48823")
KONTAK_URL = f"{BASE_URL}/kontak/"
API_CONTACT_URL = f"{BASE_URL}/wp-json/umm-lib/v1/contact"


class TestKontakRouting(unittest.TestCase):
    """Validation of Kontak routes and HTTP response codes."""

    def test_kontak_url_returns_http_200(self):
        res = urllib.request.urlopen(KONTAK_URL)
        self.assertEqual(res.getcode(), 200, f"Expected 200 from {KONTAK_URL}, got {res.getcode()}")
        self.assertIn("text/html", res.headers.get("Content-Type", ""))

    def test_kontak_url_without_trailing_slash_resolves(self):
        res = urllib.request.urlopen(f"{BASE_URL}/kontak")
        self.assertEqual(res.getcode(), 200, f"Expected 200 from {BASE_URL}/kontak, got {res.getcode()}")

    def test_kontak_page_purpose_marker_present(self):
        html = urllib.request.urlopen(KONTAK_URL).read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        main = soup.find('main', {'data-purpose': 'kontak-page'})
        self.assertIsNotNone(main, "Main element with data-purpose='kontak-page' not found")


class TestKontakHeaderNav(unittest.TestCase):
    """Validation of header navigation active/inactive states."""

    def setUp(self):
        self.kontak_soup = BeautifulSoup(urllib.request.urlopen(KONTAK_URL).read().decode('utf-8'), 'html.parser')
        self.home_soup = BeautifulSoup(urllib.request.urlopen(f"{BASE_URL}/").read().decode('utf-8'), 'html.parser')
        self.koleksi_soup = BeautifulSoup(urllib.request.urlopen(f"{BASE_URL}/koleksi/").read().decode('utf-8'), 'html.parser')
        self.layanan_soup = BeautifulSoup(urllib.request.urlopen(f"{BASE_URL}/layanan/").read().decode('utf-8'), 'html.parser')
        self.berita_soup = BeautifulSoup(urllib.request.urlopen(f"{BASE_URL}/berita/").read().decode('utf-8'), 'html.parser')
        self.tentang_soup = BeautifulSoup(urllib.request.urlopen(f"{BASE_URL}/tentang-kami/").read().decode('utf-8'), 'html.parser')

    def test_desktop_nav_kontak_active_on_kontak_page(self):
        nav = self.kontak_soup.find('header', {'data-purpose': 'navigation-header'}).find('nav')
        self.assertIsNotNone(nav, "Header nav not found")

        kontak_link = nav.find('a', string=lambda s: s and 'Kontak' in s)
        self.assertIsNotNone(kontak_link, "Link 'Kontak' not found in desktop nav")
        classes = kontak_link.get('class', [])
        self.assertIn("text-brand-red", classes)
        self.assertIn("font-bold", classes)
        self.assertIn("border-b-2", classes)
        self.assertIn("border-brand-red", classes)
        self.assertIn("pb-1", classes)

        # Other items must not be active on kontak page
        for name in ['Beranda', 'Koleksi', 'Layanan', 'Berita', 'Tentang Kami']:
            link = nav.find('a', string=lambda s, n=name: s and n in s)
            self.assertIsNotNone(link, f"Link '{name}' not found")
            self.assertNotIn("border-b-2", link.get('class', []))

    def test_mobile_drawer_kontak_active_on_kontak_page(self):
        mobile_menu = self.kontak_soup.find('div', {'id': 'mobile-menu'})
        self.assertIsNotNone(mobile_menu, "Mobile menu #mobile-menu not found")

        kontak_link = mobile_menu.find('a', string=lambda s: s and 'Kontak' in s)
        self.assertIsNotNone(kontak_link, "Mobile link 'Kontak' not found")
        classes = kontak_link.get('class', [])
        self.assertIn("text-brand-red", classes)
        self.assertIn("font-bold", classes)
        self.assertIn("bg-red-50/70", classes)
        self.assertIn("rounded-lg", classes)
        self.assertIn("px-3", classes)
        self.assertIn("py-2.5", classes)

        # Other items must not be active on mobile menu
        for name in ['Beranda', 'Koleksi', 'Layanan', 'Berita', 'Tentang Kami']:
            link = mobile_menu.find('a', string=lambda s, n=name: s and n in s)
            self.assertIsNotNone(link, f"Mobile link '{name}' not found")
            self.assertNotIn("bg-red-50/70", link.get('class', []))

    def test_kontak_nav_inactive_on_other_pages(self):
        for page_name, soup in [
            ('Home', self.home_soup),
            ('Koleksi', self.koleksi_soup),
            ('Layanan', self.layanan_soup),
            ('Berita', self.berita_soup),
            ('Tentang Kami', self.tentang_soup),
        ]:
            nav = soup.find('header', {'data-purpose': 'navigation-header'}).find('nav')
            kontak_link = nav.find('a', string=lambda s: s and 'Kontak' in s)
            self.assertIsNotNone(kontak_link, f"Kontak link missing on {page_name}")
            self.assertNotIn("border-b-2", kontak_link.get('class', []), f"Kontak link active on {page_name}")

            mobile_menu = soup.find('div', {'id': 'mobile-menu'})
            mobile_kontak = mobile_menu.find('a', string=lambda s: s and 'Kontak' in s)
            self.assertIsNotNone(mobile_kontak, f"Mobile Kontak link missing on {page_name}")
            self.assertNotIn("bg-red-50/70", mobile_kontak.get('class', []), f"Mobile Kontak link active on {page_name}")

    def test_nav_links_point_to_kontak_page(self):
        nav = self.kontak_soup.find('header', {'data-purpose': 'navigation-header'}).find('nav')
        desktop_kontak = nav.find('a', string=lambda s: s and 'Kontak' in s)
        self.assertTrue(desktop_kontak.get('href', '').endswith('/kontak/'))

        mobile_menu = self.kontak_soup.find('div', {'id': 'mobile-menu'})
        mobile_kontak = mobile_menu.find('a', string=lambda s: s and 'Kontak' in s)
        self.assertTrue(mobile_kontak.get('href', '').endswith('/kontak/'))


class TestKontakHeroSection(unittest.TestCase):
    """Validation of Hero Banner (Node 2109) & Contact Chips (Node 2113)."""

    def setUp(self):
        html = urllib.request.urlopen(KONTAK_URL).read().decode('utf-8')
        self.soup = BeautifulSoup(html, 'html.parser')
        self.hero = self.soup.find('section', {'data-purpose': 'contact-hero'})

    def test_hero_section_exists(self):
        self.assertIsNotNone(self.hero, "Section with data-purpose='contact-hero' not found")

    def test_hero_title_and_subtitle(self):
        title = self.hero.find('h1')
        self.assertIsNotNone(title)
        self.assertIn("Hubungi & Kunjungi Perpustakaan UMM", title.text)

        p = self.hero.find('p')
        self.assertIsNotNone(p)
        self.assertIn("Kami siap membantu kebutuhan referensi", p.text)

    def test_hero_contact_chips(self):
        chips_container = self.hero.find('div', {'data-purpose': 'hero-contact-chips'})
        self.assertIsNotNone(chips_container, "Chips container data-purpose='hero-contact-chips' not found")
        chips = chips_container.find_all('span')
        self.assertEqual(len(chips), 3)

        chip_texts = [c.text.strip() for c in chips]
        self.assertTrue(any("WhatsApp Hotline: +62 821 4377 7735" in t for t in chip_texts))
        self.assertTrue(any("Email Resmi: infopus@umm.ac.id" in t for t in chip_texts))
        self.assertTrue(any("Kampus III Jl. Raya Tlogomas No. 246 Malang" in t for t in chip_texts))


class TestKontakChannelsSection(unittest.TestCase):
    """Validation of 4 Contact Channel Cards (Node 2120)."""

    def setUp(self):
        html = urllib.request.urlopen(KONTAK_URL).read().decode('utf-8')
        self.soup = BeautifulSoup(html, 'html.parser')
        self.channels_sec = self.soup.find('section', {'data-purpose': 'contact-channels'})

    def test_channels_section_exists(self):
        self.assertIsNotNone(self.channels_sec)

    def test_four_channel_cards_rendered(self):
        grid = self.channels_sec.find('div', {'data-purpose': 'channels-grid'})
        self.assertIsNotNone(grid)
        cards = grid.find_all('div', recursive=False)
        self.assertEqual(len(cards), 4)

    def test_whatsapp_channel_card(self):
        card = self.channels_sec.find('div', {'data-channel': 'whatsapp'})
        self.assertIsNotNone(card)
        self.assertIn("WhatsApp Hotline", card.text)
        self.assertIn("+62 821 4377 7735", card.text)
        self.assertIn("Respon cepat chat pustakawan", card.text)
        link = card.find('a')
        self.assertIsNotNone(link)
        self.assertIn("Kirim Chat WhatsApp", link.text)
        self.assertIn("wa.me/6282143777735", link.get('href', ''))

    def test_email_channel_card(self):
        card = self.channels_sec.find('div', {'data-channel': 'email'})
        self.assertIsNotNone(card)
        self.assertIn("Email Pelayanan", card.text)
        self.assertIn("infopus@umm.ac.id", card.text)
        self.assertIn("Pertanyaan resmi & verifikasi", card.text)
        link = card.find('a')
        self.assertIsNotNone(link)
        self.assertIn("Kirim Email Resmi", link.text)
        self.assertEqual(link.get('href', ''), "mailto:infopus@umm.ac.id")

    def test_telepon_channel_card(self):
        card = self.channels_sec.find('div', {'data-channel': 'telepon'})
        self.assertIsNotNone(card)
        self.assertIn("Telepon Kantor", card.text)
        self.assertIn("(0341) 464318", card.text)
        self.assertIn("Pesawat ext. 130 & 131", card.text)
        link = card.find('a')
        self.assertIsNotNone(link)
        self.assertIn("Hubungi Jam Kantor", link.text)
        self.assertEqual(link.get('href', ''), "tel:0341464318")

    def test_meja_referensi_channel_card(self):
        card = self.channels_sec.find('div', {'data-channel': 'meja-referensi'})
        self.assertIsNotNone(card)
        self.assertIn("Meja Referensi", card.text)
        self.assertIn("Lantai 2 Kampus III", card.text)
        self.assertIn("Konsultasi langsung di tempat", card.text)
        link = card.find('a')
        self.assertIsNotNone(link)
        self.assertIn("Petunjuk Lokasi Meja", link.text)
        self.assertEqual(link.get('href', ''), "#lokasi-kampus")


class TestKontakFormAndInfoSection(unittest.TestCase):
    """Validation of Contact Two-Col Container (Node 2166)."""

    def setUp(self):
        html = urllib.request.urlopen(KONTAK_URL).read().decode('utf-8')
        self.soup = BeautifulSoup(html, 'html.parser')

    def test_form_card_fields_and_notice(self):
        form_card = self.soup.find('div', {'data-purpose': 'contact-form-card'})
        self.assertIsNotNone(form_card)

        # Title & Subtitle
        self.assertIn("Kirim Pesan, Pertanyaan & Saran", form_card.text)
        self.assertIn("Silakan isi formulir berikut", form_card.text)

        # Form element
        form = form_card.find('form', {'id': 'kontak-form'})
        self.assertIsNotNone(form)

        # Fields
        nama_input = form.find('input', {'name': 'nama'})
        self.assertIsNotNone(nama_input)
        self.assertEqual(nama_input.get('placeholder', ''), "Masukkan nama Anda")

        kontak_input = form.find('input', {'name': 'kontak'})
        self.assertIsNotNone(kontak_input)
        self.assertEqual(kontak_input.get('placeholder', ''), "email@umm.ac.id / 0812...")

        kategori_select = form.find('select', {'name': 'kategori'})
        self.assertIsNotNone(kategori_select)
        options = [o.text.strip() for o in kategori_select.find_all('option')]
        self.assertTrue(any("Bebas Pustaka" in opt for opt in options))
        self.assertTrue(any("Turnitin" in opt for opt in options))
        self.assertTrue(any("Sirkulasi" in opt for opt in options))

        subjek_input = form.find('input', {'name': 'subjek'})
        self.assertIsNotNone(subjek_input)
        self.assertEqual(subjek_input.get('placeholder', ''), "Tuliskan subjek pertanyaan singkat")

        pesan_textarea = form.find('textarea', {'name': 'pesan'})
        self.assertIsNotNone(pesan_textarea)
        self.assertIn("nomor panggil naskah", pesan_textarea.get('placeholder', ''))

        # Disclaimer Notice
        self.assertIn("* Tanggapan resmi dikirimkan dalam 1x24 jam kerja.", form_card.text)

        # Submit button
        submit_btn = form.find('button', {'id': 'contact-submit-btn'})
        self.assertIsNotNone(submit_btn)
        self.assertIn("Kirim Pesan Sekarang", submit_btn.text)

    def test_operating_hours_card(self):
        card = self.soup.find('div', {'data-purpose': 'operating-hours-card'})
        self.assertIsNotNone(card)
        self.assertIn("Jam Buka Layanan Tatap Muka", card.text)
        self.assertIn("Senin – Jumat", card.text)
        self.assertIn("08.00 – 18.00 WIB", card.text)
        self.assertIn("Sabtu", card.text)
        self.assertIn("08.00 – 12.00 WIB", card.text)
        self.assertIn("Minggu & Libur Nasional", card.text)
        self.assertIn("Tutup", card.text)

    def test_visitor_policy_card(self):
        card = self.soup.find('div', {'data-purpose': 'visitor-policy-card'})
        self.assertIsNotNone(card)
        self.assertIn("Kunjungan Pemustaka Luar UMM", card.text)
        self.assertIn("Membawa KTP/KTM", card.text)
        self.assertIn("buku tamu digital", card.text)
        self.assertIn("Akses baca di tempat", card.text)


class TestKontakMapAndLocationsSection(unittest.TestCase):
    """Validation of Lokasi & Panduan Akses (Node 2218)."""

    def setUp(self):
        html = urllib.request.urlopen(KONTAK_URL).read().decode('utf-8')
        self.soup = BeautifulSoup(html, 'html.parser')
        self.sec = self.soup.find('section', {'data-purpose': 'map-locations-section'})

    def test_map_section_exists_and_has_anchor(self):
        self.assertIsNotNone(self.sec)
        self.assertEqual(self.sec.get('id', ''), "lokasi-kampus")
        self.assertIn("Lokasi & Panduan Akses Perpustakaan Kampus", self.sec.text)
        self.assertIn("Gedung Pusat Kampus III dan 3 perpustakaan cabang", self.sec.text)

    def test_central_library_map_card(self):
        card = self.sec.find('div', {'data-purpose': 'central-library-map-card'})
        self.assertIsNotNone(card)
        self.assertIn("Gedung Perpustakaan Pusat UMM (Kampus III)", card.text)
        self.assertIn("Jl. Raya Tlogomas No. 246", card.text)

        # Iframe embed
        iframe = card.find('iframe')
        self.assertIsNotNone(iframe)
        self.assertIn("google.com/maps/embed", iframe.get('src', ''))

        # External Google Maps button
        btn = card.find('a')
        self.assertIsNotNone(btn)
        self.assertIn("Buka Petunjuk Arah Google Maps ↗", btn.text)
        self.assertEqual(btn.get('href', ''), "https://share.google/SJ0TMT4hWGZQZVL6m")

    def test_branches_stack_has_three_branches(self):
        stack = self.sec.find('div', {'data-purpose': 'branches-stack'})
        self.assertIsNotNone(stack)
        branch_cards = stack.find_all('div', {'data-purpose': 'branch-card'})
        self.assertEqual(len(branch_cards), 3)

        stack_text = stack.text
        self.assertIn("Perpustakaan Kampus II", stack_text)
        self.assertIn("Jl. Bendungan Sutami No. 188", stack_text)
        self.assertIn("Perpustakaan Pascasarjana", stack_text)
        self.assertIn("Gedung Kuliah Bersama (GKB) 4", stack_text)
        self.assertIn("Perpustakaan Masjid AR Fachruddin", stack_text)
        self.assertIn("Kompleks Masjid AR Fachruddin", stack_text)


class TestKontakAPI(unittest.TestCase):
    """Validation of REST API Route POST /wp-json/umm-lib/v1/contact."""

    def test_contact_api_success_with_valid_payload(self):
        payload = json.dumps({
            "nama": "Ahmad Dahlan",
            "kontak": "dahlan@umm.ac.id",
            "kategori": "Bebas Pustaka Online",
            "subjek": "Verifikasi Surat Bebas Pustaka",
            "pesan": "Mohon konfirmasi status bebas pustaka untuk syarat yudisium."
        }).encode('utf-8')

        req = urllib.request.Request(
            API_CONTACT_URL,
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST"
        )
        with urllib.request.urlopen(req) as res:
            self.assertEqual(res.getcode(), 200)
            data = json.loads(res.read().decode('utf-8'))
            self.assertTrue(data.get("success"))
            self.assertIn("message", data)
            self.assertEqual(data.get("data", {}).get("nama"), "Ahmad Dahlan")
            self.assertEqual(data.get("data", {}).get("kategori"), "Bebas Pustaka Online")

    def test_contact_api_fails_with_empty_payload(self):
        payload = json.dumps({}).encode('utf-8')
        req = urllib.request.Request(
            API_CONTACT_URL,
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST"
        )
        try:
            urllib.request.urlopen(req)
            self.fail("Expected HTTPError 400")
        except urllib.error.HTTPError as e:
            self.assertEqual(e.code, 400)
            data = json.loads(e.read().decode('utf-8'))
            self.assertFalse(data.get("success"))
            self.assertIn("errors", data)

    def test_contact_api_fails_with_missing_field(self):
        payload = json.dumps({
            "nama": "Siti Walidah",
            "kontak": "08123456789",
            "kategori": "Sirkulasi & Peminjaman",
            # missing subjek and pesan
        }).encode('utf-8')

        req = urllib.request.Request(
            API_CONTACT_URL,
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST"
        )
        try:
            urllib.request.urlopen(req)
            self.fail("Expected HTTPError 400")
        except urllib.error.HTTPError as e:
            self.assertEqual(e.code, 400)
            data = json.loads(e.read().decode('utf-8'))
            self.assertFalse(data.get("success"))


class TestKontakFooter(unittest.TestCase):
    """Validation that standard site footer is rendered on Kontak page."""

    def test_footer_present(self):
        html = urllib.request.urlopen(KONTAK_URL).read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        footer = soup.find('footer', {'data-purpose': 'site-footer'})
        self.assertIsNotNone(footer, "Site footer with data-purpose='site-footer' not found")
        self.assertIn("Perpustakaan Universitas Muhammadiyah Malang", footer.text)


if __name__ == '__main__':
    unittest.main()
