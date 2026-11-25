<?php
if (!defined('ABSPATH')) {
    exit;
}

class UMM_AI_Research_Widget extends \Elementor\Widget_Base {

    public function get_name() {
        return 'umm_ai_research';
    }

    public function get_title() {
        return __('UMM AI & Research Hub', 'umm-library-core');
    }

    public function get_icon() {
        return 'eicon-code';
    }

    public function get_categories() {
        return ['general', 'umm-library-widgets'];
    }

    public function get_keywords() {
        return ['ai', 'research', 'support', 'scopus', 'sinta', 'mendeley', 'umm'];
    }

    protected function register_controls() {
        $this->start_controls_section('section_ai', [
            'label' => __('AI Library', 'umm-library-core'),
            'tab'   => \Elementor\Controls_Manager::TAB_CONTENT,
        ]);

        $this->add_control('ai_title', [
            'label'   => __('Judul AI Library', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'AI Library',
        ]);

        $this->add_control('ai_badge', [
            'label'   => __('Badge Label', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'BARU',
        ]);

        $this->add_control('ai_desc', [
            'label'   => __('Deskripsi Singkat', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'Asisten AI Perpustakaan UMM siap membantu Anda',
        ]);

        $this->add_control('ai_btn_text', [
            'label'   => __('Teks Tombol Chat', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'Chat dengan AI',
        ]);

        $this->add_control('ai_btn_link', [
            'label'   => __('Tautan Tombol Chat', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => home_url('/ai-library/'),
        ]);

        $this->end_controls_section();

        $this->start_controls_section('section_research', [
            'label' => __('Research Support', 'umm-library-core'),
            'tab'   => \Elementor\Controls_Manager::TAB_CONTENT,
        ]);

        $this->add_control('research_title', [
            'label'   => __('Judul Research Support', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'Research Support',
        ]);

        $this->add_control('research_desc', [
            'label'   => __('Deskripsi Singkat', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'Dukungan lengkap untuk penelitian dan publikasi Anda',
        ]);

        $this->add_control('research_link_text', [
            'label'   => __('Teks Tautan Panduan', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => 'Jelajahi Panduan Riset',
        ]);

        $this->add_control('research_link_url', [
            'label'   => __('Tautan URL Panduan', 'umm-library-core'),
            'type'    => \Elementor\Controls_Manager::TEXT,
            'default' => home_url('/research-support/'),
        ]);

        $this->end_controls_section();
    }

    protected function render() {
        $settings = $this->get_settings_for_display();
        $ai_title = !empty($settings['ai_title']) ? $settings['ai_title'] : 'AI Library';
        $ai_badge = !empty($settings['ai_badge']) ? $settings['ai_badge'] : 'BARU';
        $ai_desc = !empty($settings['ai_desc']) ? $settings['ai_desc'] : 'Asisten AI Perpustakaan UMM siap membantu Anda';
        $ai_btn_text = !empty($settings['ai_btn_text']) ? $settings['ai_btn_text'] : 'Chat dengan AI';
        $ai_btn_link = (!empty($settings['ai_btn_link']) && trim($settings['ai_btn_link']) !== '#')
            ? $settings['ai_btn_link']
            : home_url('/ai-library/');

        $res_title = !empty($settings['research_title']) ? $settings['research_title'] : 'Research Support';
        $res_desc = !empty($settings['research_desc']) ? $settings['research_desc'] : 'Dukungan lengkap untuk penelitian dan publikasi Anda';
        $res_link_text = !empty($settings['research_link_text']) ? $settings['research_link_text'] : 'Jelajahi Panduan Riset';
        $res_link_url = (!empty($settings['research_link_url']) && trim($settings['research_link_url']) !== '#')
            ? $settings['research_link_url']
            : home_url('/research-support/');
        ?>
        <!-- BEGIN: AIAndResearchHub -->
        <section id="research-support" class="py-12 bg-white" data-purpose="ai-and-research-support">
            <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                <div class="grid grid-cols-1 lg:grid-cols-2 gap-8 items-stretch">
                    <!-- Left: AI Library Card -->
                    <div id="ai-library" class="bg-[#fef9f9] border border-red-100/70 rounded-2xl p-6 sm:p-8 flex flex-col justify-between shadow-sm relative overflow-hidden">
                        <div>
                            <div class="flex items-center space-x-2">
                                <h3 class="text-2xl font-black text-brand-red tracking-tight"><?php echo esc_html($ai_title); ?></h3>
                                <?php if (!empty($ai_badge)) : ?>
                                    <span class="bg-brand-crimson text-white text-[9px] uppercase px-2 py-0.5 rounded font-bold tracking-wider"><?php echo esc_html($ai_badge); ?></span>
                                <?php endif; ?>
                            </div>
                            <p class="text-xs text-slate-600 font-medium mt-2">
                                <?php echo esc_html($ai_desc); ?>
                            </p>
                            <div class="mt-6 flex flex-col sm:flex-row items-center gap-6">
                                <!-- Checklist -->
                                <ul class="space-y-3 text-xs text-slate-700 flex-1">
                                    <li class="flex items-start space-x-2.5">
                                        <span class="w-4 h-4 rounded-full bg-brand-lightRed text-brand-red flex items-center justify-center flex-shrink-0 mt-0.5 text-[10px]">
                                            <i class="fa-solid fa-check"></i>
                                        </span>
                                        <span><?php esc_html_e('Tanya jawab seputar koleksi & layanan', 'umm-library-core'); ?></span>
                                    </li>
                                    <li class="flex items-start space-x-2.5">
                                        <span class="w-4 h-4 rounded-full bg-brand-lightRed text-brand-red flex items-center justify-center flex-shrink-0 mt-0.5 text-[10px]">
                                            <i class="fa-solid fa-check"></i>
                                        </span>
                                        <span><?php esc_html_e('Rekomendasi sumber referensi', 'umm-library-core'); ?></span>
                                    </li>
                                    <li class="flex items-start space-x-2.5">
                                        <span class="w-4 h-4 rounded-full bg-brand-lightRed text-brand-red flex items-center justify-center flex-shrink-0 mt-0.5 text-[10px]">
                                            <i class="fa-solid fa-check"></i>
                                        </span>
                                        <span><?php esc_html_e('Bantuan penulisan akademik', 'umm-library-core'); ?></span>
                                    </li>
                                    <li class="flex items-start space-x-2.5">
                                        <span class="w-4 h-4 rounded-full bg-brand-lightRed text-brand-red flex items-center justify-center flex-shrink-0 mt-0.5 text-[10px]">
                                            <i class="fa-solid fa-check"></i>
                                        </span>
                                        <span><?php esc_html_e('Ringkasan artikel & dokumen', 'umm-library-core'); ?></span>
                                    </li>
                                </ul>
                                <!-- Mascot Robot Graphic -->
                                <div class="w-36 h-36 flex-shrink-0 flex items-center justify-center relative">
                                    <div class="w-28 h-28 bg-white border-2 border-red-200 rounded-3xl p-3 shadow-sm flex flex-col items-center justify-center relative">
                                        <div class="w-12 h-10 bg-slate-900 rounded-xl border border-red-300 flex items-center justify-center space-x-1.5 shadow-inner">
                                            <span class="w-2.5 h-2.5 bg-red-500 rounded-full animate-pulse"></span>
                                            <span class="w-2.5 h-2.5 bg-red-500 rounded-full animate-pulse"></span>
                                        </div>
                                        <div class="mt-2 text-red-600 text-lg">
                                            <i class="fa-solid fa-cube"></i>
                                        </div>
                                        <div class="absolute -top-3 w-1.5 h-3 bg-red-300 rounded-full"></div>
                                        <div class="absolute -top-4 w-2.5 h-2.5 bg-brand-red rounded-full"></div>
                                    </div>
                                </div>
                            </div>
                        </div>
                        <div class="mt-6 pt-2">
                            <a href="<?php echo esc_url($ai_btn_link); ?>" class="bg-brand-crimson hover:bg-brand-red text-white text-xs font-semibold px-5 py-2.5 rounded-lg inline-flex items-center space-x-2 transition-colors shadow-sm">
                                <i class="fa-regular fa-comment-dots"></i>
                                <span><?php echo esc_html($ai_btn_text); ?></span>
                            </a>
                        </div>
                    </div>

                    <!-- Right: Research Support Hub -->
                    <div class="bg-white border border-slate-100 rounded-2xl p-6 sm:p-8 flex flex-col justify-between shadow-sm">
                        <div>
                            <h3 class="text-2xl font-black text-brand-red tracking-tight"><?php echo esc_html($res_title); ?></h3>
                            <p class="text-xs text-slate-500 mt-1">
                                <?php echo esc_html($res_desc); ?>
                            </p>
                            <!-- Database & Indexing Grid -->
                            <div class="mt-6 grid grid-cols-3 sm:grid-cols-5 gap-3">
                                <!-- Scopus -->
                                <div class="border border-slate-100 hover:border-slate-200 rounded-xl p-3 flex flex-col items-center justify-center text-center bg-slate-50/50 hover:bg-white transition-all group">
                                    <div class="w-8 h-8 rounded-full bg-amber-50 text-amber-600 flex items-center justify-center font-bold text-xs group-hover:scale-110 transition-transform">
                                        Sc
                                    </div>
                                    <span class="text-[11px] font-semibold text-slate-700 mt-2">Scopus</span>
                                </div>
                                <!-- SINTA -->
                                <div class="border border-slate-100 hover:border-slate-200 rounded-xl p-3 flex flex-col items-center justify-center text-center bg-slate-50/50 hover:bg-white transition-all group">
                                    <div class="w-8 h-8 rounded-full bg-blue-50 text-blue-600 flex items-center justify-center font-bold text-xs group-hover:scale-110 transition-transform">
                                        <i class="fa-solid fa-atom"></i>
                                    </div>
                                    <span class="text-[11px] font-semibold text-slate-700 mt-2">SINTA</span>
                                </div>
                                <!-- Mendeley -->
                                <div class="border border-slate-100 hover:border-slate-200 rounded-xl p-3 flex flex-col items-center justify-center text-center bg-slate-50/50 hover:bg-white transition-all group">
                                    <div class="w-8 h-8 rounded-full bg-red-50 text-red-600 flex items-center justify-center font-bold text-xs group-hover:scale-110 transition-transform">
                                        <i class="fa-brands fa-mendeley"></i>
                                    </div>
                                    <span class="text-[11px] font-semibold text-slate-700 mt-2">Mendeley</span>
                                </div>
                                <!-- Zotero -->
                                <div class="border border-slate-100 hover:border-slate-200 rounded-xl p-3 flex flex-col items-center justify-center text-center bg-slate-50/50 hover:bg-white transition-all group">
                                    <div class="w-8 h-8 rounded-full bg-red-100 text-red-700 flex items-center justify-center font-bold text-xs group-hover:scale-110 transition-transform">
                                        Z
                                    </div>
                                    <span class="text-[11px] font-semibold text-slate-700 mt-2">Zotero</span>
                                </div>
                                <!-- EndNote -->
                                <div class="border border-slate-100 hover:border-slate-200 rounded-xl p-3 flex flex-col items-center justify-center text-center bg-slate-50/50 hover:bg-white transition-all group">
                                    <div class="w-8 h-8 rounded-full bg-blue-50 text-blue-800 flex items-center justify-center font-bold text-xs group-hover:scale-110 transition-transform">
                                        EN
                                    </div>
                                    <span class="text-[11px] font-semibold text-slate-700 mt-2">EndNote</span>
                                </div>
                                <!-- ORCID -->
                                <div class="border border-slate-100 hover:border-slate-200 rounded-xl p-3 flex flex-col items-center justify-center text-center bg-slate-50/50 hover:bg-white transition-all group">
                                    <div class="w-8 h-8 rounded-full bg-lime-50 text-lime-600 flex items-center justify-center font-bold text-xs group-hover:scale-110 transition-transform">
                                        iD
                                    </div>
                                    <span class="text-[11px] font-semibold text-slate-700 mt-2">ORCID</span>
                                </div>
                                <!-- Google Scholar -->
                                <div class="border border-slate-100 hover:border-slate-200 rounded-xl p-3 flex flex-col items-center justify-center text-center bg-slate-50/50 hover:bg-white transition-all group">
                                    <div class="w-8 h-8 rounded-full bg-sky-50 text-sky-600 flex items-center justify-center font-bold text-xs group-hover:scale-110 transition-transform">
                                        <i class="fa-solid fa-graduation-cap"></i>
                                    </div>
                                    <span class="text-[11px] font-semibold text-slate-700 mt-2">Scholar</span>
                                </div>
                                <!-- Journal Finder -->
                                <div class="border border-slate-100 hover:border-slate-200 rounded-xl p-3 flex flex-col items-center justify-center text-center bg-slate-50/50 hover:bg-white transition-all group">
                                    <div class="w-8 h-8 rounded-full bg-indigo-50 text-indigo-600 flex items-center justify-center font-bold text-xs group-hover:scale-110 transition-transform">
                                        <i class="fa-regular fa-compass"></i>
                                    </div>
                                    <span class="text-[11px] font-semibold text-slate-700 mt-2">Finder</span>
                                </div>
                                <!-- Publish Support -->
                                <div class="border border-slate-100 hover:border-slate-200 rounded-xl p-3 flex flex-col items-center justify-center text-center bg-slate-50/50 hover:bg-white transition-all group">
                                    <div class="w-8 h-8 rounded-full bg-emerald-50 text-emerald-600 flex items-center justify-center font-bold text-xs group-hover:scale-110 transition-transform">
                                        <i class="fa-solid fa-cloud-arrow-up"></i>
                                    </div>
                                    <span class="text-[11px] font-semibold text-slate-700 mt-2">Publish</span>
                                </div>
                            </div>
                        </div>
                        <div class="mt-6 flex justify-end">
                            <a class="text-xs font-bold text-brand-red hover:underline flex items-center space-x-1" href="<?php echo esc_url($res_link_url); ?>">
                                <span><?php echo esc_html($res_link_text); ?></span>
                                <i class="fa-solid fa-arrow-right text-[10px]"></i>
                            </a>
                        </div>
                    </div>
                </div>
            </div>
        </section>
        <!-- END: AIAndResearchHub -->
        <?php
    }
}
