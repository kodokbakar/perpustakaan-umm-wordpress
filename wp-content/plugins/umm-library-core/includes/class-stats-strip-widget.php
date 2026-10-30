<?php
if (!defined('ABSPATH')) {
    exit;
}

class UMM_Stats_Strip_Widget extends \Elementor\Widget_Base {

    public function get_name() {
        return 'umm_stats_strip';
    }

    public function get_title() {
        return __('UMM Stats Strip', 'umm-library-core');
    }

    public function get_icon() {
        return 'eicon-counter';
    }

    public function get_categories() {
        return ['general', 'umm-library-widgets'];
    }

    public function get_keywords() {
        return ['stats', 'statistics', 'counter', 'library', 'umm'];
    }

    public function get_default_stats() {
        return [
            [
                'value' => '200.000+',
                'label' => 'Judul Koleksi',
                'icon'  => 'fa-solid fa-book-open',
            ],
            [
                'value' => '5.000+',
                'label' => 'e-Book',
                'icon'  => 'fa-regular fa-newspaper',
            ],
            [
                'value' => '70+',
                'label' => 'Database',
                'icon'  => 'fa-solid fa-server',
            ],
            [
                'value' => '25.000+',
                'label' => 'Tugas Akhir',
                'icon'  => 'fa-solid fa-graduation-cap',
            ],
            [
                'value' => '120.000+',
                'label' => 'Pengunjung / Tahun',
                'icon'  => 'fa-solid fa-users',
            ],
            [
                'value' => '98%',
                'label' => 'Kepuasan Pengguna',
                'icon'  => 'fa-regular fa-thumbs-up',
            ],
        ];
    }

    protected function register_controls() {
        $this->start_controls_section('section_stats', [
            'label' => __('Statistik Kunci', 'umm-library-core'),
            'tab'   => \Elementor\Controls_Manager::TAB_CONTENT,
        ]);

        $repeater = new \Elementor\Repeater();

        $repeater->add_control('value', [
            'label'   => __('Nilai / Angka', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => '100+',
        ]);

        $repeater->add_control('label', [
            'label'   => __('Label Statistik', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'Koleksi',
        ]);

        $repeater->add_control('icon', [
            'label'   => __('Icon Class (Font Awesome)', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'fa-solid fa-chart-simple',
        ]);

        $this->add_control('stats', [
            'label'       => __('Daftar Statistik', 'umm-library-core'),
            'type'        => \Elementor\Controls_Manager::REPEATER,
            'fields'      => $repeater->get_controls(),
            'default'     => $this->get_default_stats(),
            'title_field' => '{{{ value }}} - {{{ label }}}',
        ]);

        $this->end_controls_section();
    }

    protected function render() {
        $settings = $this->get_settings_for_display();
        $stats = (!empty($settings['stats']) && is_array($settings['stats'])) ? $settings['stats'] : $this->get_default_stats();
        ?>
        <!-- BEGIN: StatsStrip -->
        <section class="mt-14 bg-brand-crimson py-6 text-white" data-purpose="key-statistics">
            <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                <div class="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-6 sm:gap-4 text-center divide-x-0 sm:divide-x divide-white/10">
                    <?php foreach ($stats as $st) : ?>
                        <div class="flex flex-col items-center">
                            <div class="flex items-center space-x-2">
                                <i class="<?php echo esc_attr($st['icon'] ?? 'fa-solid fa-chart-simple'); ?> text-xl opacity-90"></i>
                                <span class="text-lg sm:text-xl font-bold tracking-tight"><?php echo esc_html($st['value'] ?? ''); ?></span>
                            </div>
                            <span class="text-[11px] text-red-200 mt-1 font-light"><?php echo esc_html($st['label'] ?? ''); ?></span>
                        </div>
                    <?php endforeach; ?>
                </div>
            </div>
        </section>
        <!-- END: StatsStrip -->
        <?php
    }
}
