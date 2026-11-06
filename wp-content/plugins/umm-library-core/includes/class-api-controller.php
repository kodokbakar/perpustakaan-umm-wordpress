<?php
if (!defined('ABSPATH')) {
    exit;
}

class UMM_Library_API_Controller {
    const NAMESPACE = 'umm-lib/v1';
    const ROUTE     = '/search';

    public static function register_routes() {
        register_rest_route(self::NAMESPACE, self::ROUTE, [
            'methods'             => 'GET',
            'callback'            => [__CLASS__, 'handle_search'],
            'permission_callback' => '__return_true',
            'args'                => [
                'q'        => [
                    'sanitize_callback' => 'sanitize_text_field',
                    'default'           => '',
                ],
                'type'     => [
                    'sanitize_callback' => 'sanitize_text_field',
                    'default'           => 'all',
                ],
                'page'     => [
                    'sanitize_callback' => 'absint',
                    'default'           => 1,
                ],
                'per_page' => [
                    'sanitize_callback' => 'absint',
                    'default'           => 10,
                ],
            ],
        ]);

        register_rest_route(self::NAMESPACE, '/contact', [
            'methods'             => 'POST',
            'callback'            => [__CLASS__, 'handle_contact'],
            'permission_callback' => '__return_true',
        ]);
    }

    public static function handle_search($request) {
        $query    = strtolower(trim((string)$request->get_param('q')));
        $type     = sanitize_text_field((string)$request->get_param('type'));
        $page     = max(1, (int)$request->get_param('page'));
        $per_page = max(1, min(50, (int)$request->get_param('per_page')));

        $api_mode = defined('UMM_LIBRARY_API_MODE') ? UMM_LIBRARY_API_MODE : 'cpt';

        if ($api_mode === 'live') {
            return self::fetch_live_data($query, $type, $page, $per_page);
        }

        if ($api_mode === 'mock') {
            return self::fetch_mock_data($query, $type, $page, $per_page);
        }

        return self::fetch_cpt_data($query, $type, $page, $per_page);
    }

    private static function fetch_mock_data($query, $type, $page, $per_page) {
        $data_file = UMM_LIBRARY_CORE_DIR . 'assets/data/mock-library.json';
        if (!file_exists($data_file)) {
            return new WP_REST_Response([
                'error'   => 'Data sumber mock tidak ditemukan',
                'results' => []
            ], 500);
        }

        $items = json_decode(file_get_contents($data_file), true);
        if (!is_array($items)) {
            $items = [];
        }

        // Filter pencarian
        $filtered = array_values(array_filter($items, function($item) use ($query, $type) {
            $match_type = ($type === 'all' || empty($type)) ? true : (isset($item['type']) && $item['type'] === $type);
            if (!$match_type) {
                return false;
            }
            if ($query === '') {
                return true;
            }
            $searchable = strtolower(($item['title'] ?? '') . ' ' . ($item['author'] ?? '') . ' ' . ($item['call_number'] ?? ''));
            return strpos($searchable, $query) !== false;
        }));

        $total       = count($filtered);
        $total_pages = $total > 0 ? (int)ceil($total / $per_page) : 1;
        $offset      = ($page - 1) * $per_page;
        $paginated   = array_slice($filtered, $offset, $per_page);

        return new WP_REST_Response([
            'query'       => $query,
            'type'        => $type,
            'total'       => $total,
            'page'        => $page,
            'per_page'    => $per_page,
            'total_pages' => $total_pages,
            'results'     => $paginated,
        ], 200);
    }

    private static function fetch_live_data($query, $type, $page, $per_page) {
        $endpoint = defined('UMM_LIBRARY_LIVE_ENDPOINT') ? UMM_LIBRARY_LIVE_ENDPOINT : '';
        if (empty($endpoint)) {
            return new WP_REST_Response([
                'error'   => 'Live endpoint tidak terkonfigurasi',
                'results' => []
            ], 500);
        }

        $url = add_query_arg([
            'q'        => $query,
            'type'     => $type,
            'page'     => $page,
            'per_page' => $per_page,
        ], $endpoint);

        $response = wp_remote_get($url, ['timeout' => 10]);
        if (is_wp_error($response)) {
            return new WP_REST_Response([
                'error'   => $response->get_error_message(),
                'results' => []
            ], 502);
        }

        $body = wp_remote_retrieve_body($response);
        $data = json_decode($body, true);

        return new WP_REST_Response($data, wp_remote_retrieve_response_code($response));
    }

    private static function fetch_cpt_data($query, $type, $page, $per_page) {
        if (class_exists('UMM_CPT_Collections')) {
            UMM_CPT_Collections::maybe_seed();
        }

        $published_count = class_exists('UMM_CPT_Collections')
            ? UMM_CPT_Collections::get_collection_count()
            : (int) (wp_count_posts('library_collection')->publish ?? 0);

        if ($published_count === 0) {
            return self::fetch_mock_data($query, $type, $page, $per_page);
        }

        $query_args = [
            'post_type'              => 'library_collection',
            'post_status'            => 'publish',
            'posts_per_page'         => $per_page,
            'paged'                  => $page,
            'orderby'                => 'ID',
            'order'                  => 'ASC',
            'no_found_rows'          => false,
            'update_post_meta_cache' => true,
            'update_post_term_cache' => true,
        ];

        if (!empty($type) && $type !== 'all') {
            $query_args['tax_query'] = [
                [
                    'taxonomy' => 'collection_type',
                    'field'    => 'slug',
                    'terms'    => $type,
                ],
            ];
        }

        $posts_clauses_callback = null;
        if ($query !== '') {
            $query_args['umm_search_keyword'] = $query;
            $posts_clauses_callback = function($clauses, $q_obj) use ($query) {
                global $wpdb;
                if ($q_obj->get('umm_search_keyword') !== $query) {
                    return $clauses;
                }

                $like = '%' . $wpdb->esc_like($query) . '%';
                $clauses['join'] .= " LEFT JOIN {$wpdb->postmeta} AS pm_umm_s ON ({$wpdb->posts}.ID = pm_umm_s.post_id AND pm_umm_s.meta_key IN ('_umm_author', '_umm_call_number'))";

                $where = $wpdb->prepare(
                    "({$wpdb->posts}.post_title LIKE %s OR pm_umm_s.meta_value LIKE %s)",
                    $like,
                    $like
                );

                $clauses['where'] .= " AND {$where}";
                $clauses['distinct'] = 'DISTINCT';

                return $clauses;
            };
            add_filter('posts_clauses', $posts_clauses_callback, 10, 2);
        }

        $wp_query = new WP_Query($query_args);

        if ($posts_clauses_callback !== null) {
            remove_filter('posts_clauses', $posts_clauses_callback, 10);
        }

        $total = (int) $wp_query->found_posts;

        // Handle out-of-range pagination where WP_Query sets found_posts = 0 when posts is empty
        if ($total === 0 && $page > 1) {
            $count_args = $query_args;
            $count_args['posts_per_page'] = 1;
            $count_args['paged'] = 1;
            $count_args['fields'] = 'ids';

            if ($query !== '' && $posts_clauses_callback !== null) {
                add_filter('posts_clauses', $posts_clauses_callback, 10, 2);
            }

            $count_query = new WP_Query($count_args);

            if ($query !== '' && $posts_clauses_callback !== null) {
                remove_filter('posts_clauses', $posts_clauses_callback, 10);
            }

            $total = (int) $count_query->found_posts;
        }

        $total_pages = $total > 0 ? (int) ceil($total / $per_page) : 1;

        $results = [];
        if (!empty($wp_query->posts)) {
            foreach ($wp_query->posts as $post) {
                $terms = get_the_terms($post->ID, 'collection_type');
                $item_type = ($terms && !is_wp_error($terms)) ? $terms[0]->slug : '';

                $legacy_id    = get_post_meta($post->ID, '_umm_legacy_id', true);
                $author       = get_post_meta($post->ID, '_umm_author', true);
                $year_meta    = get_post_meta($post->ID, '_umm_year', true);
                $call_number  = get_post_meta($post->ID, '_umm_call_number', true);
                $availability = get_post_meta($post->ID, '_umm_availability', true);
                $location     = get_post_meta($post->ID, '_umm_location', true);
                $link         = get_post_meta($post->ID, '_umm_link', true);

                $results[] = [
                    'id'           => !empty($legacy_id) ? $legacy_id : (string)$post->ID,
                    'title'        => wp_specialchars_decode(get_the_title($post->ID), ENT_QUOTES),
                    'author'       => (string)$author,
                    'type'         => $item_type,
                    'year'         => $year_meta !== '' ? (int)$year_meta : null,
                    'call_number'  => (string)$call_number,
                    'availability' => (string)$availability,
                    'location'     => (string)$location,
                    'link'         => (string)$link,
                ];
            }
        }

        return new WP_REST_Response([
            'query'       => $query,
            'type'        => $type,
            'total'       => $total,
            'page'        => $page,
            'per_page'    => $per_page,
            'total_pages' => $total_pages,
            'results'     => $results,
        ], 200);
    }

    public static function handle_contact($request) {
        $nama     = sanitize_text_field(trim((string)$request->get_param('nama')));
        $kontak   = sanitize_text_field(trim((string)$request->get_param('kontak')));
        $kategori = sanitize_text_field(trim((string)$request->get_param('kategori')));
        $subjek   = sanitize_text_field(trim((string)$request->get_param('subjek')));
        $pesan    = sanitize_textarea_field(trim((string)$request->get_param('pesan')));

        if (empty($nama) || empty($kontak) || empty($kategori) || empty($subjek) || empty($pesan)) {
            return new WP_REST_Response([
                'success' => false,
                'message' => 'Semua bidang formulir wajib diisi.',
                'errors'  => [
                    'nama'     => empty($nama) ? 'Nama lengkap wajib diisi' : null,
                    'kontak'   => empty($kontak) ? 'Email / WhatsApp wajib diisi' : null,
                    'kategori' => empty($kategori) ? 'Kategori layanan wajib dipilih' : null,
                    'subjek'   => empty($subjek) ? 'Subjek pertanyaan wajib diisi' : null,
                    'pesan'    => empty($pesan) ? 'Isi pesan wajib diisi' : null,
                ],
            ], 400);
        }

        return new WP_REST_Response([
            'success' => true,
            'message' => 'Pesan Anda berhasil dikirim! Tim kami akan menindaklanjuti dalam 1x24 jam kerja.',
            'data'    => [
                'nama'     => $nama,
                'kontak'   => $kontak,
                'kategori' => $kategori,
                'subjek'   => $subjek,
                'pesan'    => $pesan,
                'received' => current_time('mysql'),
            ],
        ], 200);
    }
}
