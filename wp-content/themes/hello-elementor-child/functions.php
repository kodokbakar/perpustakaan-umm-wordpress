<?php
if (!defined('ABSPATH')) {
    exit;
}

add_action('after_setup_theme', function() {
    add_theme_support('title-tag');
    add_theme_support('post-thumbnails');
});

add_action('wp_enqueue_scripts', function() {
    // 1. Parent and child theme styles
    wp_enqueue_style('hello-elementor-parent-style', get_template_directory_uri() . '/style.css');
    wp_enqueue_style('umm-tokens-style', get_stylesheet_directory_uri() . '/assets/css/umm-tokens.css', [], '1.0.0');
    wp_enqueue_style('hello-elementor-child-style', get_stylesheet_uri(), ['hello-elementor-parent-style'], '1.0.0');

    // 2. Font Awesome 6
    wp_enqueue_style(
        'font-awesome-6',
        'https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css',
        [],
        '6.4.0'
    );

    // 3. Google Fonts (Inter)
    wp_enqueue_style(
        'google-font-inter',
        'https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap',
        [],
        null
    );

    // 4. Tailwind CSS v3 via CDN
    wp_enqueue_script(
        'tailwind-cdn',
        'https://cdn.tailwindcss.com?plugins=forms,container-queries',
        [],
        '3.4.0',
        false
    );

    $tailwind_config = "
        tailwind.config = {
            theme: {
                extend: {
                    colors: {
                        brand: {
                            crimson: '#880816',
                            dark: '#58040d',
                            red: '#ab1121',
                            lightRed: '#faeaeb',
                            textDark: '#1e293b'
                        }
                    },
                    fontFamily: {
                        sans: ['Inter', 'system-ui', '-apple-system', 'Segoe UI', 'Roboto', 'sans-serif']
                    }
                }
            }
        };
    ";
    wp_add_inline_script('tailwind-cdn', $tailwind_config);
});

/**
 * Configure search query for library collections:
 * - Exactly 10 results per page for library_collection searches.
 * - Taxonomy filter collection_type (book, repository, journal, thesis).
 * - Support empty query search (browse all / by category).
 */
add_action('pre_get_posts', function($query) {
    if (is_admin() || !$query->is_main_query()) {
        return;
    }

    $post_type = $query->get('post_type');
    $is_search = $query->is_search() || isset($_GET['s']);

    if ($is_search && (empty($post_type) || $post_type === 'library_collection')) {
        $query->is_search = true;
        $query->set('post_type', 'library_collection');
        $query->set('posts_per_page', 10);

        if (!empty($_GET['collection_type']) && $_GET['collection_type'] !== 'all') {
            $term_slug = sanitize_text_field($_GET['collection_type']);
            $query->set('tax_query', [
                [
                    'taxonomy' => 'collection_type',
                    'field'    => 'slug',
                    'terms'    => $term_slug,
                ],
            ]);
        }
    }
});

/**
 * Extend search query to match title, author (_umm_author), and call number (_umm_call_number)
 */
add_filter('posts_join', function($join, $q) {
    if ($q->is_main_query() && $q->is_search() && $q->get('post_type') === 'library_collection' && !empty($q->get('s'))) {
        global $wpdb;
        $join .= " LEFT JOIN {$wpdb->postmeta} AS pm_umm_s ON ({$wpdb->posts}.ID = pm_umm_s.post_id AND pm_umm_s.meta_key IN ('_umm_author', '_umm_call_number'))";
    }
    return $join;
}, 10, 2);

add_filter('posts_distinct', function($distinct, $q) {
    if ($q->is_main_query() && $q->is_search() && $q->get('post_type') === 'library_collection' && !empty($q->get('s'))) {
        return 'DISTINCT';
    }
    return $distinct;
}, 10, 2);

add_filter('posts_search', function($search, $q) {
    if (empty($search) || !$q->is_main_query() || !$q->is_search() || $q->get('post_type') !== 'library_collection') {
        return $search;
    }
    global $wpdb;
    $s = $q->get('s');
    $like = '%' . $wpdb->esc_like($s) . '%';
    $extra = $wpdb->prepare(" OR (pm_umm_s.meta_value LIKE %s)", $like);
    return preg_replace('/\)\)\)/', $extra . ')))', $search, 1);
}, 10, 2);
