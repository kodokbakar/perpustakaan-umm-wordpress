<?php
if (!defined('ABSPATH')) {
    exit;
}

class UMM_Quick_Access_Widget extends \Elementor\Widget_Base {

    public function get_name() {
        return 'umm_quick_access';
    }

    public function get_title() {
        return __('UMM Quick Access Bar', 'umm-library-core');
    }

    public function get_icon() {
        return 'eicon-apps';
    }

    public function get_categories() {
        return ['general', 'umm-library-widgets'];
    }

    public function get_keywords() {
        return ['quick access', 'menu', 'shortcuts', 'opac', 'repository', 'umm'];
    }

    public function get_default_items() {
        return [
            [
                'title'    => 'OPAC',
                'subtitle' => 'Cari Koleksi',
                'icon'     => 'fa-solid fa-magnifying-glass',
                'link'     => '#',
            ],
            [
                'title'    => 'Repository',
                'subtitle' => 'Karya Ilmiah',
                'icon'     => 'fa-regular fa-file-lines',
                'link'     => '#',
            ],
            [
                'title'    => 'e-Thesis',
                'subtitle' => 'Tugas Akhir',
                'icon'     => 'fa-solid fa-graduation-cap',
                'link'     => '#',
            ],
            [
                'title'    => 'e-Resources',
                'subtitle' => 'Database',
                'icon'     => 'fa-solid fa-globe',
                'link'     => '#',
            ],
            [
                'title'    => 'AI Library',
                'subtitle' => 'Asisten AI',
                'icon'     => 'fa-solid fa-robot',
                'link'     => '#',
            ],
            [
                'title'    => 'Ask Librarian',
                'subtitle' => 'Tanya Pustakawan',
                'icon'     => 'fa-regular fa-comments',
                'link'     => '#',
            ],
            [
                'title'    => 'Booking Room',
                'subtitle' => 'Ruang Belajar',
                'icon'     => 'fa-regular fa-calendar-check',
                'link'     => '#',
            ],
            [
                'title'    => 'My Library',
                'subtitle' => 'Akun Saya',
                'icon'     => 'fa-regular fa-circle-user',
                'link'     => '#',
            ],
        ];
    }

    protected function register_controls() {
        $this->start_controls_section('section_items', [
            'label' => __('Item Akses Cepat', 'umm-library-core'),
            'tab'   => \Elementor\Controls_Manager::TAB_CONTENT,
        ]);

        $repeater = new \Elementor\Repeater();

        $repeater->add_control('title', [
            'label'   => __('Judul', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'Layanan',
        ]);

        $repeater->add_control('subtitle', [
            'label'   => __('Sub-judul', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'Akses',
        ]);

        $repeater->add_control('icon', [
            'label'   => __('Icon Class (Font Awesome)', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'fa-solid fa-link',
        ]);

        $repeater->add_control('link', [
            'label'   => __('Tautan URL', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => '#',
        ]);

        $this->add_control('items', [
            'label'       => __('Daftar Akses Cepat', 'umm-library-core'),
            'type'        => \Elementor\Controls_Manager::REPEATER,
            'fields'      => $repeater->get_controls(),
            'default'     => $this->get_default_items(),
            'title_field' => '{{{ title }}}',
        ]);

        $this->end_controls_section();
    }

    protected function render() {
        $settings = $this->get_settings_for_display();
        $items = (!empty($settings['items']) && is_array($settings['items'])) ? $settings['items'] : $this->get_default_items();
        ?>
        <!-- BEGIN: FloatingQuickAccess -->
        <div class="relative z-20 -mt-14 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8" data-purpose="quick-access-bar">
            <div class="bg-white rounded-2xl shadow-xl border border-gray-100 p-5 sm:p-7">
                <div class="grid grid-cols-4 md:grid-cols-8 gap-4 sm:gap-6 text-center divide-x-0 sm:divide-x divide-slate-100">
                    <?php foreach ($items as $item) : ?>
                        <a class="group flex flex-col items-center p-2 hover:-translate-y-1 transition-transform duration-200" href="<?php echo esc_url($item['link'] ?? '#'); ?>">
                            <div class="w-11 h-11 flex items-center justify-center text-brand-red mb-2 text-2xl group-hover:scale-110 transition-transform">
                                <i class="<?php echo esc_attr($item['icon'] ?? 'fa-solid fa-link'); ?>"></i>
                            </div>
                            <span class="text-xs font-bold text-slate-800"><?php echo esc_html($item['title'] ?? ''); ?></span>
                            <span class="text-[10px] text-slate-400 font-normal"><?php echo esc_html($item['subtitle'] ?? ''); ?></span>
                        </a>
                    <?php endforeach; ?>
                </div>
            </div>
        </div>
        <!-- END: FloatingQuickAccess -->
        <?php
    }
}
