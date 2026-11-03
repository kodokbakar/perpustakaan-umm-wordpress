<?php
/**
 * Archive Template for library_collection (Halaman Koleksi Perpustakaan)
 *
 * @package HelloElementorChild
 */

if (!defined('ABSPATH')) {
    exit;
}

get_header();

// Gradient mappings for collection card covers based on taxonomy slug
$gradient_map = [
    'book'       => 'from-[#880816] to-[#ab1121]',
    'repository' => 'from-[#0f172a] to-[#1e293b]',
    'journal'    => 'from-[#1e40af] to-[#3b82f6]',
    'thesis'     => 'from-[#065f46] to-[#10b981]',
];

// Query 8 curated collection posts
$curated_query = new WP_Query([
    'post_type'      => 'library_collection',
    'posts_per_page' => 8,
    'post_status'    => 'publish',
    'orderby'        => 'date',
    'order'          => 'DESC',
]);

// If database was empty, seed and retry query
if (!$curated_query->have_posts() && class_exists('UMM_CPT_Collections')) {
    UMM_CPT_Collections::maybe_seed();
    $curated_query = new WP_Query([
        'post_type'      => 'library_collection',
        'posts_per_page' => 8,
        'post_status'    => 'publish',
        'orderby'        => 'date',
        'order'          => 'DESC',
    ]);
}
?>

<main id="content" class="site-main bg-[#fcfdfd] min-h-[calc(100vh-280px)] w-full max-w-full !max-w-none !p-0 !m-0" role="main" data-purpose="koleksi-page">

    <!-- BEGIN: KoleksiHero -->
    <section class="relative w-full max-w-full bg-gradient-to-r from-[#58040d] via-[#880816] to-[#58040d] py-14 sm:py-16 overflow-hidden" data-purpose="koleksi-hero">
        <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 text-center relative z-10">
            <h1 class="text-3xl sm:text-[32px] font-bold text-white tracking-tight leading-tight">
                <?php esc_html_e('Koleksi & Sumber Daya Perpustakaan', 'hello-elementor-child'); ?>
            </h1>
            <p class="mt-2 text-sm text-red-200 max-w-2xl mx-auto font-normal">
                <?php esc_html_e('Jelajahi lebih dari 200.000 judul buku, karya ilmiah repository, e-journal, dan database internasional.', 'hello-elementor-child'); ?>
            </p>

            <form role="search" method="get" action="<?php echo esc_url(home_url('/')); ?>" class="mt-6 max-w-xl sm:max-w-2xl mx-auto">
                <input type="hidden" name="post_type" value="library_collection">
                <div class="relative flex items-center bg-white rounded-xl shadow-xl p-1.5 focus-within:ring-2 focus-within:ring-brand-red/30 transition-all">
                    <div class="pl-3.5 pr-2 text-slate-400">
                        <i class="fa-solid fa-magnifying-glass text-sm"></i>
                    </div>
                    <input type="text" name="s" placeholder="<?php esc_attr_e('Cari judul buku, topik karya ilmiah, jurnal...', 'hello-elementor-child'); ?>" class="w-full py-2 px-1 text-xs sm:text-sm text-slate-800 placeholder-slate-400 bg-transparent border-0 border-none outline-none focus:outline-none focus:ring-0 shadow-none" aria-label="<?php esc_attr_e('Pencarian koleksi', 'hello-elementor-child'); ?>">
                    <button type="submit" class="bg-brand-crimson hover:bg-brand-red text-white text-xs sm:text-sm font-semibold px-5 sm:px-6 py-2.5 rounded-lg transition-colors flex-shrink-0 shadow-sm">
                        <?php esc_html_e('Cari', 'hello-elementor-child'); ?>
                    </button>
                </div>
            </form>
        </div>
    </section>
    <!-- END: KoleksiHero -->

    <!-- BEGIN: MajorCategories -->
    <section class="py-10 sm:py-12 bg-white" data-purpose="major-categories">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
                <!-- Category 1: Buku & Cetak -->
                <div class="category-card bg-white rounded-2xl border border-slate-200 p-5 flex flex-col justify-between shadow-sm hover:shadow-md transition-shadow">
                    <div>
                        <div class="flex items-center justify-between mb-4">
                            <div class="w-[42px] h-[42px] rounded-full bg-[#FAEAEB] flex items-center justify-center text-brand-red">
                                <i class="fa-solid fa-book-open text-base"></i>
                            </div>
                            <span class="inline-flex items-center px-2 py-0.5 rounded text-xs font-medium bg-slate-50 border border-slate-100 text-slate-600">
                                <?php esc_html_e('150.000+ Judul', 'hello-elementor-child'); ?>
                            </span>
                        </div>
                        <h2 class="text-[15px] font-bold text-slate-900 mb-1">
                            <?php esc_html_e('Koleksi Buku & Cetak', 'hello-elementor-child'); ?>
                        </h2>
                        <p class="text-[11px] text-slate-500 leading-4">
                            <?php esc_html_e('Buku teks, referensi umum, dan tandon di perpustakaan fisik.', 'hello-elementor-child'); ?>
                        </p>
                    </div>
                    <div class="mt-4 pt-2">
                        <a href="<?php echo esc_url(home_url('/?s=&post_type=library_collection&collection_type=book')); ?>" class="inline-flex items-center space-x-1.5 text-xs font-bold text-brand-red hover:underline group">
                            <span><?php esc_html_e('Buka OPAC', 'hello-elementor-child'); ?></span>
                            <span class="transition-transform group-hover:translate-x-0.5">&rarr;</span>
                        </a>
                    </div>
                </div>

                <!-- Category 2: UMM Repository -->
                <div class="category-card bg-white rounded-2xl border border-slate-200 p-5 flex flex-col justify-between shadow-sm hover:shadow-md transition-shadow">
                    <div>
                        <div class="flex items-center justify-between mb-4">
                            <div class="w-[42px] h-[42px] rounded-full bg-[#FAEAEB] flex items-center justify-center text-brand-red">
                                <i class="fa-solid fa-file-lines text-base"></i>
                            </div>
                            <span class="inline-flex items-center px-2 py-0.5 rounded text-xs font-medium bg-slate-50 border border-slate-100 text-slate-600">
                                <?php esc_html_e('25.000+ Karya', 'hello-elementor-child'); ?>
                            </span>
                        </div>
                        <h2 class="text-[15px] font-bold text-slate-900 mb-1">
                            <?php esc_html_e('UMM Repository', 'hello-elementor-child'); ?>
                        </h2>
                        <p class="text-[11px] text-slate-500 leading-4">
                            <?php esc_html_e('Skripsi, tesis, disertasi, dan laporan penelitian dosen & mahasiswa.', 'hello-elementor-child'); ?>
                        </p>
                    </div>
                    <div class="mt-4 pt-2">
                        <a href="<?php echo esc_url(home_url('/?s=&post_type=library_collection&collection_type=repository')); ?>" class="inline-flex items-center space-x-1.5 text-xs font-bold text-brand-red hover:underline group">
                            <span><?php esc_html_e('Buka Repository', 'hello-elementor-child'); ?></span>
                            <span class="transition-transform group-hover:translate-x-0.5">&rarr;</span>
                        </a>
                    </div>
                </div>

                <!-- Category 3: E-Journal & Database -->
                <div class="category-card bg-white rounded-2xl border border-slate-200 p-5 flex flex-col justify-between shadow-sm hover:shadow-md transition-shadow">
                    <div>
                        <div class="flex items-center justify-between mb-4">
                            <div class="w-[42px] h-[42px] rounded-full bg-[#FAEAEB] flex items-center justify-center text-brand-red">
                                <i class="fa-solid fa-globe text-base"></i>
                            </div>
                            <span class="inline-flex items-center px-2 py-0.5 rounded text-xs font-medium bg-slate-50 border border-slate-100 text-slate-600">
                                <?php esc_html_e('70+ Database', 'hello-elementor-child'); ?>
                            </span>
                        </div>
                        <h2 class="text-[15px] font-bold text-slate-900 mb-1">
                            <?php esc_html_e('E-Journal & Database', 'hello-elementor-child'); ?>
                        </h2>
                        <p class="text-[11px] text-slate-500 leading-4">
                            <?php esc_html_e('Jurnal terakreditasi SINTA, Scopus, dan database langganan resmi.', 'hello-elementor-child'); ?>
                        </p>
                    </div>
                    <div class="mt-4 pt-2">
                        <a href="<?php echo esc_url(home_url('/?s=&post_type=library_collection&collection_type=journal')); ?>" class="inline-flex items-center space-x-1.5 text-xs font-bold text-brand-red hover:underline group">
                            <span><?php esc_html_e('Akses E-Resources', 'hello-elementor-child'); ?></span>
                            <span class="transition-transform group-hover:translate-x-0.5">&rarr;</span>
                        </a>
                    </div>
                </div>

                <!-- Category 4: e-Thesis & Tugas Akhir -->
                <div class="category-card bg-white rounded-2xl border border-slate-200 p-5 flex flex-col justify-between shadow-sm hover:shadow-md transition-shadow">
                    <div>
                        <div class="flex items-center justify-between mb-4">
                            <div class="w-[42px] h-[42px] rounded-full bg-[#FAEAEB] flex items-center justify-center text-brand-red">
                                <i class="fa-solid fa-graduation-cap text-base"></i>
                            </div>
                            <span class="inline-flex items-center px-2 py-0.5 rounded text-xs font-medium bg-slate-50 border border-slate-100 text-slate-600">
                                <?php esc_html_e('Fulltext Digital', 'hello-elementor-child'); ?>
                            </span>
                        </div>
                        <h2 class="text-[15px] font-bold text-slate-900 mb-1">
                            <?php esc_html_e('e-Thesis & Tugas Akhir', 'hello-elementor-child'); ?>
                        </h2>
                        <p class="text-[11px] text-slate-500 leading-4">
                            <?php esc_html_e('Katalog tugas akhir dan naskah publikasi program diploma hingga doktor.', 'hello-elementor-child'); ?>
                        </p>
                    </div>
                    <div class="mt-4 pt-2">
                        <a href="<?php echo esc_url(home_url('/?s=&post_type=library_collection&collection_type=thesis')); ?>" class="inline-flex items-center space-x-1.5 text-xs font-bold text-brand-red hover:underline group">
                            <span><?php esc_html_e('Cari e-Thesis', 'hello-elementor-child'); ?></span>
                            <span class="transition-transform group-hover:translate-x-0.5">&rarr;</span>
                        </a>
                    </div>
                </div>
            </div>
        </div>
    </section>
    <!-- END: MajorCategories -->

    <!-- BEGIN: CuratedCollections -->
    <section class="py-12 sm:py-14 bg-slate-50/70 border-y border-slate-200/60" data-purpose="curated-collections">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <!-- Header with Title & Filter Pills -->
            <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-6 sm:mb-8">
                <h2 class="text-xl sm:text-[22px] font-bold text-slate-900 tracking-tight">
                    <?php esc_html_e('Koleksi Terpopuler & Terbaru', 'hello-elementor-child'); ?>
                </h2>
                <div class="flex items-center gap-2 overflow-x-auto pb-1" id="curated-filter-pills" role="tablist" aria-label="<?php esc_attr_e('Filter Koleksi', 'hello-elementor-child'); ?>">
                    <button type="button" class="curated-filter-pill px-3.5 py-1.5 rounded-lg text-xs font-semibold transition-all bg-brand-crimson text-white shadow-sm" data-filter="all" role="tab" aria-selected="true">
                        <?php esc_html_e('Semua', 'hello-elementor-child'); ?>
                    </button>
                    <button type="button" class="curated-filter-pill px-3.5 py-1.5 rounded-lg text-xs font-medium transition-all bg-white text-slate-600 hover:text-brand-crimson hover:bg-slate-50 border border-slate-200" data-filter="book" role="tab" aria-selected="false">
                        <?php esc_html_e('Buku Teks', 'hello-elementor-child'); ?>
                    </button>
                    <button type="button" class="curated-filter-pill px-3.5 py-1.5 rounded-lg text-xs font-medium transition-all bg-white text-slate-600 hover:text-brand-crimson hover:bg-slate-50 border border-slate-200" data-filter="repository" role="tab" aria-selected="false">
                        <?php esc_html_e('Repository', 'hello-elementor-child'); ?>
                    </button>
                    <button type="button" class="curated-filter-pill px-3.5 py-1.5 rounded-lg text-xs font-medium transition-all bg-white text-slate-600 hover:text-brand-crimson hover:bg-slate-50 border border-slate-200" data-filter="journal" role="tab" aria-selected="false">
                        <?php esc_html_e('E-Journal', 'hello-elementor-child'); ?>
                    </button>
                </div>
            </div>

            <!-- Curated 8 Cards Grid -->
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5 sm:gap-6" id="curated-collections-grid">
                <?php
                if ($curated_query->have_posts()) :
                    while ($curated_query->have_posts()) :
                        $curated_query->the_post();
                        $post_id      = get_the_ID();
                        $terms        = get_the_terms($post_id, 'collection_type');
                        $type_name    = (!empty($terms) && !is_wp_error($terms)) ? $terms[0]->name : __('Koleksi', 'hello-elementor-child');
                        $type_slug    = (!empty($terms) && !is_wp_error($terms)) ? $terms[0]->slug : 'other';
                        $author       = get_post_meta($post_id, '_umm_author', true) ?: '-';
                        $availability = get_post_meta($post_id, '_umm_availability', true) ?: '-';
                        $link         = get_post_meta($post_id, '_umm_link', true);
                        $gradient     = isset($gradient_map[$type_slug]) ? $gradient_map[$type_slug] : 'from-[#58040d] to-[#880816]';
                        ?>
                        <article class="curated-collection-card bg-white rounded-xl border border-slate-200/90 overflow-hidden shadow-sm hover:shadow-md transition-all flex flex-col group" data-type="<?php echo esc_attr($type_slug); ?>">
                            <!-- Cover 90px -->
                            <div class="h-[90px] relative w-full overflow-hidden flex items-start justify-start p-2.5 bg-gradient-to-br <?php echo esc_attr($gradient); ?>">
                                <span class="collection-badge inline-flex items-center px-2 py-0.5 rounded text-[10px] font-bold bg-black/50 text-white backdrop-blur-sm">
                                    <?php echo esc_html($type_name); ?>
                                </span>
                            </div>

                            <!-- Content Area 105px -->
                            <div class="p-3.5 flex-1 flex flex-col justify-between">
                                <h3 class="text-xs font-bold text-slate-900 line-clamp-2 leading-4 mb-2 group-hover:text-brand-crimson transition-colors">
                                    <?php if (!empty($link) && $link !== '#') : ?>
                                        <a href="<?php echo esc_url($link); ?>" target="_blank" rel="noopener noreferrer">
                                            <?php the_title(); ?>
                                        </a>
                                    <?php else : ?>
                                        <a href="<?php the_permalink(); ?>">
                                            <?php the_title(); ?>
                                        </a>
                                    <?php endif; ?>
                                </h3>

                                <div class="flex items-center justify-between text-[10px] text-slate-500 mt-auto pt-2 border-t border-slate-50 gap-2">
                                    <span class="truncate text-slate-500 font-normal" title="<?php echo esc_attr($author); ?>">
                                        <?php echo esc_html($author); ?>
                                    </span>
                                    <span class="font-semibold text-emerald-700 flex-shrink-0">
                                        <?php echo esc_html($availability); ?>
                                    </span>
                                </div>
                            </div>
                        </article>
                    <?php
                    endwhile;
                    wp_reset_postdata();
                else :
                    ?>
                    <div class="col-span-full py-8 text-center text-sm text-slate-500">
                        <?php esc_html_e('Belum ada koleksi yang tersedia.', 'hello-elementor-child'); ?>
                    </div>
                <?php endif; ?>
            </div>
        </div>
    </section>
    <!-- END: CuratedCollections -->

    <!-- BEGIN: AccessGuides -->
    <section class="py-12 sm:py-14 bg-white" data-purpose="access-guides">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
                <!-- Guide 1 -->
                <div class="guide-card bg-slate-50 rounded-2xl border border-slate-100 p-5 flex items-start space-x-3.5 shadow-sm">
                    <div class="w-11 h-11 rounded-full bg-[#FAEAEB] flex items-center justify-center text-brand-red flex-shrink-0 mt-0.5">
                        <i class="fa-solid fa-bookmark text-base"></i>
                    </div>
                    <div>
                        <h3 class="text-sm font-bold text-slate-900 mb-1">
                            <?php esc_html_e('Peminjaman Mandiri', 'hello-elementor-child'); ?>
                        </h3>
                        <p class="text-[11px] text-slate-500 leading-relaxed">
                            <?php esc_html_e('Layanan sirkulasi lantai 2 dengan kuota hingga 5 buku dan masa pinjam 14 hari kerja.', 'hello-elementor-child'); ?>
                        </p>
                    </div>
                </div>

                <!-- Guide 2 -->
                <div class="guide-card bg-slate-50 rounded-2xl border border-slate-100 p-5 flex items-start space-x-3.5 shadow-sm">
                    <div class="w-11 h-11 rounded-full bg-[#FAEAEB] flex items-center justify-center text-brand-red flex-shrink-0 mt-0.5">
                        <i class="fa-solid fa-shield-halved text-base"></i>
                    </div>
                    <div>
                        <h3 class="text-sm font-bold text-slate-900 mb-1">
                            <?php esc_html_e('Akses E-Resources Remote', 'hello-elementor-child'); ?>
                        </h3>
                        <p class="text-[11px] text-slate-500 leading-relaxed">
                            <?php esc_html_e('Gunakan autentikasi SSO MyUMM atau konfigurasi proxy kampus untuk akses luar jaringan.', 'hello-elementor-child'); ?>
                        </p>
                    </div>
                </div>

                <!-- Guide 3 -->
                <div class="guide-card bg-slate-50 rounded-2xl border border-slate-100 p-5 flex items-start space-x-3.5 shadow-sm">
                    <div class="w-11 h-11 rounded-full bg-[#FAEAEB] flex items-center justify-center text-brand-red flex-shrink-0 mt-0.5">
                        <i class="fa-solid fa-cloud-arrow-up text-base"></i>
                    </div>
                    <div>
                        <h3 class="text-sm font-bold text-slate-900 mb-1">
                            <?php esc_html_e('Unggah Mandiri Karya Ilmiah', 'hello-elementor-child'); ?>
                        </h3>
                        <p class="text-[11px] text-slate-500 leading-relaxed">
                            <?php esc_html_e('Prosedur serah simpan digital skripsi/tesis untuk keperluan bebas pustaka dan wisuda.', 'hello-elementor-child'); ?>
                        </p>
                    </div>
                </div>
            </div>
        </div>
    </section>
    <!-- END: AccessGuides -->

</main>

<script>
document.addEventListener('DOMContentLoaded', function() {
    var pills = document.querySelectorAll('.curated-filter-pill');
    var cards = document.querySelectorAll('.curated-collection-card');
    
    if (!pills.length || !cards.length) return;

    pills.forEach(function(pill) {
        pill.addEventListener('click', function(e) {
            e.preventDefault();
            var filter = this.getAttribute('data-filter');
            
            pills.forEach(function(p) {
                p.classList.remove('bg-brand-crimson', 'text-white', 'shadow-sm', 'font-semibold');
                p.classList.add('bg-white', 'text-slate-600', 'border', 'border-slate-200', 'font-medium');
                p.setAttribute('aria-selected', 'false');
            });
            
            this.classList.remove('bg-white', 'text-slate-600', 'border', 'border-slate-200', 'font-medium');
            this.classList.add('bg-brand-crimson', 'text-white', 'shadow-sm', 'font-semibold');
            this.setAttribute('aria-selected', 'true');
            
            cards.forEach(function(card) {
                var cardType = card.getAttribute('data-type');
                if (filter === 'all' || cardType === filter) {
                    card.style.display = '';
                } else {
                    card.style.display = 'none';
                }
            });
        });
    });
});
</script>

<?php
get_footer();
