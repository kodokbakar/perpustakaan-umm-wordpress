<?php
if (!defined('ABSPATH')) {
    exit;
}
?>
<!doctype html>
<html <?php language_attributes(); ?>>
<head>
    <meta charset="<?php bloginfo('charset'); ?>">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link rel="profile" href="https://gmpg.org/xfn/11">
    <?php wp_head(); ?>
</head>
<body <?php body_class('bg-[#fcfdfd] text-slate-800 antialiased font-sans flex flex-col min-h-screen'); ?>>
<?php wp_body_open(); ?>

<!-- BEGIN: MainHeader -->
<header class="sticky top-0 z-50 bg-white border-b border-gray-100 shadow-sm" data-purpose="navigation-header">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-20 flex items-center justify-between">
        <!-- Brand Logo & Identity -->
        <a class="flex items-center space-x-3 group" href="<?php echo esc_url(home_url('/')); ?>" title="UMM Library Home">
            <img class="w-11 h-11 flex-shrink-0 object-contain" src="<?php echo esc_url(get_stylesheet_directory_uri() . '/assets/images/logo-umm.svg'); ?>" alt="<?php esc_attr_e('Logo Perpustakaan Universitas Muhammadiyah Malang', 'hello-elementor-child'); ?>" width="44" height="44">
            <div class="flex flex-col">
                <span class="text-xl font-black tracking-tight text-brand-red uppercase leading-none">PERPUSTAKAAN</span>
                <span class="text-[10px] font-bold tracking-wider text-slate-700 uppercase mt-1">UNIVERSITAS MUHAMMADIYAH MALANG</span>
            </div>
        </a>
        <!-- Desktop Navigation Links -->
        <?php
        $is_koleksi = is_post_type_archive('library_collection') || is_page('koleksi') || is_page_template('page-koleksi.php') || (isset($_SERVER['REQUEST_URI']) && strpos(parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH), '/koleksi') === 0);
        $is_home    = (is_front_page() || is_home()) && !$is_koleksi;
        ?>
        <nav class="hidden lg:flex items-center space-x-6 text-[13px] font-medium text-slate-600">
            <a class="<?php echo $is_home ? 'text-brand-red font-bold border-b-2 border-brand-red pb-1' : 'hover:text-brand-red transition-colors'; ?>" href="<?php echo esc_url(home_url('/')); ?>">Beranda</a>
            <a class="<?php echo $is_koleksi ? 'text-brand-red font-bold border-b-2 border-brand-red pb-1' : 'hover:text-brand-red transition-colors'; ?>" href="<?php echo esc_url(home_url('/koleksi/')); ?>">Koleksi</a>
            <a class="hover:text-brand-red transition-colors" href="#">Layanan</a>
            <a class="hover:text-brand-red transition-colors" href="#">Research Support</a>
            <a class="hover:text-brand-red transition-colors" href="#">AI Library</a>
            <a class="hover:text-brand-red transition-colors" href="#">Berita</a>
            <a class="hover:text-brand-red transition-colors" href="#">Tentang Kami</a>
            <a class="hover:text-brand-red transition-colors" href="#">Kontak</a>
        </nav>
        <!-- Search & Auth CTA -->
        <div class="relative flex items-center space-x-4">
            <button aria-label="<?php esc_attr_e('Cari', 'hello-elementor-child'); ?>" class="p-2 text-slate-500 hover:text-brand-red transition-colors bg-transparent border-0 border-none outline-none focus:outline-none focus:ring-0 shadow-none" type="button" id="header-search-toggle" aria-expanded="false" aria-controls="header-search-popover">
                <i class="fa-solid fa-magnifying-glass text-lg"></i>
            </button>

            <!-- Header Search Floating Popover -->
            <div id="header-search-popover" class="hidden absolute right-0 top-full mt-2 w-80 sm:w-96 md:w-[460px] bg-white rounded-2xl shadow-2xl border border-slate-200 z-50 p-3 sm:p-4 text-slate-800" role="dialog" aria-modal="true" aria-label="<?php esc_attr_e('Pencarian Koleksi', 'hello-elementor-child'); ?>" style="display:none;">
                <form id="header-search-form" action="<?php echo esc_url(home_url('/')); ?>" method="get" class="relative flex items-center bg-slate-50 rounded-xl border border-slate-200 focus-within:border-brand-red focus-within:ring-2 focus-within:ring-brand-red/20 transition-all p-1">
                    <input type="hidden" name="post_type" value="library_collection">
                    <div class="pl-3 pr-2 text-slate-400">
                        <i class="fa-solid fa-magnifying-glass text-xs"></i>
                    </div>
                    <input id="header-search-input" name="s" type="text" class="w-full py-2 px-1 text-xs sm:text-sm text-slate-800 placeholder-slate-400 bg-transparent border-0 border-none outline-none focus:outline-none focus:ring-0 shadow-none" placeholder="<?php esc_attr_e('Cari buku, repositori, jurnal...', 'hello-elementor-child'); ?>" autocomplete="off" aria-label="<?php esc_attr_e('Pencarian cepat', 'hello-elementor-child'); ?>">
                    <button id="header-search-submit" type="submit" class="bg-brand-crimson hover:bg-brand-red text-white px-4 py-2 rounded-lg text-xs font-semibold flex items-center space-x-1.5 transition-colors flex-shrink-0 shadow-sm">
                        <span><?php esc_html_e('Cari', 'hello-elementor-child'); ?></span>
                    </button>
                </form>

                <!-- Recommendations Container -->
                <div id="header-search-results" class="mt-3 max-h-80 overflow-y-auto divide-y divide-slate-100 hidden rounded-lg" aria-live="polite"></div>
            </div>

            <button class="bg-brand-crimson hover:bg-brand-red text-white text-xs font-semibold px-5 py-2.5 rounded-lg transition-all duration-200 shadow-sm hover:shadow" type="button">
                Login
            </button>
        </div>
    </div>
</header>
<!-- END: MainHeader -->
