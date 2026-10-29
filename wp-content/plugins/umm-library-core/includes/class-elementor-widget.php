<?php
if (!defined('ABSPATH')) {
    exit;
}

class UMM_Search_Hero_Widget extends \Elementor\Widget_Base {

    public function get_name() {
        return 'umm_search_hero';
    }

    public function get_title() {
        return __('UMM Search Hero', 'umm-library-core');
    }

    public function get_icon() {
        return 'eicon-search-bold';
    }

    public function get_categories() {
        return ['general', 'umm-library-widgets'];
    }

    public function get_keywords() {
        return ['search', 'library', 'umm', 'perpustakaan', 'katalog', 'opac'];
    }

    protected function register_controls() {
        $this->start_controls_section('content_section', [
            'label' => __('Pengaturan Pencarian', 'umm-library-core'),
            'tab'   => \Elementor\Controls_Manager::TAB_CONTENT,
        ]);

        $this->add_control('placeholder_text', [
            'label'   => __('Placeholder Input', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => __('Cari buku, repositori skripsi, e-journal UMM...', 'umm-library-core'),
        ]);

        $this->end_controls_section();
    }

    protected function render() {
        $settings = $this->get_settings_for_display();
        $placeholder = !empty($settings['placeholder_text']) ? $settings['placeholder_text'] : __('Cari buku, repositori skripsi, e-journal UMM...', 'umm-library-core');
        ?>
        <div class="umm-search-box">
            <div class="umm-search-tabs">
                <button type="button" class="umm-search-tab active" data-type="all"><?php esc_html_e('Semua Koleksi', 'umm-library-core'); ?></button>
                <button type="button" class="umm-search-tab" data-type="book"><?php esc_html_e('Buku (OPAC)', 'umm-library-core'); ?></button>
                <button type="button" class="umm-search-tab" data-type="repository"><?php esc_html_e('Repository', 'umm-library-core'); ?></button>
                <button type="button" class="umm-search-tab" data-type="journal"><?php esc_html_e('E-Journal', 'umm-library-core'); ?></button>
            </div>
            <div class="umm-search-input-wrap">
                <input type="text" class="umm-search-input" placeholder="<?php echo esc_attr($placeholder); ?>" aria-label="<?php esc_attr_e('Kata kunci pencarian', 'umm-library-core'); ?>">
                <button type="button" class="umm-search-submit"><?php esc_html_e('Cari', 'umm-library-core'); ?></button>
            </div>
            <div class="umm-search-results" aria-live="polite"></div>
        </div>
        <?php
    }
}
