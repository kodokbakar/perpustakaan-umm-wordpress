<?php
if (!defined('ABSPATH')) {
    exit;
}

class UMM_News_Agenda_Widget extends \Elementor\Widget_Base {

    public function get_name() {
        return 'umm_news_agenda';
    }

    public function get_title() {
        return __('UMM News & Agenda', 'umm-library-core');
    }

    public function get_icon() {
        return 'eicon-post-list';
    }

    public function get_categories() {
        return ['general', 'umm-library-widgets'];
    }

    public function get_keywords() {
        return ['news', 'agenda', 'berita', 'kegiatan', 'event', 'perpustakaan', 'umm'];
    }

    public function get_default_agenda_items() {
        return [
            [
                'day'      => '25',
                'month'    => 'MEI',
                'title'    => 'Workshop AI untuk Penelitian',
                'time'     => '09.00 - 12.00 WIB',
                'location' => 'Ruang Training Perpustakaan',
                'link'     => home_url('/bimbingan-teknis-pemanfaatan-ai-riset/'),
            ],
            [
                'day'      => '27',
                'month'    => 'MEI',
                'title'    => 'Kelas Literasi Informasi',
                'time'     => '09.00 - 11.00 WIB',
                'location' => 'Ruang Literasi Informasi',
                'link'     => home_url('/kelas-literasi-informasi-zotero/'),
            ],
            [
                'day'      => '30',
                'month'    => 'MEI',
                'title'    => 'Pelatihan Zotero',
                'time'     => '13.00 - 15.00 WIB',
                'location' => 'Ruang Komputer Perpustakaan',
                'link'     => home_url('/kelas-literasi-informasi-zotero/'),
            ],
        ];
    }

    protected function register_controls() {
        $this->start_controls_section('section_news', [
            'label' => __('Pengaturan Berita', 'umm-library-core'),
            'tab'   => \Elementor\Controls_Manager::TAB_CONTENT,
        ]);

        $this->add_control('news_title', [
            'label'   => __('Judul Bagian Berita', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'Berita Terbaru',
        ]);

        $this->add_control('news_btn_text', [
            'label'   => __('Teks Tombol Berita', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'Lihat Semua',
        ]);

        $this->add_control('news_btn_link', [
            'label'   => __('Tautan Tombol Berita', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => home_url('/berita/'),
        ]);

        $this->end_controls_section();

        $this->start_controls_section('section_agenda', [
            'label' => __('Pengaturan Agenda', 'umm-library-core'),
            'tab'   => \Elementor\Controls_Manager::TAB_CONTENT,
        ]);

        $this->add_control('agenda_title', [
            'label'   => __('Judul Bagian Agenda', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'Agenda Mendatang',
        ]);

        $this->add_control('agenda_btn_text', [
            'label'   => __('Teks Tombol Agenda', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'Lihat Semua',
        ]);

        $this->add_control('agenda_btn_link', [
            'label'   => __('Tautan Tombol Agenda', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => home_url('/berita/?kategori=agenda'),
        ]);

        $repeater = new \Elementor\Repeater();

        $repeater->add_control('day', [
            'label'   => __('Tanggal (Angka)', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => '25',
        ]);

        $repeater->add_control('month', [
            'label'   => __('Bulan (Singkatan)', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'MEI',
        ]);

        $repeater->add_control('title', [
            'label'   => __('Judul Kegiatan', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'Workshop Perpustakaan',
        ]);

        $repeater->add_control('time', [
            'label'   => __('Waktu Pelaksanaan', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => '09.00 - 12.00 WIB',
        ]);

        $repeater->add_control('location', [
            'label'   => __('Lokasi Pelaksanaan', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'Ruang Training Perpustakaan',
        ]);

        $repeater->add_control('link', [
            'label'   => __('Tautan URL Agenda', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => '#',
        ]);

        $this->add_control('agenda_items', [
            'label'       => __('Daftar Agenda', 'umm-library-core'),
            'type'        => \Elementor\Controls_Manager::REPEATER,
            'fields'      => $repeater->get_controls(),
            'default'     => $this->get_default_agenda_items(),
            'title_field' => '{{{ day }}} {{{ month }}} - {{{ title }}}',
        ]);

        $this->end_controls_section();
    }

    protected function render() {
        $settings = $this->get_settings_for_display();
        $news_title = !empty($settings['news_title']) ? $settings['news_title'] : 'Berita Terbaru';
        $news_btn_text = !empty($settings['news_btn_text']) ? $settings['news_btn_text'] : 'Lihat Semua';
        $news_btn_link = (!empty($settings['news_btn_link']) && $settings['news_btn_link'] !== '#')
            ? $settings['news_btn_link']
            : home_url('/berita/');

        $agenda_title = !empty($settings['agenda_title']) ? $settings['agenda_title'] : 'Agenda Mendatang';
        $agenda_btn_text = !empty($settings['agenda_btn_text']) ? $settings['agenda_btn_text'] : 'Lihat Semua';
        $agenda_btn_link = (!empty($settings['agenda_btn_link']) && $settings['agenda_btn_link'] !== '#')
            ? $settings['agenda_btn_link']
            : home_url('/berita/?kategori=agenda');
        $agenda_items = (!empty($settings['agenda_items']) && is_array($settings['agenda_items'])) ? $settings['agenda_items'] : $this->get_default_agenda_items();

        $default_news_image = function_exists('umm_get_post_thumbnail_url')
            ? umm_get_post_thumbnail_url(null, 'medium')
            : (get_stylesheet_directory_uri() . '/assets/images/news-placeholder.svg');

        $fallback_news = [
            [
                'title'    => 'Workshop Mendeley untuk Penulisan Karya Ilmiah',
                'category' => 'WORKSHOP',
                'date'     => '20 Mei 2024',
                'pos'      => '10% 75%',
                'link'     => '#',
            ],
            [
                'title'    => 'Perpanjangan Akses Database ProQuest & EBSCO',
                'category' => 'PENGUMUMAN',
                'date'     => '18 Mei 2024',
                'pos'      => '25% 75%',
                'link'     => '#',
            ],
            [
                'title'    => 'Literasi Informasi untuk Mahasiswa Baru 2024',
                'category' => 'KEGIATAN',
                'date'     => '15 Mei 2024',
                'pos'      => '42% 75%',
                'link'     => '#',
            ],
            [
                'title'    => 'Webinar Strategi Publikasi di Jurnal Bereputasi',
                'category' => 'WEBINAR',
                'date'     => '10 Mei 2024',
                'pos'      => '55% 75%',
                'link'     => '#',
            ],
        ];

        // Query published WordPress posts if any
        $wp_posts = get_posts([
            'numberposts' => 4,
            'post_status' => 'publish',
        ]);
        ?>
        <!-- BEGIN: NewsAndAgenda -->
        <section id="berita" class="py-12 bg-slate-50/60" data-purpose="news-and-agenda">
            <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                <div class="grid grid-cols-1 lg:grid-cols-12 gap-8">
                    <!-- Left: Berita Terbaru (8 cols) -->
                    <div class="lg:col-span-8">
                        <div class="flex items-center justify-between mb-6">
                            <h2 class="text-xl font-bold text-slate-900 tracking-tight"><?php echo esc_html($news_title); ?></h2>
                            <a class="px-3 py-1 border border-brand-red/30 hover:border-brand-red text-brand-red text-xs font-semibold rounded-lg bg-white transition-colors" href="<?php echo esc_url($news_btn_link); ?>">
                                <?php echo esc_html($news_btn_text); ?>
                            </a>
                        </div>
                        <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-4 gap-4">
                            <?php
                            if (!empty($wp_posts) && count($wp_posts) >= 4) :
                                foreach ($wp_posts as $post_item) :
                                    $cats = get_the_category($post_item->ID);
                                    $cat_name = !empty($cats) ? $cats[0]->name : 'BERITA';
                                    $post_thumb = function_exists('umm_get_post_thumbnail_url')
                                        ? umm_get_post_thumbnail_url($post_item->ID, 'medium')
                                        : (get_the_post_thumbnail_url($post_item->ID, 'medium') ?: $default_news_image);
                                    $post_permalink = get_permalink($post_item);
                            ?>
                                    <article class="bg-white rounded-xl border border-slate-100 overflow-hidden shadow-sm hover:shadow-md transition-all flex flex-col">
                                        <div class="h-28 w-full bg-slate-200 overflow-hidden relative">
                                            <a href="<?php echo esc_url($post_permalink); ?>" class="block w-full h-full">
                                                <img alt="<?php echo esc_attr(get_the_title($post_item)); ?>" class="w-full h-full object-cover hover:scale-105 transition-transform duration-300" src="<?php echo esc_url($post_thumb); ?>">
                                            </a>
                                        </div>
                                        <div class="p-3 flex flex-col justify-between flex-1">
                                            <div>
                                                <span class="inline-block bg-brand-crimson text-[9px] font-bold text-white px-1.5 py-0.5 rounded uppercase"><?php echo esc_html($cat_name); ?></span>
                                                <h4 class="text-xs font-bold text-slate-800 mt-1.5 line-clamp-2 leading-snug">
                                                    <a href="<?php echo esc_url($post_permalink); ?>" class="hover:text-brand-red transition-colors"><?php echo esc_html(get_the_title($post_item)); ?></a>
                                                </h4>
                                            </div>
                                            <span class="text-[10px] text-slate-400 mt-3 font-normal"><?php echo esc_html(get_the_date('j F Y', $post_item)); ?></span>
                                        </div>
                                    </article>
                            <?php
                                endforeach;
                            else :
                                foreach ($fallback_news as $fn) :
                            ?>
                                    <article class="bg-white rounded-xl border border-slate-100 overflow-hidden shadow-sm hover:shadow-md transition-all flex flex-col">
                                        <div class="h-28 w-full bg-slate-200 overflow-hidden">
                                            <img alt="<?php echo esc_attr($fn['title']); ?>" class="w-full h-full object-cover" style="object-position: <?php echo esc_attr($fn['pos']); ?>;" src="<?php echo esc_url($default_news_image); ?>">
                                        </div>
                                        <div class="p-3 flex flex-col justify-between flex-1">
                                            <div>
                                                <span class="inline-block bg-brand-crimson text-[9px] font-bold text-white px-1.5 py-0.5 rounded"><?php echo esc_html($fn['category']); ?></span>
                                                <h4 class="text-xs font-bold text-slate-800 mt-1.5 line-clamp-2 leading-snug">
                                                    <a href="<?php echo esc_url($fn['link']); ?>" class="hover:text-brand-red transition-colors"><?php echo esc_html($fn['title']); ?></a>
                                                </h4>
                                            </div>
                                            <span class="text-[10px] text-slate-400 mt-3 font-normal"><?php echo esc_html($fn['date']); ?></span>
                                        </div>
                                    </article>
                            <?php
                                endforeach;
                            endif;
                            ?>
                        </div>
                    </div>

                    <!-- Right: Agenda Mendatang (4 cols) -->
                    <div class="lg:col-span-4">
                        <div class="flex items-center justify-between mb-6">
                            <h2 class="text-xl font-bold text-slate-900 tracking-tight"><?php echo esc_html($agenda_title); ?></h2>
                            <a class="px-3 py-1 border border-brand-red/30 hover:border-brand-red text-brand-red text-xs font-semibold rounded-lg bg-white transition-colors" href="<?php echo esc_url($agenda_btn_link); ?>">
                                <?php echo esc_html($agenda_btn_text); ?>
                            </a>
                        </div>
                        <div class="space-y-3">
                            <?php
                            foreach ($agenda_items as $ag) :
                                $ag_link = (!empty($ag['link']) && $ag['link'] !== '#') ? $ag['link'] : '';
                                if (empty($ag_link)) {
                                    $item_title = $ag['title'] ?? '';
                                    if (stripos($item_title, 'AI') !== false) {
                                        $ag_post = get_page_by_path('bimbingan-teknis-pemanfaatan-ai-riset', OBJECT, 'post');
                                        $ag_link = $ag_post ? get_permalink($ag_post) : home_url('/berita/?kategori=agenda');
                                    } elseif (stripos($item_title, 'Zotero') !== false || stripos($item_title, 'Literasi') !== false) {
                                        $ag_post = get_page_by_path('kelas-literasi-informasi-zotero', OBJECT, 'post');
                                        $ag_link = $ag_post ? get_permalink($ag_post) : home_url('/berita/?kategori=agenda');
                                    } else {
                                        $ag_link = home_url('/berita/?kategori=agenda');
                                    }
                                }
                            ?>
                                <a class="block bg-white border border-slate-100 rounded-xl p-3.5 shadow-sm hover:shadow-md transition-all group" href="<?php echo esc_url($ag_link); ?>">
                                    <div class="flex items-center space-x-4">
                                        <div class="text-center min-w-[50px] border-r border-slate-100 pr-3">
                                            <span class="block text-xl font-black text-brand-red leading-tight"><?php echo esc_html($ag['day'] ?? '01'); ?></span>
                                            <span class="block text-[10px] font-bold text-slate-500 uppercase"><?php echo esc_html($ag['month'] ?? 'JAN'); ?></span>
                                        </div>
                                        <div class="flex-1">
                                            <h4 class="text-xs font-bold text-slate-800 leading-snug group-hover:text-brand-red transition-colors"><?php echo esc_html($ag['title'] ?? ''); ?></h4>
                                            <div class="text-[10px] text-slate-500 mt-1 flex flex-col space-y-0.5">
                                                <span><i class="fa-regular fa-clock mr-1 text-slate-400"></i><?php echo esc_html($ag['time'] ?? ''); ?></span>
                                                <span><i class="fa-solid fa-location-dot mr-1 text-slate-400"></i><?php echo esc_html($ag['location'] ?? ''); ?></span>
                                            </div>
                                        </div>
                                    </div>
                                </a>
                            <?php endforeach; ?>
                        </div>
                    </div>
                </div>
            </div>
        </section>
        <!-- END: NewsAndAgenda -->
        <?php
    }
}
