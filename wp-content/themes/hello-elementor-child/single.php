<?php
/**
 * Single Post Template (Detail Berita & Informasi)
 * Matching FigCraft Node 1548 ("Detail Berita - Desktop")
 *
 * @package HelloElementorChild
 */

if (!defined('ABSPATH')) {
    exit;
}

get_header();

while (have_posts()) :
    the_post();
    $post_id = get_the_ID();
    $categories = get_the_category();
    $primary_cat = !empty($categories) ? $categories[0] : null;
    $primary_cat_name = $primary_cat ? $primary_cat->name : 'Berita';
    $primary_cat_slug = $primary_cat ? $primary_cat->slug : 'berita';

    // Badge text
    $badge_text = get_post_meta($post_id, '_umm_news_badge', true) ?: strtoupper($primary_cat_name);

    // Author
    $custom_author = get_post_meta($post_id, '_umm_news_author', true);
    if (!empty($custom_author)) {
        $display_author = $custom_author;
    } else {
        $author_name = get_the_author();
        $display_author = (!empty($author_name) && strtolower($author_name) !== 'admin')
            ? $author_name
            : 'Humas Perpustakaan UMM';
    }
    // Date
    $agenda_date = get_post_meta($post_id, '_umm_agenda_date', true);
    $agenda_time = get_post_meta($post_id, '_umm_agenda_time', true);
    $agenda_location = get_post_meta($post_id, '_umm_agenda_location', true);
    $raw_display_date = get_post_meta($post_id, '_umm_display_date', true);
    if (!empty($raw_display_date)) {
        $display_date = $raw_display_date;
    } elseif (!empty($agenda_date) && function_exists('umm_format_agenda_display_date')) {
        $display_date = umm_format_agenda_display_date($agenda_date);
    } else {
        $display_date = get_the_date('d M Y');
    }
    // Reading time calculation
    $content_clean = wp_strip_all_tags(get_the_content());
    $word_count = str_word_count($content_clean);
    $reading_time = max(1, (int) ceil($word_count / 150));

    // Current page URL for share buttons
    $current_url = get_permalink();
    $encoded_url = urlencode($current_url);
    $encoded_title = urlencode(get_the_title());

    // Tags
    $post_tags = get_the_tags();

    // Image caption
    $caption_text = get_post_meta($post_id, '_umm_image_caption', true);
    if (empty($caption_text)) {
        if (has_post_thumbnail()) {
            $caption_text = wp_get_attachment_caption(get_post_thumbnail_id());
        }
        if (empty($caption_text)) {
            $caption_text = 'Dokumentasi ' . get_the_title() . ' — UPT Perpustakaan UMM';
        }
    }

    // Quote callout text
    $quote_text = get_post_meta($post_id, '_umm_quote_text', true);
    $quote_author = get_post_meta($post_id, '_umm_quote_author', true);
    if (empty($quote_author)) {
        $quote_author = 'Kepala UPT Perpustakaan Universitas Muhammadiyah Malang';
    }
?>

<main id="content" class="site-main bg-[#fcfdfd] min-h-[calc(100vh-280px)] w-full max-w-full !max-w-none !p-0 !m-0" role="main" data-purpose="single-berita-page">

    <!-- BEGIN: Article Header Banner (FigCraft Node 1580) -->
    <section class="bg-white border-b border-[#F1F5F9] py-6 sm:py-8" data-purpose="article-header-banner">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 space-y-4">
            <!-- Breadcrumbs (Node 1582) -->
            <nav class="flex items-center space-x-2 text-xs text-[#64748B] flex-wrap" aria-label="<?php esc_attr_e('Breadcrumb', 'hello-elementor-child'); ?>">
                <a href="<?php echo esc_url(home_url('/')); ?>" class="hover:text-brand-red transition-colors"><?php esc_html_e('Beranda', 'hello-elementor-child'); ?></a>
                <span class="text-[#94A3B8]">&rsaquo;</span>
                <a href="<?php echo esc_url(home_url('/berita/')); ?>" class="hover:text-brand-red transition-colors"><?php esc_html_e('Berita', 'hello-elementor-child'); ?></a>
                <span class="text-[#94A3B8]">&rsaquo;</span>
                <span class="text-[#AB1121] font-semibold truncate max-w-md"><?php the_title(); ?></span>
            </nav>

            <!-- Category Badge & Title (Node 1588) -->
            <div class="space-y-3">
                <span class="inline-flex items-center bg-[#880816] text-white text-[10px] font-bold px-2.5 py-1 rounded uppercase tracking-wider">
                    <?php echo esc_html($badge_text); ?>
                </span>
                <h1 class="text-2xl sm:text-3xl font-bold text-[#0F172A] tracking-tight leading-snug">
                    <?php the_title(); ?>
                </h1>
            </div>

            <!-- Meta Bar (Node 1592) -->
            <div class="pt-2 flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3 text-xs text-[#64748B] border-t border-slate-100">
                <!-- Meta Left (Node 1593) -->
                <div class="flex items-center flex-wrap gap-4 sm:gap-6">
                    <span class="inline-flex items-center">
                        📅 &nbsp;<?php echo esc_html($display_date); ?>
                    </span>
                    <span class="inline-flex items-center">
                        👤 &nbsp;<?php echo esc_html($display_author); ?>
                    </span>
                    <span class="inline-flex items-center">
                        ⏱ &nbsp;<?php echo esc_html($reading_time); ?> Menit Baca
                    </span>
                </div>

                <!-- Meta Right: Social Share Buttons (Node 1597) -->
                <div class="flex items-center space-x-2 text-xs font-semibold text-[#AB1121]">
                    <span class="text-slate-500 font-medium mr-1">Bagikan:</span>
                    <!-- WhatsApp -->
                    <a href="<?php echo esc_url('https://api.whatsapp.com/send?text=' . $encoded_title . '%20' . $encoded_url); ?>" target="_blank" rel="noopener noreferrer" class="hover:underline font-bold px-1.5 py-0.5 rounded bg-red-50 hover:bg-red-100 transition-colors" title="Bagikan ke WhatsApp">
                        [WA]
                    </a>
                    <!-- X / Twitter -->
                    <a href="<?php echo esc_url('https://twitter.com/intent/tweet?text=' . $encoded_title . '&url=' . $encoded_url); ?>" target="_blank" rel="noopener noreferrer" class="hover:underline font-bold px-1.5 py-0.5 rounded bg-red-50 hover:bg-red-100 transition-colors" title="Bagikan ke X">
                        [X]
                    </a>
                    <!-- Facebook -->
                    <a href="<?php echo esc_url('https://www.facebook.com/sharer/sharer.php?u=' . $encoded_url); ?>" target="_blank" rel="noopener noreferrer" class="hover:underline font-bold px-1.5 py-0.5 rounded bg-red-50 hover:bg-red-100 transition-colors" title="Bagikan ke Facebook">
                        [FB]
                    </a>
                    <!-- Copy Link -->
                    <button type="button" id="copy-link-btn" onclick="navigator.clipboard.writeText(window.location.href).then(function(){var btn=document.getElementById('copy-link-btn');btn.innerText='[Tersalin!]';setTimeout(function(){btn.innerText='[Salin Tautan]';},2000);});" class="hover:underline font-bold px-1.5 py-0.5 rounded bg-red-50 hover:bg-red-100 transition-colors" title="Salin Tautan Artikel">
                        [Salin Tautan]
                    </button>
                </div>
            </div>
        </div>
    </section>
    <!-- END: Article Header Banner -->

    <!-- BEGIN: Article Body Two-Col Container (FigCraft Node 1598) -->
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 sm:py-10">
        <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">

            <!-- LEFT COLUMN: Article Content (Node 1599, 8 cols) -->
            <div class="lg:col-span-8 space-y-6">

                <!-- Featured Image Banner (Node 1600) -->
                <div class="relative w-full h-64 sm:h-96 rounded-2xl overflow-hidden bg-gradient-to-br from-[#880816] via-[#ab1121] to-[#58040d] shadow-sm flex flex-col justify-end p-5 sm:p-6" data-purpose="featured-banner">
                    <?php
                    $featured_thumb_url = function_exists('umm_get_post_thumbnail_url')
                        ? umm_get_post_thumbnail_url($post_id, 'full')
                        : get_the_post_thumbnail_url($post_id, 'full');
                    if (!empty($featured_thumb_url)) :
                    ?>
                        <img src="<?php echo esc_url($featured_thumb_url); ?>" alt="<?php echo esc_attr(get_the_title()); ?>" class="absolute inset-0 w-full h-full object-cover">
                        <div class="absolute inset-0 bg-gradient-to-t from-black/80 via-black/30 to-transparent"></div>
                    <?php endif; ?>
                    <p class="relative z-10 text-xs sm:text-sm font-medium text-white/90 leading-snug drop-shadow">
                        <?php echo esc_html($caption_text); ?>
                    </p>
                </div>

                <!-- Article Narrative Card (Node 1602) -->
                <article class="bg-white rounded-2xl border border-slate-200 p-6 sm:p-8 shadow-sm space-y-6 text-[#334155]" data-purpose="article-narrative">
                    <!-- Formatted Content -->
                    <?php if ($primary_cat_slug === 'agenda' || !empty($agenda_date) || !empty($agenda_time) || !empty($agenda_location)) :
                        $effective_agenda_ymd = !empty($agenda_date) ? substr(trim($agenda_date), 0, 10) : get_the_date('Y-m-d');
                        $is_upcoming_agenda = ($effective_agenda_ymd >= current_time('Y-m-d'));
                        $formatted_agenda_date = (!empty($agenda_date) && function_exists('umm_format_agenda_display_date'))
                            ? umm_format_agenda_display_date($agenda_date)
                            : $display_date;
                    ?>
                        <div class="bg-[#FEF9F9] border border-[#FECACA] rounded-xl p-4 sm:p-5 flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4" data-purpose="single-agenda-schedule">
                            <div class="space-y-1.5">
                                <div class="text-xs font-bold text-[#880816] uppercase tracking-wider flex items-center gap-2">
                                    <i class="fa-regular fa-calendar-check"></i>
                                    <span>Detail Jadwal Agenda</span>
                                </div>
                                <div class="flex flex-wrap items-center gap-x-5 gap-y-1.5 text-xs text-slate-700 pt-1">
                                    <span><i class="fa-regular fa-calendar mr-1.5 text-[#AB1121]"></i><strong>Tanggal:</strong> <?php echo esc_html($formatted_agenda_date); ?></span>
                                    <?php if (!empty($agenda_time)) : ?>
                                        <span><i class="fa-regular fa-clock mr-1.5 text-[#AB1121]"></i><strong>Waktu:</strong> <?php echo esc_html($agenda_time); ?></span>
                                    <?php endif; ?>
                                    <?php if (!empty($agenda_location)) : ?>
                                        <span><i class="fa-solid fa-location-dot mr-1.5 text-[#AB1121]"></i><strong>Lokasi:</strong> <?php echo esc_html($agenda_location); ?></span>
                                    <?php endif; ?>
                                </div>
                            </div>
                            <div class="flex-shrink-0">
                                <?php if ($is_upcoming_agenda) : ?>
                                    <span class="inline-flex items-center px-3 py-1 rounded-full text-[11px] font-bold bg-emerald-100 text-emerald-800">
                                        Akan Datang
                                    </span>
                                <?php else : ?>
                                    <span class="inline-flex items-center px-3 py-1 rounded-full text-[11px] font-bold bg-slate-200 text-slate-600">
                                        Telah Berlangsung
                                    </span>
                                <?php endif; ?>
                            </div>
                        </div>
                    <?php endif; ?>
                    <div class="prose prose-slate max-w-none text-sm sm:text-[15px] leading-relaxed space-y-4">
                        <?php the_content(); ?>
                    </div>

                    <!-- Quote Callout (Node 1604) -->
                    <?php if (!empty($quote_text)) : ?>
                        <blockquote class="bg-[#FEF9F9] border-l-4 border-[#AB1121] p-4 sm:p-5 rounded-r-lg text-[#880816] space-y-2 my-6">
                            <p class="text-xs sm:text-sm italic font-medium leading-relaxed">
                                “<?php echo esc_html($quote_text); ?>”
                            </p>
                            <cite class="block text-[11px] font-bold text-[#AB1121] not-italic">
                                &mdash; <?php echo esc_html($quote_author); ?>
                            </cite>
                        </blockquote>
                    <?php else : ?>
                        <!-- Standard quote callout matching Node 1604 if no custom quote provided -->
                        <blockquote class="bg-[#FEF9F9] border-l-4 border-[#AB1121] p-4 sm:p-5 rounded-r-lg text-[#880816] space-y-2 my-6">
                            <p class="text-xs sm:text-sm italic font-medium leading-relaxed">
                                “Ketepatan sitasi dan integritas akademik adalah fondasi reputasi karya ilmiah mahasiswa. Mendeley bukan sekadar alat bantu pengetikan, melainkan manajer pengetahuan yang mengamankan orisinalitas riset dari potensi plagiarisme tidak disengaja.”
                            </p>
                            <cite class="block text-[11px] font-bold text-[#AB1121] not-italic">
                                &mdash; <?php echo esc_html($quote_author); ?>
                            </cite>
                        </blockquote>
                    <?php endif; ?>

                    <!-- Article Tags (Node 1608) -->
                    <div class="pt-6 border-t border-slate-100 flex items-center flex-wrap gap-2 text-xs sm:text-[13px] font-medium text-[#AB1121]" data-purpose="article-tags">
                        <?php if (!empty($post_tags)) : ?>
                            <?php foreach ($post_tags as $tag) : ?>
                                <a href="<?php echo esc_url(get_tag_link($tag->term_id)); ?>" class="hover:underline bg-red-50/60 px-2.5 py-1 rounded-md">
                                    #<?php echo esc_html($tag->name); ?>
                                </a>
                            <?php endforeach; ?>
                        <?php else : ?>
                            <!-- Fallback tags matching FigCraft Node 1608 -->
                            <span class="bg-red-50/60 px-2.5 py-1 rounded-md">#Mendeley</span>
                            <span class="bg-red-50/60 px-2.5 py-1 rounded-md">#LiterasiInformasi</span>
                            <span class="bg-red-50/60 px-2.5 py-1 rounded-md">#KaryaIlmiah</span>
                            <span class="bg-red-50/60 px-2.5 py-1 rounded-md">#PerpustakaanUMM</span>
                            <span class="bg-red-50/60 px-2.5 py-1 rounded-md">#Bimtek2024</span>
                        <?php endif; ?>
                    </div>
                </article>

            </div>

            <!-- RIGHT COLUMN: Sidebar (Node 1614, 4 cols) -->
            <aside class="lg:col-span-4 space-y-6" data-purpose="berita-sidebar">

                <!-- Sidebar Card 1: Kategori Informasi (Node 1615) -->
                <div class="bg-white rounded-2xl border border-slate-200 p-5 sm:p-6 shadow-sm" data-purpose="sidebar-categories">
                    <h3 class="text-base font-bold text-[#0F172A] mb-4">
                        <?php esc_html_e('Kategori Informasi', 'hello-elementor-child'); ?>
                    </h3>
                    <div class="space-y-2">
                        <?php
                        $sidebar_cats = [
                            'berita'     => 'Berita',
                            'pengumuman' => 'Pengumuman',
                            'agenda'     => 'Agenda Kegiatan',
                            'artikel'    => 'Artikel Akademik',
                        ];
                        foreach ($sidebar_cats as $slug => $label) :
                            $term = get_term_by('slug', $slug, 'category');
                            $count = $term ? (int) $term->count : 0;
                            $is_current = ($primary_cat_slug === $slug);
                            $cat_url = home_url('/berita/?kategori=' . $slug);
                        ?>
                            <a href="<?php echo esc_url($cat_url); ?>" class="flex items-center justify-between p-2.5 rounded-lg text-xs transition-colors <?php echo $is_current ? 'bg-[#FAEAEB] text-[#AB1121] font-bold' : 'bg-[#F8FAFC] hover:bg-slate-100 text-[#334155] font-medium'; ?>">
                                <span><?php echo esc_html($label); ?></span>
                                <span class="<?php echo $is_current ? 'text-[#AB1121]' : 'text-[#94A3B8]'; ?> font-semibold"><?php echo esc_html($count); ?></span>
                            </a>
                        <?php endforeach; ?>
                    </div>
                </div>

                <!-- Sidebar Card 2: Berita Terpopuler (Node 1629) -->
                <div class="bg-white rounded-2xl border border-slate-200 p-5 sm:p-6 shadow-sm" data-purpose="sidebar-popular">
                    <h3 class="text-base font-bold text-[#0F172A] mb-4">
                        <?php esc_html_e('Berita Terpopuler', 'hello-elementor-child'); ?>
                    </h3>
                    <div class="divide-y divide-slate-100">
                        <?php
                        $popular_query = new WP_Query([
                            'post_type'      => 'post',
                            'post_status'    => 'publish',
                            'posts_per_page' => 4,
                            'post__not_in'   => [$post_id],
                            'orderby'        => 'date',
                            'order'          => 'DESC',
                        ]);

                        if ($popular_query->have_posts()) :
                            while ($popular_query->have_posts()) :
                                $popular_query->the_post();
                        ?>
                            <div class="py-3 first:pt-0 last:pb-0">
                                <h4 class="text-xs font-bold text-[#1E293B] line-clamp-2 leading-snug hover:text-brand-red transition-colors">
                                    <a href="<?php the_permalink(); ?>">
                                        <?php the_title(); ?>
                                    </a>
                                </h4>
                                <span class="text-[10px] text-[#94A3B8] mt-1 block">
                                    📅 <?php echo esc_html(get_the_date('d M Y')); ?>
                                </span>
                            </div>
                        <?php
                            endwhile;
                            wp_reset_postdata();
                        else :
                        ?>
                            <p class="text-xs text-slate-400 py-2">
                                <?php esc_html_e('Belum ada berita lainnya.', 'hello-elementor-child'); ?>
                            </p>
                        <?php endif; ?>
                    </div>
                </div>

            </aside>

        </div>
    </div>
    <!-- END: Article Body Two-Col Container -->

</main>

<?php
endwhile;

get_footer();
