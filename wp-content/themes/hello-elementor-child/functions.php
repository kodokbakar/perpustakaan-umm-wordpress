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
