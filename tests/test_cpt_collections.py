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
WORKTREE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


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
    def test_all_seeded_collections_in_api_have_year_2026(self):
        """Acceptance Criterion 1: All items in REST API search return year 2026."""
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?type=all&per_page=50"
        res = urllib.request.urlopen(url)
        self.assertEqual(res.getcode(), 200)
        data = json.loads(res.read().decode("utf-8"))
        self.assertGreaterEqual(data["total"], 15)
        self.assertGreaterEqual(len(data["results"]), 15)
        for item in data["results"]:
            self.assertEqual(
                item["year"],
                2026,
                f"Collection '{item['title']}' (id: {item['id']}) has year {item['year']}, expected 2026",
            )
            if "SKR-" in item.get("call_number", ""):
                self.assertIn(
                    "2026",
                    item["call_number"],
                    f"Skripsi call number '{item['call_number']}' does not contain year 2026",
                )

    def test_all_cpt_collections_in_database_have_year_2026(self):
        """Acceptance Criterion 1: All CPT library_collection posts in database have _umm_year == 2026."""
        php = """
        $posts = get_posts([
            'post_type'      => 'library_collection',
            'post_status'    => 'publish',
            'posts_per_page' => -1,
        ]);
        $results = [];
        foreach ($posts as $p) {
            $results[] = [
                'id'          => $p->ID,
                'title'       => $p->post_title,
                'year'        => (int) get_post_meta($p->ID, '_umm_year', true),
                'call_number' => get_post_meta($p->ID, '_umm_call_number', true),
            ];
        }
        echo json_encode($results);
        """
        raw = run_wp_eval(php)
        items = json.loads(raw)
        self.assertGreaterEqual(len(items), 15)
        for item in items:
            self.assertEqual(
                item["year"],
                2026,
                f"CPT post '{item['title']}' (id: {item['id']}) has _umm_year {item['year']}, expected 2026",
            )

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


class TestDynamicLifecycle(unittest.TestCase):
    """
    Test dynamic lifecycle of library_collection posts:
    1. Create post with custom metadata and taxonomy term -> immediately visible in search API.
    2. Update metadata (availability, location, author, call_number) -> immediately updated in search response.
    3. Search matching by newly updated keyword/call_number.
    4. Trash post -> immediately excluded from search results.
    5. Untrash post -> reappears in search results.
    6. Delete post permanently -> permanently excluded.
    """

    def test_dynamic_lifecycle_create_update_trash_delete(self):
        unique_token = "LIFECYCLE_XYZ987"
        unique_call = f"CALL-{unique_token}"
        php_create = f"""
        $pid = wp_insert_post([
            'post_title'   => 'Buku Riset Dinamis {unique_token}',
            'post_content' => 'Deskripsi koleksi riset dinamis perpustakaan UMM',
            'post_status'  => 'publish',
            'post_type'    => 'library_collection',
        ]);
        wp_set_object_terms($pid, 'book', 'collection_type');
        update_post_meta($pid, '_umm_author', 'Dr. Uji Dinamis {unique_token}');
        update_post_meta($pid, '_umm_year', 2026);
        update_post_meta($pid, '_umm_call_number', '{unique_call}');
        update_post_meta($pid, '_umm_availability', 'Tersedia di Rak A1');
        update_post_meta($pid, '_umm_location', 'Perpustakaan Pusat Lantai 2');
        update_post_meta($pid, '_umm_link', 'https://lib.umm.ac.id/collection/dyn-01');
        echo $pid;
        """
        pid_str = run_wp_eval(php_create)
        post_id = int(pid_str)

        try:
            # 1. Search by keyword - post must immediately appear
            url = f"{BASE_URL}/wp-json/umm-lib/v1/search?q={unique_token}&type=book"
            res = urllib.request.urlopen(url)
            self.assertEqual(res.getcode(), 200)
            data = json.loads(res.read().decode("utf-8"))
            self.assertEqual(data["total"], 1, "New post must immediately reflect in search count")
            self.assertEqual(len(data["results"]), 1)

            item = data["results"][0]
            self.assertEqual(item["id"], str(post_id))
            self.assertEqual(item["title"], f"Buku Riset Dinamis {unique_token}")
            self.assertEqual(item["author"], f"Dr. Uji Dinamis {unique_token}")
            self.assertEqual(item["type"], "book")
            self.assertEqual(item["year"], 2026)
            self.assertEqual(item["call_number"], unique_call)
            self.assertEqual(item["availability"], "Tersedia di Rak A1")
            self.assertEqual(item["location"], "Perpustakaan Pusat Lantai 2")
            self.assertEqual(item["link"], "https://lib.umm.ac.id/collection/dyn-01")

            # Also verify searching by call_number
            url_call = f"{BASE_URL}/wp-json/umm-lib/v1/search?q={unique_call}"
            res_call = urllib.request.urlopen(url_call)
            data_call = json.loads(res_call.read().decode("utf-8"))
            self.assertEqual(data_call["total"], 1)

            # 2. Update metadata
            updated_author = f"Prof. Dr. Dinamis Revisi {unique_token}"
            updated_availability = "Dipinjam (Kembali 20 Nov 2026)"
            updated_location = "Lantai 1 - Meja Sirkulasi"
            updated_call = f"{unique_call}-REV"
            php_update = f"""
            update_post_meta({post_id}, '_umm_author', '{updated_author}');
            update_post_meta({post_id}, '_umm_availability', '{updated_availability}');
            update_post_meta({post_id}, '_umm_location', '{updated_location}');
            update_post_meta({post_id}, '_umm_call_number', '{updated_call}');
            """
            run_wp_eval(php_update)

            # Verify immediate update in search results
            res_updated = urllib.request.urlopen(url)
            self.assertEqual(res_updated.getcode(), 200)
            data_updated = json.loads(res_updated.read().decode("utf-8"))
            self.assertEqual(data_updated["total"], 1)
            item_up = data_updated["results"][0]
            self.assertEqual(item_up["author"], updated_author)
            self.assertEqual(item_up["availability"], updated_availability)
            self.assertEqual(item_up["location"], updated_location)
            self.assertEqual(item_up["call_number"], updated_call)

            # Verify search by updated call_number
            url_call_up = f"{BASE_URL}/wp-json/umm-lib/v1/search?q={updated_call}"
            res_call_up = urllib.request.urlopen(url_call_up)
            data_call_up = json.loads(res_call_up.read().decode("utf-8"))
            self.assertEqual(data_call_up["total"], 1)

            # 3. Trash post
            php_trash = f"wp_trash_post({post_id});"
            run_wp_eval(php_trash)

            # Verify immediately excluded from search
            res_trash = urllib.request.urlopen(url)
            self.assertEqual(res_trash.getcode(), 200)
            data_trash = json.loads(res_trash.read().decode("utf-8"))
            self.assertEqual(data_trash["total"], 0, "Trashed post must immediately be excluded from search")
            self.assertEqual(data_trash["results"], [])

            # 4. Untrash and restore to publish status
            php_untrash = f"""
            wp_untrash_post({post_id});
            wp_update_post(['ID' => {post_id}, 'post_status' => 'publish']);
            """
            run_wp_eval(php_untrash)

            res_untrash = urllib.request.urlopen(url)
            self.assertEqual(res_untrash.getcode(), 200)
            data_untrash = json.loads(res_untrash.read().decode("utf-8"))
            self.assertEqual(data_untrash["total"], 1, "Restored post must immediately reappear in search")
            # 5. Permanently delete
            php_delete = f"wp_delete_post({post_id}, true);"
            run_wp_eval(php_delete)

            res_del = urllib.request.urlopen(url)
            self.assertEqual(res_del.getcode(), 200)
            data_del = json.loads(res_del.read().decode("utf-8"))
            self.assertEqual(data_del["total"], 0, "Permanently deleted post must not appear in search")

        finally:
            php_cleanup = f"""
            if (get_post({post_id})) {{
                wp_delete_post({post_id}, true);
            }}
            """
            run_wp_eval(php_cleanup)

    def test_draft_post_excluded_from_search(self):
        unique_token = "DRAFT_ONLY_777"
        php_create = f"""
        $pid = wp_insert_post([
            'post_title'   => 'Koleksi Draf {unique_token}',
            'post_content' => 'Koleksi masih dalam status draft',
            'post_status'  => 'draft',
            'post_type'    => 'library_collection',
        ]);
        wp_set_object_terms($pid, 'book', 'collection_type');
        update_post_meta($pid, '_umm_author', 'Penulis Draf');
        echo $pid;
        """
        post_id = int(run_wp_eval(php_create))
        try:
            url = f"{BASE_URL}/wp-json/umm-lib/v1/search?q={unique_token}"
            res = urllib.request.urlopen(url)
            data = json.loads(res.read().decode("utf-8"))
            self.assertEqual(data["total"], 0, "Draft posts must not appear in search results")
            self.assertEqual(data["results"], [])
        finally:
            run_wp_eval(f"wp_delete_post({post_id}, true);")

    def test_direct_delete_post_removes_from_search(self):
        unique_token = "DIRECT_DEL_888"
        php_create = f"""
        $pid = wp_insert_post([
            'post_title'   => 'Koleksi Hapus Langsung {unique_token}',
            'post_status'  => 'publish',
            'post_type'    => 'library_collection',
        ]);
        wp_set_object_terms($pid, 'repository', 'collection_type');
        echo $pid;
        """
        post_id = int(run_wp_eval(php_create))
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?q={unique_token}"

        # Verify present
        res = urllib.request.urlopen(url)
        data = json.loads(res.read().decode("utf-8"))
        self.assertEqual(data["total"], 1)

        # Permanently delete directly
        run_wp_eval(f"wp_delete_post({post_id}, true);")

        # Verify immediately removed
        res_del = urllib.request.urlopen(url)
        data_del = json.loads(res_del.read().decode("utf-8"))
        self.assertEqual(data_del["total"], 0, "Directly deleted post must immediately disappear from search")


class TestSeederIdempotency(unittest.TestCase):
    """
    Test Seeder Idempotency:
    1. Calling maybe_seed() multiple times never duplicates posts.
    2. Default 15 collections remain 15 collections.
    3. Reseeding with force preserves exactly 15 items and all taxonomy terms.
    4. Each seeded item has complete metadata populated.
    """

    def test_maybe_seed_multiple_calls_preserves_count(self):
        php_test = """
        $initial_count = UMM_CPT_Collections::get_collection_count();
        // Invoke maybe_seed 5 times consecutively
        for ($i = 0; $i < 5; $i++) {
            UMM_CPT_Collections::maybe_seed();
        }
        $final_count = UMM_CPT_Collections::get_collection_count();

        // Check for duplicate titles or duplicate legacy ids
        $all_posts = get_posts([
            'post_type'      => 'library_collection',
            'post_status'    => 'publish',
            'posts_per_page' => -1,
        ]);
        $titles = [];
        $duplicate_titles = [];
        foreach ($all_posts as $p) {
            if (in_array($p->post_title, $titles)) {
                $duplicate_titles[] = $p->post_title;
            }
            $titles[] = $p->post_title;
        }

        echo json_encode([
            'initial_count'    => $initial_count,
            'final_count'      => $final_count,
            'total_posts'      => count($all_posts),
            'duplicate_titles' => $duplicate_titles,
        ]);
        """
        output = run_wp_eval(php_test)
        res = json.loads(output)
        self.assertEqual(res["initial_count"], 15)
        self.assertEqual(res["final_count"], 15, "Calling maybe_seed multiple times must not duplicate posts")
        self.assertEqual(res["total_posts"], 15)
        self.assertEqual(res["duplicate_titles"], [], "No duplicate titles should exist after multiple seed calls")

        # Also verify search API returns exactly 15 items total
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?type=all"
        api_res = urllib.request.urlopen(url)
        self.assertEqual(api_res.getcode(), 200)
        api_data = json.loads(api_res.read().decode("utf-8"))
        self.assertEqual(api_data["total"], 15)

    def test_force_reseed_idempotency(self):
        php_test = """
        // Reseed with force = true
        $inserted = UMM_CPT_Collections::seed(true);
        $count = UMM_CPT_Collections::get_collection_count();
        echo json_encode([
            'inserted' => $inserted,
            'count'    => $count,
        ]);
        """
        output = run_wp_eval(php_test)
        res = json.loads(output)
        self.assertEqual(res["inserted"], 15)
        self.assertEqual(res["count"], 15)

        # Confirm all 4 default terms exist
        php_terms = """
        $expected = ['book', 'repository', 'journal', 'thesis'];
        $missing = [];
        foreach ($expected as $slug) {
            if (!term_exists($slug, 'collection_type')) {
                $missing[] = $slug;
            }
        }
        echo json_encode(['missing' => $missing]);
        """
        terms_res = json.loads(run_wp_eval(php_terms))
        self.assertEqual(terms_res["missing"], [])

        # Verify search endpoint returns total 15
        url = f"{BASE_URL}/wp-json/umm-lib/v1/search?type=all"
        api_res = urllib.request.urlopen(url)
        self.assertEqual(api_res.getcode(), 200)
        api_data = json.loads(api_res.read().decode("utf-8"))
        self.assertEqual(api_data["total"], 15)


class TestMetaSanitizationRules(unittest.TestCase):
    """
    Test meta field sanitize callbacks registered via register_post_meta:
    - _umm_year: absint (positive int conversion)
    - _umm_author: sanitize_text_field (strips tags, strips extra whitespace)
    - _umm_link: esc_url_raw (cleans dangerous protocols)
    - _umm_call_number: sanitize_text_field
    - _umm_availability: sanitize_text_field
    - _umm_location: sanitize_text_field
    """

    def test_sanitize_callbacks_behavior(self):
        php_test = """
        $meta_keys = get_registered_meta_keys('post', 'library_collection');

        // Test each sanitize callback
        $author_cb       = $meta_keys['_umm_author']['sanitize_callback'];
        $year_cb         = $meta_keys['_umm_year']['sanitize_callback'];
        $call_cb         = $meta_keys['_umm_call_number']['sanitize_callback'];
        $avail_cb        = $meta_keys['_umm_availability']['sanitize_callback'];
        $loc_cb          = $meta_keys['_umm_location']['sanitize_callback'];
        $link_cb         = $meta_keys['_umm_link']['sanitize_callback'];

        $sanitized_author = call_user_func($author_cb, '<b>Dr.</b> Budi <script>alert(1)</script>');
        $sanitized_year   = call_user_func($year_cb, '-2025');
        $sanitized_year_str = call_user_func($year_cb, ' 2026abc ');
        $sanitized_call   = call_user_func($call_cb, ' 005.133 <tag>PYTHON</tag> ');
        $sanitized_avail  = call_user_func($avail_cb, 'Tersedia <span>(1)</span>');
        $sanitized_loc    = call_user_func($loc_cb, 'Lantai 2 <em>Rak 5</em>');
        $sanitized_link_bad = call_user_func($link_cb, 'javascript:alert(document.cookie)');
        $sanitized_link_good = call_user_func($link_cb, 'https://library.umm.ac.id/opac/123');

        echo json_encode([
            'author'    => $sanitized_author,
            'year'      => $sanitized_year,
            'year_str'  => $sanitized_year_str,
            'call'      => $sanitized_call,
            'avail'     => $sanitized_avail,
            'loc'       => $sanitized_loc,
            'link_bad'  => $sanitized_link_bad,
            'link_good' => $sanitized_link_good,
        ]);
        """
        output = run_wp_eval(php_test)
        res = json.loads(output)
        self.assertEqual(res["author"], "Dr. Budi")
        self.assertEqual(res["year"], 2025)
        self.assertEqual(res["year_str"], 2026)
        self.assertEqual(res["call"], "005.133 PYTHON")
        self.assertEqual(res["avail"], "Tersedia (1)")
        self.assertEqual(res["loc"], "Lantai 2 Rak 5")
        self.assertEqual(res["link_bad"], "")
        self.assertEqual(res["link_good"], "https://library.umm.ac.id/opac/123")


class TestAgentsMdCheckCommands(unittest.TestCase):
    """Verify the exact commands specified in AGENTS.md §1 pass."""

    def test_php_lint_syntax_all_files(self):
        cmd = [
            "docker", "compose", "exec", "-T", "wordpress",
            "find", "/var/www/html/wp-content/plugins/umm-library-core",
            "/var/www/html/wp-content/themes/hello-elementor-child",
            "-name", "*.php", "-exec", "php", "-l", "{}", "+"
        ]
        env = os.environ.copy()
        env["COMPOSE_PROJECT_NAME"] = COMPOSE_PROJECT
        res = subprocess.run(cmd, cwd=WORKTREE_DIR, capture_output=True, text=True, env=env)
        self.assertEqual(res.returncode, 0, f"PHP lint failed: {res.stderr}")
        self.assertNotIn("Parse error", res.stdout)
        self.assertNotIn("Fatal error", res.stdout)

    def test_homepage_http_200(self):
        res = urllib.request.urlopen(f"{BASE_URL}/")
        self.assertEqual(res.getcode(), 200)

    def test_search_endpoint_http_200(self):
        res = urllib.request.urlopen(f"{BASE_URL}/wp-json/umm-lib/v1/search?q=test")
        self.assertEqual(res.getcode(), 200)
        data = json.loads(res.read().decode("utf-8"))
        self.assertIn("results", data)

if __name__ == "__main__":
    unittest.main(verbosity=2)
