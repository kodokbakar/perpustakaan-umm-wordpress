<?php
/**
 * Template Name: Halaman Research Support & Publikasi Ilmiah
 *
 * @package HelloElementorChild
 */

if (!defined('ABSPATH')) {
    exit;
}

get_header();

// 6 Research Services items from FigCraft Node 2484
$research_services = [
    [
        'id'          => 'database',
        'category'    => 'database',
        'title'       => 'Akses E-Journal & Database Internasional',
        'icon'        => 'fa-solid fa-database',
        'tags'        => ['Scopus & ScienceDirect', 'Akses Kampus & Remote (VPN)'],
        'description' => 'Akses teks lengkap ke jutaan artikel jurnal ilmiah bereputasi, prosiding konferensi, dan e-book dari publisher terkemuka dunia dengan otentikasi akun SSO UMM.',
        'cta_text'    => 'Lihat Daftar Database E-Journal',
        'cta_url'     => '#academic-databases',
        'is_external' => false,
    ],
    [
        'id'          => 'turnitin',
        'category'    => 'turnitin',
        'title'       => 'Pemeriksaan Similaritas (Turnitin)',
        'icon'        => 'fa-solid fa-shield-halved',
        'tags'        => ['Hasil Cepat < 24 Jam', 'Bebas Biaya Mahasiswa'],
        'description' => 'Layanan verifikasi tingkat similaritas dan deteksi plagiarisme untuk naskah skripsi, tesis, disertasi, serta artikel ilmiah civitas akademika UMM berlisensi resmi.',
        'cta_text'    => 'Kirim Berkas untuk Uji Kemiripan',
        'cta_url'     => home_url('/layanan/#turnitin'),
        'is_external' => false,
    ],
    [
        'id'          => 'reference',
        'category'    => 'reference',
        'title'       => 'Bimbingan Reference Manager',
        'icon'        => 'fa-solid fa-book-open',
        'tags'        => ['Mendeley / Zotero / EndNote', 'Gaya Sitasi APA & IEEE'],
        'description' => 'Pelatihan teknis instalasi dan integrasi reference manager, manajemen sitasi otomatis, standarisasi daftar pustaka, serta workshop penulisan sitasi berkala.',
        'cta_text'    => 'Unduh Panduan & Ikuti Bimbingan',
        'cta_url'     => home_url('/layanan/#jadwal-bimtek'),
        'is_external' => false,
    ],
    [
        'id'          => 'manuskrip',
        'category'    => 'manuskrip',
        'title'       => 'Klinik Manuskrip & Konsultasi Jurnal',
        'icon'        => 'fa-regular fa-file-lines',
        'tags'        => ['Konsultasi 1-on-1', 'Journal Finder Support'],
        'description' => 'Pendampingan penelusuran jurnal tujuan terakreditasi SINTA atau Scopus, verifikasi publisher bereputasi (bebas predator), dan telaah format naskah publikasi.',
        'cta_text'    => 'Jadwalkan Konsultasi Manuskrip',
        'cta_url'     => 'https://wa.me/6282143777735?text=' . rawurlencode('Halo Pustakawan UMM, saya ingin konsultasi klinik manuskrip & jurnal ilmiah.'),
        'is_external' => true,
    ],
    [
        'id'          => 'profiling',
        'category'    => 'profiling',
        'title'       => 'Author Profiling & Sinkronisasi SINTA',
        'icon'        => 'fa-solid fa-award',
        'tags'        => ['Dosen & Peneliti UMM', 'Sinkronisasi ORCID & Scopus'],
        'description' => 'Layanan bantuan pemutakhiran identitas digital peneliti: registrasi ORCID, merger Scopus Author ID, verifikasi Google Scholar, dan sinkronisasi data publikasi di portal SINTA.',
        'cta_text'    => 'Panduan & Bantuan Sinkronisasi',
        'cta_url'     => home_url('/layanan/#panduan-registrasi'),
        'is_external' => false,
    ],
    [
        'id'          => 'theses',
        'category'    => 'database',
        'title'       => 'Repositori Institusi & UMM E-Theses',
        'icon'        => 'fa-solid fa-graduation-cap',
        'tags'        => ['Open Access', 'Arsip Karya Ilmiah UMM'],
        'description' => 'Akses terbuka ke pangkalan data karya ilmiah sivitas akademika Universitas Muhammadiyah Malang: tugas akhir, skripsi, tesis, disertasi, laporan riset, dan prosiding.',
        'cta_text'    => 'Jelajahi Repositori Institusi',
        'cta_url'     => 'https://eprints.umm.ac.id',
        'is_external' => true,
    ],
];

// 7 Academic Databases from FigCraft Node 2663
$academic_databases = [
    [
        'name' => 'Scopus',
        'url'  => 'https://www.scopus.com',
    ],
    [
        'name' => 'ScienceDirect',
        'url'  => 'https://www.sciencedirect.com',
    ],
    [
        'name' => 'IEEE Xplore',
        'url'  => 'https://ieeexplore.ieee.org',
    ],
    [
        'name' => 'SINTA Kemdikbud',
        'url'  => 'https://sinta.kemdikbud.go.id',
    ],
    [
        'name' => 'SpringerLink',
        'url'  => 'https://link.springer.com',
    ],
    [
        'name' => 'Wiley Online',
        'url'  => 'https://onlinelibrary.wiley.com',
    ],
    [
        'name' => 'Emerald Insight',
        'url'  => 'https://www.emerald.com/insight',
    ],
];
?>

<main id="content" class="site-main bg-[#fcfdfd] min-h-[calc(100vh-280px)] w-full max-w-full !max-w-none !p-0 !m-0" role="main" data-purpose="research-support-page">

    <!-- BEGIN: Research Hero Banner (Node 2539) -->
    <section class="relative w-full max-w-full bg-[#58040D] bg-gradient-to-r from-[#58040D] via-[#7B0714] to-[#58040D] py-12 sm:py-16 text-center text-white overflow-hidden" data-purpose="research-hero">
        <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10 flex flex-col items-center justify-center space-y-3.5">
            <!-- Breadcrumbs (Node 2540) -->
            <nav class="flex items-center justify-center text-xs text-red-200/90 font-medium tracking-normal space-x-2" aria-label="<?php esc_attr_e('Breadcrumb', 'hello-elementor-child'); ?>">
                <a href="<?php echo esc_url(home_url('/')); ?>" class="hover:text-white transition-colors"><?php esc_html_e('Beranda', 'hello-elementor-child'); ?></a>
                <span class="text-red-300/60">/</span>
                <a href="<?php echo esc_url(home_url('/layanan/')); ?>" class="hover:text-white transition-colors"><?php esc_html_e('Layanan', 'hello-elementor-child'); ?></a>
                <span class="text-red-300/60">/</span>
                <span class="text-white font-semibold" aria-current="page"><?php esc_html_e('Research Support', 'hello-elementor-child'); ?></span>
            </nav>

            <!-- Hero Title (Node 2541) -->
            <h1 class="text-2xl sm:text-[32px] md:text-4xl font-bold text-white tracking-tight leading-tight">
                <?php esc_html_e('Research Support & Publikasi Ilmiah', 'hello-elementor-child'); ?>
            </h1>

            <!-- Hero Subtitle (Node 2542) -->
            <p class="text-xs sm:text-sm text-red-200 max-w-3xl mx-auto font-normal leading-relaxed">
                <?php esc_html_e('Layanan pendampingan riset terpadu civitas akademika Universitas Muhammadiyah Malang: sitasi, penulisan ilmiah, pengecekan similaritas, serta akses database jurnal internasional.', 'hello-elementor-child'); ?>
            </p>

            <!-- Status Badges (Node 2543) -->
            <div class="flex flex-wrap items-center justify-center gap-2.5 sm:gap-3 pt-2" data-purpose="hero-status-badges">
                <span class="inline-flex items-center bg-white/12 rounded-full px-3.5 py-1 text-white text-[11px] font-medium tracking-normal backdrop-blur-sm">
                    ⚡ <?php esc_html_e('Akses Database Scopus & E-Journal 24/7', 'hello-elementor-child'); ?>
                </span>
                <span class="inline-flex items-center bg-white/12 rounded-full px-3.5 py-1 text-white text-[11px] font-medium tracking-normal backdrop-blur-sm">
                    🛡️ <?php esc_html_e('Cek Turnitin & Plagiarisme Resmi UMM', 'hello-elementor-child'); ?>
                </span>
                <span class="inline-flex items-center bg-white/12 rounded-full px-3.5 py-1 text-white text-[11px] font-medium tracking-normal backdrop-blur-sm">
                    👥 <?php esc_html_e('Konsultasi 1-on-1 Pustakawan Riset', 'hello-elementor-child'); ?>
                </span>
            </div>
        </div>
    </section>
    <!-- END: Research Hero Banner -->

    <!-- BEGIN: Filter Tabs Bar (Node 2550) -->
    <section class="w-full border-b border-slate-200/80 bg-white sticky top-0 z-30 shadow-[0_1px_3px_rgba(0,0,0,0.03)]" data-purpose="filter-tabs-section">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-3 flex items-center justify-start lg:justify-center gap-2 sm:gap-2.5 overflow-x-auto no-scrollbar" role="tablist" aria-label="<?php esc_attr_e('Filter Layanan Riset', 'hello-elementor-child'); ?>">
            <button type="button" role="tab" aria-selected="true" data-filter="all" class="tab-filter-btn flex-shrink-0 font-semibold rounded-full px-4 py-2 text-[12px] sm:text-[13px] transition-all bg-[#AB1121] text-white shadow-sm">
                <?php esc_html_e('Semua Layanan Riset', 'hello-elementor-child'); ?>
            </button>
            <button type="button" role="tab" aria-selected="false" data-filter="database" class="tab-filter-btn flex-shrink-0 font-medium rounded-full px-4 py-2 text-[12px] sm:text-[13px] transition-all bg-[#F8FAFC] text-slate-600 border border-slate-200 hover:border-slate-300 hover:text-slate-800">
                <?php esc_html_e('Database & E-Journal', 'hello-elementor-child'); ?>
            </button>
            <button type="button" role="tab" aria-selected="false" data-filter="reference" class="tab-filter-btn flex-shrink-0 font-medium rounded-full px-4 py-2 text-[12px] sm:text-[13px] transition-all bg-[#F8FAFC] text-slate-600 border border-slate-200 hover:border-slate-300 hover:text-slate-800">
                <?php esc_html_e('Reference Manager', 'hello-elementor-child'); ?>
            </button>
            <button type="button" role="tab" aria-selected="false" data-filter="turnitin" class="tab-filter-btn flex-shrink-0 font-medium rounded-full px-4 py-2 text-[12px] sm:text-[13px] transition-all bg-[#F8FAFC] text-slate-600 border border-slate-200 hover:border-slate-300 hover:text-slate-800">
                <?php esc_html_e('Uji Similaritas (Turnitin)', 'hello-elementor-child'); ?>
            </button>
            <button type="button" role="tab" aria-selected="false" data-filter="manuskrip" class="tab-filter-btn flex-shrink-0 font-medium rounded-full px-4 py-2 text-[12px] sm:text-[13px] transition-all bg-[#F8FAFC] text-slate-600 border border-slate-200 hover:border-slate-300 hover:text-slate-800">
                <?php esc_html_e('Klinik Manuskrip', 'hello-elementor-child'); ?>
            </button>
            <button type="button" role="tab" aria-selected="false" data-filter="profiling" class="tab-filter-btn flex-shrink-0 font-medium rounded-full px-4 py-2 text-[12px] sm:text-[13px] transition-all bg-[#F8FAFC] text-slate-600 border border-slate-200 hover:border-slate-300 hover:text-slate-800">
                <?php esc_html_e('Author Profiling (SINTA/ORCID)', 'hello-elementor-child'); ?>
            </button>
        </div>
    </section>
    <!-- END: Filter Tabs Bar -->

    <!-- BEGIN: Research Services Directory Grid (Node 2563) -->
    <section class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 sm:py-12" data-purpose="services-directory">
        <div id="research-services-grid" class="grid grid-cols-1 md:grid-cols-2 gap-5 sm:gap-6">
            <?php foreach ($research_services as $item) : ?>
                <article class="research-service-card bg-white rounded-2xl border border-slate-200/90 p-5 sm:p-[22px] flex flex-col justify-between shadow-sm hover:shadow-md transition-all duration-200" data-category="<?php echo esc_attr($item['category']); ?>" data-card-id="<?php echo esc_attr($item['id']); ?>">
                    <div>
                        <!-- Header Row (Icon Circle + Title & Badges) -->
                        <div class="flex items-start gap-3.5">
                            <div class="w-11 h-11 rounded-full bg-[#FAEAEB] flex items-center justify-center flex-shrink-0 text-[#AB1121] text-lg">
                                <i class="<?php echo esc_attr($item['icon']); ?>"></i>
                            </div>
                            <div class="flex-1 min-w-0">
                                <h2 class="text-base font-bold text-slate-900 leading-snug">
                                    <?php echo esc_html($item['title']); ?>
                                </h2>
                                <div class="flex flex-wrap items-center gap-1.5 mt-1.5">
                                    <?php foreach ($item['tags'] as $tag) : ?>
                                        <span class="inline-flex items-center px-2 py-0.5 rounded text-[10px] font-medium bg-slate-50 text-slate-600 border border-slate-100">
                                            <?php echo esc_html($tag); ?>
                                        </span>
                                    <?php endforeach; ?>
                                </div>
                            </div>
                        </div>

                        <!-- Card Description -->
                        <p class="text-xs text-slate-600 leading-relaxed mt-4 mb-5">
                            <?php echo esc_html($item['description']); ?>
                        </p>
                    </div>

                    <!-- Action Link / Button -->
                    <div>
                        <a href="<?php echo esc_url($item['cta_url']); ?>"<?php echo !empty($item['is_external']) ? ' target="_blank" rel="noopener noreferrer"' : ''; ?> class="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-lg bg-[#FAEAEB] text-[#AB1121] hover:bg-red-100/70 text-xs font-semibold transition-colors w-fit">
                            <span><?php echo esc_html($item['cta_text']); ?></span>
                            <i class="<?php echo !empty($item['is_external']) ? 'fa-solid fa-arrow-up-right-from-square text-[10px]' : 'fa-solid fa-arrow-right text-[11px]'; ?>"></i>
                        </a>
                    </div>
                </article>
            <?php endforeach; ?>
        </div>
    </section>
    <!-- END: Research Services Directory Grid -->

    <!-- BEGIN: Academic Databases Strip (Node 2663) -->
    <section id="academic-databases" class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 mb-10 sm:mb-12 scroll-mt-16" data-purpose="academic-databases-strip">
        <div class="bg-slate-50/80 border border-slate-200/90 rounded-2xl p-6 sm:p-7 shadow-sm text-center">
            <!-- Strip Title & Subtitle -->
            <h3 class="text-base sm:text-lg font-bold text-slate-900 mb-1.5">
                <?php esc_html_e('Database Riset & E-Journal Internasional Terlanggan UMM', 'hello-elementor-child'); ?>
            </h3>
            <p class="text-xs text-slate-500 max-w-2xl mx-auto mb-5 leading-relaxed">
                <?php esc_html_e('Akses langsung melalui jaringan kampus UMM atau menggunakan akun Single Sign-On (SSO) & VPN Perpustakaan', 'hello-elementor-child'); ?>
            </p>

            <!-- 7 Databases Pills Grid/Row -->
            <div class="flex flex-wrap items-center justify-center gap-2.5 sm:gap-3">
                <?php foreach ($academic_databases as $db) : ?>
                    <a href="<?php echo esc_url($db['url']); ?>" target="_blank" rel="noopener noreferrer" class="inline-flex items-center gap-2 px-3.5 py-2 rounded-lg bg-white border border-slate-200 text-slate-700 hover:text-brand-crimson hover:border-red-200 text-xs font-semibold shadow-xs hover:shadow-sm transition-all group">
                        <span><?php echo esc_html($db['name']); ?></span>
                        <i class="fa-solid fa-arrow-up-right-from-square text-[10px] text-slate-400 group-hover:text-brand-crimson transition-colors"></i>
                    </a>
                <?php endforeach; ?>
            </div>
        </div>
    </section>
    <!-- END: Academic Databases Strip -->

    <!-- BEGIN: Consultation CTA Banner (Node 2688) -->
    <section class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 mb-12 sm:mb-16" data-purpose="consultation-cta-banner">
        <div class="bg-white border border-slate-200/90 rounded-2xl p-6 sm:p-8 shadow-sm flex flex-col lg:flex-row items-center justify-between gap-6">
            <!-- Text Container -->
            <div class="text-left flex-1 min-w-0">
                <h3 class="text-base sm:text-lg font-bold text-slate-900 leading-snug mb-1.5">
                    <?php esc_html_e('Butuh Bimbingan Riset Personal atau Bantuan Sitasi Khusus?', 'hello-elementor-child'); ?>
                </h3>
                <p class="text-xs sm:text-sm text-slate-600 leading-relaxed max-w-2xl">
                    <?php esc_html_e('Pustakawan referensi UMM siap memberikan konsultasi penelusuran literatur dan asistensi sitasi secara tatap muka di Ruang Referensi Lt. 2 maupun sesi daring terjadwal.', 'hello-elementor-child'); ?>
                </p>
            </div>

            <!-- Action Buttons -->
            <div class="flex flex-wrap sm:flex-nowrap items-center gap-3 w-full lg:w-auto flex-shrink-0">
                <a href="https://wa.me/6282143777735?text=<?php echo rawurlencode('Halo Pustakawan Riset UMM, saya ingin konsultasi bimbingan riset & sitasi.'); ?>" target="_blank" rel="noopener noreferrer" class="inline-flex items-center justify-center gap-2 py-2.5 px-4 bg-[#880816] hover:bg-brand-red text-white text-xs font-bold rounded-lg shadow-sm transition-colors w-full sm:w-auto">
                    <i class="fa-brands fa-whatsapp text-sm"></i>
                    <span><?php esc_html_e('Hubungi Pustakawan Riset', 'hello-elementor-child'); ?></span>
                </a>
                <a href="<?php echo esc_url(home_url('/layanan/#jadwal-bimtek')); ?>" class="inline-flex items-center justify-center gap-2 py-2.5 px-4 bg-slate-50 hover:bg-slate-100 text-slate-700 border border-slate-200 text-xs font-semibold rounded-lg shadow-2xs transition-colors w-full sm:w-auto">
                    <i class="fa-regular fa-calendar-check text-xs text-slate-500"></i>
                    <span><?php esc_html_e('Jadwal Workshop & Pelatihan', 'hello-elementor-child'); ?></span>
                </a>
            </div>
        </div>
    </section>
    <!-- END: Consultation CTA Banner -->

</main>

<!-- Vanilla JS Filter Controller -->
<script>
document.addEventListener('DOMContentLoaded', function() {
    var tabButtons = document.querySelectorAll('.tab-filter-btn');
    var serviceCards = document.querySelectorAll('.research-service-card');

    if (!tabButtons.length || !serviceCards.length) return;

    var activeClasses = ['bg-[#AB1121]', 'text-white', 'shadow-sm', 'font-semibold'];
    var inactiveClasses = ['bg-[#F8FAFC]', 'text-slate-600', 'border', 'border-slate-200', 'hover:border-slate-300', 'hover:text-slate-800', 'font-medium'];

    function filterServices(category) {
        // Update tab styling
        tabButtons.forEach(function(btn) {
            var btnFilter = btn.getAttribute('data-filter');
            if (btnFilter === category) {
                btn.setAttribute('aria-selected', 'true');
                inactiveClasses.forEach(function(c) { btn.classList.remove(c); });
                activeClasses.forEach(function(c) { btn.classList.add(c); });
            } else {
                btn.setAttribute('aria-selected', 'false');
                activeClasses.forEach(function(c) { btn.classList.remove(c); });
                inactiveClasses.forEach(function(c) { btn.classList.add(c); });
            }
        });

        // Filter cards visibility
        serviceCards.forEach(function(card) {
            var cardCat = card.getAttribute('data-category');
            if (category === 'all' || cardCat === category) {
                card.style.display = '';
            } else {
                card.style.display = 'none';
            }
        });
    }

    tabButtons.forEach(function(btn) {
        btn.addEventListener('click', function(e) {
            e.preventDefault();
            var filter = btn.getAttribute('data-filter');
            filterServices(filter);
            if (history.pushState) {
                var newUrl = window.location.protocol + "//" + window.location.host + window.location.pathname + (filter === 'all' ? '' : '?category=' + encodeURIComponent(filter));
                history.pushState({ category: filter }, '', newUrl);
            }
        });
    });

    // Check URL query param or hash for initial category filter
    var urlParams = new URLSearchParams(window.location.search);
    var initialCategory = urlParams.get('category') || urlParams.get('filter') || (window.location.hash ? window.location.hash.substring(1) : '');
    var validCategories = ['all', 'database', 'reference', 'turnitin', 'manuskrip', 'profiling'];
    if (initialCategory && validCategories.indexOf(initialCategory) !== -1) {
        filterServices(initialCategory);
    }
});
</script>

<?php
get_footer();
