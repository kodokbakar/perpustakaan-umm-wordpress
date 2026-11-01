#!/usr/bin/env python3
"""
Test Suite: Custom Post Type library_collection & Taxonomy collection_type
Perpustakaan UMM (umm-library-core)

Verifies:
1. Registration of CPT 'library_collection' (show_in_rest=true, admin menu, supports).
2. Registration of taxonomy 'collection_type' (show_in_rest=true, hierarchical, terms).
3. Post meta fields registration (_umm_author, _umm_year, _umm_call_number, _umm_availability, _umm_location, _umm_link).
4. Meta box save & sanitization logic (nonce validation, absint, esc_url_raw, sanitize_text_field).
5. Seeder population from mock-library.json.
6. REST API /wp-json/umm-lib/v1/search database query, type filters, keyword filters, schema matching.
7. Graceful fallback when empty.
"""

import json
import os
import subprocess
import unittest
import urllib.parse
import urllib.request

BASE_URL = os.environ.get("WP_URL", "http://localhost:48823")
COMPOSE_PROJECT = os.environ.get("COMPOSE_PROJECT_NAME", "perpustakaan-umm")
WORKTREE_DIR = "/home/dokbakar/Projects/perpustakaan-umm-wt/cpt-collections"


def run_wp_eval(php_code: str) -> str:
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
    return res.stdout.strip()


class TestCPTAndTaxonomyRegistration(unittest.TestCase):
    """Test registration and configuration of CPT and taxonomy."""

    @classmethod
    def setUpClass(cls):
        php = """
        $cpt = get_post_type_object('library_collection');
        $tax = get_taxonomy('collection_type');
        $registered_meta = get_registered_meta_keys('post', 'library_collection');
        
        $terms = get_terms([
            'taxonomy'   => 'collection_type',
            'hide_empty' => false,
        ]);
        $term_slugs = is_array($terms) ? wp_list_pluck($terms, 'slug') : [];

        echo json_encode([
            'cpt_exists'        => !empty($cpt),
            'cpt_show_in_rest'  => $cpt ? $cpt->show_in_rest : false,
            'cpt_show_in_menu'  => $cpt ? $cpt->show_in_menu : false,
            'cpt_has_archive'   => $cpt ? $cpt->has_archive : false,
            'cpt_supports_title'=> $cpt ? post_type_supports('library_collection', 'title') : false,
            'cpt_supports_editor'=> $cpt ? post_type_supports('library_collection', 'editor') : false,
            'cpt_supports_custom_fields' => $cpt ? post_type_supports('library_collection', 'custom-fields') : false,
            'tax_exists'        => !empty($tax),
            'tax_show_in_rest'  => $tax ? $tax->show_in_rest : false,
            'tax_hierarchical'  => $tax ? $tax->hierarchical : false,
            'tax_objects'       => $tax ? $tax->object_type : [],
            'registered_meta'   => array_keys($registered_meta),
            'term_slugs'        => $term_slugs,
        ]);
        """
        output = run_wp_eval(php)
        cls.info = json.loads(output)

    def test_cpt_library_collection_registered(self):
        self.assertTrue(self.info["cpt_exists"], "CPT library_collection is not registered")
        self.assertTrue(self.info["cpt_show_in_rest"], "CPT library_collection show_in_rest must be true")
        self.assertTrue(self.info["cpt_show_in_menu"], "CPT library_collection show_in_menu must be true")
        self.assertTrue(self.info["cpt_has_archive"], "CPT library_collection has_archive must be true")
        self.assertTrue(self.info["cpt_supports_title"], "CPT library_collection must support title")
        self.assertTrue(self.info["cpt_supports_editor"], "CPT library_collection must support editor")
        self.assertTrue(self.info["cpt_supports_custom_fields"], "CPT library_collection must support custom-fields")

    def test_taxonomy_collection_type_registered(self):
        self.assertTrue(self.info["tax_exists"], "Taxonomy collection_type is not registered")
        self.assertTrue(self.info["tax_show_in_rest"], "Taxonomy collection_type show_in_rest must be true")
        self.assertTrue(self.info["tax_hierarchical"], "Taxonomy collection_type must be hierarchical")
        self.assertIn(
            "library_collection",
            self.info["tax_objects"],
            "Taxonomy collection_type must be attached to library_collection",
        )

    def test_taxonomy_default_terms_exist(self):
        slugs = self.info["term_slugs"]
        for expected in ["book", "repository", "journal", "thesis"]:
            self.assertIn(expected, slugs, f"Expected taxonomy term '{expected}' not found in collection_type")

    def test_metadata_fields_registered(self):
        meta_keys = self.info["registered_meta"]
        required_keys = [
            "_umm_author",
            "_umm_year",
            "_umm_call_number",
            "_umm_availability",
            "_umm_location",
            "_umm_link",
        ]
        for key in required_keys:
            self.assertIn(key, meta_keys, f"Post meta field '{key}' not registered for library_collection")

    def test_wp_rest_v2_endpoints(self):
        url_cpt = f"{BASE_URL}/wp-json/wp/v2/library_collections"
        req_cpt = urllib.request.urlopen(url_cpt)
        self.assertEqual(req_cpt.getcode(), 200)

        url_tax = f"{BASE_URL}/wp-json/wp/v2/collection_types"
        req_tax = urllib.request.urlopen(url_tax)
        self.assertEqual(req_tax.getcode(), 200)


class TestMetaBoxAndSanitization(unittest.TestCase):
    """Test meta box save behavior and sanitization rules."""

    def test_meta_box_sanitization_and_saving(self):
        php = """
        $admin_user = get_user_by('login', 'admin');
        if ($admin_user) {
            wp_set_current_user($admin_user->ID);
        }

        $post_id = wp_insert_post([
            'post_title'   => 'Buku Uji Sanitasi Metadata',
            'post_status'  => 'publish',
            'post_type'    => 'library_collection',
        ]);

        $_POST['umm_collection_meta_nonce'] = wp_create_nonce('umm_save_collection_meta');
        $_POST['umm_author']       = '<script>alert("xss")</script>Dr. Uji Coba';
        $_POST['umm_year']         = ' 2025 ';
        $_POST['umm_call_number']  = ' 999.99 UJI u <tag> ';
        $_POST['umm_availability'] = 'Tersedia <b>(1)</b>';
        $_POST['umm_location']     = 'Rak Uji <i>Lantai 3</i>';
        $_POST['umm_link']         = 'javascript:alert(1)';

        UMM_CPT_Collections::save_meta_box($post_id, get_post($post_id));

        $saved_author       = get_post_meta($post_id, '_umm_author', true);
        $saved_year         = get_post_meta($post_id, '_umm_year', true);
        $saved_call_number  = get_post_meta($post_id, '_umm_call_number', true);
        $saved_availability = get_post_meta($post_id, '_umm_availability', true);
        $saved_location     = get_post_meta($post_id, '_umm_location', true);
        $saved_link         = get_post_meta($post_id, '_umm_link', true);

        // Test invalid nonce rejection
        $_POST['umm_collection_meta_nonce'] = 'invalid_nonce_abc';
        $_POST['umm_author'] = 'Should Not Update';
        UMM_CPT_Collections::save_meta_box($post_id, get_post($post_id));
        $rejected_author = get_post_meta($post_id, '_umm_author', true);

        // Cleanup test post
        wp_delete_post($post_id, true);

        echo json_encode([
            'author'       => $saved_author,
            'year'         => $saved_year,
            'call_number'  => $saved_call_number,
            'availability' => $saved_availability,
            'location'     => $saved_location,
            'link'         => $saved_link,
            'rejected'     => $rejected_author,
        ]);
        """
        output = run_wp_eval(php)
        res = json.loads(output)

        self.assertNotIn("<script>", res["author"])
        self.assertIn("Dr. Uji Coba", res["author"])
        self.assertEqual(int(res["year"]), 2025)
        self.assertNotIn("<tag>", res["call_number"])
        self.assertNotIn("<b>", res["availability"])
        self.assertNotIn("<i>", res["location"])
        self.assertEqual(res["link"], "", "Unsafe javascript: link should be sanitized away by esc_url_raw")
        self.assertNotEqual(res["rejected"], "Should Not Update", "Invalid nonce should reject update")


class TestSeederAndApiIntegration(unittest.TestCase):
    """Test seeder and /wp-json/umm-lib/v1/search database query."""

    def test_seeder_populated_initial_items(self):
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?type=all"
        res = urllib.request.urlopen(url)
        self.assertEqual(res.getcode(), 200)
        data = json.loads(res.read().decode("utf-8"))
        self.assertEqual(data["total"], 15)

    def test_api_schema_full_compliance(self):
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?q=Metodologi&type=book"
        res = urllib.request.urlopen(url)
        self.assertEqual(res.getcode(), 200)
        data = json.loads(res.read().decode("utf-8"))

        # Top level schema
        for key in ["query", "type", "total", "page", "per_page", "total_pages", "results"]:
            self.assertIn(key, data)

        self.assertGreaterEqual(len(data["results"]), 1)
        item = data["results"][0]
        # Item schema
        required_fields = [
            "id",
            "title",
            "author",
            "type",
            "year",
            "call_number",
            "availability",
            "location",
            "link",
        ]
        for f in required_fields:
            self.assertIn(f, item)

        self.assertEqual(item["type"], "book")
        self.assertIn("Metodologi Penelitian", item["title"])

    def test_filter_thesis_empty_graceful(self):
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?type=thesis"
        res = urllib.request.urlopen(url)
        self.assertEqual(res.getcode(), 200)
        data = json.loads(res.read().decode("utf-8"))
        self.assertEqual(data["total"], 0)
        self.assertEqual(data["results"], [])
        self.assertEqual(data["total_pages"], 1)

    def test_create_and_search_thesis_item(self):
        php_create = """
        $pid = wp_insert_post([
            'post_title'   => 'Analisis Model Pembelajaran AI pada Mahasiswa UMM',
            'post_content' => 'Analisis Model Pembelajaran AI pada Mahasiswa UMM',
            'post_status'  => 'publish',
            'post_type'    => 'library_collection',
        ]);
        wp_set_object_terms($pid, 'thesis', 'collection_type');
        update_post_meta($pid, '_umm_author', 'Nur Aini, S.Kom.');
        update_post_meta($pid, '_umm_year', 2026);
        update_post_meta($pid, '_umm_call_number', 'TESIS-INF/2026/001');
        update_post_meta($pid, '_umm_availability', 'Tersedia (1 Eksemplar)');
        update_post_meta($pid, '_umm_location', 'Lantai 3 - Tesis');
        update_post_meta($pid, '_umm_link', 'https://eprints.umm.ac.id/thesis/001');
        echo $pid;
        """
        pid_str = run_wp_eval(php_create)
        post_id = int(pid_str)

        try:
            url = f"{BASE_URL}/wp-json/umm-lib/v1/search?type=thesis"
            res = urllib.request.urlopen(url)
            self.assertEqual(res.getcode(), 200)
            data = json.loads(res.read().decode("utf-8"))
            self.assertEqual(data["total"], 1)
            self.assertEqual(len(data["results"]), 1)
            self.assertEqual(data["results"][0]["author"], "Nur Aini, S.Kom.")
            self.assertEqual(data["results"][0]["type"], "thesis")
            self.assertEqual(data["results"][0]["call_number"], "TESIS-INF/2026/001")
        finally:
            php_delete = f"wp_delete_post({post_id}, true);"
            run_wp_eval(php_delete)


if __name__ == "__main__":
    unittest.main(verbosity=2)
