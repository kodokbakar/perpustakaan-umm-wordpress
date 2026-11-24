<?php
/**
 * Template Name: Halaman Layanan Perpustakaan
 *
 * @package HelloElementorChild
 */

if (!defined('ABSPATH')) {
    exit;
}

get_header();

// 8 Layanan Perpustakaan definition from FigCraft Node 896
$layanan_items = [
    [
        'id'          => 'sirkulasi',
        'aliases'     => ['panduan-peminjaman'],
        'category'    => 'sirkulasi',
        'title'       => 'Layanan Sirkulasi & Peminjaman',
        'icon'        => 'fa-solid fa-book-open',
        'tags'        => ['Lantai 2 Sirkulasi', 'Mandiri / Counter'],
        'description' => 'Peminjaman, perpanjangan, dan pengembalian koleksi buku teks dan tandon. Dilengkapi kuota 5-7 buku selama 14 hari serta fasilitas RFID Book Drop 24 Jam.',
        'cta_text'    => 'Panduan Peminjaman',
        'cta_url'     => home_url('/layanan/#panduan-peminjaman'),
    ],
    [
        'id'          => 'bebas-pustaka',
        'aliases'     => ['ajukan-bebas-pustaka'],
        'category'    => 'bebas-pustaka',
        'title'       => 'Layanan Bebas Pustaka Online',
        'icon'        => 'fa-solid fa-file-circle-check',
        'tags'        => ['Online 100%', 'Syarat Wisuda'],
        'description' => 'Layanan penerbitan surat bebas tanggungan perpustakaan terintegrasi secara daring sebagai syarat wajib pendaftaran yudisium, wisuda, atau pengunduran diri.',
        'cta_text'    => 'Ajukan Bebas Pustaka',
        'cta_url'     => home_url('/layanan/#ajukan-bebas-pustaka'),
    ],
    [
        'id'          => 'turnitin',
        'aliases'     => [],
        'category'    => 'riset',
        'title'       => 'Uji Kemiripan Naskah (Turnitin)',
        'icon'        => 'fa-regular fa-square-check',
        'tags'        => ['Hasil Cepat', 'Standar Kampus'],
        'description' => 'Pemeriksaan similarity index karya ilmiah tugas akhir, tesis, dan naskah publikasi untuk memastikan orisinalitas serta mencegah plagiarisme akademik.',
        'cta_text'    => 'Kirim Naskah Cek',
        'cta_url'     => home_url('/layanan/#turnitin'),
    ],
    [
        'id'          => 'bimtek',
        'aliases'     => ['jadwal-bimtek'],
        'category'    => 'riset',
        'title'       => 'Literasi Informasi & Bimtek',
        'icon'        => 'fa-solid fa-chalkboard-user',
        'tags'        => ['Reguler & Khusus', 'Gratis Sivitas'],
        'description' => 'Program pelatihan penelusuran database ilmiah, penggunaan reference manager (Mendeley & Zotero), dan strategi penulisan karya ilmiah bereputasi.',
        'cta_text'    => 'Jadwal & Daftar Kelas',
        'cta_url'     => home_url('/layanan/#jadwal-bimtek'),
    ],
    [
        'id'          => 'ask-librarian',
        'aliases'     => [],
        'category'    => 'riset',
        'title'       => 'Konsultasi Riset (Ask Librarian)',
        'icon'        => 'fa-regular fa-comment-dots',
        'tags'        => ['WhatsApp Hotline', 'Konsultasi 1-on-1'],
        'description' => 'Pendampingan personal oleh pustakawan referensi untuk penelusuran literatur akademik, rujukan metodologi, dan pencarian artikel spesifik bidang ilmu.',
        'cta_text'    => 'Hubungi Pustakawan',
        'cta_url'     => 'https://wa.me/6282143777735',
    ],
    [
        'id'          => 'publikasi',
        'aliases'     => ['panduan-registrasi'],
        'category'    => 'riset',
        'title'       => 'Dukungan Publikasi, DOI & ORCID',
        'icon'        => 'fa-solid fa-microscope',
        'tags'        => ['Dosen & Mahasiswa', 'Riset Unggul'],
        'description' => 'Layanan pendaftaran identitas peneliti digital (ORCID iD, Scopus ID, SINTA, Google Scholar), alokasi DOI naskah, dan analisis profil sitasi bibliometrik.',
        'cta_text'    => 'Panduan Registrasi',
        'cta_url'     => home_url('/layanan/#panduan-registrasi'),
    ],
    [
        'id'          => 'reservasi',
        'aliases'     => ['reservasi-ruangan'],
        'category'    => 'fasilitas',
        'title'       => 'Reservasi Ruang & Fasilitas Belajar',
        'icon'        => 'fa-regular fa-calendar-check',
        'tags'        => ['Gedung Perpus', 'Booking Online'],
        'description' => 'Peminjaman ruang diskusi kelompok, ruang multimedia training, area belajar tenang (silent study room), dan akses international corners tematik.',
        'cta_text'    => 'Reservasi Ruangan',
        'cta_url'     => home_url('/layanan/#reservasi-ruangan'),
    ],
    [
        'id'          => 'ill',
        'aliases'     => ['ajukan-ill'],
        'category'    => 'sirkulasi',
        'title'       => 'Silang Layan Antarperpustakaan (ILL)',
        'icon'        => 'fa-solid fa-landmark',
        'tags'        => ['Jejaring Nasional', 'Koleksi Eksternal'],
        'description' => 'Kerja sama peminjaman koleksi dan penyediaan dokumen ilmiah antarperpustakaan perguruan tinggi anggota jaringan Forum Perpustakaan Perguruan Tinggi (FPPT).',
        'cta_text'    => 'Ajukan Permohonan',
        'cta_url'     => home_url('/layanan/#ajukan-ill'),
    ],
];
?>

<main id="content" class="site-main bg-[#fcfdfd] min-h-[calc(100vh-280px)] w-full max-w-full !max-w-none !p-0 !m-0" role="main" data-purpose="layanan-page">

    <!-- BEGIN: LayananHero (Node 928) -->
    <section class="relative w-full max-w-full bg-gradient-to-r from-[#58040d] via-[#880816] to-[#58040d] py-14 sm:py-16 text-center text-white overflow-hidden" data-purpose="layanan-hero">
        <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10 flex flex-col items-center justify-center space-y-3">
            <h1 class="text-2xl sm:text-[32px] font-bold text-white tracking-tight leading-tight">
                <?php esc_html_e('Layanan Perpustakaan UMM', 'hello-elementor-child'); ?>
            </h1>
            <p class="text-xs sm:text-sm text-red-200 max-w-2xl mx-auto font-normal">
                <?php esc_html_e('Portal layanan informasi terintegrasi untuk mendukung proses pembelajaran, penelitian, dan publikasi ilmiah sivitas akademika.', 'hello-elementor-child'); ?>
            </p>

            <!-- Status Badges (Node 932) -->
            <div class="flex flex-wrap items-center justify-center gap-2.5 sm:gap-3 pt-2" data-purpose="hero-status-badges">
                <span class="inline-flex items-center bg-white/12 rounded-full px-3.5 py-1 text-white text-[11px] font-medium tracking-normal backdrop-blur-sm">
                    ✔ Layanan Sirkulasi Buka
                </span>
                <span class="inline-flex items-center bg-white/12 rounded-full px-3.5 py-1 text-white text-[11px] font-medium tracking-normal backdrop-blur-sm">
                    ⚡ Akses Digital &amp; E-Resources 24/7
                </span>
                <span class="inline-flex items-center bg-white/12 rounded-full px-3.5 py-1 text-white text-[11px] font-medium tracking-normal backdrop-blur-sm">
                    💬 Helpdesk &amp; Konsultasi Online
                </span>
            </div>
        </div>
    </section>
    <!-- END: LayananHero -->

    <!-- BEGIN: FilterTabsBar (Node 939) -->
    <section class="w-full border-b border-slate-200/80 bg-white" data-purpose="filter-tabs-section">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-3.5 flex items-center gap-2.5 overflow-x-auto no-scrollbar" role="tablist" aria-label="<?php esc_attr_e('Filter Kategori Layanan', 'hello-elementor-child'); ?>">
            <button type="button" role="tab" aria-selected="true" data-filter="all" class="tab-filter-btn flex-shrink-0 font-semibold rounded-[10px] px-4 py-2 text-[13px] transition-all bg-[#880816] text-white shadow-sm">
                <?php esc_html_e('Semua Layanan', 'hello-elementor-child'); ?>
            </button>
            <button type="button" role="tab" aria-selected="false" data-filter="sirkulasi" class="tab-filter-btn flex-shrink-0 font-medium rounded-[10px] px-4 py-2 text-[13px] transition-all bg-white text-slate-600 border border-slate-200 hover:border-slate-300 hover:text-slate-800">
                <?php esc_html_e('Sirkulasi & Peminjaman', 'hello-elementor-child'); ?>
            </button>
            <button type="button" role="tab" aria-selected="false" data-filter="riset" class="tab-filter-btn flex-shrink-0 font-medium rounded-[10px] px-4 py-2 text-[13px] transition-all bg-white text-slate-600 border border-slate-200 hover:border-slate-300 hover:text-slate-800">
                <?php esc_html_e('Dukungan Riset & Turnitin', 'hello-elementor-child'); ?>
            </button>
            <button type="button" role="tab" aria-selected="false" data-filter="bebas-pustaka" class="tab-filter-btn flex-shrink-0 font-medium rounded-[10px] px-4 py-2 text-[13px] transition-all bg-white text-slate-600 border border-slate-200 hover:border-slate-300 hover:text-slate-800">
                <?php esc_html_e('Bebas Pustaka', 'hello-elementor-child'); ?>
            </button>
            <button type="button" role="tab" aria-selected="false" data-filter="fasilitas" class="tab-filter-btn flex-shrink-0 font-medium rounded-[10px] px-4 py-2 text-[13px] transition-all bg-white text-slate-600 border border-slate-200 hover:border-slate-300 hover:text-slate-800">
                <?php esc_html_e('Fasilitas & Ruang Belajar', 'hello-elementor-child'); ?>
            </button>
        </div>
    </section>
    <!-- END: FilterTabsBar -->

    <!-- BEGIN: ServicesDirectoryGrid (Node 950) -->
    <section class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 sm:py-10" data-purpose="services-directory">
        <div id="services-grid" class="grid grid-cols-1 md:grid-cols-2 gap-5">
            <?php foreach ($layanan_items as $item) : ?>
                <article id="<?php echo esc_attr($item['id']); ?>" class="service-card bg-white rounded-2xl border border-slate-200 p-5 sm:p-[22px] flex flex-col justify-between shadow-sm hover:shadow-md transition-all duration-200 scroll-mt-24 sm:scroll-mt-28 relative" data-category="<?php echo esc_attr($item['category']); ?>" data-card-id="<?php echo esc_attr($item['id']); ?>">
                    <?php if (!empty($item['aliases'])) : ?>
                        <?php foreach ($item['aliases'] as $alias) : ?>
                            <span id="<?php echo esc_attr($alias); ?>" class="scroll-mt-24 sm:scroll-mt-28 absolute -top-0 left-0 pointer-events-none" aria-hidden="true"></span>
                        <?php endforeach; ?>
                    <?php endif; ?>
                    <div>
                        <!-- Header Row: Icon + Title & Tags -->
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

                        <!-- Description -->
                        <p class="text-xs text-slate-600 leading-relaxed mt-4 mb-5">
                            <?php echo esc_html($item['description']); ?>
                        </p>
                    </div>

                    <!-- Action Link / Button -->
                    <div>
                        <a href="<?php echo esc_url($item['cta_url']); ?>" class="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-lg bg-[#FAEAEB] text-[#880816] hover:bg-red-100/70 text-xs font-semibold transition-colors w-fit">
                            <span><?php echo esc_html($item['cta_text']); ?></span>
                            <i class="fa-solid fa-arrow-right text-[11px]"></i>
                        </a>
                    </div>
                </article>
            <?php endforeach; ?>
        </div>
    </section>
    <!-- END: ServicesDirectoryGrid -->

    <!-- BEGIN: HelpdeskHoursSection (Node 1083) -->
    <section class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 mb-12" data-purpose="helpdesk-hours-section">
        <div class="bg-slate-50 border border-slate-200 rounded-2xl p-6 sm:p-7 shadow-sm">
            <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 lg:gap-8 items-center">
                <!-- Col 1: Jam Layanan Tatap Muka -->
                <div class="lg:col-span-4">
                    <h3 class="text-base font-bold text-slate-900 mb-2">
                        <?php esc_html_e('Jam Layanan Tatap Muka', 'hello-elementor-child'); ?>
                    </h3>
                    <div class="text-xs text-slate-600 space-y-1.5 leading-relaxed">
                        <p><?php esc_html_e('Senin – Jumat : 08.00 – 18.00 WIB', 'hello-elementor-child'); ?></p>
                        <p><?php esc_html_e('Sabtu : 08.00 – 12.00 WIB', 'hello-elementor-child'); ?></p>
                        <p><?php esc_html_e('Minggu & Hari Libur Nasional : Tutup', 'hello-elementor-child'); ?></p>
                    </div>
                </div>

                <!-- Col 2: Prosedur Akses Mandiri -->
                <div class="lg:col-span-5">
                    <h3 class="text-base font-bold text-slate-900 mb-2">
                        <?php esc_html_e('Prosedur Akses Mandiri', 'hello-elementor-child'); ?>
                    </h3>
                    <ol class="text-xs text-slate-600 space-y-1.5 leading-relaxed list-decimal list-inside">
                        <li><?php esc_html_e('Siapkan KTM / Akun SSO MyUMM Anda', 'hello-elementor-child'); ?></li>
                        <li><?php esc_html_e('Gunakan anjungan mandiri untuk sirkulasi & RFID', 'hello-elementor-child'); ?></li>
                        <li><?php esc_html_e('Konsultasi langsung ke pustakawan di meja referensi', 'hello-elementor-child'); ?></li>
                    </ol>
                </div>

                <!-- Col 3: Butuh Bantuan Langsung? (Hotline WhatsApp) -->
                <div class="lg:col-span-3">
                    <div class="bg-white rounded-xl border border-red-100 p-4 text-center shadow-sm">
                        <h4 class="text-[13px] font-bold text-[#AB1121] mb-1">
                            <?php esc_html_e('Butuh Bantuan Langsung?', 'hello-elementor-child'); ?>
                        </h4>
                        <p class="text-[10px] text-slate-500 mb-3 leading-snug">
                            <?php esc_html_e('Hubungi Hotline WhatsApp Pustakawan untuk respon cepat.', 'hello-elementor-child'); ?>
                        </p>
                        <a href="https://wa.me/6282143777735" target="_blank" rel="noopener noreferrer" class="inline-flex items-center justify-center gap-2 w-full py-2.5 px-3 bg-[#880816] hover:bg-brand-red text-white text-xs font-bold rounded-lg shadow-sm transition-colors">
                            <i class="fa-brands fa-whatsapp text-sm"></i>
                            <span>+62 821 4377 7735</span>
                        </a>
                    </div>
                </div>
            </div>
        </div>
    </section>
    <!-- END: HelpdeskHoursSection -->

</main>

<script>
document.addEventListener('DOMContentLoaded', function() {
    var tabButtons = document.querySelectorAll('.tab-filter-btn');
    var serviceCards = document.querySelectorAll('.service-card');

    if (!tabButtons.length || !serviceCards.length) return;

    var activeClasses = ['bg-[#880816]', 'text-white', 'shadow-sm', 'font-semibold'];
    var inactiveClasses = ['bg-white', 'text-slate-600', 'border', 'border-slate-200', 'hover:border-slate-300', 'hover:text-slate-800', 'font-medium'];
    var highlightClasses = ['ring-2', 'ring-[#880816]', 'ring-offset-2', 'bg-red-50/40'];

    var serviceMap = {
        'sirkulasi': { id: 'sirkulasi', category: 'sirkulasi' },
        'panduan-peminjaman': { id: 'sirkulasi', category: 'sirkulasi' },
        'bebas-pustaka': { id: 'bebas-pustaka', category: 'bebas-pustaka' },
        'ajukan-bebas-pustaka': { id: 'bebas-pustaka', category: 'bebas-pustaka' },
        'turnitin': { id: 'turnitin', category: 'riset' },
        'bimtek': { id: 'bimtek', category: 'riset' },
        'jadwal-bimtek': { id: 'bimtek', category: 'riset' },
        'ask-librarian': { id: 'ask-librarian', category: 'riset' },
        'publikasi': { id: 'publikasi', category: 'riset' },
        'panduan-registrasi': { id: 'publikasi', category: 'riset' },
        'reservasi': { id: 'reservasi', category: 'fasilitas' },
        'reservasi-ruangan': { id: 'reservasi', category: 'fasilitas' },
        'ill': { id: 'ill', category: 'sirkulasi' },
        'ajukan-ill': { id: 'ill', category: 'sirkulasi' }
    };

    var highlightTimeout = null;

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

    function highlightCard(card) {
        if (highlightTimeout) {
            clearTimeout(highlightTimeout);
        }
        serviceCards.forEach(function(c) {
            highlightClasses.forEach(function(cls) { c.classList.remove(cls); });
        });
        highlightClasses.forEach(function(cls) { card.classList.add(cls); });
        highlightTimeout = setTimeout(function() {
            highlightClasses.forEach(function(cls) { card.classList.remove(cls); });
        }, 2000);
    }

    function handleHashNavigation() {
        var hash = window.location.hash ? window.location.hash.substring(1) : '';
        if (!hash) return;

        var target = serviceMap[hash];
        if (target) {
            filterServices(target.category);
            var card = document.getElementById(target.id);
            if (card) {
                setTimeout(function() {
                    card.scrollIntoView({ behavior: 'smooth' });
                    highlightCard(card);
                }, 50);
            }
        } else if (validCategories.indexOf(hash) !== -1) {
            filterServices(hash);
        }
    }

    tabButtons.forEach(function(btn) {
        btn.addEventListener('click', function(e) {
            e.preventDefault();
            var filter = btn.getAttribute('data-filter');
            filterServices(filter);
        });
    });

    // Check URL query param for initial category filter
    var validCategories = ['all', 'sirkulasi', 'riset', 'bebas-pustaka', 'fasilitas'];
    var urlParams = new URLSearchParams(window.location.search);
    var initialCategory = urlParams.get('filter') || urlParams.get('category');

    if (initialCategory && validCategories.indexOf(initialCategory) !== -1) {
        filterServices(initialCategory);
    }

    // Coordinated anchor navigation and filter synchronization
    handleHashNavigation();
    window.addEventListener('hashchange', handleHashNavigation);
});
</script>

<?php
get_footer();
