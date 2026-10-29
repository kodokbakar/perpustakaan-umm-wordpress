<?php
if (!defined('ABSPATH')) {
    exit;
}

add_action('wp_enqueue_scripts', function() {
    wp_enqueue_style('hello-elementor-parent-style', get_template_directory_uri() . '/style.css');
    wp_enqueue_style('umm-tokens-style', get_stylesheet_directory_uri() . '/assets/css/umm-tokens.css', [], '1.0.0');
    wp_enqueue_style('hello-elementor-child-style', get_stylesheet_uri(), ['hello-elementor-parent-style'], '1.0.0');
});
