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
            <div class="w-11 h-11 flex-shrink-0 flex items-center justify-center rounded-full bg-brand-lightRed text-brand-red">
                <i class="fa-solid fa-sun text-2xl group-hover:rotate-45 transition-transform duration-500"></i>
            </div>
            <div class="flex flex-col">
                <span class="text-xl font-black tracking-tight text-brand-red uppercase leading-none">PERPUSTAKAAN</span>
                <span class="text-[10px] font-bold tracking-wider text-slate-700 uppercase mt-1">UNIVERSITAS MUHAMMADIYAH MALANG</span>
            </div>
        </a>
        <!-- Desktop Navigation Links -->
        <nav class="hidden lg:flex items-center space-x-6 text-[13px] font-medium text-slate-600">
            <a class="text-brand-red font-bold border-b-2 border-brand-red pb-1" href="<?php echo esc_url(home_url('/')); ?>">Beranda</a>
            <a class="hover:text-brand-red transition-colors" href="#">Koleksi</a>
            <a class="hover:text-brand-red transition-colors" href="#">Layanan</a>
            <a class="hover:text-brand-red transition-colors" href="#">Research Support</a>
            <a class="hover:text-brand-red transition-colors" href="#">AI Library</a>
            <a class="hover:text-brand-red transition-colors" href="#">Berita</a>
            <a class="hover:text-brand-red transition-colors" href="#">Tentang Kami</a>
            <a class="hover:text-brand-red transition-colors" href="#">Kontak</a>
        </nav>
        <!-- Search & Auth CTA -->
        <div class="flex items-center space-x-4">
            <button aria-label="<?php esc_attr_e('Cari', 'hello-elementor-child'); ?>" class="p-2 text-slate-500 hover:text-brand-red transition-colors bg-transparent border-0 border-none outline-none focus:outline-none focus:ring-0 shadow-none" type="button">
                <i class="fa-solid fa-magnifying-glass text-lg"></i>
            </button>
            <button class="bg-brand-crimson hover:bg-brand-red text-white text-xs font-semibold px-5 py-2.5 rounded-lg transition-all duration-200 shadow-sm hover:shadow" type="button">
                Login
            </button>
        </div>
    </div>
</header>
<!-- END: MainHeader -->
