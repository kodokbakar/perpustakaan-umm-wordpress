<?php
if (!defined('ABSPATH')) {
    exit;
}

class UMM_CPT_Collections {
    const POST_TYPE = 'library_collection';
    const TAXONOMY  = 'collection_type';

    public static function init() {
        add_action('init', [__CLASS__, 'register_post_type_and_taxonomy'], 10);
        add_action('init', [__CLASS__, 'register_meta_fields'], 10);
        add_action('init', [__CLASS__, 'maybe_seed'], 20);
        add_action('add_meta_boxes', [__CLASS__, 'register_meta_boxes']);
        add_action('save_post_' . self::POST_TYPE, [__CLASS__, 'save_meta_box'], 10, 2);
        add_filter('manage_' . self::POST_TYPE . '_posts_columns', [__CLASS__, 'filter_columns']);
        add_action('manage_' . self::POST_TYPE . '_posts_custom_column', [__CLASS__, 'render_column'], 10, 2);

        if (defined('WP_CLI') && WP_CLI) {
            \WP_CLI::add_command('umm-library seed', [__CLASS__, 'cli_seed']);
        }
    }

    public static function register_post_type_and_taxonomy() {
        $tax_labels = [
            'name'              => __('Jenis Koleksi', 'umm-library-core'),
            'singular_name'     => __('Jenis Koleksi', 'umm-library-core'),
            'search_items'      => __('Cari Jenis Koleksi', 'umm-library-core'),
            'all_items'         => __('Semua Jenis Koleksi', 'umm-library-core'),
            'parent_item'       => __('Induk Jenis Koleksi', 'umm-library-core'),
            'parent_item_colon' => __('Induk Jenis Koleksi:', 'umm-library-core'),
            'edit_item'         => __('Edit Jenis Koleksi', 'umm-library-core'),
            'update_item'       => __('Perbarui Jenis Koleksi', 'umm-library-core'),
            'add_new_item'      => __('Tambah Jenis Koleksi Baru', 'umm-library-core'),
            'new_item_name'     => __('Nama Jenis Koleksi Baru', 'umm-library-core'),
            'menu_name'         => __('Jenis Koleksi', 'umm-library-core'),
        ];

        register_taxonomy(self::TAXONOMY, [self::POST_TYPE], [
            'hierarchical'      => true,
            'labels'            => $tax_labels,
            'show_ui'           => true,
            'show_admin_column' => true,
            'query_var'         => true,
            'rewrite'           => ['slug' => 'jenis-koleksi'],
            'show_in_rest'      => true,
            'rest_base'         => 'collection_types',
        ]);

        $cpt_labels = [
            'name'                  => __('Koleksi Perpustakaan', 'umm-library-core'),
            'singular_name'         => __('Koleksi Perpustakaan', 'umm-library-core'),
            'menu_name'             => __('Koleksi Perpustakaan', 'umm-library-core'),
            'name_admin_bar'        => __('Koleksi Perpustakaan', 'umm-library-core'),
            'add_new'               => __('Tambah Baru', 'umm-library-core'),
            'add_new_item'          => __('Tambah Koleksi Baru', 'umm-library-core'),
            'new_item'              => __('Koleksi Baru', 'umm-library-core'),
            'edit_item'             => __('Edit Koleksi', 'umm-library-core'),
            'view_item'             => __('Lihat Koleksi', 'umm-library-core'),
            'all_items'             => __('Semua Koleksi', 'umm-library-core'),
            'search_items'          => __('Cari Koleksi', 'umm-library-core'),
            'parent_item_colon'     => __('Induk Koleksi:', 'umm-library-core'),
            'not_found'             => __('Tidak ditemukan koleksi.', 'umm-library-core'),
            'not_found_in_trash'    => __('Tidak ada koleksi di tempat sampah.', 'umm-library-core'),
        ];

        register_post_type(self::POST_TYPE, [
            'labels'             => $cpt_labels,
            'public'             => true,
            'publicly_queryable' => true,
            'show_ui'            => true,
            'show_in_menu'       => true,
            'query_var'          => true,
            'rewrite'            => ['slug' => 'koleksi'],
            'capability_type'    => 'post',
            'has_archive'        => true,
            'hierarchical'       => false,
            'menu_position'      => 20,
            'menu_icon'          => 'dashicons-book-alt',
            'supports'           => ['title', 'editor', 'thumbnail', 'excerpt', 'custom-fields'],
            'show_in_rest'       => true,
            'rest_base'          => 'library_collections',
            'taxonomies'         => [self::TAXONOMY],
        ]);
    }

    public static function register_meta_fields() {
        $meta_fields = [
            '_umm_author' => [
                'type'              => 'string',
                'description'       => 'Penulis / Pengarang Koleksi',
                'sanitize_callback' => 'sanitize_text_field',
            ],
            '_umm_year' => [
                'type'              => 'integer',
                'description'       => 'Tahun Terbit Koleksi',
                'sanitize_callback' => 'absint',
            ],
            '_umm_call_number' => [
                'type'              => 'string',
                'description'       => 'Nomor Panggil (Call Number)',
                'sanitize_callback' => 'sanitize_text_field',
            ],
            '_umm_availability' => [
                'type'              => 'string',
                'description'       => 'Status Ketersediaan Koleksi',
                'sanitize_callback' => 'sanitize_text_field',
            ],
            '_umm_location' => [
                'type'              => 'string',
                'description'       => 'Lokasi Fisik Koleksi',
                'sanitize_callback' => 'sanitize_text_field',
            ],
            '_umm_link' => [
                'type'              => 'string',
                'description'       => 'Tautan Sumber / OPAC / Repository',
                'sanitize_callback' => 'esc_url_raw',
            ],
        ];

        foreach ($meta_fields as $meta_key => $config) {
            register_post_meta(self::POST_TYPE, $meta_key, [
                'show_in_rest'      => true,
                'single'            => true,
                'type'              => $config['type'],
                'description'       => $config['description'],
                'sanitize_callback' => $config['sanitize_callback'],
                'auth_callback'     => function() {
                    return current_user_can('edit_posts');
                },
            ]);
        }
    }

    public static function register_meta_boxes() {
        add_meta_box(
            'umm_collection_details',
            __('Detail Metadata Koleksi Perpustakaan', 'umm-library-core'),
            [__CLASS__, 'render_meta_box'],
            self::POST_TYPE,
            'normal',
            'high'
        );
    }

    public static function render_meta_box($post) {
        wp_nonce_field('umm_save_collection_meta', 'umm_collection_meta_nonce');

        $author       = get_post_meta($post->ID, '_umm_author', true);
        $year         = get_post_meta($post->ID, '_umm_year', true);
        $call_number  = get_post_meta($post->ID, '_umm_call_number', true);
        $availability = get_post_meta($post->ID, '_umm_availability', true);
        $location     = get_post_meta($post->ID, '_umm_location', true);
        $link         = get_post_meta($post->ID, '_umm_link', true);
        ?>
        <table class="form-table">
            <tbody>
                <tr>
                    <th scope="row"><label for="umm_author"><?php esc_html_e('Penulis / Pengarang', 'umm-library-core'); ?></label></th>
                    <td>
                        <input type="text" name="umm_author" id="umm_author" class="regular-text" value="<?php echo esc_attr($author); ?>" placeholder="Contoh: Prof. Dr. Sugiyono" />
                    </td>
                </tr>
                <tr>
                    <th scope="row"><label for="umm_year"><?php esc_html_e('Tahun Terbit', 'umm-library-core'); ?></label></th>
                    <td>
                        <input type="number" name="umm_year" id="umm_year" class="small-text" value="<?php echo esc_attr($year); ?>" min="1800" max="2100" placeholder="2024" />
                    </td>
                </tr>
                <tr>
                    <th scope="row"><label for="umm_call_number"><?php esc_html_e('Nomor Panggil (Call Number)', 'umm-library-core'); ?></label></th>
                    <td>
                        <input type="text" name="umm_call_number" id="umm_call_number" class="regular-text" value="<?php echo esc_attr($call_number); ?>" placeholder="Contoh: 001.42 SUG m" />
                    </td>
                </tr>
                <tr>
                    <th scope="row"><label for="umm_availability"><?php esc_html_e('Status Ketersediaan', 'umm-library-core'); ?></label></th>
                    <td>
                        <input type="text" name="umm_availability" id="umm_availability" class="regular-text" value="<?php echo esc_attr($availability); ?>" placeholder="Contoh: Tersedia (4 Eksemplar)" />
                    </td>
                </tr>
                <tr>
                    <th scope="row"><label for="umm_location"><?php esc_html_e('Lokasi Koleksi', 'umm-library-core'); ?></label></th>
                    <td>
                        <input type="text" name="umm_location" id="umm_location" class="regular-text" value="<?php echo esc_attr($location); ?>" placeholder="Contoh: Lantai 2 - Sirkulasi" />
                    </td>
                </tr>
                <tr>
                    <th scope="row"><label for="umm_link"><?php esc_html_e('Tautan (URL)', 'umm-library-core'); ?></label></th>
                    <td>
                        <input type="url" name="umm_link" id="umm_link" class="large-text" value="<?php echo esc_url($link); ?>" placeholder="https://opac.umm.ac.id/..." />
                    </td>
                </tr>
            </tbody>
        </table>
        <?php
    }

    public static function save_meta_box($post_id, $post) {
        if (!isset($_POST['umm_collection_meta_nonce']) || !wp_verify_nonce($_POST['umm_collection_meta_nonce'], 'umm_save_collection_meta')) {
            return;
        }

        if (defined('DOING_AUTOSAVE') && DOING_AUTOSAVE) {
            return;
        }

        if (!current_user_can('edit_post', $post_id)) {
            return;
        }

        $text_fields = [
            'umm_author'       => '_umm_author',
            '_umm_author'      => '_umm_author',
            'umm_call_number'  => '_umm_call_number',
            '_umm_call_number' => '_umm_call_number',
            'umm_availability' => '_umm_availability',
            '_umm_availability'=> '_umm_availability',
            'umm_location'     => '_umm_location',
            '_umm_location'    => '_umm_location',
        ];

        foreach ($text_fields as $field_key => $meta_key) {
            if (isset($_POST[$field_key])) {
                update_post_meta($post_id, $meta_key, sanitize_text_field($_POST[$field_key]));
            }
        }

        if (isset($_POST['umm_year']) || isset($_POST['_umm_year'])) {
            $year_input = isset($_POST['umm_year']) ? trim($_POST['umm_year']) : trim($_POST['_umm_year']);
            if ($year_input !== '') {
                update_post_meta($post_id, '_umm_year', absint($year_input));
            } else {
                delete_post_meta($post_id, '_umm_year');
            }
        }

        if (isset($_POST['umm_link']) || isset($_POST['_umm_link'])) {
            $link_input = isset($_POST['umm_link']) ? trim($_POST['umm_link']) : trim($_POST['_umm_link']);
            if ($link_input !== '') {
                update_post_meta($post_id, '_umm_link', esc_url_raw($link_input));
            } else {
                delete_post_meta($post_id, '_umm_link');
            }
        }
    }

    public static function filter_columns($columns) {
        $new_columns = [];
        foreach ($columns as $key => $title) {
            $new_columns[$key] = $title;
            if ($key === 'title') {
                $new_columns['author']      = __('Penulis', 'umm-library-core');
                $new_columns['call_number'] = __('No. Panggil', 'umm-library-core');
                $new_columns['year']        = __('Tahun', 'umm-library-core');
            }
        }
        return $new_columns;
    }

    public static function render_column($column, $post_id) {
        switch ($column) {
            case 'author':
                $val = get_post_meta($post_id, '_umm_author', true);
                echo esc_html($val ?: '-');
                break;
            case 'call_number':
                $val = get_post_meta($post_id, '_umm_call_number', true);
                echo esc_html($val ?: '-');
                break;
            case 'year':
                $val = get_post_meta($post_id, '_umm_year', true);
                echo esc_html($val ?: '-');
                break;
        }
    }

    public static function get_collection_count() {
        $counts = (array) wp_count_posts(self::POST_TYPE);
        return isset($counts['publish']) ? (int)$counts['publish'] : 0;
    }

    public static function maybe_seed() {
        if (self::get_collection_count() === 0) {
            self::seed();
        }
    }

    public static function seed($force = false) {
        if ($force) {
            $existing_posts = get_posts([
                'post_type'      => self::POST_TYPE,
                'post_status'    => 'any',
                'posts_per_page' => -1,
                'fields'         => 'ids',
            ]);
            foreach ($existing_posts as $pid) {
                wp_delete_post($pid, true);
            }
        }

        $default_terms = [
            'book'       => 'Buku',
            'repository' => 'Repository',
            'journal'    => 'Jurnal',
            'thesis'     => 'Tugas Akhir / Skripsi',
        ];

        foreach ($default_terms as $slug => $name) {
            if (!term_exists($slug, self::TAXONOMY)) {
                wp_insert_term($name, self::TAXONOMY, ['slug' => $slug]);
            }
        }

        $json_file = UMM_LIBRARY_CORE_DIR . 'assets/data/mock-library.json';
        if (!file_exists($json_file)) {
            return 0;
        }

        $items = json_decode(file_get_contents($json_file), true);
        if (!is_array($items) || empty($items)) {
            return 0;
        }

        $inserted = 0;
        foreach ($items as $item) {
            $post_title = sanitize_text_field($item['title'] ?? '');
            if (empty($post_title)) {
                continue;
            }

            $post_id = wp_insert_post([
                'post_title'   => $post_title,
                'post_content' => $post_title,
                'post_status'  => 'publish',
                'post_type'    => self::POST_TYPE,
            ]);

            if (is_wp_error($post_id) || !$post_id) {
                continue;
            }

            if (!empty($item['type'])) {
                wp_set_object_terms($post_id, sanitize_key($item['type']), self::TAXONOMY);
            }

            if (!empty($item['id'])) {
                update_post_meta($post_id, '_umm_legacy_id', sanitize_text_field($item['id']));
            }
            if (isset($item['author'])) {
                update_post_meta($post_id, '_umm_author', sanitize_text_field($item['author']));
            }
            if (isset($item['year'])) {
                update_post_meta($post_id, '_umm_year', absint($item['year']));
            }
            if (isset($item['call_number'])) {
                update_post_meta($post_id, '_umm_call_number', sanitize_text_field($item['call_number']));
            }
            if (isset($item['availability'])) {
                update_post_meta($post_id, '_umm_availability', sanitize_text_field($item['availability']));
            }
            if (isset($item['location'])) {
                update_post_meta($post_id, '_umm_location', sanitize_text_field($item['location']));
            }
            if (isset($item['link'])) {
                update_post_meta($post_id, '_umm_link', esc_url_raw($item['link']));
            }

            $inserted++;
        }

        return $inserted;
    }

    public static function cli_seed($args, $assoc_args) {
        $force = isset($assoc_args['force']);
        $count = self::seed($force);
        \WP_CLI::success(sprintf('Seeding selesai: %d item koleksi berhasil dimasukkan.', $count));
    }

    public static function activate() {
        self::register_post_type_and_taxonomy();
        self::register_meta_fields();
        self::maybe_seed();
        flush_rewrite_rules();
    }
}
