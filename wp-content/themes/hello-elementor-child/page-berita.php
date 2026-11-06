<?php
/**
 * Template Name: Halaman Berita & Informasi
 *
 * @package HelloElementorChild
 */

if (!defined('ABSPATH')) {
    exit;
}

get_header();

// 1. Parse query variables
$current_page = max(1, intval(get_query_var('paged') ?: (get_query_var('page') ?: (isset($_GET['paged']) ? $_GET['paged'] : 1))));
$current_cat  = isset($_GET['kategori']) ? sanitize_text_field($_GET['kategori']) : (isset($_GET['cat']) ? sanitize_text_field($_GET['cat']) : 'all');
$search_query = isset($_GET['s_news']) ? sanitize_text_field($_GET['s_news']) : (isset($_GET['s']) ? sanitize_text_field($_GET['s']) : '');
$sort_order   = isset($_GET['sort']) ? sanitize_text_field($_GET['sort']) : 'terbaru';

// 2. Fetch category counts for pills
$categories_to_display = [
    'berita'     => 'Berita',
    'pengumuman' => 'Pengumuman',
    'agenda'     => 'Agenda',
    'artikel'    => 'Artikel',
];

$all_post_count = (int) wp_count_posts('post')->publish;
$category_counts = ['all' => $all_post_count];
foreach ($categories_to_display as $slug => $label) {
    $term = get_term_by('slug', $slug, 'category');
    $category_counts[$slug] = $term ? (int) $term->count : 0;
}

// 3. Setup WP_Query arguments
$query_args = [
    'post_type'      => 'post',
    'post_status'    => 'publish',
    'posts_per_page' => 10,
    'paged'          => $current_page,
];

if (!empty($search_query)) {
    $query_args['s'] = $search_query;
}

if (!empty($current_cat) && $current_cat !== 'all') {
    $query_args['category_name'] = $current_cat;
}

switch ($sort_order) {
    case 'terlama':
        $query_args['orderby'] = 'date';
        $query_args['order']   = 'ASC';
        break;
    case 'title':
        $query_args['orderby'] = 'title';
        $query_args['order']   = 'ASC';
        break;
    case 'terbaru':
    default:
        $query_args['orderby'] = 'date';
        $query_args['order']   = 'DESC';
        break;
}

$berita_query = new WP_Query($query_args);
$total_posts  = (int) $berita_query->found_posts;
$max_pages    = (int) $berita_query->max_num_pages;
$start_num    = $total_posts > 0 ? (($current_page - 1) * 10) + 1 : 0;
$end_num      = min($total_posts, $current_page * 10);

// Palettes for cards cover gradient fallback matching FigCraft
$palette_gradients = [
    'from-[#880816] to-[#ab1121]', // crimson
    'from-[#0f172a] to-[#1e293b]', // slate dark
    'from-[#1e40af] to-[#3b82f6]', // blue
    'from-[#065f46] to-[#10b981]', // emerald
    'from-[#b45309] to-[#d97706]', // amber
    'from-[#4338ca] to-[#6366f1]', // indigo
    'from-[#831843] to-[#db2777]', // pink
    'from-[#0f766e] to-[#14b8a6]', // teal
    'from-[#7c2d12] to-[#c2410c]', // orange-red
    'from-[#1e293b] to-[#334155]', // charcoal
];
?>

<main id="content" class="site-main bg-[#fcfdfd] min-h-[calc(100vh-280px)] w-full max-w-full !max-w-none !p-0 !m-0" role="main" data-purpose="berita-page">

    <!-- BEGIN: News Hero Banner (FigCraft Node 1370) -->
    <section class="relative w-full max-w-full bg-[#58040D] py-12 sm:py-14 text-white overflow-hidden" data-purpose="berita-hero">
        <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 text-center relative z-10">
            <h1 class="text-2xl sm:text-3xl lg:text-[32px] font-bold text-white tracking-tight leading-tight">
                <?php esc_html_e('Berita & Informasi Terkini', 'hello-elementor-child'); ?>
            </h1>
            <p class="mt-2 text-xs sm:text-sm text-[#FECACA] max-w-2xl mx-auto font-normal">
                <?php esc_html_e('Pusat warta kegiatan, pengumuman resmi, jadwal agenda pelatihan, dan artikel edukasi Perpustakaan UMM.', 'hello-elementor-child'); ?>
            </p>

            <!-- Search Input Box (FigCraft Node 1373) -->
            <form role="search" method="get" action="<?php echo esc_url(home_url('/berita/')); ?>" class="mt-6 max-w-[540px] mx-auto">
                <?php if ($current_cat !== 'all') : ?>
                    <input type="hidden" name="kategori" value="<?php echo esc_attr($current_cat); ?>">
                <?php endif; ?>
                <?php if ($sort_order !== 'terbaru') : ?>
                    <input type="hidden" name="sort" value="<?php echo esc_attr($sort_order); ?>">
                <?php endif; ?>
                <div class="relative flex items-center bg-white rounded-xl shadow-lg p-1.5 focus-within:ring-2 focus-within:ring-brand-red/30 transition-all">
                    <div class="pl-3.5 pr-2 text-slate-400">
                        <i class="fa-solid fa-magnifying-glass text-sm"></i>
                    </div>
                    <input type="text" name="s_news" value="<?php echo esc_attr($search_query); ?>" placeholder="<?php esc_attr_e('Cari berita, pengumuman, agenda, artikel...', 'hello-elementor-child'); ?>" class="w-full py-2 px-1 text-xs sm:text-[13px] text-slate-800 placeholder-slate-400 bg-transparent border-0 border-none outline-none focus:outline-none focus:ring-0 shadow-none" aria-label="<?php esc_attr_e('Cari berita dan informasi', 'hello-elementor-child'); ?>">
                    <button type="submit" class="bg-[#880816] hover:bg-[#a00a1b] text-white text-xs font-semibold px-5 sm:px-6 py-2.5 rounded-lg transition-colors flex-shrink-0 shadow-sm">
                        <?php esc_html_e('Cari', 'hello-elementor-child'); ?>
                    </button>
                </div>
            </form>
        </div>
    </section>
    <!-- END: News Hero Banner -->

    <!-- BEGIN: Category Filter Bar (FigCraft Node 1379) -->
    <section class="border-b border-slate-200/80 bg-white" data-purpose="category-filter-bar">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4 flex flex-col md:flex-row md:items-center md:justify-between gap-4">
            <!-- Filter Pills (Node 1380) -->
            <div class="flex items-center flex-wrap gap-2" role="tablist" aria-label="<?php esc_attr_e('Kategori Berita', 'hello-elementor-child'); ?>">
                <?php
                // "Semua Kategori" Pill
                $is_all_active = ($current_cat === 'all');
                $all_url = add_query_arg(array_filter([
                    'kategori' => null,
                    's_news'   => $search_query ?: null,
                    'sort'     => $sort_order !== 'terbaru' ? $sort_order : null,
                ]), home_url('/berita/'));
                ?>
                <a href="<?php echo esc_url($all_url); ?>" class="<?php echo $is_all_active ? 'bg-[#880816] text-white shadow-sm font-semibold' : 'bg-white text-slate-600 border border-slate-200 hover:border-slate-300 font-medium'; ?> rounded-[10px] px-3.5 py-1.5 text-xs transition-colors inline-flex items-center space-x-1">
                    <span><?php esc_html_e('Semua Kategori', 'hello-elementor-child'); ?></span>
                    <span class="opacity-90">(<?php echo esc_html($category_counts['all']); ?>)</span>
                </a>

                <?php foreach ($categories_to_display as $slug => $label) :
                    $is_cat_active = ($current_cat === $slug);
                    $cat_url = add_query_arg(array_filter([
                        'kategori' => $slug,
                        's_news'   => $search_query ?: null,
                        'sort'     => $sort_order !== 'terbaru' ? $sort_order : null,
                    ]), home_url('/berita/'));
                ?>
                    <a href="<?php echo esc_url($cat_url); ?>" class="<?php echo $is_cat_active ? 'bg-[#880816] text-white shadow-sm font-semibold' : 'bg-white text-slate-600 border border-slate-200 hover:border-slate-300 font-medium'; ?> rounded-[10px] px-3.5 py-1.5 text-xs transition-colors inline-flex items-center space-x-1">
                        <span><?php echo esc_html($label); ?></span>
                        <span class="opacity-80">(<?php echo esc_html($category_counts[$slug]); ?>)</span>
                    </a>
                <?php endforeach; ?>
            </div>

            <!-- Sort Dropdown (Node 1391) -->
            <div class="flex items-center self-end md:self-center">
                <form method="get" action="<?php echo esc_url(home_url('/berita/')); ?>" id="berita-sort-form" class="inline-flex items-center">
                    <?php if ($current_cat !== 'all') : ?>
                        <input type="hidden" name="kategori" value="<?php echo esc_attr($current_cat); ?>">
                    <?php endif; ?>
                    <?php if (!empty($search_query)) : ?>
                        <input type="hidden" name="s_news" value="<?php echo esc_attr($search_query); ?>">
                    <?php endif; ?>
                    <label for="sort-select" class="sr-only"><?php esc_html_e('Urutkan', 'hello-elementor-child'); ?></label>
                    <div class="relative inline-flex items-center">
                        <select id="sort-select" name="sort" onchange="document.getElementById('berita-sort-form').submit();" class="appearance-none bg-white text-slate-600 border border-slate-200 hover:border-slate-300 rounded-lg text-xs py-1.5 pl-3 pr-8 font-medium cursor-pointer focus:outline-none focus:ring-1 focus:ring-brand-red">
                            <option value="terbaru" <?php selected($sort_order, 'terbaru'); ?>>Urutkan: Terbaru ▾</option>
                            <option value="terlama" <?php selected($sort_order, 'terlama'); ?>>Urutkan: Terlama</option>
                            <option value="title" <?php selected($sort_order, 'title'); ?>>Urutkan: Judul A-Z</option>
                        </select>
                    </div>
                </form>
            </div>
        </div>
    </section>
    <!-- END: Category Filter Bar -->

    <!-- BEGIN: 10 News Cards Grid (FigCraft Node 1392) -->
    <section class="py-8 sm:py-10" data-purpose="news-cards-grid">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <?php if ($berita_query->have_posts()) : ?>
                <div class="grid grid-cols-1 lg:grid-cols-2 gap-5" data-purpose="cards-container">
                    <?php
                    $card_idx = 0;
                    while ($berita_query->have_posts()) :
                        $berita_query->the_post();
                        $post_id = get_the_ID();
                        $cats = get_the_category();
                        $primary_cat = !empty($cats) ? $cats[0]->name : 'Berita';
                        $author_name = get_the_author();
                        $custom_author = get_post_meta($post_id, '_umm_news_author', true);
                        if (!empty($custom_author)) {
                            $display_author = $custom_author;
                        } elseif (strtolower($author_name) === 'admin' || empty($author_name)) {
                            $display_author = 'Humas Perpus';
                        } else {
                            $display_author = $author_name;
                        }
                        $agenda_date = get_post_meta($post_id, '_umm_agenda_date', true);
                        $agenda_time = get_post_meta($post_id, '_umm_agenda_time', true);
                        $agenda_location = get_post_meta($post_id, '_umm_agenda_location', true);
                        $raw_display_date = get_post_meta($post_id, '_umm_display_date', true);
                        if (!empty($raw_display_date)) {
                            $post_display_date = $raw_display_date;
                        } elseif (!empty($agenda_date) && function_exists('umm_format_agenda_display_date')) {
                            $post_display_date = umm_format_agenda_display_date($agenda_date);
                        } else {
                            $post_display_date = get_the_date('d M Y');
                        }
                        $gradient_class = $palette_gradients[$card_idx % count($palette_gradients)];
                        $badge_text = get_post_meta($post_id, '_umm_news_badge', true) ?: strtoupper($primary_cat);
                        $card_idx++;
                    ?>
                        <!-- Card Item (FigCraft Node 1394) -->
                        <article class="flex flex-col sm:flex-row bg-white rounded-2xl border border-slate-200 overflow-hidden shadow-sm hover:shadow-md transition-shadow group h-full sm:h-[195px]" data-purpose="news-card">
                            <!-- Cover Thumb (Node 1395) -->
                            <div class="relative sm:w-[190px] h-44 sm:h-auto flex-shrink-0 flex flex-col justify-start p-3 bg-gradient-to-br <?php echo esc_attr($gradient_class); ?> overflow-hidden">
                                <?php
                                $card_thumb_url = function_exists('umm_get_post_thumbnail_url')
                                    ? umm_get_post_thumbnail_url($post_id, 'medium')
                                    : get_the_post_thumbnail_url($post_id, 'medium');
                                if (!empty($card_thumb_url)) :
                                ?>
                                    <img src="<?php echo esc_url($card_thumb_url); ?>" alt="<?php echo esc_attr(get_the_title()); ?>" class="absolute inset-0 w-full h-full object-cover group-hover:scale-105 transition-transform duration-300" loading="lazy">
                                    <div class="absolute inset-0 bg-gradient-to-t from-black/60 via-black/20 to-transparent"></div>
                                <?php endif; ?>
                                <!-- Category Badge (Node 1396) -->
                                <span class="relative z-10 inline-flex items-center self-start bg-black/55 text-white text-[9px] font-bold px-2 py-0.5 rounded uppercase tracking-wider">
                                    <?php echo esc_html($badge_text); ?>
                                </span>
                            </div>

                            <!-- Content Info (Node 1398) -->
                            <div class="flex-1 flex flex-col justify-between p-4 sm:p-[18px]">
                                <div class="space-y-1.5">
                                    <h2 class="text-sm font-bold text-[#0F172A] line-clamp-2 leading-snug group-hover:text-brand-red transition-colors">
                                        <a href="<?php the_permalink(); ?>">
                                            <?php the_title(); ?>
                                        </a>
                                    </h2>
                                    <p class="text-[11px] text-[#64748B] line-clamp-2 leading-relaxed">
                                        <?php echo esc_html(wp_strip_all_tags(get_the_excerpt())); ?>
                                    </p>
                                    <?php if (!empty($agenda_time) || !empty($agenda_location)) : ?>
                                        <div class="flex items-center flex-wrap gap-x-3 gap-y-0.5 text-[10px] text-[#AB1121] font-medium pt-0.5" data-purpose="card-agenda-meta">
                                            <?php if (!empty($agenda_time)) : ?>
                                                <span><i class="fa-regular fa-clock mr-1"></i><?php echo esc_html($agenda_time); ?></span>
                                            <?php endif; ?>
                                            <?php if (!empty($agenda_location)) : ?>
                                                <span><i class="fa-solid fa-location-dot mr-1"></i><?php echo esc_html($agenda_location); ?></span>
                                            <?php endif; ?>
                                        </div>
                                    <?php endif; ?>
                                </div>
                                <div class="flex items-center justify-between pt-3 mt-3 border-t border-slate-50">
                                    <span class="text-[10px] text-[#94A3B8]">
                                        📅 <?php echo esc_html($post_display_date); ?> &nbsp;•&nbsp; <?php echo esc_html($display_author); ?>
                                    </span>
                                    <a href="<?php the_permalink(); ?>" class="text-[11px] font-semibold text-[#AB1121] hover:underline flex items-center space-x-1">
                                        <span>Baca Selengkapnya &rarr;</span>
                                    </a>
                                </div>
                            </div>
                        </article>
                    <?php endwhile; wp_reset_postdata(); ?>
                </div>

                <!-- BEGIN: Pagination Bar (FigCraft Node 1508) -->
                <div class="mt-8 pt-6 border-t border-slate-100 flex flex-col sm:flex-row items-center justify-between gap-4" data-purpose="pagination-bar">
                    <!-- Left: Counter text -->
                    <p class="text-xs text-[#64748B]">
                        Menampilkan <?php echo esc_html($start_num); ?>-<?php echo esc_html($end_num); ?> dari <?php echo esc_html($total_posts); ?> informasi
                    </p>

                    <!-- Right: Pagination Links -->
                    <?php if ($max_pages > 1) : ?>
                        <nav class="flex items-center space-x-1.5" aria-label="<?php esc_attr_e('Navigasi Halaman Berita', 'hello-elementor-child'); ?>">
                            <?php
                            // Previous Page Button
                            if ($current_page > 1) {
                                $prev_url = ($current_page == 2)
                                    ? home_url('/berita/')
                                    : home_url('/berita/page/' . ($current_page - 1) . '/');
                                $prev_url = add_query_arg(array_filter([
                                    'kategori' => $current_cat !== 'all' ? $current_cat : null,
                                    's_news'   => $search_query ?: null,
                                    'sort'     => $sort_order !== 'terbaru' ? $sort_order : null,
                                ]), $prev_url);
                                echo '<a href="' . esc_url($prev_url) . '" class="bg-white text-slate-700 border border-slate-200 hover:border-slate-300 rounded-lg px-3 py-1.5 text-xs font-medium transition-colors">‹ Sebelumnya</a>';
                            }

                            // Page Number Buttons
                            for ($i = 1; $i <= $max_pages; $i++) {
                                if ($max_pages > 7) {
                                    if ($i > 3 && $i < $max_pages - 1 && abs($i - $current_page) > 1) {
                                        if ($i == 4 || $i == $max_pages - 2) {
                                            echo '<span class="px-2 py-1.5 text-xs text-slate-400">...</span>';
                                        }
                                        continue;
                                    }
                                }

                                $page_url = ($i == 1)
                                    ? home_url('/berita/')
                                    : home_url('/berita/page/' . $i . '/');
                                $page_url = add_query_arg(array_filter([
                                    'kategori' => $current_cat !== 'all' ? $current_cat : null,
                                    's_news'   => $search_query ?: null,
                                    'sort'     => $sort_order !== 'terbaru' ? $sort_order : null,
                                ]), $page_url);

                                if ($i == $current_page) {
                                    echo '<span class="bg-[#880816] text-white font-bold rounded-lg px-3 py-1.5 text-xs shadow-sm" aria-current="page">' . $i . '</span>';
                                } else {
                                    echo '<a href="' . esc_url($page_url) . '" class="bg-white text-slate-700 border border-slate-200 hover:border-slate-300 rounded-lg px-3 py-1.5 text-xs font-medium transition-colors">' . $i . '</a>';
                                }
                            }

                            // Next Page Button
                            if ($current_page < $max_pages) {
                                $next_url = home_url('/berita/page/' . ($current_page + 1) . '/');
                                $next_url = add_query_arg(array_filter([
                                    'kategori' => $current_cat !== 'all' ? $current_cat : null,
                                    's_news'   => $search_query ?: null,
                                    'sort'     => $sort_order !== 'terbaru' ? $sort_order : null,
                                ]), $next_url);
                                echo '<a href="' . esc_url($next_url) . '" class="bg-white text-slate-700 border border-slate-200 hover:border-slate-300 rounded-lg px-3 py-1.5 text-xs font-medium transition-colors">Selanjutnya ›</a>';
                            }
                            ?>
                        </nav>
                    <?php endif; ?>
                </div>
                <!-- END: Pagination Bar -->

            <?php else : ?>
                <!-- Empty State -->
                <div class="bg-white rounded-2xl border border-slate-200 p-12 text-center max-w-xl mx-auto my-8">
                    <div class="w-14 h-14 bg-red-50 text-brand-red rounded-full flex items-center justify-center mx-auto mb-4">
                        <i class="fa-regular fa-newspaper text-2xl"></i>
                    </div>
                    <h3 class="text-base font-bold text-slate-800 mb-1">
                        <?php esc_html_e('Tidak ada informasi ditemukan', 'hello-elementor-child'); ?>
                    </h3>
                    <p class="text-xs text-slate-500 mb-6">
                        <?php esc_html_e('Tidak ada artikel atau pengumuman yang sesuai dengan kriteria filter saat ini.', 'hello-elementor-child'); ?>
                    </p>
                    <a href="<?php echo esc_url(home_url('/berita/')); ?>" class="inline-flex items-center px-4 py-2 bg-brand-crimson hover:bg-brand-red text-white text-xs font-semibold rounded-lg shadow-sm transition-colors">
                        <?php esc_html_e('Reset Filter', 'hello-elementor-child'); ?>
                    </a>
                </div>
            <?php endif; ?>
        </div>
    </section>
    <!-- END: 10 News Cards Grid -->

</main>

<?php
get_footer();
