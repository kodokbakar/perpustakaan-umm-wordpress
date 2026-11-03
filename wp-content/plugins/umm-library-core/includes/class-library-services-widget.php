<?php
if (!defined('ABSPATH')) {
    exit;
}

class UMM_Library_Services_Widget extends \Elementor\Widget_Base {

    public function get_name() {
        return 'umm_library_services';
    }

    public function get_title() {
        return __('UMM Library Services', 'umm-library-core');
    }

    public function get_icon() {
        return 'eicon-gallery-grid';
    }

    public function get_categories() {
        return ['general', 'umm-library-widgets'];
    }

    public function get_keywords() {
        return ['services', 'layanan', 'perpustakaan', 'umm', 'peminjaman', 'turnitin'];
    }

    public function get_default_services() {
        return [
            [
                'title'       => 'Peminjaman',
                'description' => 'Pinjam koleksi cetak & digital',
                'icon'        => 'fa-solid fa-book-bookmark',
                'link'        => '#',
            ],
            [
                'title'       => 'Pengembalian',
                'description' => 'Kembalikan koleksi dengan mudah',
                'icon'        => 'fa-solid fa-rotate-left',
                'link'        => '#',
            ],
            [
                'title'       => 'Bebas Pustaka',
                'description' => 'Layanan bebas pustaka online',
                'icon'        => 'fa-regular fa-file-check',
                'link'        => '#',
            ],
            [
                'title'       => 'Turnitin',
                'description' => 'Pemeriksaan similarity',
                'icon'        => 'fa-regular fa-square-check',
                'link'        => '#',
            ],
            [
                'title'       => 'Literasi Informasi',
                'description' => 'Kelas & pelatihan literasi informasi',
                'icon'        => 'fa-solid fa-chalkboard-user',
                'link'        => '#',
            ],
            [
                'title'       => 'Research Support',
                'description' => 'Pendampingan penelitian',
                'icon'        => 'fa-solid fa-microscope',
                'link'        => '#',
            ],
            [
                'title'       => 'Konsultasi',
                'description' => 'Konsultasi dengan pustakawan',
                'icon'        => 'fa-regular fa-user',
                'link'        => '#',
            ],
            [
                'title'       => 'DOI & ORCID',
                'description' => 'Layanan DOI dan ORCID',
                'icon'        => 'fa-solid fa-fingerprint',
                'link'        => '#',
            ],
            [
                'title'       => 'Bibliometrik',
                'description' => 'Analisis sitasi dan bibliometrik',
                'icon'        => 'fa-solid fa-chart-line',
                'link'        => '#',
            ],
            [
                'title'       => 'Interlibrary Loan',
                'description' => 'Layanan peminjaman antarperpustakaan',
                'icon'        => 'fa-solid fa-book-journal-whills',
                'link'        => '#',
            ],
        ];
    }

    protected function register_controls() {
        $this->start_controls_section('section_header', [
            'label' => __('Header Layanan', 'umm-library-core'),
            'tab'   => \Elementor\Controls_Manager::TAB_CONTENT,
        ]);

        $this->add_control('title', [
            'label'   => __('Judul Bagian', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'Layanan Perpustakaan',
        ]);

        $this->add_control('subtitle', [
            'label'   => __('Sub-judul Bagian', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'Kami hadir untuk mendukung pembelajaran, penelitian, dan inovasi Anda',
        ]);

        $this->end_controls_section();

        $this->start_controls_section('section_services', [
            'label' => __('Daftar Layanan', 'umm-library-core'),
            'tab'   => \Elementor\Controls_Manager::TAB_CONTENT,
        ]);

        $repeater = new \Elementor\Repeater();

        $repeater->add_control('title', [
            'label'   => __('Nama Layanan', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'Layanan',
        ]);

        $repeater->add_control('description', [
            'label'   => __('Deskripsi Singkat', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'Keterangan layanan',
        ]);

        $repeater->add_control('icon', [
            'label'   => __('Icon Class (Font Awesome)', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'fa-solid fa-cube',
        ]);

        $repeater->add_control('link', [
            'label'   => __('Tautan URL', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => '#',
        ]);

        $this->add_control('services', [
            'label'       => __('Kartu Layanan', 'umm-library-core'),
            'type'        => \Elementor\Controls_Manager::REPEATER,
            'fields'      => $repeater->get_controls(),
            'default'     => $this->get_default_services(),
            'title_field' => '{{{ title }}}',
        ]);

        $this->end_controls_section();
    }

    protected function render() {
        $settings = $this->get_settings_for_display();
        $title = !empty($settings['title']) ? $settings['title'] : 'Layanan Perpustakaan';
        $subtitle = !empty($settings['subtitle']) ? $settings['subtitle'] : 'Kami hadir untuk mendukung pembelajaran, penelitian, dan inovasi Anda';
        $services = (!empty($settings['services']) && is_array($settings['services'])) ? $settings['services'] : $this->get_default_services();
        ?>
        <!-- BEGIN: LibraryServices -->
        <section id="layanan" class="py-14 bg-white" data-purpose="library-services">
            <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                <!-- Section Header -->
                <div class="text-center max-w-2xl mx-auto mb-10">
                    <h2 class="text-2xl sm:text-3xl font-extrabold text-brand-dark tracking-tight"><?php echo esc_html($title); ?></h2>
                    <p class="mt-2 text-xs sm:text-sm text-slate-500"><?php echo esc_html($subtitle); ?></p>
                </div>
                <!-- Services 10-Card Grid -->
                <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-5 gap-4">
                    <?php foreach ($services as $srv) : ?>
                        <a class="group border border-slate-100 rounded-xl p-4 bg-white shadow-sm hover:shadow-md transition-all flex flex-col justify-between" href="<?php echo esc_url($srv['link'] ?? '#'); ?>">
                            <div class="flex items-start space-x-3">
                                <div class="text-brand-red text-xl mt-1">
                                    <i class="<?php echo esc_attr($srv['icon'] ?? 'fa-solid fa-cube'); ?>"></i>
                                </div>
                                <div>
                                    <h3 class="text-xs font-bold text-slate-800"><?php echo esc_html($srv['title'] ?? ''); ?></h3>
                                    <p class="text-[11px] text-slate-500 mt-0.5 leading-snug"><?php echo esc_html($srv['description'] ?? ''); ?></p>
                                </div>
                            </div>
                            <div class="flex justify-end mt-3 text-slate-400 group-hover:text-brand-red group-hover:translate-x-1 transition-all">
                                <i class="fa-solid fa-arrow-right text-[11px]"></i>
                            </div>
                        </a>
                    <?php endforeach; ?>
                </div>
            </div>
        </section>
        <!-- END: LibraryServices -->
        <?php
    }
}
