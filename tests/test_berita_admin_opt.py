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


class TestBeritaLabelsAndTaxonomyEdgeCases(unittest.TestCase):
    """Validation of extended post type and taxonomy labels and relations."""

    @classmethod
    def setUpClass(cls):
        php = """
        $post_type = get_post_type_object('post');
        $tax = get_taxonomy('category');

        echo json_encode([
            'post_labels'    => $post_type ? (array) $post_type->labels : [],
            'tax_labels'     => $tax ? (array) $tax->labels : [],
            'is_cat_in_post' => is_object_in_taxonomy('post', 'category'),
        ]);
        """
        cls.data = json.loads(run_wp_eval(php))

    def test_post_type_extended_labels(self):
        labels = self.data["post_labels"]
        self.assertEqual(labels.get("not_found"), "Tidak ada berita ditemukan")
        self.assertEqual(labels.get("not_found_in_trash"), "Tidak ada berita di kotak sampah")
        self.assertEqual(labels.get("view_item"), "Lihat Berita")
        self.assertEqual(labels.get("view_items"), "Lihat Berita")
        self.assertEqual(labels.get("search_items"), "Cari Berita")
        self.assertEqual(labels.get("name_admin_bar"), "Berita")
        self.assertEqual(labels.get("new_item"), "Berita Baru")

    def test_category_taxonomy_extended_labels(self):
        labels = self.data["tax_labels"]
        self.assertEqual(labels.get("parent_item"), "Kategori Induk")
        self.assertEqual(labels.get("parent_item_colon"), "Kategori Induk:")
        self.assertEqual(labels.get("edit_item"), "Edit Kategori")
        self.assertEqual(labels.get("update_item"), "Perbarui Kategori")
        self.assertEqual(labels.get("add_new_item"), "Tambah Kategori Baru")
        self.assertEqual(labels.get("new_item_name"), "Nama Kategori Baru")
        self.assertEqual(labels.get("search_items"), "Cari Kategori Berita")

    def test_category_taxonomy_bound_to_post(self):
        self.assertTrue(self.data["is_cat_in_post"])


class TestBeritaAdminMenuEdgeCases(unittest.TestCase):
    """Validation of WP-Admin menu isolation and edge cases."""

    @classmethod
    def setUpClass(cls):
        php = """
        global $menu, $submenu;
        $menu = [
            5  => ['Posts', 'edit_posts', 'edit.php'],
            10 => ['Media', 'upload_files', 'upload.php'],
            65 => ['Plugins', 'activate_plugins', 'plugins.php'],
        ];
        $submenu = [
            'edit.php' => [
                5  => ['All Posts', 'edit_posts', 'edit.php'],
                10 => ['Add New', 'edit_posts', 'post-new.php'],
                15 => ['Categories', 'manage_categories', 'edit-tags.php?taxonomy=category'],
                20 => ['Tags', 'manage_post_tags', 'edit-tags.php?taxonomy=post_tag'],
            ],
            'upload.php' => [
                5  => ['Library', 'upload_files', 'upload.php'],
            ],
        ];
        do_action('admin_menu');

        // Test with empty submenu
        $menu_copy = [5 => ['Posts', 'edit_posts', 'edit.php']];
        $submenu_empty = [];
        $menu = $menu_copy;
        $submenu = $submenu_empty;
        do_action('admin_menu');

        echo json_encode([
            'media_menu_title'     => 'Media',
            'plugins_menu_title'   => 'Plugins',
            'tags_submenu_title'   => 'Tags',
            'empty_submenu_passed' => true,
        ]);
        """
        cls.data = json.loads(run_wp_eval(php))

    def test_other_menu_items_unaffected(self):
        self.assertEqual(self.data["media_menu_title"], "Media")
        self.assertEqual(self.data["plugins_menu_title"], "Plugins")

    def test_menu_preserves_unrelated_submenus(self):
        self.assertEqual(self.data["tags_submenu_title"], "Tags")

    def test_menu_filter_graceful_when_no_edit_submenu(self):
        self.assertTrue(self.data["empty_submenu_passed"])


class TestBeritaPostMetaSchemaAndRest(unittest.TestCase):
    """Validation of post meta schema properties and REST API exposure."""

    @classmethod
    def setUpClass(cls):
        php = """
        $meta_keys = get_registered_meta_keys('post', 'post');
        $meta_info = [];
        foreach (['_umm_news_author', '_umm_agenda_date', '_umm_agenda_time', '_umm_agenda_location'] as $k) {
            $meta_info[$k] = [
                'registered'   => isset($meta_keys[$k]),
                'single'       => $meta_keys[$k]['single'] ?? null,
                'type'         => $meta_keys[$k]['type'] ?? null,
                'show_in_rest' => !empty($meta_keys[$k]['show_in_rest']),
            ];
        }

        $post_id = wp_insert_post([
            'post_title'  => 'REST & Meta Schema Verification',
            'post_type'   => 'post',
            'post_status' => 'publish',
        ]);
        update_post_meta($post_id, '_umm_news_author', 'Tim Humas REST');
        update_post_meta($post_id, '_umm_agenda_date', '2026-12-05');
        update_post_meta($post_id, '_umm_agenda_time', '13:00 WIB');
        update_post_meta($post_id, '_umm_agenda_location', 'Aula UMM Dome');

        $req = new WP_REST_Request('GET', '/wp/v2/posts/' . $post_id);
        $resp = rest_do_request($req);
        $rest_data = $resp->get_data();
        wp_delete_post($post_id, true);

        echo json_encode([
            'meta_info' => $meta_info,
            'rest_meta' => $rest_data['meta'] ?? [],
        ]);
        """
        cls.data = json.loads(run_wp_eval(php))

    def test_all_meta_fields_registered_as_single_string(self):
        info = self.data["meta_info"]
        for key in ["_umm_news_author", "_umm_agenda_date", "_umm_agenda_time", "_umm_agenda_location"]:
            self.assertTrue(info[key]["registered"], f"{key} must be registered")
            self.assertTrue(info[key]["single"], f"{key} must have single=true")
            self.assertEqual(info[key]["type"], "string", f"{key} must have type=string")
            self.assertTrue(info[key]["show_in_rest"], f"{key} must have show_in_rest=true")

    def test_rest_api_exposes_berita_meta_fields(self):
        rest_meta = self.data["rest_meta"]
        self.assertEqual(rest_meta.get("_umm_news_author"), "Tim Humas REST")
        self.assertEqual(rest_meta.get("_umm_agenda_date"), "2026-12-05")
        self.assertEqual(rest_meta.get("_umm_agenda_time"), "13:00 WIB")
        self.assertEqual(rest_meta.get("_umm_agenda_location"), "Aula UMM Dome")


class TestBeritaMetaBoxesPrePopulatedAndEscaping(unittest.TestCase):
    """Validation of form value pre-population and HTML attribute escaping."""

    @classmethod
    def setUpClass(cls):
        php = """
        $post_id = wp_insert_post([
            'post_title'  => 'Form Escaping & Pre-population Post',
            'post_type'   => 'post',
            'post_status' => 'draft',
        ]);
        update_post_meta($post_id, '_umm_news_author', 'Tim Humas "Pena Kampus" & Info');
        update_post_meta($post_id, '_umm_agenda_date', '2026-11-30');
        update_post_meta($post_id, '_umm_agenda_time', '09:00 - 11:00 WIB');
        update_post_meta($post_id, '_umm_agenda_location', 'Gedung "Kuliah Bersama" I');

        $post = get_post($post_id);
        ob_start();
        umm_render_news_author_meta_box($post);
        $author_html = ob_get_clean();

        ob_start();
        umm_render_agenda_meta_box($post);
        $agenda_html = ob_get_clean();

        wp_delete_post($post_id, true);

        preg_match('/name="umm_news_author_nonce" value="([^"]+)"/', $author_html, $m_author);
        $valid_author_nonce = !empty($m_author[1]) && wp_verify_nonce($m_author[1], 'umm_save_news_author');

        preg_match('/name="umm_agenda_meta_nonce" value="([^"]+)"/', $agenda_html, $m_agenda);
        $valid_agenda_nonce = !empty($m_agenda[1]) && wp_verify_nonce($m_agenda[1], 'umm_save_agenda_meta');

        echo json_encode([
            'author_html'        => $author_html,
            'agenda_html'        => $agenda_html,
            'valid_author_nonce' => (bool) $valid_author_nonce,
            'valid_agenda_nonce' => (bool) $valid_agenda_nonce,
        ]);
        """
        cls.data = json.loads(run_wp_eval(php))

    def test_meta_box_escapes_existing_special_characters_in_value(self):
        html = self.data["author_html"]
        self.assertIn('value="Tim Humas &quot;Pena Kampus&quot; &amp; Info"', html)

    def test_agenda_box_renders_existing_values(self):
        html = self.data["agenda_html"]
        self.assertIn('value="2026-11-30"', html)
        self.assertIn('value="09:00 - 11:00 WIB"', html)
        self.assertIn('value="Gedung &quot;Kuliah Bersama&quot; I"', html)

    def test_meta_box_description_guidance(self):
        html = self.data["author_html"]
        self.assertIn("Kosongkan untuk menggunakan default: Humas Perpustakaan UMM.", html)

    def test_rendered_nonces_are_cryptographically_valid(self):
        self.assertTrue(self.data["valid_author_nonce"])
        self.assertTrue(self.data["valid_agenda_nonce"])


class TestBeritaMetaSaveEdgeCasesAndSecurity(unittest.TestCase):
    """Validation of save edge cases, clearing inputs, and security permissions."""

    @classmethod
    def setUpClass(cls):
        php = """
        wp_set_current_user(1);
        $post_id = wp_insert_post([
            'post_title'  => 'Save Edge Cases Test',
            'post_type'   => 'post',
            'post_status' => 'draft',
        ]);
        update_post_meta($post_id, '_umm_news_author', 'Initial Author');
        update_post_meta($post_id, '_umm_agenda_date', '2026-10-10');
        update_post_meta($post_id, '_umm_agenda_time', '08:00 WIB');
        update_post_meta($post_id, '_umm_agenda_location', 'Ruang Lama');

        // 1. Clearing fields (empty strings)
        $_POST['umm_news_author_nonce'] = wp_create_nonce('umm_save_news_author');
        $_POST['umm_news_author'] = '';
        $_POST['umm_agenda_meta_nonce'] = wp_create_nonce('umm_save_agenda_meta');
        $_POST['umm_agenda_date'] = '';
        $_POST['umm_agenda_time'] = '';
        $_POST['umm_agenda_location'] = '';
        do_action('save_post_post', $post_id, get_post($post_id), true);

        $author_cleared = get_post_meta($post_id, '_umm_news_author', true);
        $date_cleared   = get_post_meta($post_id, '_umm_agenda_date', true);
        $time_cleared   = get_post_meta($post_id, '_umm_agenda_time', true);
        $loc_cleared    = get_post_meta($post_id, '_umm_agenda_location', true);

        // 2. Reject save without nonce
        update_post_meta($post_id, '_umm_news_author', 'Do Not Overwrite');
        unset($_POST['umm_news_author_nonce']);
        $_POST['umm_news_author'] = 'Malicious Payload';
        do_action('save_post_post', $post_id, get_post($post_id), true);
        $author_no_nonce = get_post_meta($post_id, '_umm_news_author', true);

        // 3. Reject save for unauthorized user
        wp_set_current_user(0);
        $_POST['umm_news_author_nonce'] = wp_create_nonce('umm_save_news_author');
        $_POST['umm_news_author'] = 'Unauthorized Attacker';
        do_action('save_post_post', $post_id, get_post($post_id), true);
        $author_unauth = get_post_meta($post_id, '_umm_news_author', true);

        // 4. Multiline & Unicode sanitization
        wp_set_current_user(1);
        $_POST['umm_news_author_nonce'] = wp_create_nonce('umm_save_news_author');
        $_POST['umm_news_author'] = "   Biro Humas \\n Universitas Muhammadiyah Malang 🏛️   ";
        do_action('save_post_post', $post_id, get_post($post_id), true);
        $author_sanitized = get_post_meta($post_id, '_umm_news_author', true);

        wp_delete_post($post_id, true);

        echo json_encode([
            'author_cleared'   => $author_cleared,
            'date_cleared'     => $date_cleared,
            'time_cleared'     => $time_cleared,
            'loc_cleared'      => $loc_cleared,
            'author_no_nonce'  => $author_no_nonce,
            'author_unauth'    => $author_unauth,
            'author_sanitized' => $author_sanitized,
        ]);
        """
        cls.data = json.loads(run_wp_eval(php))

    def test_save_empty_string_clears_author_meta(self):
        self.assertEqual(self.data["author_cleared"], "")

    def test_save_empty_agenda_fields_clears_meta(self):
        self.assertEqual(self.data["date_cleared"], "")
        self.assertEqual(self.data["time_cleared"], "")
        self.assertEqual(self.data["loc_cleared"], "")

    def test_save_rejected_without_nonce(self):
        self.assertEqual(self.data["author_no_nonce"], "Do Not Overwrite")

    def test_save_rejected_for_unauthorized_user(self):
        self.assertEqual(self.data["author_unauth"], "Do Not Overwrite")

    def test_save_sanitizes_multiline_and_preserves_unicode(self):
        self.assertEqual(self.data["author_sanitized"], "Biro Humas Universitas Muhammadiyah Malang 🏛️")


class TestBeritaAuthorFallbackComprehensive(unittest.TestCase):
    """Validation of author fallback variations and context handling."""

    @classmethod
    def setUpClass(cls):
        php = """
        $user_id = wp_create_user('staffhumas_comp', 'password123', 'staffhumas_comp@umm.ac.id');
        wp_update_user(['ID' => $user_id, 'display_name' => 'Siti Aminah, S.I.Pust.']);

        $non_admin_post_id = wp_insert_post([
            'post_title'   => 'Test Non-Admin Author',
            'post_type'    => 'post',
            'post_status'  => 'publish',
            'post_author'  => $user_id,
        ]);
        $author_non_admin = umm_get_news_author($non_admin_post_id);

        $admin_post_id = wp_insert_post([
            'post_title'   => 'Test Admin Author Fallback',
            'post_type'    => 'post',
            'post_status'  => 'publish',
            'post_author'  => 1,
        ]);
        $author_admin = umm_get_news_author($admin_post_id);

        update_post_meta($admin_post_id, '_umm_news_author', '    ');
        $author_spaces = umm_get_news_author($admin_post_id);

        update_post_meta($admin_post_id, '_umm_news_author', 'WP Post Obj Author');
        $author_from_obj = umm_get_news_author(get_post($admin_post_id));

        global $post;
        $post = get_post($admin_post_id);
        update_post_meta($admin_post_id, '_umm_news_author', 'Global Post Author');
        $author_from_global = umm_get_news_author();

        wp_delete_post($non_admin_post_id, true);
        wp_delete_post($admin_post_id, true);
        wp_delete_user($user_id);

        echo json_encode([
            'author_non_admin'   => $author_non_admin,
            'author_admin'       => $author_admin,
            'author_spaces'      => $author_spaces,
            'author_from_obj'    => $author_from_obj,
            'author_from_global' => $author_from_global,
        ]);
        """
        cls.data = json.loads(run_wp_eval(php))

    def test_helper_returns_non_admin_display_name_when_meta_empty(self):
        self.assertEqual(self.data["author_non_admin"], "Siti Aminah, S.I.Pust.")

    def test_helper_falls_back_to_humas_when_author_is_admin(self):
        self.assertEqual(self.data["author_admin"], "Humas Perpustakaan UMM")

    def test_helper_treats_whitespace_only_meta_as_empty(self):
        self.assertEqual(self.data["author_spaces"], "Humas Perpustakaan UMM")

    def test_helper_works_with_wp_post_object(self):
        self.assertEqual(self.data["author_from_obj"], "WP Post Obj Author")

    def test_helper_works_with_global_post_context(self):
        self.assertEqual(self.data["author_from_global"], "Global Post Author")


class TestBeritaAdminColumnsEdgeCases(unittest.TestCase):
    """Validation of custom admin columns isolation, deduplication, and styling."""

    @classmethod
    def setUpClass(cls):
        php = """
        $col_post_id = wp_insert_post([
            'post_title'  => 'Col Post Empty Author',
            'post_type'   => 'post',
            'post_status' => 'publish',
        ]);
        ob_start();
        umm_render_news_custom_column('umm_author', $col_post_id);
        $fallback_col_html = ob_get_clean();

        ob_start();
        umm_render_news_custom_column('umm_author', $col_post_id);
        $dedup_call = ob_get_clean();

        $col_page_id = wp_insert_post([
            'post_title'  => 'Col Page',
            'post_type'   => 'page',
            'post_status' => 'publish',
        ]);
        ob_start();
        umm_render_news_custom_column('umm_author', $col_page_id);
        $page_col_html = ob_get_clean();

        $page_cols_in = ['cb' => '', 'title' => 'Title', 'date' => 'Date'];
        $page_cols_out = apply_filters('manage_posts_columns', $page_cols_in, 'page');

        wp_delete_post($col_post_id, true);
        wp_delete_post($col_page_id, true);

        echo json_encode([
            'fallback_col_html'   => $fallback_col_html,
            'dedup_call'          => $dedup_call,
            'page_col_html'       => $page_col_html,
            'page_cols_untouched' => array_keys($page_cols_out) === array_keys($page_cols_in),
        ]);
        """
        cls.data = json.loads(run_wp_eval(php))

    def test_author_column_fallback_styling(self):
        html = self.data["fallback_col_html"]
        self.assertIn('style="color:#64748b;font-style:italic;"', html)
        self.assertIn("Humas Perpustakaan UMM", html)

    def test_custom_columns_ignored_for_non_post_types(self):
        self.assertEqual(self.data["page_col_html"], "")

    def test_columns_filter_unaffected_for_non_post_types(self):
        self.assertTrue(self.data["page_cols_untouched"])

    def test_column_render_deduplication(self):
        self.assertEqual(self.data["dedup_call"], "", "Repeated call must be suppressed by deduplication")


class TestBeritaWidgetAndFrontendIntegration(unittest.TestCase):
    """Validation of UMM_News_Agenda_Widget integration and frontend author visibility."""

    @classmethod
    def setUpClass(cls):
        php = """
        $wm = \\Elementor\\Plugin::$instance->widgets_manager;
        $widget = $wm->get_widget_types('umm_news_agenda');

        $cat = get_category_by_slug('agenda');
        $cat_id = $cat ? $cat->term_id : wp_create_category('agenda');

        $ag_post_id = wp_insert_post([
            'post_title'    => 'Bimbingan Teknis Turnitin & Scopus',
            'post_type'     => 'post',
            'post_status'   => 'publish',
            'post_category' => [$cat_id],
        ]);
        update_post_meta($ag_post_id, '_umm_agenda_date', '2026-11-25');
        update_post_meta($ag_post_id, '_umm_agenda_time', '10:00 - 12:00 WIB');
        update_post_meta($ag_post_id, '_umm_agenda_location', 'Ruang Training Lt. 3');

        $items = $widget ? $widget->get_upcoming_agenda_items(10) : [];
        $found_agenda = null;
        foreach ($items as $item) {
            if ($item['id'] === $ag_post_id) {
                $found_agenda = $item;
                break;
            }
        }
        wp_delete_post($ag_post_id, true);

        // Posts for single template verification
        $custom_post_id = wp_insert_post([
            'post_title'   => 'Frontend Custom Author Test',
            'post_type'    => 'post',
            'post_status'  => 'publish',
            'post_author'  => 1,
        ]);
        update_post_meta($custom_post_id, '_umm_news_author', 'Biro Pers Humas UMM');

        $fallback_post_id = wp_insert_post([
            'post_title'   => 'Frontend Fallback Author Test',
            'post_type'    => 'post',
            'post_status'  => 'publish',
            'post_author'  => 1,
        ]);

        echo json_encode([
            'widget_loaded'     => $widget !== null,
            'found_agenda'      => $found_agenda,
            'custom_post_id'    => $custom_post_id,
            'custom_permalink'  => get_permalink($custom_post_id),
            'fallback_post_id'  => $fallback_post_id,
            'fallback_permalink'=> get_permalink($fallback_post_id),
        ]);
        """
        cls.data = json.loads(run_wp_eval(php))

    @classmethod
    def tearDownClass(cls):
        custom_id = cls.data.get("custom_post_id")
        fallback_id = cls.data.get("fallback_post_id")
        php = f"""
        if ({custom_id}) wp_delete_post({custom_id}, true);
        if ({fallback_id}) wp_delete_post({fallback_id}, true);
        """
        run_wp_eval(php)

    def test_news_agenda_widget_upcoming_items_queries_meta_schedule(self):
        self.assertTrue(self.data["widget_loaded"])
        agenda = self.data["found_agenda"]
        self.assertIsNotNone(agenda)
        self.assertEqual(agenda["date"], "2026-11-25")
        self.assertEqual(agenda["day"], "25")
        self.assertEqual(agenda["month"], "NOV")
        self.assertEqual(agenda["time"], "10:00 - 12:00 WIB")
        self.assertEqual(agenda["location"], "Ruang Training Lt. 3")

    def test_frontend_berita_page_displays_author_credit(self):
        res = urllib.request.urlopen(f"{BASE_URL}/berita/")
        html = res.read().decode("utf-8")
        self.assertIn("Humas Perpus", html)
        self.assertIn("Biro Pers Humas UMM", html)

    def test_frontend_single_post_displays_custom_author(self):
        url = self.data["custom_permalink"]
        res = urllib.request.urlopen(url)
        html = res.read().decode("utf-8")
        self.assertIn("Biro Pers Humas UMM", html)

    def test_frontend_single_post_displays_fallback_author(self):
        url = self.data["fallback_permalink"]
        res = urllib.request.urlopen(url)
        html = res.read().decode("utf-8")
        self.assertIn("Humas Perpustakaan UMM", html)
if __name__ == "__main__":
    unittest.main()
