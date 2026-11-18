<?php
/**
 * Plugin Name: UMM Library Core
 * Plugin URI: https://library.umm.ac.id
 * Description: Modul integrasi perpustakaan UMM (Mock API & Elementor Search Widget)
 * Version: 1.0.0
 * Author: Perpustakaan UMM
 * Text Domain: umm-library-core
 */

if (!defined('ABSPATH')) {
    exit;
}

define('UMM_LIBRARY_CORE_VERSION', '1.0.0');
define('UMM_LIBRARY_CORE_DIR', plugin_dir_path(__FILE__));
define('UMM_LIBRARY_CORE_URL', plugin_dir_url(__FILE__));

// Load Custom Post Type & Taxonomy
require_once UMM_LIBRARY_CORE_DIR . 'includes/class-cpt-collections.php';
UMM_CPT_Collections::init();
register_activation_hook(__FILE__, ['UMM_CPT_Collections', 'activate']);

// Load REST API Controller
require_once UMM_LIBRARY_CORE_DIR . 'includes/class-api-controller.php';

// Hook REST API
add_action('rest_api_init', ['UMM_Library_API_Controller', 'register_routes']);

// Enqueue frontend scripts & styles
add_action('wp_enqueue_scripts', function() {
    wp_enqueue_style(
        'umm-search-widget',
        UMM_LIBRARY_CORE_URL . 'assets/css/search-widget.css',
        [],
        UMM_LIBRARY_CORE_VERSION
    );

    wp_enqueue_script(
        'umm-search-widget',
        UMM_LIBRARY_CORE_URL . 'assets/js/search-widget.js',
        [],
        UMM_LIBRARY_CORE_VERSION,
        true
    );
});

// Register Elementor Widget Category
add_action('elementor/elements/categories_registered', function($elements_manager) {
    $elements_manager->add_category(
        'umm-library-widgets',
        [
            'title' => esc_html__('UMM Library Widgets', 'umm-library-core'),
            'icon'  => 'fa fa-plug',
        ]
    );
});

// Register Elementor Widgets
add_action('elementor/widgets/register', function($widgets_manager) {
    if (!class_exists('\Elementor\Widget_Base')) {
        return;
    }
    require_once UMM_LIBRARY_CORE_DIR . 'includes/class-elementor-widget.php';
    require_once UMM_LIBRARY_CORE_DIR . 'includes/class-quick-access-widget.php';
    require_once UMM_LIBRARY_CORE_DIR . 'includes/class-stats-strip-widget.php';
    require_once UMM_LIBRARY_CORE_DIR . 'includes/class-library-services-widget.php';
    require_once UMM_LIBRARY_CORE_DIR . 'includes/class-featured-collections-widget.php';
    require_once UMM_LIBRARY_CORE_DIR . 'includes/class-ai-research-widget.php';
    require_once UMM_LIBRARY_CORE_DIR . 'includes/class-news-agenda-widget.php';

    $widgets_manager->register(new \UMM_Search_Hero_Widget());
    $widgets_manager->register(new \UMM_Quick_Access_Widget());
    $widgets_manager->register(new \UMM_Stats_Strip_Widget());
    $widgets_manager->register(new \UMM_Library_Services_Widget());
    $widgets_manager->register(new \UMM_Featured_Collections_Widget());
    $widgets_manager->register(new \UMM_AI_Research_Widget());
    $widgets_manager->register(new \UMM_News_Agenda_Widget());
});

/**
 * Auto-provision Layanan & Berita pages and rewrite rules
 */
add_action('init', function() {
    add_rewrite_rule('^layanan/?$', 'index.php?pagename=layanan', 'top');
    add_rewrite_rule('^berita/?$', 'index.php?pagename=berita', 'top');
    add_rewrite_rule('^berita/page/([0-9]+)/?$', 'index.php?pagename=berita&paged=$matches[1]', 'top');
    add_rewrite_rule('^research-support/?$', 'index.php?pagename=research-support', 'top');
    add_rewrite_rule('^ai-library/chat/?$', 'index.php?pagename=ai-library/chat', 'top');
    add_rewrite_rule('^ai-library/?$', 'index.php?pagename=ai-library', 'top');
    add_rewrite_rule('^kontak/?$', 'index.php?pagename=kontak', 'top');

    if (!defined('DOING_CRON') && !defined('DOING_AJAX') && is_blog_installed()) {
        $page = get_page_by_path('layanan');
        if (!$page) {
            wp_insert_post([
                'post_title'    => 'Layanan',
                'post_name'     => 'layanan',
                'post_status'   => 'publish',
                'post_type'     => 'page',
                'page_template' => 'page-layanan.php',
            ]);
        } elseif (get_post_meta($page->ID, '_wp_page_template', true) !== 'page-layanan.php') {
            update_post_meta($page->ID, '_wp_page_template', 'page-layanan.php');
        }

        $page_berita = get_page_by_path('berita');
        if (!$page_berita) {
            wp_insert_post([
                'post_title'    => 'Berita',
                'post_name'     => 'berita',
                'post_status'   => 'publish',
                'post_type'     => 'page',
                'page_template' => 'page-berita.php',
            ]);
        } elseif (get_post_meta($page_berita->ID, '_wp_page_template', true) !== 'page-berita.php') {
            update_post_meta($page_berita->ID, '_wp_page_template', 'page-berita.php');
        }

        $page_kontak = get_page_by_path('kontak');
        if (!$page_kontak) {
            wp_insert_post([
                'post_title'    => 'Kontak',
                'post_name'     => 'kontak',
                'post_status'   => 'publish',
                'post_type'     => 'page',
                'page_template' => 'page-kontak.php',
            ]);
        } elseif (get_post_meta($page_kontak->ID, '_wp_page_template', true) !== 'page-kontak.php') {
            update_post_meta($page_kontak->ID, '_wp_page_template', 'page-kontak.php');
        }

        $page_research = get_page_by_path('research-support');
        if (!$page_research) {
            wp_insert_post([
                'post_title'    => 'Research Support & Publikasi Ilmiah',
                'post_name'     => 'research-support',
                'post_status'   => 'publish',
                'post_type'     => 'page',
                'page_template' => 'page-research-support.php',
            ]);
        } elseif (get_post_meta($page_research->ID, '_wp_page_template', true) !== 'page-research-support.php') {
            update_post_meta($page_research->ID, '_wp_page_template', 'page-research-support.php');
        }

        $page_ai = get_page_by_path('ai-library');
        if (!$page_ai) {
            $page_ai_id = wp_insert_post([
                'post_title'    => 'AI Library UMM',
                'post_name'     => 'ai-library',
                'post_status'   => 'publish',
                'post_type'     => 'page',
                'page_template' => 'page-ai-library.php',
            ]);
        } else {
            $page_ai_id = $page_ai->ID;
            if (get_post_meta($page_ai->ID, '_wp_page_template', true) !== 'page-ai-library.php') {
                update_post_meta($page_ai->ID, '_wp_page_template', 'page-ai-library.php');
            }
        }

        $page_ai_chat = get_page_by_path('ai-library/chat');
        if (!$page_ai_chat) {
            wp_insert_post([
                'post_title'    => 'AI Library Chat Assistant',
                'post_name'     => 'chat',
                'post_parent'   => $page_ai_id,
                'post_status'   => 'publish',
                'post_type'     => 'page',
                'page_template' => 'page-ai-library-chat.php',
            ]);
        } elseif (get_post_meta($page_ai_chat->ID, '_wp_page_template', true) !== 'page-ai-library-chat.php') {
            update_post_meta($page_ai_chat->ID, '_wp_page_template', 'page-ai-library-chat.php');
        }
    }
});

/**
 * Fallback route handler for /layanan/
 */
add_filter('template_include', function($template) {
    $path = trim(parse_url($_SERVER['REQUEST_URI'] ?? '', PHP_URL_PATH), '/');
    if ($path === 'layanan' || strpos($path, 'layanan/') === 0 || is_page('layanan')) {
        $layanan_template = locate_template('page-layanan.php');
        if ($layanan_template) {
            status_header(200);
            global $wp_query;
            if ($wp_query) {
                $wp_query->is_404 = false;
            }
            return $layanan_template;
        }
    }

    if ($path === 'berita' || strpos($path, 'berita/') === 0 || is_page('berita')) {
        $berita_template = locate_template('page-berita.php');
        if ($berita_template) {
            status_header(200);
            global $wp_query;
            if ($wp_query) {
                $wp_query->is_404 = false;
            }
            return $berita_template;
        }
    }

    if ($path === 'kontak' || strpos($path, 'kontak/') === 0 || is_page('kontak')) {
        $kontak_template = locate_template('page-kontak.php');
        if ($kontak_template) {
            status_header(200);
            global $wp_query;
            if ($wp_query) {
                $wp_query->is_404 = false;
            }
            return $kontak_template;
        }
    }

    if ($path === 'research-support' || strpos($path, 'research-support/') === 0 || is_page('research-support')) {
        $research_template = locate_template('page-research-support.php');
        if ($research_template) {
            status_header(200);
            global $wp_query;
            if ($wp_query) {
                $wp_query->is_404 = false;
            }
            return $research_template;
        }
    }

    if ($path === 'ai-library/chat' || strpos($path, 'ai-library/chat/') === 0 || is_page('chat') || is_page('ai-library/chat')) {
        $chat_template = locate_template('page-ai-library-chat.php');
        if ($chat_template) {
            status_header(200);
            global $wp_query;
            if ($wp_query) {
                $wp_query->is_404 = false;
            }
            return $chat_template;
        }
    }

    if ($path === 'ai-library' || ($path !== 'ai-library/chat' && strpos($path, 'ai-library/chat/') !== 0 && strpos($path, 'ai-library/') === 0) || (is_page('ai-library') && !is_page('chat') && !is_page('ai-library/chat'))) {
        $ai_template = locate_template('page-ai-library.php');
        if ($ai_template) {
            status_header(200);
            global $wp_query;
            if ($wp_query) {
                $wp_query->is_404 = false;
            }
            return $ai_template;
        }
    }
    return $template;
});

add_action('template_redirect', function() {
    $path = trim(parse_url($_SERVER['REQUEST_URI'] ?? '', PHP_URL_PATH), '/');
    if (($path === 'layanan' || strpos($path, 'layanan/') === 0) && is_404()) {
        status_header(200);
        global $wp_query;
        if ($wp_query) {
            $wp_query->is_404 = false;
            $wp_query->is_page = true;
            $page = get_page_by_path('layanan');
            if ($page) {
                $wp_query->queried_object = $page;
                $wp_query->queried_object_id = $page->ID;
            }
        }
        $layanan_template = locate_template('page-layanan.php');
        if ($layanan_template) {
            include $layanan_template;
            exit;
        }
    }

    if (($path === 'berita' || strpos($path, 'berita/') === 0) && is_404()) {
        status_header(200);
        global $wp_query;
        if ($wp_query) {
            $wp_query->is_404 = false;
            $wp_query->is_page = true;
            $page = get_page_by_path('berita');
            if ($page) {
                $wp_query->queried_object = $page;
                $wp_query->queried_object_id = $page->ID;
            }
        }
        $berita_template = locate_template('page-berita.php');
        if ($berita_template) {
            include $berita_template;
            exit;
        }
    }

    if (($path === 'kontak' || strpos($path, 'kontak/') === 0) && is_404()) {
        status_header(200);
        global $wp_query;
        if ($wp_query) {
            $wp_query->is_404 = false;
            $wp_query->is_page = true;
            $page = get_page_by_path('kontak');
            if ($page) {
                $wp_query->queried_object = $page;
                $wp_query->queried_object_id = $page->ID;
            }
        }
        $kontak_template = locate_template('page-kontak.php');
        if ($kontak_template) {
            include $kontak_template;
            exit;
        }
    }

    if (($path === 'research-support' || strpos($path, 'research-support/') === 0) && is_404()) {
        status_header(200);
        global $wp_query;
        if ($wp_query) {
            $wp_query->is_404 = false;
            $wp_query->is_page = true;
            $page = get_page_by_path('research-support');
            if ($page) {
                $wp_query->queried_object = $page;
                $wp_query->queried_object_id = $page->ID;
            }
        }
        $research_template = locate_template('page-research-support.php');
        if ($research_template) {
            include $research_template;
            exit;
        }
    }

    if (($path === 'ai-library/chat' || strpos($path, 'ai-library/chat/') === 0) && is_404()) {
        status_header(200);
        global $wp_query;
        if ($wp_query) {
            $wp_query->is_404 = false;
            $wp_query->is_page = true;
            $page = get_page_by_path('ai-library/chat');
            if ($page) {
                $wp_query->queried_object = $page;
                $wp_query->queried_object_id = $page->ID;
            }
        }
        $chat_template = locate_template('page-ai-library-chat.php');
        if ($chat_template) {
            include $chat_template;
            exit;
        }
    }

    if (($path === 'ai-library' || ($path !== 'ai-library/chat' && strpos($path, 'ai-library/chat/') !== 0 && strpos($path, 'ai-library/') === 0)) && is_404()) {
        status_header(200);
        global $wp_query;
        if ($wp_query) {
            $wp_query->is_404 = false;
            $wp_query->is_page = true;
            $page = get_page_by_path('ai-library');
            if ($page) {
                $wp_query->queried_object = $page;
                $wp_query->queried_object_id = $page->ID;
            }
        }
        $ai_template = locate_template('page-ai-library.php');
        if ($ai_template) {
            include $ai_template;
            exit;
        }
    }
});
