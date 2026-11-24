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
        return [
            [
                'title'           => 'Koleksi Terbaru',
                'subtitle'        => 'New Arrival',
                'badge'           => 'NEW',
                'gradient'        => 'from-[#880816] to-[#ab1121]',
                'icon'            => 'fa-solid fa-book-open',
                'image_url'       => '',
                'object_position' => 'center',
                'link'            => home_url('/koleksi/'),
            ],
            [
                'title'           => 'Koleksi Terpopuler',
                'subtitle'        => 'Most Popular',
                'badge'           => 'POPULER',
                'gradient'        => 'from-[#1e40af] to-[#3b82f6]',
                'icon'            => 'fa-solid fa-fire',
                'image_url'       => '',
                'object_position' => 'center',
                'link'            => home_url('/koleksi/'),
            ],
            [
                'title'           => 'Koleksi Terbanyak Dipinjam',
                'subtitle'        => 'Most Borrowed',
                'badge'           => 'PINJAM',
                'gradient'        => 'from-[#065f46] to-[#10b981]',
                'icon'            => 'fa-solid fa-award',
                'image_url'       => '',
                'object_position' => 'center',
                'link'            => home_url('/?s=&post_type=library_collection&collection_type=book'),
            ],
            [
                'title'           => 'Koleksi Digital',
                'subtitle'        => 'Digital Collection',
                'badge'           => 'DIGITAL',
                'gradient'        => 'from-[#0f172a] to-[#1e293b]',
                'icon'            => 'fa-solid fa-laptop-file',
                'image_url'       => '',
                'object_position' => 'center',
                'link'            => home_url('/?s=&post_type=library_collection&collection_type=repository'),
            ],
            [
                'title'           => 'Koleksi Langka',
                'subtitle'        => 'Rare Collection',
                'badge'           => 'LANGKA',
                'gradient'        => 'from-[#78350f] to-[#b45309]',
                'icon'            => 'fa-solid fa-landmark',
                'image_url'       => '',
                'object_position' => 'center',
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
            'label'   => __('Sub-label / Keterangan', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'New Arrival',
        ]);

        $repeater->add_control('badge', [
            'label'   => __('Badge Overlay', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'NEW',
        ]);

        $repeater->add_control('gradient', [
            'label'   => __('Tailwind Gradient Classes', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'from-[#880816] to-[#ab1121]',
        ]);

        $repeater->add_control('icon', [
            'label'   => __('FontAwesome Icon Class', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'fa-solid fa-book-open',
        ]);

        $repeater->add_control('image_url', [
            'label'   => __('URL Gambar Cover (Opsional)', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => '',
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
        $defaults_map = [
            'Koleksi Terbaru' => [
                'badge'    => 'NEW',
                'gradient' => 'from-[#880816] to-[#ab1121]',
                'icon'     => 'fa-solid fa-book-open',
                'link'     => home_url('/koleksi/'),
            ],
            'Koleksi Terpopuler' => [
                'badge'    => 'POPULER',
                'gradient' => 'from-[#1e40af] to-[#3b82f6]',
                'icon'     => 'fa-solid fa-fire',
                'link'     => home_url('/koleksi/'),
            ],
            'Koleksi Terbanyak Dipinjam' => [
                'badge'    => 'PINJAM',
                'gradient' => 'from-[#065f46] to-[#10b981]',
                'icon'     => 'fa-solid fa-award',
                'link'     => home_url('/?s=&post_type=library_collection&collection_type=book'),
            ],
            'Koleksi Digital' => [
                'badge'    => 'DIGITAL',
                'gradient' => 'from-[#0f172a] to-[#1e293b]',
                'icon'     => 'fa-solid fa-laptop-file',
                'link'     => home_url('/?s=&post_type=library_collection&collection_type=repository'),
            ],
            'Koleksi Langka' => [
                'badge'    => 'LANGKA',
                'gradient' => 'from-[#78350f] to-[#b45309]',
                'icon'     => 'fa-solid fa-landmark',
                'link'     => home_url('/?s=&post_type=library_collection'),
            ],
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
                            <button aria-label="<?php esc_attr_e('Previous', 'umm-library-core'); ?>" class="fc-carousel-prev w-7 h-7 flex items-center justify-center rounded-full bg-white border border-gray-200 text-gray-500 hover:text-brand-red hover:border-brand-red transition-colors text-xs disabled:opacity-40 disabled:cursor-not-allowed" type="button">
                                <i class="fa-solid fa-chevron-left"></i>
                            </button>
                            <button aria-label="<?php esc_attr_e('Next', 'umm-library-core'); ?>" class="fc-carousel-next w-7 h-7 flex items-center justify-center rounded-full bg-white border border-gray-200 text-gray-500 hover:text-brand-red hover:border-brand-red transition-colors text-xs disabled:opacity-40 disabled:cursor-not-allowed" type="button">
                                <i class="fa-solid fa-chevron-right"></i>
                            </button>
                        </div>
                    </div>
                </div>
                <!-- Collection Track -->
                <div class="flex overflow-x-auto scroll-smooth snap-x snap-mandatory gap-4 pb-2 no-scrollbar" data-purpose="featured-collections-track">
                    <?php foreach ($collections as $col) :
                        $col_title = $col['title'] ?? '';
                        $col_subtitle = $col['subtitle'] ?? '';
                        $col_badge = !empty($col['badge']) ? $col['badge'] : ($defaults_map[$col_title]['badge'] ?? 'KOLEKSI');
                        $col_gradient = !empty($col['gradient']) ? $col['gradient'] : ($defaults_map[$col_title]['gradient'] ?? 'from-[#880816] to-[#ab1121]');
                        $col_icon = !empty($col['icon']) ? $col['icon'] : ($defaults_map[$col_title]['icon'] ?? 'fa-solid fa-book-open');
                        $col_link = (!empty($col['link']) && $col['link'] !== '#') ? $col['link'] : ($defaults_map[$col_title]['link'] ?? home_url('/koleksi/'));
                        $col_image = !empty($col['image_url']) ? trim($col['image_url']) : '';
                        if (strpos($col_image, 'googleusercontent.com') !== false) {
                            $col_image = '';
                        }
                    ?>
                        <a class="group flex-shrink-0 w-[240px] sm:w-[260px] lg:w-[calc((100%-4*1rem)/5)] snap-start bg-white rounded-xl overflow-hidden border border-slate-100 shadow-sm hover:shadow-md transition-all flex flex-col cursor-pointer" href="<?php echo esc_url($col_link); ?>">
                            <?php if (!empty($col_image)) : ?>
                                <div class="h-32 w-full overflow-hidden border-l-[3px] border-white/20 relative select-none bg-slate-100">
                                    <img alt="<?php echo esc_attr($col_title); ?>" class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300" style="object-position: <?php echo esc_attr($col['object_position'] ?? 'center'); ?>;" src="<?php echo esc_url($col_image); ?>">
                                    <?php if (!empty($col_badge)) : ?>
                                        <div class="absolute top-2.5 left-2.5">
                                            <span class="bg-black/45 backdrop-blur-sm text-[9px] font-bold text-white uppercase tracking-wider px-2 py-0.5 rounded"><?php echo esc_html($col_badge); ?></span>
                                        </div>
                                    <?php endif; ?>
                                </div>
                            <?php else : ?>
                                <div class="h-32 w-full overflow-hidden bg-gradient-to-br <?php echo esc_attr($col_gradient); ?> border-l-[3px] border-white/20 flex flex-col justify-between p-2.5 relative select-none">
                                    <div>
                                        <?php if (!empty($col_badge)) : ?>
                                            <span class="bg-black/45 backdrop-blur-sm text-[9px] font-bold text-white uppercase tracking-wider px-2 py-0.5 rounded"><?php echo esc_html($col_badge); ?></span>
                                        <?php endif; ?>
                                    </div>
                                    <i class="<?php echo esc_attr($col_icon); ?> absolute -right-2 -bottom-2 text-5xl text-white/15 pointer-events-none group-hover:scale-110 group-hover:text-white/20 transition-all duration-300"></i>
                                </div>
                            <?php endif; ?>
                            <div class="p-3.5 flex items-center justify-between flex-1">
                                <div>
                                    <h4 class="text-xs font-bold text-slate-800"><?php echo esc_html($col_title); ?></h4>
                                    <p class="text-[10px] text-slate-400"><?php echo esc_html($col_subtitle); ?></p>
                                </div>
                                <i class="fa-solid fa-chevron-right text-[10px] text-brand-red group-hover:translate-x-1 transition-transform"></i>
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
