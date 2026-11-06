#!/usr/bin/env python3
"""
Test Suite: Tentang Kami Page Validation
Verifies the Tentang Kami page (http://localhost:48823/tentang-kami/) according to
FigCraft node 1663 ("Tentang Kami - Desktop") design and official data from lib.umm.ac.id.
"""

import os
import unittest
import urllib.request
import urllib.error
from bs4 import BeautifulSoup

BASE_URL = os.environ.get("WORDPRESS_BASE_URL", "http://localhost:48823")
TENTANG_URL = f"{BASE_URL}/tentang-kami/"


class TestTentangKamiRouting(unittest.TestCase):
    """Validation of Tentang Kami routes and HTTP response codes."""

    def test_tentang_kami_url_returns_http_200(self):
        res = urllib.request.urlopen(TENTANG_URL)
        self.assertEqual(res.getcode(), 200, f"Expected 200 from {TENTANG_URL}, got {res.getcode()}")
        self.assertIn("text/html", res.headers.get("Content-Type", ""))

    def test_tentang_kami_url_without_trailing_slash_resolves(self):
        res = urllib.request.urlopen(f"{BASE_URL}/tentang-kami")
        self.assertEqual(res.getcode(), 200, f"Expected 200 from {BASE_URL}/tentang-kami, got {res.getcode()}")

    def test_tentang_kami_page_purpose_marker_present(self):
        html = urllib.request.urlopen(TENTANG_URL).read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        main = soup.find('main', {'data-purpose': 'tentang-kami-page'})
        self.assertIsNotNone(main, "Main element with data-purpose='tentang-kami-page' not found")


class TestTentangKamiHeaderNav(unittest.TestCase):
    """Validation of header navigation active/inactive states."""

    def setUp(self):
        self.tentang_soup = BeautifulSoup(urllib.request.urlopen(TENTANG_URL).read().decode('utf-8'), 'html.parser')
        self.home_soup = BeautifulSoup(urllib.request.urlopen(f"{BASE_URL}/").read().decode('utf-8'), 'html.parser')
        self.koleksi_soup = BeautifulSoup(urllib.request.urlopen(f"{BASE_URL}/koleksi/").read().decode('utf-8'), 'html.parser')
        self.layanan_soup = BeautifulSoup(urllib.request.urlopen(f"{BASE_URL}/layanan/").read().decode('utf-8'), 'html.parser')
        self.berita_soup = BeautifulSoup(urllib.request.urlopen(f"{BASE_URL}/berita/").read().decode('utf-8'), 'html.parser')

    def test_desktop_nav_tentang_active_on_tentang_page(self):
        nav = self.tentang_soup.find('header', {'data-purpose': 'navigation-header'}).find('nav')
        self.assertIsNotNone(nav, "Header nav not found")

        tentang_link = nav.find('a', string=lambda s: s and 'Tentang Kami' in s)
        self.assertIsNotNone(tentang_link, "Link 'Tentang Kami' not found in desktop nav")
        classes = tentang_link.get('class', [])
        self.assertIn("text-brand-red", classes)
        self.assertIn("font-bold", classes)
        self.assertIn("border-b-2", classes)
        self.assertIn("border-brand-red", classes)
        self.assertIn("pb-1", classes)

        # Other items must not be active on tentang page
        for name in ['Beranda', 'Koleksi', 'Layanan', 'Berita']:
            link = nav.find('a', string=lambda s, n=name: s and n in s)
            self.assertIsNotNone(link, f"Link '{name}' not found")
            self.assertNotIn("border-b-2", link.get('class', []))

    def test_mobile_drawer_tentang_active_on_tentang_page(self):
        mobile_menu = self.tentang_soup.find('div', {'id': 'mobile-menu'})
        self.assertIsNotNone(mobile_menu, "Mobile menu #mobile-menu not found")

        tentang_link = mobile_menu.find('a', string=lambda s: s and 'Tentang Kami' in s)
        self.assertIsNotNone(tentang_link, "Mobile link 'Tentang Kami' not found")
        classes = tentang_link.get('class', [])
        self.assertIn("text-brand-red", classes)
        self.assertIn("font-bold", classes)
        self.assertIn("bg-red-50/70", classes)
        self.assertIn("rounded-lg", classes)
        self.assertIn("px-3", classes)
        self.assertIn("py-2.5", classes)

        # Other items must not be active on mobile menu
        for name in ['Beranda', 'Koleksi', 'Layanan', 'Berita']:
            link = mobile_menu.find('a', string=lambda s, n=name: s and n in s)
            self.assertIsNotNone(link, f"Mobile link '{name}' not found")
            self.assertNotIn("bg-red-50/70", link.get('class', []))

    def test_tentang_link_inactive_on_other_pages(self):
        pages = {
            'home': self.home_soup,
            'koleksi': self.koleksi_soup,
            'layanan': self.layanan_soup,
            'berita': self.berita_soup,
        }
        for page_name, soup in pages.items():
            nav = soup.find('header', {'data-purpose': 'navigation-header'}).find('nav')
            tentang_link = nav.find('a', string=lambda s: s and 'Tentang Kami' in s)
            self.assertIsNotNone(tentang_link, f"Tentang Kami link not found on {page_name}")
            self.assertNotIn("border-b-2", tentang_link.get('class', []), f"Tentang Kami should not be active on {page_name}")

            mobile_menu = soup.find('div', {'id': 'mobile-menu'})
            mobile_tentang = mobile_menu.find('a', string=lambda s: s and 'Tentang Kami' in s)
            self.assertIsNotNone(mobile_tentang, f"Mobile Tentang Kami link not found on {page_name}")
            self.assertNotIn("bg-red-50/70", mobile_tentang.get('class', []), f"Mobile Tentang Kami should not be active on {page_name}")

    def test_tentang_links_target_url(self):
        nav = self.tentang_soup.find('header', {'data-purpose': 'navigation-header'}).find('nav')
        tentang_link = nav.find('a', string=lambda s: s and 'Tentang Kami' in s)
        self.assertTrue(tentang_link.get('href', '').endswith('/tentang-kami/'))

        mobile_menu = self.tentang_soup.find('div', {'id': 'mobile-menu'})
        mobile_tentang = mobile_menu.find('a', string=lambda s: s and 'Tentang Kami' in s)
        self.assertTrue(mobile_tentang.get('href', '').endswith('/tentang-kami/'))


class TestTentangKamiHeroBanner(unittest.TestCase):
    """Validation of Hero Banner (Node 1695)."""

    def setUp(self):
        self.soup = BeautifulSoup(urllib.request.urlopen(TENTANG_URL).read().decode('utf-8'), 'html.parser')
        self.hero = self.soup.find('section', {'data-purpose': 'about-hero'})

    def test_hero_section_rendered(self):
        self.assertIsNotNone(self.hero, "Section data-purpose='about-hero' not found")

    def test_hero_heading_and_subtitle(self):
        h1 = self.hero.find('h1')
        self.assertIsNotNone(h1, "Hero H1 not found")
        self.assertIn("Tentang Perpustakaan UMM", h1.get_text())

        subtitle = self.hero.find('p')
        self.assertIsNotNone(subtitle, "Hero subtitle paragraph not found")
        self.assertIn("Pusat sumber belajar, penelitian ilmiah, dan inovasi literasi digital", subtitle.get_text())
        self.assertIn("Universitas Muhammadiyah Malang", subtitle.get_text())

    def test_hero_status_badges(self):
        badges_container = self.hero.find('div', {'data-purpose': 'hero-status-badges'})
        self.assertIsNotNone(badges_container, "Hero status badges container not found")
        badges_text = badges_container.get_text()

        expected_badges = [
            "Akreditasi A (Unggul) Perpustakaan Nasional RI",
            "Luas 5.586,72 m² di 4 Lokasi Kampus",
            "8 International & Thematic Corners",
            "Full Wi-Fi & RFID Self-Service",
        ]
        for badge in expected_badges:
            self.assertIn(badge, badges_text, f"Expected badge '{badge}' not found in hero")


class TestTentangKamiVisiMisi(unittest.TestCase):
    """Validation of Visi & Misi Section (Node 1708)."""

    def setUp(self):
        self.soup = BeautifulSoup(urllib.request.urlopen(TENTANG_URL).read().decode('utf-8'), 'html.parser')
        self.section = self.soup.find('section', {'data-purpose': 'about-visi-misi'})

    def test_visi_misi_section_rendered(self):
        self.assertIsNotNone(self.section, "Section data-purpose='about-visi-misi' not found")

    def test_visi_card_content(self):
        visi_card = self.section.find('div', {'data-purpose': 'about-visi-card'})
        self.assertIsNotNone(visi_card, "Visi card container not found")

        self.assertIn("VISI KAMI", visi_card.get_text())
        self.assertIn("Menjadi perpustakaan perguruan tinggi terkemuka bertaraf internasional", visi_card.get_text())
        self.assertIn("nilai-nilai Islam dan Kemuhammadiyahan", visi_card.get_text())
        self.assertIn("— Komitmen Menuju World Class University UMM", visi_card.get_text())

    def test_misi_card_content(self):
        misi_card = self.section.find('div', {'data-purpose': 'about-misi-card'})
        self.assertIsNotNone(misi_card, "Misi card container not found")

        self.assertIn("MISI PERPUSTAKAAN UMM", misi_card.get_text())
        expected_points = [
            "1. Mengembangkan koleksi cetak dan digital ilmiah bermutu tinggi sesuai dinamika kurikulum dan riset.",
            "2. Memberikan layanan informasi cerdas (Smart Library) berbasis teknologi mandiri, ramah pengguna, dan terpadu.",
            "3. Mendukung peningkatan reputasi dan publikasi ilmiah sivitas akademika melalui pendampingan literasi informasi.",
            "4. Menjalin kemitraan strategis nasional dan internasional guna memperluas akses sumber daya pengetahuan.",
        ]
        card_text = misi_card.get_text()
        for point in expected_points:
            self.assertIn(point, card_text, f"Misi point '{point}' not found in card")


class TestTentangKamiSejarah(unittest.TestCase):
    """Validation of Sejarah & Perkembangan Section (Node 1721)."""

    def setUp(self):
        self.soup = BeautifulSoup(urllib.request.urlopen(TENTANG_URL).read().decode('utf-8'), 'html.parser')
        self.section = self.soup.find('section', {'data-purpose': 'about-sejarah'})

    def test_sejarah_section_rendered(self):
        self.assertIsNotNone(self.section, "Section data-purpose='about-sejarah' not found")

    def test_sejarah_heading_and_paragraphs(self):
        self.assertIn("SEJARAH & PERKEMBANGAN", self.section.get_text())
        h2 = self.section.find('h2')
        self.assertIsNotNone(h2, "Sejarah H2 not found")
        self.assertIn("Transformasi Menuju Ekosistem Smart Library Modern", h2.get_text())

        paragraphs = self.section.find_all('p')
        self.assertGreaterEqual(len(paragraphs), 2, "Expected at least 2 history paragraphs")
        text = " ".join([p.get_text() for p in paragraphs])
        self.assertIn("tahun 1964", text)
        self.assertIn("tahun 1986", text)
        self.assertIn("tahun 1993", text)
        self.assertIn("2002–sekarang", text)
        self.assertIn("MDLRG", text)
        self.assertIn("myUMM Library", text)
        self.assertIn("5.586,72 m²", text)
        self.assertIn("0011 O/LAP.PT/XI.2019", text)
        self.assertIn("Juara Favorit East Java Academic Librarian Awards 2020", text)

    def test_sejarah_stats_cards(self):
        stats_grid = self.section.find('div', {'data-purpose': 'about-stats-grid'})
        self.assertIsNotNone(stats_grid, "Stats grid not found")

        expected_stats = [
            ("1964", "Tahun Berdiri", "Bersama lahirnya UMM"),
            ("5.586,72 m²", "Total Luas Gedung", "4 Lokasi Layanan Terpadu"),
            ("Akreditasi A", "Perpusnas RI", "No. Sertifikat: 0011 O/LAP.PT/XI.2019"),
            ("Juara Favorit", "Librarian Awards", "East Java Academic Librarian 2020"),
        ]
        grid_text = stats_grid.get_text()
        for val, title, sub in expected_stats:
            self.assertIn(val, grid_text, f"Stat value '{val}' not found")
            self.assertIn(title, grid_text, f"Stat title '{title}' not found")
            self.assertIn(sub, grid_text, f"Stat sub '{sub}' not found")

    def test_sejarah_history_milestones(self):
        milestones_grid = self.section.find('div', {'data-purpose': 'about-milestones-grid'})
        self.assertIsNotNone(milestones_grid, "Milestones grid not found")
        grid_text = milestones_grid.get_text()

        expected_milestones = [
            ("1964", "Berdiri Bersama UMM", "berdirinya Universitas Muhammadiyah Malang"),
            ("1986", "Penataan Standar PT", "standardisasi layanan perpustakaan perguruan tinggi"),
            ("1993", "Relokasi Kampus III", "Kampus III Tlogomas"),
            ("2002–sekarang", "Otomasi LASer & myUMM", "MDLRG"),
        ]
        for year, title, desc_frag in expected_milestones:
            self.assertIn(year, grid_text, f"Milestone year '{year}' not found")
            self.assertIn(title, grid_text, f"Milestone title '{title}' not found")
            self.assertIn(desc_frag, grid_text, f"Milestone desc fragment '{desc_frag}' not found")


class TestTentangKamiBranches(unittest.TestCase):
    """Validation of Jaringan Lokasi & Unit Perpustakaan (Node 1746)."""

    def setUp(self):
        self.soup = BeautifulSoup(urllib.request.urlopen(TENTANG_URL).read().decode('utf-8'), 'html.parser')
        self.section = self.soup.find('section', {'data-purpose': 'about-branches'})

    def test_branches_section_rendered(self):
        self.assertIsNotNone(self.section, "Section data-purpose='about-branches' not found")

    def test_branches_header(self):
        h2 = self.section.find('h2')
        self.assertIsNotNone(h2)
        self.assertIn("Jaringan Lokasi & Unit Perpustakaan", h2.get_text())
        self.assertIn("5.586,72 m²", self.section.get_text())
        self.assertIn("4 lokasi", self.section.get_text())

    def test_branches_cards(self):
        grid = self.section.find('div', {'data-purpose': 'about-branches-grid'})
        self.assertIsNotNone(grid, "Branches grid not found")

        expected_branches = [
            ("Pusat", "Perpustakaan Pusat (Kampus III)", "Jl. Raya Tlogomas No. 246", "Gedung 3 lantai, sirkulasi utama"),
            ("FK & FIKES", "Perpustakaan Kampus II", "Jl. Bendungan Sutami No. 188", "Fakultas Kedokteran dan Fakultas Ilmu Kesehatan"),
            ("S2 & S3", "Perpustakaan Pascasarjana", "GKB 4 Lantai 1, Kampus III", "Koleksi riset tesis, disertasi"),
            ("AIK", "Perpustakaan Masjid AR Fachruddin", "Kompleks Masjid Kampus III", "Al-Islam, Kemuhammadiyahan"),
        ]
        text = grid.get_text()
        for badge, title, address, desc_frag in expected_branches:
            self.assertIn(badge, text, f"Branch badge '{badge}' not found")
            self.assertIn(title, text, f"Branch title '{title}' not found")
            self.assertIn(address, text, f"Branch address '{address}' not found")
            self.assertIn(desc_frag, text, f"Branch description fragment '{desc_frag}' not found")


class TestTentangKamiThematicCorners(unittest.TestCase):
    """Validation of Fasilitas Unggulan: International & Thematic Corners (Node 1775)."""

    def setUp(self):
        self.soup = BeautifulSoup(urllib.request.urlopen(TENTANG_URL).read().decode('utf-8'), 'html.parser')
        self.section = self.soup.find('section', {'data-purpose': 'about-thematic-corners'})

    def test_corners_section_rendered(self):
        self.assertIsNotNone(self.section, "Section data-purpose='about-thematic-corners' not found")

    def test_corners_header(self):
        h2 = self.section.find('h2')
        self.assertIsNotNone(h2)
        self.assertIn("Fasilitas Unggulan: International & Thematic Corners", h2.get_text())
        self.assertIn("Kerja sama kemitraan global dan literasi kultural", self.section.get_text())

    def test_corners_cards(self):
        grid = self.section.find('div', {'data-purpose': 'about-corners-grid'})
        self.assertIsNotNone(grid, "Corners grid not found")

        expected_corners = [
            ("Muhammadiyah Corner", "Pusat Studi Kemuhammadiyahan"),
            ("American Corner & EducationUSA", "Kedutaan Besar AS & EducationUSA"),
            ("China Corner", "Konfusius Institute & Tiongkok"),
            ("Thailand Corner", "Kemitraan Pendidikan Thailand"),
            ("India Corner", "Kedutaan Besar India Jakarta"),
            ("Aussie Corner", "Pemerintah Australia"),
            ("Mandiri Corner", "Bank Mandiri Literacy Hub"),
            ("Jakob Oetama Corner", "Yayasan Kompas Gramedia"),
        ]
        text = grid.get_text()
        for title, partner in expected_corners:
            self.assertIn(title, text, f"Thematic corner title '{title}' not found")
            self.assertIn(partner, text, f"Thematic corner partner '{partner}' not found")


class TestTentangKamiLeadership(unittest.TestCase):
    """Validation of Struktur Organisasi & Tim Pengelola Perpustakaan."""

    def setUp(self):
        self.soup = BeautifulSoup(urllib.request.urlopen(TENTANG_URL).read().decode('utf-8'), 'html.parser')
        self.section = self.soup.find('section', {'data-purpose': 'about-leadership'})

    def test_leadership_section_rendered(self):
        self.assertIsNotNone(self.section, "Section data-purpose='about-leadership' not found")

    def test_leadership_header(self):
        h2 = self.section.find('h2')
        self.assertIsNotNone(h2)
        self.assertIn("Struktur Organisasi & Tim Pengelola Perpustakaan", h2.get_text())
        self.assertIn("Pustakawan tersertifikasi dan tenaga fungsional profesional", self.section.get_text())

    def test_leadership_pimpinan_members(self):
        pimpinan_grid = self.section.find('div', {'data-purpose': 'about-leadership-pimpinan-grid'})
        self.assertIsNotNone(pimpinan_grid, "Pimpinan grid not found")
        text = pimpinan_grid.get_text()

        expected_pimpinan = [
            ("Asykaria Purwaningsih, S.IIP", "Kepala Perpustakaan"),
            ("Dian Puspitasari, S.AP", "Sekretaris Perpustakaan"),
        ]
        for name, role in expected_pimpinan:
            self.assertIn(name, text, f"Pimpinan name '{name}' not found")
            self.assertIn(role, text, f"Pimpinan role '{role}' not found")

    def test_leadership_kaur_members(self):
        kaur_grid = self.section.find('div', {'data-purpose': 'about-leadership-kaur-grid'})
        self.assertIsNotNone(kaur_grid, "Kaur grid not found")
        text = kaur_grid.get_text()

        expected_kaur = [
            ("Melati Purba Bestari, S.Sos", "Kaur Referensi, Pelatihan, & Humas"),
            ("Moh. Zawawi, A.Md, S.I.Pust", "Kaur Digital Library"),
            ("Retno Widiyastuti Ika Wijaya, M.IP", "Kaur Perpustakaan Masjid AR Fachruddin"),
            ("Nurhadin, A.Md", "Kaur Perpustakaan Kampus 2"),
            ("Arif Yuni Ismanto, ST", "Kaur Sirkulasi Perpustakaan Pusat"),
            ("Fachrina Aprilia, S.AP", "Kaur Pengolahan Perpustakaan Pusat"),
        ]
        for name, role in expected_kaur:
            self.assertIn(name, text, f"Kaur name '{name}' not found")
            self.assertIn(role, text, f"Kaur role '{role}' not found")

    def test_leadership_staf_profesional_members(self):
        staf_grid = self.section.find('div', {'data-purpose': 'about-leadership-staf-grid'})
        self.assertIsNotNone(staf_grid, "Staf profesional grid not found")
        text = staf_grid.get_text()

        expected_staf = [
            "Agung Shofiyulloh Salya, S.Si",
            "Lucky Rais Irawan, S.IP",
            "Syahruly Nizar Albigaeri, S.IP",
            "Moch. Afifi",
            "DNA Iftinan, S.A.P., M.A.",
            "Umi Chasanah, S.Sos",
            "Rafikasari Sri Widya Warsa",
            "Deni Siswanto",
            "Didik Hariyanto",
        ]
        for name in expected_staf:
            self.assertIn(name, text, f"Staf profesional name '{name}' not found")


class TestTentangKamiFooter(unittest.TestCase):
    """Validation of standard site footer presence."""

    def test_footer_rendered(self):
        html = urllib.request.urlopen(TENTANG_URL).read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        footer = soup.find('footer')
        self.assertIsNotNone(footer, "Site footer element not found")
        footer_text = footer.get_text()
        self.assertIn("Perpustakaan Universitas Muhammadiyah Malang", footer_text)
        self.assertIn("All rights reserved", footer_text)


class TestTentangKamiEdgeCases(unittest.TestCase):
    """Edge cases, accessibility, section sequence, and navigation boundaries."""

    def test_tentang_kami_with_query_params_keeps_nav_active(self):
        url_with_query = f"{TENTANG_URL}?utm_source=test&tab=profile"
        html = urllib.request.urlopen(url_with_query).read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        nav = soup.find('header', {'data-purpose': 'navigation-header'}).find('nav')
        tentang_link = nav.find('a', string=lambda s: s and 'Tentang Kami' in s)
        self.assertIsNotNone(tentang_link)
        self.assertIn("border-b-2", tentang_link.get('class', []))
        self.assertIn("text-brand-red", tentang_link.get('class', []))

    def test_tentang_link_inactive_on_search_page(self):
        search_url = f"{BASE_URL}/?s=perpustakaan&post_type=library_collection"
        html = urllib.request.urlopen(search_url).read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        nav = soup.find('header', {'data-purpose': 'navigation-header'}).find('nav')
        tentang_link = nav.find('a', string=lambda s: s and 'Tentang Kami' in s)
        self.assertIsNotNone(tentang_link)
        self.assertNotIn("border-b-2", tentang_link.get('class', []))

    def test_tentang_link_inactive_on_404_page(self):
        non_existent_url = f"{BASE_URL}/halaman-tidak-ditemukan-404-test/"
        try:
            res = urllib.request.urlopen(non_existent_url)
            html = res.read().decode('utf-8')
        except urllib.error.HTTPError as e:
            html = e.read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        header = soup.find('header', {'data-purpose': 'navigation-header'})
        if header and header.find('nav'):
            tentang_link = header.find('nav').find('a', string=lambda s: s and 'Tentang Kami' in s)
            if tentang_link:
                self.assertNotIn("border-b-2", tentang_link.get('class', []))

    def test_document_title_and_main_landmark(self):
        html = urllib.request.urlopen(TENTANG_URL).read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        self.assertIsNotNone(soup.title, "HTML <title> tag missing")
        self.assertIn("Tentang Kami", soup.title.get_text())

        main = soup.find('main')
        self.assertIsNotNone(main)
        self.assertEqual(main.get('role'), 'main')
        self.assertEqual(main.get('id'), 'content')

    def test_section_sequence_and_counts(self):
        html = urllib.request.urlopen(TENTANG_URL).read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        main = soup.find('main', {'data-purpose': 'tentang-kami-page'})
        self.assertIsNotNone(main)

        sections = main.find_all('section')
        expected_purposes = [
            'about-hero',
            'about-visi-misi',
            'about-sejarah',
            'about-branches',
            'about-thematic-corners',
            'about-leadership',
        ]
        actual_purposes = [s.get('data-purpose') for s in sections]
        self.assertEqual(actual_purposes, expected_purposes, "Sections are not in the expected order")

        # Verify exact component counts matching official data
        hero_badges = main.find('div', {'data-purpose': 'hero-status-badges'}).find_all('span')
        self.assertEqual(len(hero_badges), 4, "Expected exactly 4 hero status badges")

        misi_items = main.find('div', {'data-purpose': 'about-misi-card'}).find_all('li')
        self.assertEqual(len(misi_items), 4, "Expected exactly 4 misi points")

        stats_items = main.find('div', {'data-purpose': 'about-stats-grid'}).find_all('div', recursive=False)
        self.assertEqual(len(stats_items), 4, "Expected exactly 4 sejarah stats cards")

        milestone_items = main.find('div', {'data-purpose': 'about-milestones-grid'}).find_all('div', recursive=False)
        self.assertEqual(len(milestone_items), 4, "Expected exactly 4 history milestones")

        branch_cards = main.find('div', {'data-purpose': 'about-branches-grid'}).find_all('div', recursive=False)
        self.assertEqual(len(branch_cards), 4, "Expected exactly 4 branch cards")

        corner_cards = main.find('div', {'data-purpose': 'about-corners-grid'}).find_all('div', recursive=False)
        self.assertEqual(len(corner_cards), 8, "Expected exactly 8 thematic corner cards")

        pimpinan_cards = main.find('div', {'data-purpose': 'about-leadership-pimpinan-grid'}).find_all('div', recursive=False)
        self.assertEqual(len(pimpinan_cards), 2, "Expected exactly 2 pimpinan cards")

        kaur_cards = main.find('div', {'data-purpose': 'about-leadership-kaur-grid'}).find_all('div', recursive=False)
        self.assertEqual(len(kaur_cards), 6, "Expected exactly 6 kaur cards")

        staf_cards = main.find('div', {'data-purpose': 'about-leadership-staf-grid'}).find_all('div', recursive=False)
        self.assertEqual(len(staf_cards), 9, "Expected exactly 9 staf profesional cards")

    def test_accessibility_emojis_and_headings_hierarchy(self):
        html = urllib.request.urlopen(TENTANG_URL).read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        main = soup.find('main', {'data-purpose': 'tentang-kami-page'})

        # Single H1 on page
        h1_tags = soup.find_all('h1')
        self.assertEqual(len(h1_tags), 1, "Expected exactly 1 H1 heading on the page")

        # H2 tags present for sections
        h2_tags = main.find_all('h2')
        self.assertGreaterEqual(len(h2_tags), 4, "Expected at least 4 H2 headings across sections")

        # Emoji icons in thematic corners have aria-hidden='true'
        corner_grid = main.find('div', {'data-purpose': 'about-corners-grid'})
        for corner in corner_grid.find_all('div', recursive=False):
            icon_span = corner.find('span')
            self.assertIsNotNone(icon_span)
            self.assertEqual(icon_span.get('aria-hidden'), 'true')


class TestTentangKamiOfficialDataDeepVerification(unittest.TestCase):
    """Independent deep verification of official data points from lib.umm.ac.id."""

    def setUp(self):
        self.raw_html = urllib.request.urlopen(TENTANG_URL).read().decode('utf-8')
        self.soup = BeautifulSoup(self.raw_html, 'html.parser')
        self.main = self.soup.find('main', {'data-purpose': 'tentang-kami-page'})
        self.assertIsNotNone(self.main, "Main element not found")

    def test_building_area_and_four_locations_integration(self):
        """Verify building area 5.586,72 m² and 4 distributed library locations."""
        page_text = self.main.get_text()
        self.assertIn("5.586,72 m²", page_text)
        self.assertNotIn("Â²", self.raw_html, "Encoding artifact Â² detected in HTML")
        self.assertNotIn("\ufffd", self.raw_html, "Unicode replacement character detected")

        # Verify 4 distributed locations
        branches_section = self.main.find('section', {'data-purpose': 'about-branches'})
        self.assertIsNotNone(branches_section)
        branch_cards = branches_section.find('div', {'data-purpose': 'about-branches-grid'}).find_all('div', recursive=False)
        self.assertEqual(len(branch_cards), 4)

        expected_locations = {
            'Pusat': ('Perpustakaan Pusat (Kampus III)', 'Jl. Raya Tlogomas No. 246'),
            'FK & FIKES': ('Perpustakaan Kampus II', 'Jl. Bendungan Sutami No. 188'),
            'S2 & S3': ('Perpustakaan Pascasarjana', 'GKB 4 Lantai 1, Kampus III'),
            'AIK': ('Perpustakaan Masjid AR Fachruddin', 'Kompleks Masjid Kampus III'),
        }

        for card in branch_cards:
            badge = card.find('span').get_text(strip=True)
            self.assertIn(badge, expected_locations)
            title = card.find('h3').get_text(strip=True)
            address = card.find('div').get_text(strip=True)
            exp_title, exp_addr = expected_locations[badge]
            self.assertEqual(title, exp_title)
            self.assertIn(exp_addr, address)

    def test_accreditation_and_awards_credentials(self):
        """Verify certificate 0011 O/LAP.PT/XI.2019 and East Java Academic Librarian Awards 2020."""
        page_text = self.main.get_text()
        self.assertIn("0011 O/LAP.PT/XI.2019", page_text)
        self.assertIn("East Java Academic Librarian Awards 2020", page_text)
        self.assertIn("Akreditasi Nilai A", page_text)
        self.assertIn("Juara Favorit", page_text)

        # In stats grid specifically
        stats_grid = self.main.find('div', {'data-purpose': 'about-stats-grid'})
        stats_text = stats_grid.get_text()
        self.assertIn("0011 O/LAP.PT/XI.2019", stats_text)
        self.assertIn("East Java Academic Librarian 2020", stats_text)
        self.assertIn("Perpusnas RI", stats_text)

    def test_history_four_milestones_and_mdlrg_system(self):
        """Verify 4 milestones (1964, 1986, 1993, 2002–sekarang LASer MDLRG)."""
        milestones_grid = self.main.find('div', {'data-purpose': 'about-milestones-grid'})
        cards = milestones_grid.find_all('div', recursive=False)
        self.assertEqual(len(cards), 4)

        milestones_data = []
        for card in cards:
            year = card.find('span').get_text(strip=True)
            title = card.find('h4').get_text(strip=True)
            desc = card.find('p').get_text(strip=True)
            milestones_data.append((year, title, desc))

        self.assertEqual(milestones_data[0][0], "1964")
        self.assertEqual(milestones_data[1][0], "1986")
        self.assertEqual(milestones_data[2][0], "1993")
        self.assertEqual(milestones_data[3][0], "2002–sekarang")

        self.assertIn("MDLRG", milestones_data[3][2])
        self.assertIn("LASer", milestones_data[3][1])
        self.assertIn("myUMM", milestones_data[3][1])
        self.assertIn("RFID", milestones_data[3][2])

    def test_staff_directory_hierarchy_and_full_names(self):
        """Verify 3-tier staff directory with exact names, roles, and avatar initials."""
        # Tier 1: Pimpinan
        pimpinan_grid = self.main.find('div', {'data-purpose': 'about-leadership-pimpinan-grid'})
        pimpinan_cards = pimpinan_grid.find_all('div', recursive=False)
        self.assertEqual(len(pimpinan_cards), 2)

        p1_name = pimpinan_cards[0].find('h4').get_text(strip=True)
        p1_role = pimpinan_cards[0].find('p').get_text(strip=True)
        p1_initial = pimpinan_cards[0].find('div', class_=lambda c: c and 'bg-brand-red' in c).get_text(strip=True)
        self.assertEqual(p1_name, "Asykaria Purwaningsih, S.IIP")
        self.assertEqual(p1_role, "Kepala Perpustakaan")
        self.assertEqual(p1_initial, "A")

        p2_name = pimpinan_cards[1].find('h4').get_text(strip=True)
        p2_role = pimpinan_cards[1].find('p').get_text(strip=True)
        p2_initial = pimpinan_cards[1].find('div', class_=lambda c: c and 'bg-brand-red' in c).get_text(strip=True)
        self.assertEqual(p2_name, "Dian Puspitasari, S.AP")
        self.assertEqual(p2_role, "Sekretaris Perpustakaan")
        self.assertEqual(p2_initial, "D")

        # Tier 2: Kepala Urusan (6)
        kaur_grid = self.main.find('div', {'data-purpose': 'about-leadership-kaur-grid'})
        kaur_cards = kaur_grid.find_all('div', recursive=False)
        self.assertEqual(len(kaur_cards), 6)

        expected_kaur = [
            ("Melati Purba Bestari, S.Sos", "Kaur Referensi, Pelatihan, & Humas"),
            ("Moh. Zawawi, A.Md, S.I.Pust", "Kaur Digital Library"),
            ("Retno Widiyastuti Ika Wijaya, M.IP", "Kaur Perpustakaan Masjid AR Fachruddin"),
            ("Nurhadin, A.Md", "Kaur Perpustakaan Kampus 2"),
            ("Arif Yuni Ismanto, ST", "Kaur Sirkulasi Perpustakaan Pusat"),
            ("Fachrina Aprilia, S.AP", "Kaur Pengolahan Perpustakaan Pusat"),
        ]
        for i, (exp_name, exp_role) in enumerate(expected_kaur):
            card = kaur_cards[i]
            badge = card.find('span').get_text(strip=True)
            self.assertEqual(badge, "Kepala Urusan")
            name = card.find('h4').get_text(strip=True)
            role = card.find('p').get_text(strip=True)
            self.assertEqual(name, exp_name)
            self.assertEqual(role, exp_role)

        # Tier 3: Staf Profesional (9)
        staf_grid = self.main.find('div', {'data-purpose': 'about-leadership-staf-grid'})
        staf_cards = staf_grid.find_all('div', recursive=False)
        self.assertEqual(len(staf_cards), 9)

        expected_staf = [
            "Agung Shofiyulloh Salya, S.Si",
            "Lucky Rais Irawan, S.IP",
            "Syahruly Nizar Albigaeri, S.IP",
            "Moch. Afifi",
            "DNA Iftinan, S.A.P., M.A.",
            "Umi Chasanah, S.Sos",
            "Rafikasari Sri Widya Warsa",
            "Deni Siswanto",
            "Didik Hariyanto",
        ]
        for i, exp_name in enumerate(expected_staf):
            card = staf_cards[i]
            staf_name = card.find_all('span')[1].get_text(strip=True)
            self.assertEqual(staf_name, exp_name)

        # Uniqueness of all 17 personnel
        all_names = [p1_name, p2_name] + [k[0] for k in expected_kaur] + expected_staf
        self.assertEqual(len(all_names), 17)
        self.assertEqual(len(set(all_names)), 17, "All 17 staff names must be distinct")

    def test_no_php_execution_artifacts(self):
        """Verify no unexecuted PHP code or error notices leak into output."""
        self.assertNotIn("<?php", self.raw_html)
        self.assertNotIn("?>", self.raw_html)
        self.assertNotIn("Fatal error:", self.raw_html)
        self.assertNotIn("Parse error:", self.raw_html)
        self.assertNotIn("Notice:", self.raw_html)
        self.assertNotIn("Warning:", self.raw_html)

if __name__ == '__main__':
    unittest.main()
