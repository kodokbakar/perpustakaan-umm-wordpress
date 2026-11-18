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
    wp_enqueue_style('umm-tokens-style', get_stylesheet_directory_uri() . '/assets/css/umm-tokens.css', [], filemtime(get_stylesheet_directory() . '/assets/css/umm-tokens.css'));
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

/**
 * Get post thumbnail URL with fallback to custom meta or category placeholder SVG
 *
 * @param int|WP_Post|null $post Post ID or WP_Post object. Default current post.
 * @param string|int[]     $size Image size. Default 'medium'.
 * @return string Valid image URL
 */
function umm_get_post_thumbnail_url($post = null, $size = 'medium') {
    $post = get_post($post);
    $theme_img_uri = get_stylesheet_directory_uri() . '/assets/images/';
    $default_placeholder = $theme_img_uri . 'news-placeholder.svg';

    if (!$post) {
        return $default_placeholder;
    }

    // 1. Native WP featured image thumbnail
    if (has_post_thumbnail($post->ID)) {
        $thumb = get_the_post_thumbnail_url($post->ID, $size);
        if (!empty($thumb)) {
            return $thumb;
        }
    }

    // 2. Custom post meta _umm_news_thumbnail
    $meta_thumb = get_post_meta($post->ID, '_umm_news_thumbnail', true);
    if (!empty($meta_thumb)) {
        if (preg_match('#^https?://#i', $meta_thumb)) {
            return $meta_thumb;
        }
        if (str_starts_with($meta_thumb, '/')) {
            return home_url($meta_thumb);
        }
        return $theme_img_uri . ltrim($meta_thumb, '/');
    }

    // 3. Category / title contextual placeholder
    $cats = get_the_category($post->ID);
    $cat_slugs = !empty($cats) ? wp_list_pluck($cats, 'slug') : [];
    $title_lower = strtolower($post->post_title);

    if (in_array('workshop', $cat_slugs, true) || str_contains($title_lower, 'workshop') || str_contains($title_lower, 'mendeley')) {
        return $theme_img_uri . 'news-thumb-workshop.svg';
    }

    if (in_array('pengumuman', $cat_slugs, true) || str_contains($title_lower, 'pengumuman') || str_contains($title_lower, 'database') || str_contains($title_lower, 'bebas pustaka')) {
        return $theme_img_uri . 'news-thumb-pengumuman.svg';
    }

    if (in_array('agenda', $cat_slugs, true) || str_contains($title_lower, 'agenda') || str_contains($title_lower, 'bimbingan teknis') || str_contains($title_lower, 'kelas literasi')) {
        return $theme_img_uri . 'news-thumb-agenda.svg';
    }

    if (in_array('artikel', $cat_slugs, true) || str_contains($title_lower, 'artikel') || str_contains($title_lower, 'scopus') || str_contains($title_lower, 'skripsi')) {
        return $theme_img_uri . 'news-thumb-artikel.svg';
    }

    // 4. Fallback placeholder
    return $default_placeholder;
}

/**
 * Rename "Posts" post type and "Categories" taxonomy labels to "Berita & Informasi"
 */
add_action('init', function() {
    global $wp_post_types, $wp_taxonomies;

    if (isset($wp_post_types['post'])) {
        $labels = &$wp_post_types['post']->labels;
        $labels->name               = __('Berita & Informasi', 'hello-elementor-child');
        $labels->singular_name      = __('Berita', 'hello-elementor-child');
        $labels->add_new            = __('Tambah Berita', 'hello-elementor-child');
        $labels->add_new_item       = __('Tambah Berita Baru', 'hello-elementor-child');
        $labels->edit_item          = __('Edit Berita', 'hello-elementor-child');
        $labels->new_item           = __('Berita Baru', 'hello-elementor-child');
        $labels->view_item          = __('Lihat Berita', 'hello-elementor-child');
        $labels->view_items         = __('Lihat Berita', 'hello-elementor-child');
        $labels->search_items       = __('Cari Berita', 'hello-elementor-child');
        $labels->not_found          = __('Tidak ada berita ditemukan', 'hello-elementor-child');
        $labels->not_found_in_trash = __('Tidak ada berita di kotak sampah', 'hello-elementor-child');
        $labels->all_items          = __('Semua Berita', 'hello-elementor-child');
        $labels->menu_name          = __('Berita & Informasi', 'hello-elementor-child');
        $labels->name_admin_bar     = __('Berita', 'hello-elementor-child');
    }

    if (isset($wp_taxonomies['category'])) {
        $cat_labels = &$wp_taxonomies['category']->labels;
        $cat_labels->name              = __('Kategori Berita', 'hello-elementor-child');
        $cat_labels->singular_name     = __('Kategori Berita', 'hello-elementor-child');
        $cat_labels->search_items      = __('Cari Kategori Berita', 'hello-elementor-child');
        $cat_labels->all_items         = __('Semua Kategori', 'hello-elementor-child');
        $cat_labels->parent_item       = __('Kategori Induk', 'hello-elementor-child');
        $cat_labels->parent_item_colon = __('Kategori Induk:', 'hello-elementor-child');
        $cat_labels->edit_item         = __('Edit Kategori', 'hello-elementor-child');
        $cat_labels->update_item       = __('Perbarui Kategori', 'hello-elementor-child');
        $cat_labels->add_new_item      = __('Tambah Kategori Baru', 'hello-elementor-child');
        $cat_labels->new_item_name     = __('Nama Kategori Baru', 'hello-elementor-child');
        $cat_labels->menu_name         = __('Kategori Berita', 'hello-elementor-child');
    }
}, 10);

/**
 * Update WP-Admin menu and submenu labels for Berita & Informasi
 */
add_action('admin_menu', function() {
    global $menu, $submenu;

    if (!empty($menu)) {
        foreach ($menu as $key => $item) {
            if (isset($item[2]) && $item[2] === 'edit.php') {
                $menu[$key][0] = __('Berita & Informasi', 'hello-elementor-child');
                break;
            }
        }
    }

    if (isset($submenu['edit.php'])) {
        foreach ($submenu['edit.php'] as $sub_key => $sub_item) {
            if (isset($sub_item[2])) {
                if ($sub_item[2] === 'edit.php') {
                    $submenu['edit.php'][$sub_key][0] = __('Semua Berita', 'hello-elementor-child');
                } elseif ($sub_item[2] === 'post-new.php') {
                    $submenu['edit.php'][$sub_key][0] = __('Tambah Berita', 'hello-elementor-child');
                } elseif ($sub_item[2] === 'edit-tags.php?taxonomy=category') {
                    $submenu['edit.php'][$sub_key][0] = __('Kategori Berita', 'hello-elementor-child');
                }
            }
        }
    }
}, 20);

/**
 * Register post meta fields for Berita & Informasi
 */
add_action('init', function() {
    $news_meta_fields = [
        '_umm_news_author'     => 'Nama staf humas, unit kerja, atau kontributor rilis berita',
        '_umm_agenda_date'     => 'Tanggal Pelaksanaan Agenda (YYYY-MM-DD)',
        '_umm_agenda_time'     => 'Waktu Pelaksanaan Agenda',
        '_umm_agenda_location' => 'Lokasi Pelaksanaan Agenda',
    ];

    foreach ($news_meta_fields as $meta_key => $description) {
        register_post_meta('post', $meta_key, [
            'show_in_rest'      => true,
            'single'            => true,
            'type'              => 'string',
            'description'       => $description,
            'sanitize_callback' => 'sanitize_text_field',
            'auth_callback'     => function() {
                return current_user_can('edit_posts');
            },
        ]);
    }
});

/**
 * Add WP-Admin Meta Boxes for Berita & Informasi
 */
add_action('add_meta_boxes', function() {
    add_meta_box(
        'umm_post_news_author',
        __('Penulis & Kontributor Berita', 'hello-elementor-child'),
        'umm_render_news_author_meta_box',
        'post',
        'normal',
        'high'
    );

    add_meta_box(
        'umm_post_agenda_schedule',
        __('Jadwal Agenda Kegiatan (Kategori Agenda)', 'hello-elementor-child'),
        'umm_render_agenda_meta_box',
        'post',
        'normal',
        'high'
    );
});

/**
 * Render Custom Author Meta Box
 */
function umm_render_news_author_meta_box($post) {
    wp_nonce_field('umm_save_news_author', 'umm_news_author_nonce');
    $news_author = get_post_meta($post->ID, '_umm_news_author', true);

    echo '<table class="form-table"><tbody>';
    echo '<tr>';
    echo '<th scope="row"><label for="umm_news_author">' . esc_html__('Nama Penulis / Humas', 'hello-elementor-child') . '</label></th>';
    echo '<td>';
    echo '<input type="text" name="umm_news_author" id="umm_news_author" class="regular-text" value="' . esc_attr($news_author) . '" placeholder="Humas Perpustakaan UMM" />';
    echo '<p class="description">' . esc_html__('Nama staf humas, unit kerja, atau kontributor rilis berita. Kosongkan untuk menggunakan default: Humas Perpustakaan UMM.', 'hello-elementor-child') . '</p>';
    echo '</td>';
    echo '</tr>';
    echo '</tbody></table>';
}

/**
 * Render Agenda Schedule Meta Box
 */
function umm_render_agenda_meta_box($post) {
    wp_nonce_field('umm_save_agenda_meta', 'umm_agenda_meta_nonce');
    $agenda_date     = get_post_meta($post->ID, '_umm_agenda_date', true);
    $agenda_time     = get_post_meta($post->ID, '_umm_agenda_time', true);
    $agenda_location = get_post_meta($post->ID, '_umm_agenda_location', true);

    echo '<table class="form-table"><tbody>';
    echo '<tr>';
    echo '<th scope="row"><label for="umm_agenda_date">' . esc_html__('Tanggal Agenda', 'hello-elementor-child') . '</label></th>';
    echo '<td>';
    echo '<input type="date" name="umm_agenda_date" id="umm_agenda_date" class="regular-text" value="' . esc_attr($agenda_date) . '" />';
    echo '<p class="description">' . esc_html__('Format YYYY-MM-DD. Agenda hanya ditampilkan pada bagian "Agenda Mendatang" di Beranda apabila tanggal agenda >= hari ini.', 'hello-elementor-child') . '</p>';
    echo '</td>';
    echo '</tr>';
    echo '<tr>';
    echo '<th scope="row"><label for="umm_agenda_time">' . esc_html__('Waktu Pelaksanaan', 'hello-elementor-child') . '</label></th>';
    echo '<td><input type="text" name="umm_agenda_time" id="umm_agenda_time" class="regular-text" value="' . esc_attr($agenda_time) . '" placeholder="Contoh: 09.00 - 12.00 WIB" /></td>';
    echo '</tr>';
    echo '<tr>';
    echo '<th scope="row"><label for="umm_agenda_location">' . esc_html__('Lokasi Pelaksanaan', 'hello-elementor-child') . '</label></th>';
    echo '<td><input type="text" name="umm_agenda_location" id="umm_agenda_location" class="regular-text" value="' . esc_attr($agenda_location) . '" placeholder="Contoh: Ruang Training Perpustakaan Lt. 3" /></td>';
    echo '</tr>';
    echo '</tbody></table>';
}

/**
 * Save Custom Author and Agenda Meta Fields
 */
add_action('save_post_post', function($post_id) {
    if (defined('DOING_AUTOSAVE') && DOING_AUTOSAVE) {
        return;
    }
    if (!current_user_can('edit_post', $post_id)) {
        return;
    }

    // Save News Author
    if (isset($_POST['umm_news_author_nonce']) && wp_verify_nonce($_POST['umm_news_author_nonce'], 'umm_save_news_author')) {
        if (isset($_POST['umm_news_author'])) {
            $author_val = sanitize_text_field($_POST['umm_news_author']);
            update_post_meta($post_id, '_umm_news_author', $author_val);
        }
    }

    // Save Agenda Meta
    if (isset($_POST['umm_agenda_meta_nonce']) && wp_verify_nonce($_POST['umm_agenda_meta_nonce'], 'umm_save_agenda_meta')) {
        if (isset($_POST['umm_agenda_date'])) {
            $date_val = sanitize_text_field($_POST['umm_agenda_date']);
            update_post_meta($post_id, '_umm_agenda_date', $date_val);
        }
        if (isset($_POST['umm_agenda_time'])) {
            update_post_meta($post_id, '_umm_agenda_time', sanitize_text_field($_POST['umm_agenda_time']));
        }
        if (isset($_POST['umm_agenda_location'])) {
            update_post_meta($post_id, '_umm_agenda_location', sanitize_text_field($_POST['umm_agenda_location']));
        }
    }
});

/**
 * Get news author name with fallback to post author or default PR credit
 *
 * @param int|WP_Post|null $post Post ID or WP_Post object. Default current post.
 * @return string Author / PR credit name.
 */
function umm_get_news_author($post = null) {
    $post = get_post($post);
    if (!$post) {
        return 'Humas Perpustakaan UMM';
    }

    $custom_author = trim((string) get_post_meta($post->ID, '_umm_news_author', true));
    if ($custom_author !== '') {
        return $custom_author;
    }

    $author_id = (int) $post->post_author;
    if ($author_id > 0) {
        $display_name = get_the_author_meta('display_name', $author_id);
        if (!empty($display_name) && strtolower($display_name) !== 'admin') {
            return $display_name;
        }
    }

    return 'Humas Perpustakaan UMM';
}

/**
 * Customize post listing columns for Berita & Informasi
 */
function umm_filter_news_columns($columns) {
    $new_columns = [];
    if (isset($columns['cb'])) {
        $new_columns['cb'] = $columns['cb'];
    }
    $new_columns['umm_thumbnail'] = __('Thumbnail', 'hello-elementor-child');
    $new_columns['title']         = __('Judul Berita', 'hello-elementor-child');
    $new_columns['umm_author']    = __('Penulis / Humas', 'hello-elementor-child');
    $new_columns['categories']    = __('Kategori Berita', 'hello-elementor-child');
    if (isset($columns['tags'])) {
        $new_columns['tags'] = $columns['tags'];
    }
    if (isset($columns['comments'])) {
        $new_columns['comments'] = $columns['comments'];
    }
    $new_columns['date'] = __('Tanggal', 'hello-elementor-child');

    return $new_columns;
}
add_filter('manage_post_posts_columns', 'umm_filter_news_columns');
add_filter('manage_posts_columns', function($columns, $post_type = '') {
    if ($post_type === 'post') {
        return umm_filter_news_columns($columns);
    }
    return $columns;
}, 10, 2);

function umm_render_news_custom_column($column, $post_id) {
    static $rendered = [];
    $key = "{$column}_{$post_id}";
    if (isset($rendered[$key])) {
        return;
    }
    if (get_post_type($post_id) !== 'post') {
        return;
    }
    $rendered[$key] = true;

    if ($column === 'umm_thumbnail') {
        $thumb_url = umm_get_post_thumbnail_url($post_id, 'thumbnail');
        if (!empty($thumb_url)) {
            printf(
                '<img src="%s" alt="%s" style="width:50px;height:50px;object-fit:cover;border-radius:4px;border:1px solid #e2e8f0;display:block;" />',
                esc_url($thumb_url),
                esc_attr(get_the_title($post_id))
            );
        } else {
            echo '<span style="color:#94a3b8;font-size:12px;">—</span>';
        }
    } elseif ($column === 'umm_author') {
        $custom_author = trim((string) get_post_meta($post_id, '_umm_news_author', true));
        if ($custom_author !== '') {
            echo esc_html($custom_author);
        } else {
            echo '<span style="color:#64748b;font-style:italic;">Humas Perpustakaan UMM</span>';
        }
    }
}
add_action('manage_post_posts_custom_column', 'umm_render_news_custom_column', 10, 2);
add_action('manage_posts_custom_column', 'umm_render_news_custom_column', 10, 2);

add_action('admin_head', function() {
    $screen = function_exists('get_current_screen') ? get_current_screen() : null;
    if ($screen && $screen->id === 'edit-post') {
        echo '<style>
            .column-umm_thumbnail { width: 70px; text-align: center; }
            .column-umm_thumbnail img { margin: 0 auto; }
            .column-umm_author { width: 170px; }
        </style>';
    }
});

/**
 * Convert month number (1-12) to 3-letter Indonesian abbreviation
 */
function umm_get_indonesian_month_short($month_num) {
    $months = [
        1  => 'JAN',
        2  => 'FEB',
        3  => 'MAR',
        4  => 'APR',
        5  => 'MEI',
        6  => 'JUN',
        7  => 'JUL',
        8  => 'AGU',
        9  => 'SEP',
        10 => 'OKT',
        11 => 'NOV',
        12 => 'DES',
    ];
    return $months[(int) $month_num] ?? 'JAN';
}

/**
 * Format YYYY-MM-DD into full Indonesian date string (e.g., "25 Mei 2024")
 */
function umm_format_agenda_display_date($ymd_date) {
    if (!preg_match('/^(\d{4})-(\d{2})-(\d{2})/', trim((string) $ymd_date), $m)) {
        return (string) $ymd_date;
    }
    $months_full = [
        1  => 'Januari',
        2  => 'Februari',
        3  => 'Maret',
        4  => 'April',
        5  => 'Mei',
        6  => 'Juni',
        7  => 'Juli',
        8  => 'Agustus',
        9  => 'September',
        10 => 'Oktober',
        11 => 'November',
        12 => 'Desember',
    ];
    $year  = $m[1];
    $month = $months_full[(int) $m[2]] ?? 'Januari';
    $day   = (int) $m[3];
    return sprintf('%02d %s %s', $day, $month, $year);
}

/**
 * Query upcoming agenda items synchronized with the 'agenda' category
 * and filtered where agenda date >= today (current_time('Y-m-d')).
 *
 * @param int $limit Max items to return. Default 3.
 * @return array List of upcoming agenda item arrays.
 */
function umm_get_upcoming_agenda_items($limit = 3) {
    $agenda_term = get_term_by('slug', 'agenda', 'category');
    if (!$agenda_term || is_wp_error($agenda_term)) {
        return [];
    }

    $agenda_posts = get_posts([
        'post_type'        => 'post',
        'post_status'      => 'publish',
        'category'         => (int) $agenda_term->term_id,
        'numberposts'      => -1,
        'suppress_filters' => true,
    ]);

    if (empty($agenda_posts)) {
        return [];
    }

    $today = current_time('Y-m-d');
    $upcoming = [];

    foreach ($agenda_posts as $ag_post) {
        $raw_meta_date = trim((string) get_post_meta($ag_post->ID, '_umm_agenda_date', true));
        if (preg_match('/^(\d{4})-(\d{2})-(\d{2})/', $raw_meta_date, $m)) {
            $effective_date = $m[0];
            $month_num      = (int) $m[2];
            $day_str        = str_pad((string) ((int) $m[3]), 2, '0', STR_PAD_LEFT);
        } else {
            $effective_date = get_the_date('Y-m-d', $ag_post);
            $month_num      = (int) get_the_date('n', $ag_post);
            $day_str        = get_the_date('d', $ag_post);
        }

        // Filter out past agenda items (strictly before today)
        if ($effective_date < $today) {
            continue;
        }

        $time_meta     = trim((string) get_post_meta($ag_post->ID, '_umm_agenda_time', true));
        $location_meta = trim((string) get_post_meta($ag_post->ID, '_umm_agenda_location', true));

        $upcoming[] = [
            'id'       => (int) $ag_post->ID,
            'date'     => $effective_date,
            'day'      => $day_str,
            'month'    => umm_get_indonesian_month_short($month_num),
            'title'    => get_the_title($ag_post),
            'time'     => $time_meta !== '' ? $time_meta : '09.00 - 12.00 WIB',
            'location' => $location_meta !== '' ? $location_meta : 'Ruang Training Perpustakaan',
            'link'     => get_permalink($ag_post),
        ];
    }

    // Sort by nearest upcoming date ascending
    usort($upcoming, function($a, $b) {
        if ($a['date'] === $b['date']) {
            return $a['id'] <=> $b['id'];
        }
        return strcmp($a['date'], $b['date']);
    });

    return array_slice($upcoming, 0, max(1, (int) $limit));
}
