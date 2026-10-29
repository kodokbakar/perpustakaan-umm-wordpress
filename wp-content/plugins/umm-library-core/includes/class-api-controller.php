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
    }

    public static function handle_search($request) {
        $query    = strtolower(trim((string)$request->get_param('q')));
        $type     = sanitize_text_field((string)$request->get_param('type'));
        $page     = max(1, (int)$request->get_param('page'));
        $per_page = max(1, min(50, (int)$request->get_param('per_page')));

        $api_mode = defined('UMM_LIBRARY_API_MODE') ? UMM_LIBRARY_API_MODE : 'mock';

        if ($api_mode === 'live') {
            return self::fetch_live_data($query, $type, $page, $per_page);
        }

        return self::fetch_mock_data($query, $type, $page, $per_page);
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
}
