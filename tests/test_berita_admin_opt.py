#!/usr/bin/env python3
"""
Test Suite: Berita & Informasi Admin Workflow Optimization & Template Integration
Perpustakaan UMM (hello-elementor-child & umm-library-core)

Verifies:
1. Rename "Posts" post type and "Categories" taxonomy labels to "Berita & Informasi".
2. Rename WP-Admin menu and submenu items for edit.php.
3. Registration of post meta keys (_umm_news_author, _umm_agenda_date, etc.).
4. Rendering of Custom Author and Agenda Schedule meta boxes with placeholders and nonces.
5. Meta saving, sanitization, and security (nonce verification, strip_tags).
6. Admin listing table columns (Thumbnail, Title, Penulis / Humas, Kategori Berita).
7. Helper function umm_get_news_author() fallback logic.
8. Frontend template integration on /berita/ and single post.
"""

import json
import os
import subprocess
import unittest
import urllib.request
import urllib.error

BASE_URL = os.environ.get("WORDPRESS_BASE_URL", "http://localhost:48823")
COMPOSE_PROJECT = os.environ.get("COMPOSE_PROJECT_NAME", "perpustakaan-umm")
WORKTREE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def run_wp_eval(php_code: str) -> str:
    """Execute PHP code within WordPress environment via WP-CLI."""
    cmd = [
        "docker",
        "compose",
        "run",
        "--rm",
        "wpcli",
        "wp",
        "eval",
        php_code,
    ]
    env = os.environ.copy()
    env["COMPOSE_PROJECT_NAME"] = COMPOSE_PROJECT
    res = subprocess.run(
        cmd,
        cwd=WORKTREE_DIR,
        capture_output=True,
        text=True,
        check=True,
        env=env,
    )
    raw = res.stdout.strip()
    # In case of any leading output, find JSON boundaries
    if "{" in raw and raw.rfind("}") > raw.find("{"):
        start = raw.find("{")
        end = raw.rfind("}") + 1
        return raw[start:end]
    return raw


class TestBeritaLabelsAndTaxonomy(unittest.TestCase):
    """Validation of post type and category label renaming."""

    @classmethod
    def setUpClass(cls):
        php = """
        global $wp_post_types, $wp_taxonomies;
        $post_type = get_post_type_object('post');
        $tax = get_taxonomy('category');

        echo json_encode([
            'post_labels' => $post_type ? (array) $post_type->labels : [],
            'tax_labels'  => $tax ? (array) $tax->labels : [],
        ]);
        """
        out = run_wp_eval(php)
        cls.data = json.loads(out)

    def test_post_type_name_is_berita_dan_informasi(self):
        labels = self.data["post_labels"]
        self.assertEqual(labels.get("name"), "Berita & Informasi")
        self.assertEqual(labels.get("singular_name"), "Berita")
        self.assertEqual(labels.get("menu_name"), "Berita & Informasi")

    def test_post_type_action_labels(self):
        labels = self.data["post_labels"]
        self.assertEqual(labels.get("all_items"), "Semua Berita")
        self.assertEqual(labels.get("add_new"), "Tambah Berita")
        self.assertEqual(labels.get("add_new_item"), "Tambah Berita Baru")
        self.assertEqual(labels.get("edit_item"), "Edit Berita")

    def test_category_taxonomy_labels(self):
        labels = self.data["tax_labels"]
        self.assertEqual(labels.get("name"), "Kategori Berita")
        self.assertEqual(labels.get("singular_name"), "Kategori Berita")
        self.assertEqual(labels.get("menu_name"), "Kategori Berita")
        self.assertEqual(labels.get("all_items"), "Semua Kategori")


class TestBeritaAdminMenu(unittest.TestCase):
    """Validation of WP-Admin menu and submenu structure."""

    @classmethod
    def setUpClass(cls):
        php = """
        global $menu, $submenu;
        $menu = [
            5 => ['Posts', 'edit_posts', 'edit.php', '', 'menu-top', 'menu-posts', 'dashicons-admin-post'],
        ];
        $submenu = [
            'edit.php' => [
                5  => ['All Posts', 'edit_posts', 'edit.php'],
                10 => ['Add New Post', 'edit_posts', 'post-new.php'],
                15 => ['Categories', 'manage_categories', 'edit-tags.php?taxonomy=category'],
            ],
        ];
        do_action('admin_menu');

        $posts_menu_title = '';
        foreach ($menu as $item) {
            if (isset($item[2]) && $item[2] === 'edit.php') {
                $posts_menu_title = $item[0];
                break;
            }
        }

        $edit_submenus = [];
        if (isset($submenu['edit.php'])) {
            foreach ($submenu['edit.php'] as $sub) {
                $edit_submenus[$sub[2]] = $sub[0];
            }
        }

        echo json_encode([
            'menu_title' => $posts_menu_title,
            'submenus'   => $edit_submenus,
        ]);
        """
        out = run_wp_eval(php)
        cls.data = json.loads(out)

    def test_admin_main_menu_title(self):
        self.assertEqual(self.data["menu_title"], "Berita & Informasi")

    def test_admin_submenus_renamed(self):
        submenus = self.data["submenus"]
        self.assertIn("edit.php", submenus)
        self.assertEqual(submenus.get("edit.php"), "Semua Berita")

        self.assertIn("post-new.php", submenus)
        self.assertEqual(submenus.get("post-new.php"), "Tambah Berita")

        self.assertIn("edit-tags.php?taxonomy=category", submenus)
        self.assertEqual(submenus.get("edit-tags.php?taxonomy=category"), "Kategori Berita")


class TestBeritaPostMetaRegistration(unittest.TestCase):
    """Validation of registered post meta fields."""

    @classmethod
    def setUpClass(cls):
        php = """
        $meta_keys = get_registered_meta_keys('post', 'post');
        $result = [];
        foreach (['_umm_news_author', '_umm_agenda_date', '_umm_agenda_time', '_umm_agenda_location'] as $k) {
            $result[$k] = [
                'registered'   => isset($meta_keys[$k]),
                'show_in_rest' => isset($meta_keys[$k]) ? (bool) ($meta_keys[$k]['show_in_rest'] ?? false) : false,
            ];
        }
        echo json_encode($result);
        """
        out = run_wp_eval(php)
        cls.data = json.loads(out)

    def test_news_author_meta_registered(self):
        self.assertTrue(self.data["_umm_news_author"]["registered"])
        self.assertTrue(self.data["_umm_news_author"]["show_in_rest"])

    def test_agenda_meta_registered(self):
        self.assertTrue(self.data["_umm_agenda_date"]["registered"])
        self.assertTrue(self.data["_umm_agenda_date"]["show_in_rest"])
        self.assertTrue(self.data["_umm_agenda_time"]["registered"])
        self.assertTrue(self.data["_umm_agenda_location"]["registered"])


class TestBeritaMetaBoxesAndRendering(unittest.TestCase):
    """Validation of Meta Box rendering, HTML placeholders, and nonces."""

    @classmethod
    def setUpClass(cls):
        php = """
        global $wp_meta_boxes;
        do_action('add_meta_boxes', 'post', null);

        $dummy_post = (object) ['ID' => 0];

        ob_start();
        if (function_exists('umm_render_news_author_meta_box')) {
            umm_render_news_author_meta_box($dummy_post);
        }
        $author_html = ob_get_clean();

        ob_start();
        if (function_exists('umm_render_agenda_meta_box')) {
            umm_render_agenda_meta_box($dummy_post);
        }
        $agenda_html = ob_get_clean();

        echo json_encode([
            'has_author_box' => isset($wp_meta_boxes['post']['normal']['high']['umm_post_news_author']),
            'has_agenda_box' => isset($wp_meta_boxes['post']['normal']['high']['umm_post_agenda_schedule']),
            'author_html'    => $author_html,
            'agenda_html'    => $agenda_html,
        ]);
        """
        out = run_wp_eval(php)
        cls.data = json.loads(out)

    def test_meta_boxes_registered(self):
        self.assertTrue(self.data["has_author_box"], "umm_post_news_author meta box must be registered")
        self.assertTrue(self.data["has_agenda_box"], "umm_post_agenda_schedule meta box must be registered")

    def test_news_author_meta_box_elements(self):
        html = self.data["author_html"]
        self.assertIn('name="umm_news_author"', html)
        self.assertIn('placeholder="Humas Perpustakaan UMM"', html)
        self.assertIn('umm_news_author_nonce', html)

    def test_agenda_meta_box_elements(self):
        html = self.data["agenda_html"]
        self.assertIn('type="date"', html)
        self.assertIn('name="umm_agenda_date"', html)
        self.assertIn('name="umm_agenda_time"', html)
        self.assertIn('Contoh: 09.00 - 12.00 WIB', html)
        self.assertIn('name="umm_agenda_location"', html)
        self.assertIn('Ruang Training Perpustakaan', html)
        self.assertIn('umm_agenda_meta_nonce', html)


class TestBeritaMetaSaveAndSanitization(unittest.TestCase):
    """Validation of meta saving security, nonces, and XSS sanitization."""

    def test_save_with_valid_nonce_and_xss_sanitization(self):
        php = """
        wp_set_current_user(1);
        $post_id = wp_insert_post([
            'post_title'   => 'Test Berita Sanitization',
            'post_type'    => 'post',
            'post_status'  => 'draft',
        ]);

        $_POST['umm_news_author_nonce'] = wp_create_nonce('umm_save_news_author');
        $_POST['umm_news_author']       = '<script>alert("xss")</script>Tim Humas & Promosi';

        $_POST['umm_agenda_meta_nonce'] = wp_create_nonce('umm_save_agenda_meta');
        $_POST['umm_agenda_date']       = '2026-11-20';
        $_POST['umm_agenda_time']       = '08.30 - 11.30 WIB';
        $_POST['umm_agenda_location']   = '<b>Gedung Kuliah Bersama I</b>';

        do_action('save_post_post', $post_id, get_post($post_id), true);

        $saved_author   = get_post_meta($post_id, '_umm_news_author', true);
        $saved_date     = get_post_meta($post_id, '_umm_agenda_date', true);
        $saved_time     = get_post_meta($post_id, '_umm_agenda_time', true);
        $saved_location = get_post_meta($post_id, '_umm_agenda_location', true);

        wp_delete_post($post_id, true);

        echo json_encode([
            'author'   => $saved_author,
            'date'     => $saved_date,
            'time'     => $saved_time,
            'location' => $saved_location,
        ]);
        """
        out = run_wp_eval(php)
        data = json.loads(out)

        self.assertEqual(data["author"], "Tim Humas & Promosi", "Script tags must be stripped from author field")
        self.assertEqual(data["date"], "2026-11-20")
        self.assertEqual(data["time"], "08.30 - 11.30 WIB")
        self.assertEqual(data["location"], "Gedung Kuliah Bersama I", "HTML tags must be stripped from location")

    def test_save_ignored_with_invalid_nonce(self):
        php = """
        wp_set_current_user(1);
        $post_id = wp_insert_post([
            'post_title'   => 'Test Berita Nonce Security',
            'post_type'    => 'post',
            'post_status'  => 'draft',
        ]);
        update_post_meta($post_id, '_umm_news_author', 'Original Author');

        $_POST['umm_news_author_nonce'] = 'invalid_nonce_token_123';
        $_POST['umm_news_author']       = 'Tampered Author';

        do_action('save_post_post', $post_id, get_post($post_id), true);

        $saved_author = get_post_meta($post_id, '_umm_news_author', true);
        wp_delete_post($post_id, true);

        echo json_encode(['author' => $saved_author]);
        """
        out = run_wp_eval(php)
        data = json.loads(out)
        self.assertEqual(data["author"], "Original Author", "Invalid nonce must not modify post meta")


class TestBeritaAdminColumns(unittest.TestCase):
    """Validation of admin post listing columns and render output."""

    @classmethod
    def setUpClass(cls):
        php = """
        $original = [
            'cb'         => '<input type="checkbox" />',
            'title'      => 'Title',
            'author'     => 'Author',
            'categories' => 'Categories',
            'tags'       => 'Tags',
            'comments'   => 'Comments',
            'date'       => 'Date',
        ];

        $filtered = apply_filters('manage_post_posts_columns', $original);

        // Test rendering custom columns
        $test_post_id = wp_insert_post([
            'post_title'  => 'Test Kolom Admin',
            'post_type'   => 'post',
            'post_status' => 'publish',
        ]);
        update_post_meta($test_post_id, '_umm_news_author', 'Redaksi Perpus UMM');

        $empty_post_id = wp_insert_post([
            'post_title'  => 'Test Kolom Empty Author',
            'post_type'   => 'post',
            'post_status' => 'publish',
        ]);

        ob_start();
        do_action('manage_post_posts_custom_column', 'umm_thumbnail', $test_post_id);
        $thumb_out = ob_get_clean();

        ob_start();
        do_action('manage_post_posts_custom_column', 'umm_author', $test_post_id);
        $author_out = ob_get_clean();

        ob_start();
        do_action('manage_post_posts_custom_column', 'umm_author', $empty_post_id);
        $fallback_author_out = ob_get_clean();

        wp_delete_post($test_post_id, true);
        wp_delete_post($empty_post_id, true);

        echo json_encode([
            'columns'             => $filtered,
            'thumb_html'          => $thumb_out,
            'author_html'         => $author_out,
            'fallback_author_html'=> $fallback_author_out,
        ]);
        """
        out = run_wp_eval(php)
        cls.data = json.loads(out)

    def test_columns_structure_and_labels(self):
        cols = self.data["columns"]
        keys = list(cols.keys())

        self.assertIn("umm_thumbnail", keys)
        self.assertIn("umm_author", keys)
        self.assertIn("title", keys)
        self.assertIn("categories", keys)
        self.assertIn("date", keys)

        # Check order: cb, umm_thumbnail, title, umm_author, categories...
        self.assertEqual(keys[0], "cb")
        self.assertEqual(keys[1], "umm_thumbnail")
        self.assertEqual(keys[2], "title")
        self.assertEqual(keys[3], "umm_author")

        self.assertEqual(cols.get("umm_thumbnail"), "Thumbnail")
        self.assertEqual(cols.get("umm_author"), "Penulis / Humas")
        self.assertEqual(cols.get("title"), "Judul Berita")
        self.assertEqual(cols.get("categories"), "Kategori Berita")

    def test_custom_column_thumbnail_renders_img(self):
        html = self.data["thumb_html"]
        self.assertIn("<img", html)
        self.assertIn("width:50px", html)
        self.assertIn("object-fit:cover", html)

    def test_custom_column_author_renders_value(self):
        html = self.data["author_html"]
        self.assertIn("Redaksi Perpus UMM", html)

    def test_custom_column_author_fallback(self):
        html = self.data["fallback_author_html"]
        self.assertIn("Humas Perpustakaan UMM", html)


class TestBeritaAuthorFallbackHelper(unittest.TestCase):
    """Validation of umm_get_news_author() helper function."""

    def test_helper_returns_custom_meta(self):
        php = """
        $post_id = wp_insert_post([
            'post_title'  => 'Test Helper Custom Meta',
            'post_type'   => 'post',
            'post_status' => 'publish',
        ]);
        update_post_meta($post_id, '_umm_news_author', 'Unit Humas & Publikasi');
        $author = function_exists('umm_get_news_author') ? umm_get_news_author($post_id) : '';
        wp_delete_post($post_id, true);
        echo json_encode(['author' => $author]);
        """
        out = run_wp_eval(php)
        data = json.loads(out)
        self.assertEqual(data["author"], "Unit Humas & Publikasi")

    def test_helper_returns_default_pr_credit_when_empty(self):
        php = """
        $post_id = wp_insert_post([
            'post_title'   => 'Test Helper Default Fallback',
            'post_type'    => 'post',
            'post_status'  => 'publish',
            'post_author'  => 0,
        ]);
        $author = function_exists('umm_get_news_author') ? umm_get_news_author($post_id) : '';
        wp_delete_post($post_id, true);
        echo json_encode(['author' => $author]);
        """
        out = run_wp_eval(php)
        data = json.loads(out)
        self.assertEqual(data["author"], "Humas Perpustakaan UMM")

    def test_helper_graceful_on_null_or_invalid(self):
        php = """
        $author = function_exists('umm_get_news_author') ? umm_get_news_author(9999999) : '';
        echo json_encode(['author' => $author]);
        """
        out = run_wp_eval(php)
        data = json.loads(out)
        self.assertEqual(data["author"], "Humas Perpustakaan UMM")


class TestBeritaFrontendIntegration(unittest.TestCase):
    """Validation of frontend pages HTTP response and author rendering."""

    def test_berita_archive_page_responds_200(self):
        res = urllib.request.urlopen(f"{BASE_URL}/berita/")
        self.assertEqual(res.getcode(), 200)

    def test_single_news_post_responds_200(self):
        res = urllib.request.urlopen(f"{BASE_URL}/workshop-mendeley-karya-ilmiah/")
        self.assertEqual(res.getcode(), 200)


if __name__ == "__main__":
    unittest.main()
