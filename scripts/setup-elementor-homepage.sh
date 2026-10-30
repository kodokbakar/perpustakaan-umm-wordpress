#!/usr/bin/env bash
set -e

# Resolve script directory to repository/worktree root
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
cd "$ROOT_DIR"

echo "=== Menyiapkan Halaman Beranda Elementor Perpustakaan UMM ==="

# Pastikan container berjalan
docker compose up -d wordpress db

# Pastikan plugin Elementor & umm-library-core serta child theme aktif
docker compose run --rm wpcli wp theme activate hello-elementor-child || true
docker compose run --rm wpcli wp plugin activate elementor umm-library-core || true

# Eksekusi provisioning halaman Elementor melalui WP-CLI
docker compose run --rm wpcli wp eval '
$title = "Beranda Perpustakaan UMM";
$page = get_page_by_title($title);

if (!$page) {
    $page_id = wp_insert_post([
        "post_title"  => $title,
        "post_name"   => "beranda-perpustakaan-umm",
        "post_type"   => "page",
        "post_status" => "publish",
    ]);
    echo "Dibuat halaman baru dengan ID: $page_id\n";
} else {
    $page_id = $page->ID;
    wp_update_post([
        "ID"          => $page_id,
        "post_status" => "publish",
    ]);
    echo "Menggunakan halaman yang sudah ada dengan ID: $page_id\n";
}

$sections = [
    [
        "id"       => "sec_hero",
        "elType"   => "section",
        "settings" => (object)["layout" => "full_width"],
        "elements" => [
            [
                "id"       => "col_hero",
                "elType"   => "column",
                "settings" => (object)["_column_size" => 100],
                "elements" => [
                    [
                        "id"         => "wid_hero",
                        "elType"     => "widget",
                        "widgetType" => "umm_search_hero",
                        "settings"   => new stdClass(),
                    ]
                ]
            ]
        ]
    ],
    [
        "id"       => "sec_quick_access",
        "elType"   => "section",
        "settings" => (object)["layout" => "full_width"],
        "elements" => [
            [
                "id"       => "col_quick_access",
                "elType"   => "column",
                "settings" => (object)["_column_size" => 100],
                "elements" => [
                    [
                        "id"         => "wid_quick_access",
                        "elType"     => "widget",
                        "widgetType" => "umm_quick_access",
                        "settings"   => new stdClass(),
                    ]
                ]
            ]
        ]
    ],
    [
        "id"       => "sec_stats",
        "elType"   => "section",
        "settings" => (object)["layout" => "full_width"],
        "elements" => [
            [
                "id"       => "col_stats",
                "elType"   => "column",
                "settings" => (object)["_column_size" => 100],
                "elements" => [
                    [
                        "id"         => "wid_stats",
                        "elType"     => "widget",
                        "widgetType" => "umm_stats_strip",
                        "settings"   => new stdClass(),
                    ]
                ]
            ]
        ]
    ],
    [
        "id"       => "sec_services",
        "elType"   => "section",
        "settings" => (object)["layout" => "full_width"],
        "elements" => [
            [
                "id"       => "col_services",
                "elType"   => "column",
                "settings" => (object)["_column_size" => 100],
                "elements" => [
                    [
                        "id"         => "wid_services",
                        "elType"     => "widget",
                        "widgetType" => "umm_library_services",
                        "settings"   => new stdClass(),
                    ]
                ]
            ]
        ]
    ],
    [
        "id"       => "sec_collections",
        "elType"   => "section",
        "settings" => (object)["layout" => "full_width"],
        "elements" => [
            [
                "id"       => "col_collections",
                "elType"   => "column",
                "settings" => (object)["_column_size" => 100],
                "elements" => [
                    [
                        "id"         => "wid_collections",
                        "elType"     => "widget",
                        "widgetType" => "umm_featured_collections",
                        "settings"   => new stdClass(),
                    ]
                ]
            ]
        ]
    ],
    [
        "id"       => "sec_ai_research",
        "elType"   => "section",
        "settings" => (object)["layout" => "full_width"],
        "elements" => [
            [
                "id"       => "col_ai_research",
                "elType"   => "column",
                "settings" => (object)["_column_size" => 100],
                "elements" => [
                    [
                        "id"         => "wid_ai_research",
                        "elType"     => "widget",
                        "widgetType" => "umm_ai_research",
                        "settings"   => new stdClass(),
                    ]
                ]
            ]
        ]
    ],
    [
        "id"       => "sec_news_agenda",
        "elType"   => "section",
        "settings" => (object)["layout" => "full_width"],
        "elements" => [
            [
                "id"       => "col_news_agenda",
                "elType"   => "column",
                "settings" => (object)["_column_size" => 100],
                "elements" => [
                    [
                        "id"         => "wid_news_agenda",
                        "elType"     => "widget",
                        "widgetType" => "umm_news_agenda",
                        "settings"   => new stdClass(),
                    ]
                ]
            ]
        ]
    ],
];

update_post_meta($page_id, "_elementor_edit_mode", "builder");
update_post_meta($page_id, "_elementor_template_type", "wp-page");
update_post_meta($page_id, "_elementor_version", "4.3.5");
update_post_meta($page_id, "_wp_page_template", "elementor_header_footer");
update_post_meta($page_id, "_elementor_data", wp_slash(json_encode($sections)));

// Jadikan halaman ini sebagai front page WordPress
update_option("show_on_front", "page");
update_option("page_on_front", $page_id);

if (class_exists("\Elementor\Plugin")) {
    \Elementor\Plugin::$instance->files_manager->clear_cache();
}

echo "✓ Halaman Beranda (ID: $page_id) berhasil dikonfigurasi sebagai Front Page Elementor.\n";
echo "✓ Editor Visual Elementor dapat diakses di: http://localhost:48823/wp-admin/post.php?post=$page_id&action=elementor\n";
'

# Flush rewrite rules
docker compose run --rm wpcli wp rewrite flush --hard || true

echo "=== Verifikasi Homepage HTTP Status ==="
HTTP_CODE=$(python3 -c "import urllib.request; print(urllib.request.urlopen('http://localhost:48823/').getcode())")
if [ "$HTTP_CODE" = "200" ]; then
    echo "✓ Homepage berhasil merespons dengan HTTP 200."
else
    echo "✗ Homepage merespons dengan HTTP $HTTP_CODE"
    exit 1
fi

echo "=== Setup Elementor Homepage Selesai! ==="
