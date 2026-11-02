<?php
/**
 * The template for displaying search results in Perpustakaan UMM.
 *
 * @package HelloElementorChild
 */

if (!defined('ABSPATH')) {
    exit;
}

get_header();

global $wp_query;

$search_query  = get_search_query();
$current_type  = !empty($_GET['collection_type']) ? sanitize_text_field($_GET['collection_type']) : 'all';
$total_results = (int) $wp_query->found_posts;
$current_page  = max(1, (int) get_query_var('paged'));

// Taxonomy filter tabs
$tax_tabs = [
    'all'        => __('Semua', 'hello-elementor-child'),
    'book'       => __('Buku', 'hello-elementor-child'),
    'repository' => __('Repository', 'hello-elementor-child'),
    'journal'    => __('E-Journal', 'hello-elementor-child'),
    'thesis'     => __('Tesis', 'hello-elementor-child'),
];
?>

<main id="content" class="site-main bg-[#fcfdfd] min-h-[calc(100vh-280px)] py-8 sm:py-12" role="main" data-purpose="search-results-page">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <!-- Page Header & Search Bar -->
        <div class="max-w-3xl mx-auto text-center mb-8">
            <h1 class="text-2xl sm:text-3xl font-extrabold text-slate-900 tracking-tight">
                <?php esc_html_e('Pencarian Koleksi Perpustakaan', 'hello-elementor-child'); ?>
            </h1>
            <p class="mt-2 text-xs sm:text-sm text-slate-500">
                <?php if (!empty($search_query)) : ?>
                    <?php printf(esc_html__('Menampilkan hasil pencarian untuk "%s"', 'hello-elementor-child'), '<span class="font-semibold text-slate-800">' . esc_html($search_query) . '</span>'); ?>
                <?php else : ?>
                    <?php esc_html_e('Katalog terintegrasi buku, repository, tesis, dan e-journal Universitas Muhammadiyah Malang.', 'hello-elementor-child'); ?>
                <?php endif; ?>
            </p>

            <!-- Search Form on Search Page -->
            <form method="get" action="<?php echo esc_url(home_url('/')); ?>" class="mt-6" role="search">
                <input type="hidden" name="post_type" value="library_collection">
                <?php if ($current_type !== 'all') : ?>
                    <input type="hidden" name="collection_type" value="<?php echo esc_attr($current_type); ?>">
                <?php endif; ?>
                <div class="relative flex items-center bg-white rounded-2xl shadow-md border border-slate-200 p-2 focus-within:ring-2 focus-within:ring-brand-red focus-within:border-brand-red transition-all">
                    <div class="pl-3.5 pr-2.5 text-slate-400">
                        <i class="fa-solid fa-magnifying-glass text-base"></i>
                    </div>
                    <input type="text" name="s" value="<?php echo esc_attr($search_query); ?>" placeholder="<?php esc_attr_e('Cari judul buku, pengarang, nomor panggil...', 'hello-elementor-child'); ?>" class="umm-search-page-input w-full py-2.5 text-xs sm:text-sm text-slate-800 placeholder-slate-400 bg-transparent border-0 border-none outline-none focus:border-none focus:outline-none focus:ring-0 shadow-none focus:shadow-none" style="border: none !important; outline: none !important; box-shadow: none !important;" aria-label="<?php esc_attr_e('Kata kunci pencarian', 'hello-elementor-child'); ?>">
                    <button type="submit" class="bg-brand-crimson hover:bg-brand-red text-white text-xs sm:text-sm font-semibold px-5 sm:px-6 py-2.5 rounded-xl transition-all shadow-sm flex-shrink-0">
                        <?php esc_html_e('Cari', 'hello-elementor-child'); ?>
                    </button>
                </div>
            </form>
        </div>

        <!-- Taxonomy Filter Tabs (collection_type) -->
        <div class="collection-filter-tabs flex items-center justify-center sm:justify-start overflow-x-auto gap-2 pb-4 mb-6 border-b border-slate-200/80">
            <?php foreach ($tax_tabs as $slug => $label) : ?>
                <?php
                $is_active = ($current_type === $slug);
                $tab_url = add_query_arg([
                    's'               => !empty($search_query) ? $search_query : false,
                    'post_type'       => 'library_collection',
                    'collection_type' => ($slug === 'all') ? false : $slug,
                    'paged'           => false,
                ], home_url('/'));
                ?>
                <a href="<?php echo esc_url($tab_url); ?>" data-type="<?php echo esc_attr($slug); ?>" class="filter-tab-pill px-4 py-2 rounded-xl text-xs sm:text-sm font-semibold transition-all whitespace-nowrap <?php echo $is_active ? 'bg-brand-crimson text-white shadow-sm' : 'bg-white text-slate-600 hover:text-brand-crimson hover:bg-slate-50 border border-slate-200'; ?>">
                    <?php echo esc_html($label); ?>
                </a>
            <?php endforeach; ?>
        </div>

        <!-- Result Stats & Info -->
        <div class="flex items-center justify-between text-xs text-slate-500 mb-6">
            <div class="search-result-count">
                <?php printf(esc_html__('Ditemukan %d koleksi', 'hello-elementor-child'), $total_results); ?>
                <?php if ($wp_query->max_num_pages > 1) : ?>
                    <span class="ml-1">• <?php printf(esc_html__('Halaman %d dari %d', 'hello-elementor-child'), $current_page, $wp_query->max_num_pages); ?></span>
                <?php endif; ?>
            </div>
        </div>

        <!-- Results List -->
        <?php if (have_posts()) : ?>
            <div class="search-results-list space-y-4">
                <?php while (have_posts()) : the_post(); ?>
                    <?php
                    $post_id      = get_the_ID();
                    $terms        = get_the_terms($post_id, 'collection_type');
                    $type_name    = (!empty($terms) && !is_wp_error($terms)) ? $terms[0]->name : __('Koleksi', 'hello-elementor-child');
                    $type_slug    = (!empty($terms) && !is_wp_error($terms)) ? $terms[0]->slug : '';
                    $author       = get_post_meta($post_id, '_umm_author', true) ?: '-';
                    $year         = get_post_meta($post_id, '_umm_year', true) ?: '-';
                    $call_number  = get_post_meta($post_id, '_umm_call_number', true) ?: '-';
                    $availability = get_post_meta($post_id, '_umm_availability', true) ?: '-';
                    $location     = get_post_meta($post_id, '_umm_location', true) ?: '-';
                    $link         = get_post_meta($post_id, '_umm_link', true);
                    ?>
                    <article class="search-result-card bg-white rounded-2xl border border-slate-200/90 shadow-sm hover:shadow-md transition-all p-5 sm:p-6 group">
                        <div class="flex flex-col sm:flex-row sm:items-start sm:justify-between gap-4">
                            <div class="flex-1 min-w-0">
                                <div class="flex items-center gap-2 mb-2">
                                    <span class="collection-type-badge inline-flex items-center px-2.5 py-0.5 rounded-full text-[11px] font-semibold bg-red-50 text-brand-crimson border border-red-100">
                                        <?php echo esc_html($type_name); ?>
                                    </span>
                                    <?php if ($year !== '-') : ?>
                                        <span class="text-xs text-slate-400 font-medium"><?php echo esc_html($year); ?></span>
                                    <?php endif; ?>
                                </div>
                                
                                <h2 class="text-base sm:text-lg font-bold text-slate-900 group-hover:text-brand-crimson transition-colors leading-snug">
                                    <?php if (!empty($link) && $link !== '#') : ?>
                                        <a href="<?php echo esc_url($link); ?>" target="_blank" rel="noopener noreferrer">
                                            <?php the_title(); ?>
                                        </a>
                                    <?php else : ?>
                                        <a href="<?php the_permalink(); ?>">
                                            <?php the_title(); ?>
                                        </a>
                                    <?php endif; ?>
                                </h2>

                                <div class="metadata-grid mt-4 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2.5 text-xs text-slate-600">
                                    <div class="flex items-start gap-1.5 metadata-author">
                                        <span class="font-semibold text-slate-700 flex-shrink-0">Penulis:</span>
                                        <span class="text-slate-800 line-clamp-1"><?php echo esc_html($author); ?></span>
                                    </div>
                                    <div class="flex items-start gap-1.5 metadata-year">
                                        <span class="font-semibold text-slate-700 flex-shrink-0">Tahun:</span>
                                        <span class="text-slate-800"><?php echo esc_html($year); ?></span>
                                    </div>
                                    <div class="flex items-start gap-1.5 metadata-call-number">
                                        <span class="font-semibold text-slate-700 flex-shrink-0">Nomor Panggil:</span>
                                        <span class="font-mono bg-slate-100 text-slate-800 px-1.5 py-0.5 rounded text-[11px]"><?php echo esc_html($call_number); ?></span>
                                    </div>
                                    <div class="flex items-start gap-1.5 metadata-availability">
                                        <span class="font-semibold text-slate-700 flex-shrink-0">Status Ketersediaan:</span>
                                        <span class="text-emerald-700 font-medium"><?php echo esc_html($availability); ?></span>
                                    </div>
                                    <div class="flex items-start gap-1.5 metadata-location sm:col-span-2">
                                        <span class="font-semibold text-slate-700 flex-shrink-0">Lokasi Rak:</span>
                                        <span class="text-slate-800"><?php echo esc_html($location); ?></span>
                                    </div>
                                </div>
                            </div>

                            <?php if (!empty($link) && $link !== '#') : ?>
                                <div class="flex-shrink-0 sm:self-center mt-2 sm:mt-0">
                                    <a href="<?php echo esc_url($link); ?>" target="_blank" rel="noopener noreferrer" class="inline-flex items-center space-x-1.5 px-4 py-2 rounded-xl text-xs font-semibold bg-brand-lightRed text-brand-crimson hover:bg-brand-crimson hover:text-white transition-all shadow-sm">
                                        <span>Akses Koleksi</span>
                                        <i class="fa-solid fa-arrow-up-right-from-square text-[10px]"></i>
                                    </a>
                                </div>
                            <?php endif; ?>
                        </div>
                    </article>
                <?php endwhile; ?>
            </div>

            <!-- Pagination (strictly 'Sebelumnya' and 'Selanjutnya') -->
            <?php if ($wp_query->max_num_pages > 1) : ?>
                <nav class="search-pagination flex justify-center items-center gap-2 mt-10" aria-label="<?php esc_attr_e('Navigasi Halaman', 'hello-elementor-child'); ?>">
                    <?php
                    $pagination_links = paginate_links([
                        'base'      => esc_url(add_query_arg('paged', '%#%')),
                        'format'    => '',
                        'current'   => $current_page,
                        'total'     => $wp_query->max_num_pages,
                        'prev_text' => '<i class="fa-solid fa-chevron-left mr-1 text-xs"></i> ' . esc_html__('Sebelumnya', 'hello-elementor-child'),
                        'next_text' => esc_html__('Selanjutnya', 'hello-elementor-child') . ' <i class="fa-solid fa-chevron-right ml-1 text-xs"></i>',
                        'type'      => 'array',
                    ]);

                    if (!empty($pagination_links)) {
                        foreach ($pagination_links as $link) {
                            if (strpos($link, 'current') !== false) {
                                echo str_replace('page-numbers current', 'page-numbers current px-4 py-2 rounded-xl text-xs font-bold bg-brand-crimson text-white shadow-sm', $link);
                            } else {
                                echo str_replace('page-numbers', 'page-numbers px-4 py-2 rounded-xl text-xs font-semibold bg-white border border-slate-200 text-slate-700 hover:bg-slate-50 hover:text-brand-crimson transition-colors', $link);
                            }
                        }
                    }
                    ?>
                </nav>
            <?php endif; ?>

        <?php else : ?>
            <!-- Empty State -->
            <div class="search-empty-state bg-white rounded-2xl border border-slate-200 p-8 sm:p-12 text-center max-w-xl mx-auto shadow-sm">
                <div class="w-14 h-14 mx-auto rounded-full bg-red-50 text-brand-crimson flex items-center justify-center text-xl mb-4">
                    <i class="fa-solid fa-magnifying-glass"></i>
                </div>
                <h3 class="text-base sm:text-lg font-bold text-slate-800">
                    <?php esc_html_e('Tidak ada koleksi yang ditemukan', 'hello-elementor-child'); ?>
                </h3>
                <p class="mt-2 text-xs sm:text-sm text-slate-500 leading-relaxed">
                    <?php if (!empty($search_query)) : ?>
                        <?php printf(esc_html__('Koleksi dengan kata kunci "%s" tidak ditemukan pada kategori ini.', 'hello-elementor-child'), esc_html($search_query)); ?>
                    <?php else : ?>
                        <?php esc_html_e('Belum ada koleksi yang tersedia untuk kategori yang dipilih.', 'hello-elementor-child'); ?>
                    <?php endif; ?>
                </p>
                <div class="mt-6 flex flex-wrap items-center justify-center gap-3">
                    <a href="<?php echo esc_url(home_url('/?s=&post_type=library_collection')); ?>" class="px-4 py-2 rounded-xl text-xs font-semibold bg-brand-crimson hover:bg-brand-red text-white transition-colors shadow-sm">
                        <?php esc_html_e('Lihat Semua Koleksi', 'hello-elementor-child'); ?>
                    </a>
                    <a href="<?php echo esc_url(home_url('/')); ?>" class="px-4 py-2 rounded-xl text-xs font-semibold bg-slate-100 hover:bg-slate-200 text-slate-700 transition-colors">
                        <?php esc_html_e('Kembali ke Beranda', 'hello-elementor-child'); ?>
                    </a>
                </div>
            </div>
        <?php endif; ?>
    </div>
</main>

<?php
get_footer();
