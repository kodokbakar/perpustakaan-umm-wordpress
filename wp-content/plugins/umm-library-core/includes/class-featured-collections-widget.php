<?php
if (!defined('ABSPATH')) {
    exit;
}

class UMM_Featured_Collections_Widget extends \Elementor\Widget_Base {

    public function get_name() {
        return 'umm_featured_collections';
    }

    public function get_title() {
        return __('UMM Featured Collections', 'umm-library-core');
    }

    public function get_icon() {
        return 'eicon-image-box';
    }

    public function get_categories() {
        return ['general', 'umm-library-widgets'];
    }

    public function get_keywords() {
        return ['collections', 'koleksi', 'unggulan', 'books', 'perpustakaan', 'umm'];
    }

    public function get_default_collections() {
        $default_image = 'https://lh3.googleusercontent.com/aida-public/AB6AXuBP3GsXi8Lgc8DUwvUASsSE4HnYl6MDurcoKqii3bbpBopHylXPVgUR91nRNJfEYBglVDhHwqcVSHCTaAXpj7unev9f57On3lHQQYOGGt2_kK4ZJKR6wRm6JXw8vMfIYLkwm4xzFVeLwrldkzaKuf1LySaVQqdMCmiB9qU5wt6-lqpX83iIA3G5Ws4V3B4hv9cCpRpL2bQi-1PVhqkb3Q_6Q-94FiPN8ocHj5SqICq4rDoEUCV73EjdiQJ1NrwQdVz18zo';
        return [
            [
                'title'           => 'Koleksi Terbaru',
                'subtitle'        => 'New Arrival',
                'image_url'       => $default_image,
                'object_position' => '15% 15%',
                'link'            => home_url('/koleksi/'),
            ],
            [
                'title'           => 'Koleksi Terpopuler',
                'subtitle'        => 'Most Popular',
                'image_url'       => $default_image,
                'object_position' => '32% 15%',
                'link'            => home_url('/koleksi/'),
            ],
            [
                'title'           => 'Koleksi Terbanyak Dipinjam',
                'subtitle'        => 'Most Borrowed',
                'image_url'       => $default_image,
                'object_position' => '50% 15%',
                'link'            => home_url('/?s=&post_type=library_collection&collection_type=book'),
            ],
            [
                'title'           => 'Koleksi Digital',
                'subtitle'        => 'Digital Collection',
                'image_url'       => $default_image,
                'object_position' => '68% 15%',
                'link'            => home_url('/?s=&post_type=library_collection&collection_type=repository'),
            ],
            [
                'title'           => 'Koleksi Langka',
                'subtitle'        => 'Rare Collection',
                'image_url'       => $default_image,
                'object_position' => '85% 15%',
                'link'            => home_url('/?s=&post_type=library_collection'),
            ],
        ];
    }

    protected function register_controls() {
        $this->start_controls_section('section_header', [
            'label' => __('Header Bagian', 'umm-library-core'),
            'tab'   => \Elementor\Controls_Manager::TAB_CONTENT,
        ]);

        $this->add_control('title', [
            'label'   => __('Judul Bagian', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'Koleksi Unggulan',
        ]);

        $this->add_control('button_text', [
            'label'   => __('Teks Tombol Aksi', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'Lihat Semua',
        ]);

        $this->add_control('button_link', [
            'label'   => __('Tautan Tombol Aksi', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => home_url('/koleksi/'),
        ]);

        $this->end_controls_section();

        $this->start_controls_section('section_collections', [
            'label' => __('Daftar Koleksi', 'umm-library-core'),
            'tab'   => \Elementor\Controls_Manager::TAB_CONTENT,
        ]);

        $repeater = new \Elementor\Repeater();

        $repeater->add_control('title', [
            'label'   => __('Judul Koleksi', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'Koleksi Terbaru',
        ]);

        $repeater->add_control('subtitle', [
            'label'   => __('Sub-label / Badge', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'New Arrival',
        ]);

        $repeater->add_control('image_url', [
            'label'   => __('URL Gambar Cover', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'https://lh3.googleusercontent.com/aida-public/AB6AXuBP3GsXi8Lgc8DUwvUASsSE4HnYl6MDurcoKqii3bbpBopHylXPVgUR91nRNJfEYBglVDhHwqcVSHCTaAXpj7unev9f57On3lHQQYOGGt2_kK4ZJKR6wRm6JXw8vMfIYLkwm4xzFVeLwrldkzaKuf1LySaVQqdMCmiB9qU5wt6-lqpX83iIA3G5Ws4V3B4hv9cCpRpL2bQi-1PVhqkb3Q_6Q-94FiPN8ocHj5SqICq4rDoEUCV73EjdiQJ1NrwQdVz18zo',
        ]);

        $repeater->add_control('object_position', [
            'label'   => __('Posisi Objek Gambar (CSS object-position)', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'center',
        ]);

        $repeater->add_control('link', [
            'label'   => __('Tautan URL', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => '#',
        ]);

        $this->add_control('collections', [
            'label'       => __('Item Koleksi', 'umm-library-core'),
            'type'        => \Elementor\Controls_Manager::REPEATER,
            'fields'      => $repeater->get_controls(),
            'default'     => $this->get_default_collections(),
            'title_field' => '{{{ title }}}',
        ]);

        $this->end_controls_section();
    }

    protected function render() {
        $settings = $this->get_settings_for_display();
        $title = !empty($settings['title']) ? $settings['title'] : 'Koleksi Unggulan';
        $button_text = !empty($settings['button_text']) ? $settings['button_text'] : 'Lihat Semua';
        $button_link = (!empty($settings['button_link']) && $settings['button_link'] !== '#') ? $settings['button_link'] : home_url('/koleksi/');
        $collections = (!empty($settings['collections']) && is_array($settings['collections'])) ? $settings['collections'] : $this->get_default_collections();
        $fallback_card_links = [
            'Koleksi Terbaru'            => home_url('/koleksi/'),
            'Koleksi Terpopuler'          => home_url('/koleksi/'),
            'Koleksi Terbanyak Dipinjam'  => home_url('/?s=&post_type=library_collection&collection_type=book'),
            'Koleksi Digital'            => home_url('/?s=&post_type=library_collection&collection_type=repository'),
            'Koleksi Langka'             => home_url('/?s=&post_type=library_collection'),
        ];
        ?>
        <!-- BEGIN: FeaturedCollections -->
        <section class="py-12 bg-slate-50/60" data-purpose="featured-collections">
            <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                <!-- Section Title & Actions -->
                <div class="flex items-center justify-between mb-6">
                    <div>
                        <h2 class="text-xl sm:text-2xl font-bold text-slate-900 tracking-tight"><?php echo esc_html($title); ?></h2>
                    </div>
                    <div class="flex items-center space-x-3">
                        <a class="px-3.5 py-1.5 border border-brand-red/30 hover:border-brand-red text-brand-red text-xs font-semibold rounded-lg bg-white transition-colors" href="<?php echo esc_url($button_link); ?>">
                            <?php echo esc_html($button_text); ?>
                        </a>
                        <div class="flex items-center space-x-1">
                            <button aria-label="<?php esc_attr_e('Previous', 'umm-library-core'); ?>" class="w-7 h-7 flex items-center justify-center rounded-full bg-white border border-gray-200 text-gray-500 hover:text-brand-red hover:border-brand-red transition-colors text-xs" type="button">
                                <i class="fa-solid fa-chevron-left"></i>
                            </button>
                            <button aria-label="<?php esc_attr_e('Next', 'umm-library-core'); ?>" class="w-7 h-7 flex items-center justify-center rounded-full bg-white border border-gray-200 text-gray-500 hover:text-brand-red hover:border-brand-red transition-colors text-xs" type="button">
                                <i class="fa-solid fa-chevron-right"></i>
                            </button>
                        </div>
                    </div>
                </div>
                <!-- Collection Cards -->
                <div class="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-5 gap-4">
                    <?php foreach ($collections as $col) :
                        $col_title = $col['title'] ?? '';
                        $col_link = (!empty($col['link']) && $col['link'] !== '#') ? $col['link'] : ($fallback_card_links[$col_title] ?? home_url('/koleksi/'));
                    ?>
                        <a class="group bg-white rounded-xl overflow-hidden border border-slate-100 shadow-sm hover:shadow-md transition-all flex flex-col" href="<?php echo esc_url($col_link); ?>">
                            <div class="h-32 w-full overflow-hidden bg-slate-200">
                                <img alt="<?php echo esc_attr($col['title'] ?? ''); ?>" class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300" style="object-position: <?php echo esc_attr($col['object_position'] ?? 'center'); ?>;" src="<?php echo esc_url($col['image_url'] ?? ''); ?>">
                            </div>
                            <div class="p-3.5 flex items-center justify-between flex-1">
                                <div>
                                    <h4 class="text-xs font-bold text-slate-800"><?php echo esc_html($col['title'] ?? ''); ?></h4>
                                    <p class="text-[10px] text-slate-400"><?php echo esc_html($col['subtitle'] ?? ''); ?></p>
                                </div>
                                <i class="fa-solid fa-chevron-right text-[10px] text-brand-red/60 group-hover:translate-x-0.5 transition-transform"></i>
                            </div>
                        </a>
                    <?php endforeach; ?>
                </div>
            </div>
        </section>
        <!-- END: FeaturedCollections -->
        <?php
    }
}
