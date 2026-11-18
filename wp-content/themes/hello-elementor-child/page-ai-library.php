<?php
/**
 * Template Name: Halaman AI Library UMM
 *
 * @package HelloElementorChild
 */

if (!defined('ABSPATH')) {
    exit;
}

get_header();

// 4 AI Feature Cards from FigCraft Node 2784
$ai_features = [
    [
        'id'          => 'chat-assistant',
        'title'       => 'Tanya Pustakawan AI (Chat Assistant)',
        'icon'        => 'fa-regular fa-comment-dots',
        'badges'      => ['Layanan 24/7', 'Terhubung OPAC & E-Theses'],
        'description' => 'Asisten dialog interaktif untuk menjawab pertanyaan seputar sirkulasi buku, perpanjangan mandiri, ketersediaan ruang baca, dan navigasi fasilitas perpustakaan UMM.',
        'cta_text'    => 'Buka AI Chat Assistant',
        'cta_action'  => home_url('/ai-library/chat/'),
        'is_anchor'   => false,
    ],
    [
        'id'          => 'semantic-search',
        'title'       => 'Pencarian Semantik Koleksi Ilmiah',
        'icon'        => 'fa-solid fa-magnifying-glass',
        'badges'      => ['Berbasis Makna Topik', 'Akurasi Tematik Tinggi'],
        'description' => 'Temukan naskah skripsi, tesis, dan artikel jurnal terbitan UMM berdasarkan pemahaman konteks riset Anda, melampaui pencocokan kata kunci konvensional.',
        'cta_text'    => 'Eksplorasi Pencarian Semantik',
        'cta_action'  => home_url('/koleksi/'),
        'is_anchor'   => false,
    ],
    [
        'id'          => 'literature-synthesizer',
        'title'       => 'Ringkasan & Ekstraksi Literatur',
        'icon'        => 'fa-regular fa-file-lines',
        'badges'      => ['Analisis Abstrak Skripsi', 'Deteksi Research Gap'],
        'description' => 'Bantuan pembacaan naskah ilmiah open access dengan ringkasan poin metodologi, temuan kunci, serta pemetaan rujukan sitasi akademik secara objektif.',
        'cta_text'    => 'Pelajari Panduan Ringkasan',
        'cta_action'  => home_url('/research-support/'),
        'is_anchor'   => false,
    ],
    [
        'id'          => 'academic-ethics',
        'title'       => 'Etika Penggunaan AI & Integritas UMM',
        'icon'        => 'fa-solid fa-shield-halved',
        'badges'      => ['Pedoman Resmi UMM', 'Transparansi Sitasi'],
        'description' => 'Pedoman standar etika penggunaan AI generatif dalam penulisan tugas akhir, batasan asistensi yang diperbolehkan, serta deklarasi integritas sivitas akademika.',
        'cta_text'    => 'Baca Pedoman Etika AI UMM',
        'cta_action'  => '#academic-integrity',
        'is_anchor'   => true,
    ],
];

// 4 Predefined Quick Prompts from FigCraft Node 2774
$quick_prompts = [
    'Cari skripsi IoT pertanian di UMM',
    'Syarat surat bebas perpustakaan yudisium',
    'Panduan format sitasi Mendeley UMM',
    'Jadwal operasional perpus hari ini',
];
?>

<main id="content" class="site-main bg-[#fcfdfd] min-h-[calc(100vh-280px)] w-full max-w-full !max-w-none !p-0 !m-0" role="main" data-purpose="ai-library-page">

    <!-- BEGIN: Hero Section (Node 2755) -->
    <section class="relative w-full max-w-full bg-[#58040D] bg-gradient-to-r from-[#58040D] via-[#7B0714] to-[#58040D] pt-10 pb-16 sm:pt-14 sm:pb-20 text-center text-white overflow-hidden" data-purpose="ai-hero">
        <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10 flex flex-col items-center justify-center space-y-3.5">
            <!-- Breadcrumbs (Node 2756) -->
            <nav class="flex items-center justify-center text-xs text-red-200/90 font-medium tracking-normal space-x-2" aria-label="<?php esc_attr_e('Breadcrumb', 'hello-elementor-child'); ?>">
                <a href="<?php echo esc_url(home_url('/')); ?>" class="hover:text-white transition-colors"><?php esc_html_e('Beranda', 'hello-elementor-child'); ?></a>
                <span class="text-red-300/60">/</span>
                <a href="<?php echo esc_url(home_url('/layanan/')); ?>" class="hover:text-white transition-colors"><?php esc_html_e('Layanan', 'hello-elementor-child'); ?></a>
                <span class="text-red-300/60">/</span>
                <span class="text-white font-semibold" aria-current="page"><?php esc_html_e('AI Library', 'hello-elementor-child'); ?></span>
            </nav>

            <!-- Hero Title (Node 2757) -->
            <h1 class="text-2xl sm:text-[32px] md:text-4xl font-bold text-white tracking-tight leading-tight">
                <?php esc_html_e('AI Library UMM', 'hello-elementor-child'); ?>
            </h1>

            <!-- Hero Subtitle (Node 2758) -->
            <p class="text-xs sm:text-sm text-red-200 max-w-3xl mx-auto font-normal leading-relaxed">
                <?php esc_html_e('Asisten kecerdasan buatan terpadu untuk pencarian semantik koleksi, sintesis literatur, dan asistensi layanan informasi ilmiah civitas akademika Universitas Muhammadiyah Malang.', 'hello-elementor-child'); ?>
            </p>

            <!-- Status Badges (Node 2759) -->
            <div class="flex flex-wrap items-center justify-center gap-2.5 sm:gap-3 pt-2" data-purpose="ai-status-badges">
                <span class="inline-flex items-center bg-white/12 rounded-full px-3.5 py-1 text-white text-[11px] font-medium tracking-normal backdrop-blur-sm">
                    ⚡ <?php esc_html_e('Integrasi OPAC & Repositori Resmi UMM', 'hello-elementor-child'); ?>
                </span>
                <span class="inline-flex items-center bg-white/12 rounded-full px-3.5 py-1 text-white text-[11px] font-medium tracking-normal backdrop-blur-sm">
                    🛡️ <?php esc_html_e('Rujukan Terverifikasi & Anti-Halusinasi', 'hello-elementor-child'); ?>
                </span>
                <span class="inline-flex items-center bg-white/12 rounded-full px-3.5 py-1 text-white text-[11px] font-medium tracking-normal backdrop-blur-sm">
                    📚 <?php esc_html_e('Pedoman Etika & Integritas Akademik', 'hello-elementor-child'); ?>
                </span>
            </div>

            <!-- Development Demo Notice Banner (Node 2755 Extension) -->
            <div class="max-w-3xl mx-auto px-2 mt-4" data-purpose="ai-demo-notice">
                <div class="inline-flex items-center gap-2.5 bg-black/30 border border-white/20 backdrop-blur-md rounded-xl px-4 py-2 text-left text-xs text-red-100 shadow-sm">
                    <i class="fa-solid fa-circle-info text-amber-300 text-sm flex-shrink-0"></i>
                    <span>
                        <strong class="text-white font-semibold"><?php esc_html_e('Pratinjau Pengembangan (Simulasi Interaktif):', 'hello-elementor-child'); ?></strong>
                        <?php esc_html_e(' Fitur AI Library sedang dalam tahap integrasi dengan pangkalan data OPAC & E-Theses UMM. Demonstrasi interaktif di bawah menampilkan simulasi respons ilmiah terverifikasi.', 'hello-elementor-child'); ?>
                    </span>
                </div>
            </div>
        </div>
    </section>
    <!-- END: Hero Section -->

    <!-- BEGIN: Quick Prompt Bar (Node 2766) -->
    <section class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 -mt-8 sm:-mt-10 relative z-20" data-purpose="ai-quick-prompts">
        <div class="bg-white rounded-2xl border border-slate-200/90 p-4 sm:p-5 shadow-lg flex flex-col gap-3.5">
            <!-- Input Simulation Box (Node 2767) -->
            <form id="ai-quick-form" action="<?php echo esc_url(home_url('/ai-library/chat/')); ?>" method="get" class="flex items-center bg-slate-50 border border-slate-200 rounded-xl px-3 sm:px-4 py-2 gap-3 focus-within:border-brand-red focus-within:ring-2 focus-within:ring-brand-red/20 transition-all">
                <i class="fa-solid fa-robot text-[#AB1121] text-base sm:text-lg flex-shrink-0"></i>
                <input type="text" name="q" id="ai-quick-input" class="w-full bg-transparent border-none outline-none text-xs sm:text-sm text-slate-800 placeholder-slate-400 focus:ring-0 focus:outline-none p-0" placeholder="<?php esc_attr_e('Tanyakan topik riset, pencarian skripsi di repositori, atau ketentuan layanan perpustakaan...', 'hello-elementor-child'); ?>" autocomplete="off" aria-label="<?php esc_attr_e('Tanyakan ke Asisten AI', 'hello-elementor-child'); ?>">
                <button type="submit" id="ai-quick-submit" class="bg-[#880816] hover:bg-[#AB1121] text-white px-4 py-2 rounded-lg text-xs font-semibold flex items-center space-x-1.5 transition-colors flex-shrink-0 shadow-sm">
                    <span><?php esc_html_e('Buka Chat Assistant', 'hello-elementor-child'); ?></span>
                    <i class="fa-solid fa-arrow-right text-[11px]"></i>
                </button>
            </form>

            <!-- Prompts Row (Node 2774) -->
            <div class="flex flex-wrap items-center gap-2 pt-0.5" role="group" aria-label="<?php esc_attr_e('Rekomendasi Pertanyaan AI', 'hello-elementor-child'); ?>">
                <span class="text-[11px] font-medium text-slate-500 mr-1 flex items-center gap-1.5">
                    <i class="fa-regular fa-lightbulb text-amber-500 text-xs"></i>
                    <?php esc_html_e('Rekomendasi Pertanyaan:', 'hello-elementor-child'); ?>
                </span>
                <?php foreach ($quick_prompts as $prompt) : ?>
                    <button type="button" class="ai-prompt-pill bg-slate-100 hover:bg-red-50 hover:text-[#AB1121] hover:border-red-200 border border-transparent text-slate-700 text-[11px] font-normal px-2.5 py-1 rounded-md transition-all cursor-pointer" data-prompt="<?php echo esc_attr($prompt); ?>">
                        <?php echo esc_html($prompt); ?>
                    </button>
                <?php endforeach; ?>
            </div>
        </div>
    </section>
    <!-- END: Quick Prompt Bar -->

    <!-- BEGIN: Features Directory Grid (Node 2784) -->
    <section class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 sm:py-12" data-purpose="ai-features-grid">
        <div class="text-left mb-6">
            <h2 class="text-xl sm:text-2xl font-bold text-slate-900 tracking-tight">
                <?php esc_html_e('Direktori Layanan & Fitur AI Library', 'hello-elementor-child'); ?>
            </h2>
            <p class="text-xs sm:text-sm text-slate-600 mt-1">
                <?php esc_html_e('Rangkaian modul kecerdasan buatan dirancang khusus untuk mendukung produktivitas riset dan efisiensi studi civitas akademika UMM.', 'hello-elementor-child'); ?>
            </p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-5 sm:gap-6">
            <?php foreach ($ai_features as $card) : ?>
                <article class="bg-white rounded-2xl border border-slate-200/90 p-5 sm:p-[22px] flex flex-col justify-between shadow-sm hover:shadow-md transition-all duration-200" data-feature="<?php echo esc_attr($card['id']); ?>">
                    <div>
                        <!-- Header Row (Icon Circle + Title & Badges) -->
                        <div class="flex items-start gap-3.5">
                            <div class="w-11 h-11 rounded-full bg-[#FAEAEB] flex items-center justify-center flex-shrink-0 text-[#AB1121] text-lg">
                                <i class="<?php echo esc_attr($card['icon']); ?>"></i>
                            </div>
                            <div class="flex-1 min-w-0">
                                <h3 class="text-base font-bold text-slate-900 leading-snug">
                                    <?php echo esc_html($card['title']); ?>
                                </h3>
                                <div class="flex flex-wrap items-center gap-1.5 mt-1.5">
                                    <?php foreach ($card['badges'] as $badge) : ?>
                                        <span class="inline-flex items-center px-2 py-0.5 rounded text-[10px] font-medium bg-red-50 text-[#AB1121] border border-red-100">
                                            <?php echo esc_html($badge); ?>
                                        </span>
                                    <?php endforeach; ?>
                                </div>
                            </div>
                        </div>

                        <!-- Card Description -->
                        <p class="text-xs text-slate-600 leading-relaxed mt-4 mb-5">
                            <?php echo esc_html($card['description']); ?>
                        </p>
                    </div>

                    <!-- Action Button -->
                    <div>
                        <a href="<?php echo esc_url($card['cta_action']); ?>" class="<?php echo $card['is_anchor'] ? 'ai-smooth-scroll ' : ''; ?>inline-flex items-center gap-2 bg-[#FAEAEB] hover:bg-[#F3D5D7] text-[#AB1121] text-xs font-semibold px-3.5 py-2 rounded-lg transition-colors">
                            <span><?php echo esc_html($card['cta_text']); ?></span>
                            <i class="fa-solid fa-arrow-right text-[11px]"></i>
                        </a>
                    </div>
                </article>
            <?php endforeach; ?>
        </div>
    </section>
    <!-- END: Features Directory Grid -->

    <!-- BEGIN: Academic Integrity Notice Banner (Node 2874) -->
    <section id="academic-integrity" class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6 mb-12 sm:mb-16" data-purpose="ai-integrity-banner">
        <div class="bg-[#FEF2F2] border border-[#FECACA] rounded-2xl p-5 sm:p-7 flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 sm:gap-6 shadow-sm">
            <div class="max-w-3xl">
                <h3 class="text-base sm:text-lg font-bold text-[#880816]">
                    <?php esc_html_e('Prinsip Integritas Akademik & Batasan Layanan AI', 'hello-elementor-child'); ?>
                </h3>
                <p class="text-xs sm:text-sm text-slate-600 leading-relaxed mt-1.5">
                    <?php esc_html_e('AI Library UMM dirancang sebagai alat bantu penelusuran rujukan dan sintesis literatur. Mahasiswa dan peneliti tetap bertanggung jawab penuh atas keabsahan data, pengutipan sumber primer, dan kepatuhan terhadap regulasi anti-plagiarisme.', 'hello-elementor-child'); ?>
                </p>
            </div>
            <a href="<?php echo esc_url(home_url('/research-support/')); ?>" class="inline-flex items-center space-x-2 bg-white hover:bg-red-50 text-[#880816] border border-[#FECACA] font-semibold text-xs px-4 py-2.5 rounded-lg shadow-sm transition-colors whitespace-nowrap flex-shrink-0">
                <i class="fa-solid fa-shield-halved text-xs"></i>
                <span><?php esc_html_e('Pelajari Regulasi Penulisan Ilmiah', 'hello-elementor-child'); ?></span>
            </a>
        </div>
    </section>
    <!-- END: Academic Integrity Notice Banner -->

</main>

<script>
document.addEventListener('DOMContentLoaded', function() {
    var quickInput = document.getElementById('ai-quick-input');
    var quickForm = document.getElementById('ai-quick-form');
    var chatUrl = '<?php echo esc_url(home_url('/ai-library/chat/')); ?>';

    // Attach click events to quick prompt pills
    var promptPills = document.querySelectorAll('.ai-prompt-pill');
    promptPills.forEach(function(pill) {
        pill.addEventListener('click', function() {
            var promptText = this.getAttribute('data-prompt');
            if (promptText) {
                window.location.href = chatUrl + '?q=' + encodeURIComponent(promptText);
            }
        });
    });

    // Attach submit event to search form
    if (quickForm) {
        quickForm.addEventListener('submit', function(e) {
            e.preventDefault();
            var val = quickInput ? quickInput.value : '';
            if (val.trim()) {
                window.location.href = chatUrl + '?q=' + encodeURIComponent(val.trim());
            } else {
                window.location.href = chatUrl;
            }
        });
    }

    // Smooth scroll for anchor links
    var smoothScrollLinks = document.querySelectorAll('.ai-smooth-scroll');
    smoothScrollLinks.forEach(function(link) {
        link.addEventListener('click', function(e) {
            var targetId = this.getAttribute('href');
            if (targetId && targetId.indexOf('#') === 0) {
                var targetEl = document.querySelector(targetId);
                if (targetEl) {
                    e.preventDefault();
                    targetEl.scrollIntoView({ behavior: 'smooth', block: 'start' });
                }
            }
        });
    });
});
</script>

<?php
get_footer();
