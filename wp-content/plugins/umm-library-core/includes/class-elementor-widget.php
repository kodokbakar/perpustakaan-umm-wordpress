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
        return ['search', 'library', 'umm', 'perpustakaan', 'katalog', 'opac', 'hero'];
    }

    protected function register_controls() {
        $this->start_controls_section('section_hero_content', [
            'label' => __('Konten Hero', 'umm-library-core'),
            'tab'   => \Elementor\Controls_Manager::TAB_CONTENT,
        ]);

        $this->add_control('hero_title', [
            'label'   => __('Judul Utama', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXTAREA,
            'default' => "Perpustakaan<br>Universitas Muhammadiyah Malang",
        ]);

        $this->add_control('hero_subtitle', [
            'label'   => __('Sub-judul', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => __('Supporting Learning, Research and Innovation', 'umm-library-core'),
        ]);

        $this->add_control('bg_image_url', [
            'label'   => __('URL Gambar Latar Belakang', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'https://lh3.googleusercontent.com/aida-public/AB6AXuBbDPyPSW6eGVq8y33RsDEKZCol9e79VI0Lie6RWn53cOonYyhM89bfaYXNfGmBKe98yywcuv3fF7HoJKOYpXW7MBeJa0XfEUIrCEySn2uUV0c8SFnNtgjAlw6vNx5oIYl5mSpEfkd5Vge8BFt95krhhzKnkfAm2yGj-iZnG5Qo99I8CWIgQ5XjQbbpdnIgGf70GhQYKNp_-vDYnafqv3vdSm0JYjs5jFazD-Y2OlEYdPcoMZzVp40eq8lwhuleh81TqGk',
        ]);

        $this->add_control('placeholder_text', [
            'label'   => __('Placeholder Input Pencarian', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => __('Cari buku, e-book, jurnal, repository, tesis, dan lainnya...', 'umm-library-core'),
        ]);

        $this->add_control('popular_keywords', [
            'label'       => __('Kata Kunci Populer (Pisahkan koma)', 'umm-library-core'),
            'type'        => \Elementor\Controls_Manager::TEXT,
            'default'     => 'Manajemen, Teknologi, Pendidikan, Kesehatan, Hukum',
            'description' => __('Daftar kata kunci pencarian populer yang dapat diklik.', 'umm-library-core'),
        ]);

        $this->end_controls_section();
    }

    protected function render() {
        $settings = $this->get_settings_for_display();
        $hero_title = !empty($settings['hero_title']) ? $settings['hero_title'] : "Perpustakaan<br>Universitas Muhammadiyah Malang";
        $hero_subtitle = !empty($settings['hero_subtitle']) ? $settings['hero_subtitle'] : __('Supporting Learning, Research and Innovation', 'umm-library-core');
        $bg_image_url = !empty($settings['bg_image_url']) ? $settings['bg_image_url'] : 'https://lh3.googleusercontent.com/aida-public/AB6AXuBbDPyPSW6eGVq8y33RsDEKZCol9e79VI0Lie6RWn53cOonYyhM89bfaYXNfGmBKe98yywcuv3fF7HoJKOYpXW7MBeJa0XfEUIrCEySn2uUV0c8SFnNtgjAlw6vNx5oIYl5mSpEfkd5Vge8BFt95krhhzKnkfAm2yGj-iZnG5Qo99I8CWIgQ5XjQbbpdnIgGf70GhQYKNp_-vDYnafqv3vdSm0JYjs5jFazD-Y2OlEYdPcoMZzVp40eq8lwhuleh81TqGk';
        $placeholder = !empty($settings['placeholder_text']) ? $settings['placeholder_text'] : __('Cari buku, e-book, jurnal, repository, tesis, dan lainnya...', 'umm-library-core');
        $popular_kw_raw = !empty($settings['popular_keywords']) ? $settings['popular_keywords'] : 'Manajemen, Teknologi, Pendidikan, Kesehatan, Hukum';
        $keywords = array_filter(array_map('trim', explode(',', $popular_kw_raw)));
        ?>
        <!-- BEGIN: HeroSection -->
        <section class="relative bg-brand-dark min-h-[460px] flex items-center overflow-hidden" data-purpose="hero-search">
            <!-- Background Library Image with Overlay -->
            <div class="absolute inset-0 z-0">
                <img alt="<?php esc_attr_e('Gedung Perpustakaan UMM', 'umm-library-core'); ?>" class="w-full h-full object-cover object-center" src="<?php echo esc_url($bg_image_url); ?>">
                <div class="absolute inset-0 hero-bg-overlay" style="background: linear-gradient(90deg, rgb(88, 4, 13) 0%, rgb(88, 4, 13) 45%, rgba(136, 8, 22, 0.95) 65%, rgba(20, 20, 20, 0.7) 100%);"></div>
            </div>

            <div class="relative z-10 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16 w-full pb-28">
                <div class="max-w-2xl text-white">
                    <h1 class="text-3xl sm:text-4xl lg:text-[42px] font-extrabold leading-tight tracking-tight">
                        <?php echo wp_kses_post($hero_title); ?>
                    </h1>
                    <p class="mt-3 text-sm sm:text-base text-gray-200 font-light">
                        <?php echo esc_html($hero_subtitle); ?>
                    </p>

                    <!-- Interactive Search Box -->
                    <div class="umm-search-box mt-8 relative max-w-xl">
                        <!-- Search Type Tabs -->
                        <div class="umm-search-tabs flex flex-wrap gap-2 mb-3">
                            <button type="button" class="umm-search-tab active px-3 py-1 rounded-full text-xs font-medium bg-white/20 text-white backdrop-blur-sm transition-all hover:bg-white/30" data-type="all"><?php esc_html_e('Semua Koleksi', 'umm-library-core'); ?></button>
                            <button type="button" class="umm-search-tab px-3 py-1 rounded-full text-xs font-medium bg-white/10 text-white/80 backdrop-blur-sm transition-all hover:bg-white/30 hover:text-white" data-type="book"><?php esc_html_e('Buku (OPAC)', 'umm-library-core'); ?></button>
                            <button type="button" class="umm-search-tab px-3 py-1 rounded-full text-xs font-medium bg-white/10 text-white/80 backdrop-blur-sm transition-all hover:bg-white/30 hover:text-white" data-type="repository"><?php esc_html_e('Repository', 'umm-library-core'); ?></button>
                            <button type="button" class="umm-search-tab px-3 py-1 rounded-full text-xs font-medium bg-white/10 text-white/80 backdrop-blur-sm transition-all hover:bg-white/30 hover:text-white" data-type="journal"><?php esc_html_e('E-Journal', 'umm-library-core'); ?></button>
                        </div>

                        <!-- Search Input Bar -->
                        <div class="relative flex items-center bg-white rounded-xl shadow-xl overflow-hidden p-1.5 focus-within:ring-2 focus-within:ring-brand-red">
                            <input class="umm-search-input w-full px-4 py-2.5 text-xs sm:text-sm text-slate-800 placeholder-slate-400 border-0 border-none outline-none focus:border-none focus:outline-none focus:ring-0 shadow-none focus:shadow-none bg-transparent" placeholder="<?php echo esc_attr($placeholder); ?>" type="text" aria-label="<?php esc_attr_e('Kata kunci pencarian', 'umm-library-core'); ?>">
                            <button class="umm-search-submit bg-brand-crimson hover:bg-brand-red text-white px-5 sm:px-6 py-2.5 rounded-lg text-xs sm:text-sm font-semibold flex items-center space-x-2 transition-all flex-shrink-0" type="button">
                                <i class="fa-solid fa-magnifying-glass text-xs"></i>
                                <span><?php esc_html_e('Cari', 'umm-library-core'); ?></span>
                            </button>
                        </div>

                        <!-- Live Search Results Dropdown -->
                        <div class="umm-search-results absolute left-0 right-0 top-full mt-2 bg-white rounded-xl shadow-2xl border border-slate-200 z-50 max-h-96 overflow-y-auto text-left text-slate-800 hidden" aria-live="polite"></div>

                        <!-- Popular Keywords -->
                        <?php if (!empty($keywords)) : ?>
                            <div class="mt-4 flex flex-wrap items-center gap-2 text-xs">
                                <span class="text-slate-300 font-light"><?php esc_html_e('Pencarian populer:', 'umm-library-core'); ?></span>
                                <?php foreach ($keywords as $kw) : ?>
                                    <a class="umm-keyword-pill px-2.5 py-1 rounded bg-white/10 hover:bg-white/20 text-white font-normal backdrop-blur-sm transition-colors cursor-pointer" href="#" data-keyword="<?php echo esc_attr($kw); ?>"><?php echo esc_html($kw); ?></a>
                                <?php endforeach; ?>
                            </div>
                        <?php endif; ?>
                    </div>
                </div>
            </div>
        </section>
        <!-- END: HeroSection -->
        <?php
    }
}
