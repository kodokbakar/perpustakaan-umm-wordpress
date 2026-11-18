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
        $is_kontak   = (is_page('kontak') || is_page_template('page-kontak.php') || (isset($_SERVER['REQUEST_URI']) && strpos(parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH), '/kontak') === 0));
        $is_tentang  = (is_page('tentang-kami') || is_page_template('page-tentang-kami.php') || (isset($_SERVER['REQUEST_URI']) && strpos(parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH), '/tentang-kami') === 0)) && !$is_kontak;
        $is_ai_library = (is_page('ai-library') || is_page('chat') || is_page('ai-library/chat') || is_page_template('page-ai-library.php') || is_page_template('page-ai-library-chat.php') || (isset($_SERVER['REQUEST_URI']) && strpos(parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH), '/ai-library') === 0)) && !$is_tentang && !$is_kontak;
        $is_research = (is_page('research-support') || is_page_template('page-research-support.php') || (isset($_SERVER['REQUEST_URI']) && strpos(parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH), '/research-support') === 0)) && !$is_ai_library && !$is_tentang && !$is_kontak;
        $is_berita   = (is_page('berita') || is_page_template('page-berita.php') || is_singular('post') || is_category() || is_tag() || (isset($_SERVER['REQUEST_URI']) && strpos(parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH), '/berita') === 0)) && !$is_research && !$is_ai_library && !$is_tentang && !$is_kontak;
        $is_layanan  = (is_page('layanan') || is_page_template('page-layanan.php') || (isset($_SERVER['REQUEST_URI']) && strpos(parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH), '/layanan') === 0)) && !$is_berita && !$is_research && !$is_ai_library && !$is_tentang && !$is_kontak;
        $is_koleksi  = (is_post_type_archive('library_collection') || is_page('koleksi') || is_page_template('page-koleksi.php') || (isset($_SERVER['REQUEST_URI']) && strpos(parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH), '/koleksi') === 0)) && !$is_layanan && !$is_berita && !$is_research && !$is_ai_library && !$is_tentang && !$is_kontak;
        $is_home     = (is_front_page() || is_home()) && !$is_koleksi && !$is_layanan && !$is_research && !$is_ai_library && !$is_berita && !$is_tentang && !$is_kontak;
        ?>
        <nav class="hidden lg:flex items-center space-x-6 text-[13px] font-medium text-slate-600">
            <a class="<?php echo $is_home ? 'text-brand-red font-bold border-b-2 border-brand-red pb-1' : 'hover:text-brand-red transition-colors'; ?>" href="<?php echo esc_url(home_url('/')); ?>">Beranda</a>
            <a class="<?php echo $is_koleksi ? 'text-brand-red font-bold border-b-2 border-brand-red pb-1' : 'hover:text-brand-red transition-colors'; ?>" href="<?php echo esc_url(home_url('/koleksi/')); ?>">Koleksi</a>
            <a class="<?php echo $is_layanan ? 'text-brand-red font-bold border-b-2 border-brand-red pb-1' : 'hover:text-brand-red transition-colors'; ?>" href="<?php echo esc_url(home_url('/layanan/')); ?>">Layanan</a>
            <a class="<?php echo $is_research ? 'text-brand-red font-bold border-b-2 border-brand-red pb-1' : 'hover:text-brand-red transition-colors'; ?>" href="<?php echo esc_url(home_url('/research-support/')); ?>">Research Support</a>
            <a class="<?php echo $is_ai_library ? 'text-brand-red font-bold border-b-2 border-brand-red pb-1' : 'hover:text-brand-red transition-colors'; ?>" href="<?php echo esc_url(home_url('/ai-library/')); ?>">AI Library</a>
            <a class="<?php echo $is_berita ? 'text-brand-red font-bold border-b-2 border-brand-red pb-1' : 'hover:text-brand-red transition-colors'; ?>" href="<?php echo esc_url(home_url('/berita/')); ?>">Berita</a>
            <a class="<?php echo $is_tentang ? 'text-brand-red font-bold border-b-2 border-brand-red pb-1' : 'hover:text-brand-red transition-colors'; ?>" href="<?php echo esc_url(home_url('/tentang-kami/')); ?>">Tentang Kami</a>
            <a class="<?php echo $is_kontak ? 'text-brand-red font-bold border-b-2 border-brand-red pb-1' : 'hover:text-brand-red transition-colors'; ?>" href="<?php echo esc_url(home_url('/kontak/')); ?>">Kontak</a>
        </nav>
        <!-- Search & Auth CTA -->
        <div class="relative flex items-center space-x-3 sm:space-x-4">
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

            <a href="<?php echo esc_url(wp_login_url()); ?>" class="hidden sm:inline-block bg-brand-crimson hover:bg-brand-red text-white text-xs font-semibold px-5 py-2.5 rounded-lg transition-all duration-200 shadow-sm hover:shadow text-center">
                Login
            </a>

            <!-- Mobile Hamburger Menu Toggle Button (< lg) -->
            <button id="mobile-menu-toggle" type="button" aria-expanded="false" aria-controls="mobile-menu" aria-label="<?php esc_attr_e('Menu Navigasi Mobile', 'hello-elementor-child'); ?>" class="lg:hidden p-2 text-slate-600 hover:text-brand-red bg-transparent border-0 border-none outline-none focus:outline-none focus:ring-0 shadow-none transition-colors">
                <i id="mobile-menu-icon" class="fa-solid fa-bars text-xl"></i>
            </button>
        </div>
    </div>

    <!-- Mobile Drawer / Dropdown Menu (< lg) -->
    <div id="mobile-menu" class="hidden lg:hidden bg-white border-t border-slate-100 shadow-lg px-4 pt-3 pb-6 transition-all" aria-label="<?php esc_attr_e('Menu Navigasi Mobile', 'hello-elementor-child'); ?>">
        <nav class="flex flex-col space-y-1 text-sm font-medium text-slate-700">
            <a class="<?php echo $is_home ? 'text-brand-red font-bold bg-red-50/70 rounded-lg px-3 py-2.5' : 'hover:text-brand-red hover:bg-slate-50 rounded-lg px-3 py-2.5 transition-colors'; ?>" href="<?php echo esc_url(home_url('/')); ?>">Beranda</a>
            <a class="<?php echo $is_koleksi ? 'text-brand-red font-bold bg-red-50/70 rounded-lg px-3 py-2.5' : 'hover:text-brand-red hover:bg-slate-50 rounded-lg px-3 py-2.5 transition-colors'; ?>" href="<?php echo esc_url(home_url('/koleksi/')); ?>">Koleksi</a>
            <a class="<?php echo $is_layanan ? 'text-brand-red font-bold bg-red-50/70 rounded-lg px-3 py-2.5' : 'hover:text-brand-red hover:bg-slate-50 rounded-lg px-3 py-2.5 transition-colors'; ?>" href="<?php echo esc_url(home_url('/layanan/')); ?>">Layanan</a>
            <a class="<?php echo $is_research ? 'text-brand-red font-bold bg-red-50/70 rounded-lg px-3 py-2.5' : 'hover:text-brand-red hover:bg-slate-50 rounded-lg px-3 py-2.5 transition-colors'; ?>" href="<?php echo esc_url(home_url('/research-support/')); ?>">Research Support</a>
            <a class="<?php echo $is_ai_library ? 'text-brand-red font-bold bg-red-50/70 rounded-lg px-3 py-2.5' : 'hover:text-brand-red hover:bg-slate-50 rounded-lg px-3 py-2.5 transition-colors'; ?>" href="<?php echo esc_url(home_url('/ai-library/')); ?>">AI Library</a>
            <a class="<?php echo $is_berita ? 'text-brand-red font-bold bg-red-50/70 rounded-lg px-3 py-2.5' : 'hover:text-brand-red hover:bg-slate-50 rounded-lg px-3 py-2.5 transition-colors'; ?>" href="<?php echo esc_url(home_url('/berita/')); ?>">Berita</a>
            <a class="<?php echo $is_tentang ? 'text-brand-red font-bold bg-red-50/70 rounded-lg px-3 py-2.5' : 'hover:text-brand-red hover:bg-slate-50 rounded-lg px-3 py-2.5 transition-colors'; ?>" href="<?php echo esc_url(home_url('/tentang-kami/')); ?>">Tentang Kami</a>
            <a class="<?php echo $is_kontak ? 'text-brand-red font-bold bg-red-50/70 rounded-lg px-3 py-2.5' : 'hover:text-brand-red hover:bg-slate-50 rounded-lg px-3 py-2.5 transition-colors'; ?>" href="<?php echo esc_url(home_url('/kontak/')); ?>">Kontak</a>
        </nav>
        <div class="pt-3 mt-2 border-t border-slate-100">
            <a href="<?php echo esc_url(wp_login_url()); ?>" class="w-full block text-center bg-brand-crimson hover:bg-brand-red text-white text-xs font-semibold py-2.5 px-4 rounded-lg shadow-sm transition-colors">
                Login
            </a>
        </div>
    </div>
</header>
<script>
document.addEventListener('DOMContentLoaded', function() {
    var toggleBtn = document.getElementById('mobile-menu-toggle');
    var menu = document.getElementById('mobile-menu');
    var icon = document.getElementById('mobile-menu-icon');
    if (!toggleBtn || !menu) return;

    function openMenu() {
        menu.classList.remove('hidden');
        toggleBtn.setAttribute('aria-expanded', 'true');
        if (icon) {
            icon.classList.remove('fa-bars');
            icon.classList.add('fa-xmark');
        }
    }

    function closeMenu() {
        menu.classList.add('hidden');
        toggleBtn.setAttribute('aria-expanded', 'false');
        if (icon) {
            icon.classList.remove('fa-xmark');
            icon.classList.add('fa-bars');
        }
    }

    toggleBtn.addEventListener('click', function(e) {
        e.stopPropagation();
        var isExpanded = toggleBtn.getAttribute('aria-expanded') === 'true';
        if (isExpanded) {
            closeMenu();
        } else {
            openMenu();
        }
    });

    document.addEventListener('click', function(e) {
        if (!menu.contains(e.target) && !toggleBtn.contains(e.target)) {
            closeMenu();
        }
    });

    document.addEventListener('keydown', function(e) {
        if (e.key === 'Escape' || e.keyCode === 27) {
            closeMenu();
        }
    });

    var links = menu.querySelectorAll('a');
    links.forEach(function(link) {
        link.addEventListener('click', function() {
            closeMenu();
        });
    });
});
</script>
<!-- END: MainHeader -->
