<?php
/**
 * Template Name: Halaman Tentang Kami
 *
 * @package HelloElementorChild
 */

if (!defined('ABSPATH')) {
    exit;
}

get_header();

// Data definition for Tentang Kami based on FigCraft Node 1663
$hero_badges = [
    '🏆 Akreditasi A (Unggul) Perpustakaan Nasional RI',
    '🏛 Gedung 3 Lantai Kampus III Malang',
    '🌐 8 International & Thematic Corners',
    '⚡ Full Wi-Fi & RFID Self-Service',
];

$visi_quote = '“Menjadi perpustakaan perguruan tinggi terkemuka bertaraf internasional yang unggul dalam penyediaan sumber belajar, inovasi riset, dan pengembangan teknologi informasi berlandaskan nilai-nilai Islam dan Kemuhammadiyahan.”';
$visi_attribution = '— Komitmen Menuju World Class University UMM';

$misi_items = [
    '1. Mengembangkan koleksi cetak dan digital ilmiah bermutu tinggi sesuai dinamika kurikulum dan riset.',
    '2. Memberikan layanan informasi cerdas (Smart Library) berbasis teknologi mandiri, ramah pengguna, dan terpadu.',
    '3. Mendukung peningkatan reputasi dan publikasi ilmiah sivitas akademika melalui pendampingan literasi informasi.',
    '4. Menjalin kemitraan strategis nasional dan internasional guna memperluas akses sumber daya pengetahuan.',
];

$sejarah_stats = [
    [
        'value' => '1964',
        'title' => 'Tahun Berdiri',
        'sub'   => 'Bersama lahirnya UMM',
    ],
    [
        'value' => '3 Lantai',
        'title' => 'Gedung Utama',
        'sub'   => 'Kampus III Tlogomas',
    ],
    [
        'value' => '200.000+',
        'title' => 'Koleksi Aktif',
        'sub'   => 'Cetak, E-Book & Jurnal',
    ],
    [
        'value' => 'Akreditasi A',
        'title' => 'Perpusnas RI',
        'sub'   => 'Kualifikasi Tertinggi',
    ],
];

$branches = [
    [
        'badge'       => 'Pusat',
        'title'       => 'Perpustakaan Pusat (Kampus III)',
        'address'     => '📍 Jl. Raya Tlogomas No. 246',
        'description' => 'Gedung 3 lantai, sirkulasi utama, ruang multimedia, dan thematic corners.',
    ],
    [
        'badge'       => 'FK & FIKES',
        'title'       => 'Perpustakaan Kampus II',
        'address'     => '📍 Jl. Bendungan Sutami No. 188',
        'description' => 'Layanan koleksi khusus Fakultas Kedokteran dan Fakultas Ilmu Kesehatan.',
    ],
    [
        'badge'       => 'S2 & S3',
        'title'       => 'Perpustakaan Pascasarjana',
        'address'     => '📍 GKB 4 Lantai 1, Kampus III',
        'description' => 'Koleksi riset tesis, disertasi, dan referensi lanjutan jenjang S2 & S3.',
    ],
    [
        'badge'       => 'AIK',
        'title'       => 'Perpustakaan Masjid AR Fachruddin',
        'address'     => '📍 Kompleks Masjid Kampus III',
        'description' => 'Koleksi kepustakaan Al-Islam, Kemuhammadiyahan, dan studi peradaban Islam.',
    ],
];

$thematic_corners = [
    [
        'icon'    => '🏛',
        'title'   => 'Muhammadiyah Corner',
        'partner' => 'Pusat Studi Kemuhammadiyahan',
    ],
    [
        'icon'    => '🇺🇸',
        'title'   => 'American Corner (AmCor)',
        'partner' => 'Kedutaan Besar Amerika Serikat',
    ],
    [
        'icon'    => '🇨🇳',
        'title'   => 'China Corner',
        'partner' => 'Konfusius Institute & Tiongkok',
    ],
    [
        'icon'    => '🇦🇺',
        'title'   => 'Aussie Corner',
        'partner' => 'Pemerintah Australia',
    ],
    [
        'icon'    => '💳',
        'title'   => 'Mandiri Corner',
        'partner' => 'Bank Mandiri Literacy Hub',
    ],
    [
        'icon'    => '📰',
        'title'   => 'Jakob Oetama Corner',
        'partner' => 'Yayasan Kompas Gramedia',
    ],
    [
        'icon'    => '🇹🇭',
        'title'   => 'Thailand Corner',
        'partner' => 'Kemitraan Pendidikan Thailand',
    ],
    [
        'icon'    => '🇮🇳',
        'title'   => 'India Corner',
        'partner' => 'Kedutaan Besar India Jakarta',
    ],
];

$leadership_team = [
    [
        'badge'       => 'Pimpinan',
        'title'       => 'Kepala UPT Perpustakaan',
        'description' => 'Memimpin arah kebijakan strategis, akreditasi, dan kemitraan kelembagaan perpustakaan.',
    ],
    [
        'badge'       => 'Sirkulasi',
        'title'       => 'Divisi Layanan & Sirkulasi',
        'description' => 'Mengelola sirkulasi buku, perpanjangan, bebas pustaka, dan layanan meja referensi.',
    ],
    [
        'badge'       => 'Koleksi & E-Prints',
        'title'       => 'Divisi Pengolahan & Repository',
        'description' => 'Katalogisasi, klasifikasi DDC, metadata naskah, dan repositori ilmiah kampus.',
    ],
    [
        'badge'       => 'Teknologi & Bimtek',
        'title'       => 'Divisi TI & Literasi Digital',
        'description' => 'Pengembangan infrastruktur otomasi RFID, portal pencarian, AI, dan bimtek.',
    ],
];
?>

<main id="content" class="site-main bg-[#fcfdfd] min-h-[calc(100vh-280px)] w-full max-w-full !max-w-none !p-0 !m-0" role="main" data-purpose="tentang-kami-page">

    <!-- BEGIN: AboutHero (Node 1695) -->
    <section class="relative w-full max-w-full bg-gradient-to-r from-[#58040d] via-[#880816] to-[#58040d] py-14 sm:py-16 text-center text-white overflow-hidden" data-purpose="about-hero">
        <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10 flex flex-col items-center justify-center space-y-3">
            <h1 class="text-2xl sm:text-[32px] font-bold text-white tracking-tight leading-tight">
                <?php esc_html_e('Tentang Perpustakaan UMM', 'hello-elementor-child'); ?>
            </h1>
            <p class="text-xs sm:text-sm text-red-200 max-w-2xl mx-auto font-normal">
                <?php esc_html_e('Pusat sumber belajar, penelitian ilmiah, dan inovasi literasi digital berstandar internasional Universitas Muhammadiyah Malang.', 'hello-elementor-child'); ?>
            </p>

            <!-- Status Badges (Node 1699) -->
            <div class="flex flex-wrap items-center justify-center gap-2.5 sm:gap-3 pt-2" data-purpose="hero-status-badges">
                <?php foreach ($hero_badges as $badge) : ?>
                    <span class="inline-flex items-center bg-white/12 rounded-full px-3.5 py-1 text-white text-[11px] font-medium tracking-normal backdrop-blur-sm border border-white/10">
                        <?php echo esc_html($badge); ?>
                    </span>
                <?php endforeach; ?>
            </div>
        </div>
    </section>
    <!-- END: AboutHero -->

    <!-- BEGIN: VisiMisiSection (Node 1708) -->
    <section class="w-full bg-white py-12 lg:py-16 border-b border-slate-100" data-purpose="about-visi-misi">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 lg:gap-8 items-stretch">
                <!-- Card Visi (Node 1710) -->
                <div class="lg:col-span-5 bg-[#fef9f9] border border-red-100 rounded-2xl p-6 sm:p-8 shadow-sm flex flex-col justify-between" data-purpose="about-visi-card">
                    <div>
                        <span class="text-brand-red font-bold text-[11px] tracking-wider uppercase mb-4 inline-block">
                            <?php esc_html_e('VISI KAMI', 'hello-elementor-child'); ?>
                        </span>
                        <blockquote class="text-base sm:text-lg font-semibold text-slate-900 leading-relaxed italic">
                            <?php echo esc_html($visi_quote); ?>
                        </blockquote>
                    </div>
                    <div class="mt-6 pt-4 border-t border-red-50">
                        <span class="text-xs sm:text-[13px] font-medium text-slate-500">
                            <?php echo esc_html($visi_attribution); ?>
                        </span>
                    </div>
                </div>

                <!-- Card Misi (Node 1715) -->
                <div class="lg:col-span-7 bg-white border border-slate-200 rounded-2xl p-6 sm:p-8 shadow-sm flex flex-col justify-between" data-purpose="about-misi-card">
                    <div>
                        <span class="text-brand-red font-bold text-[11px] tracking-wider uppercase mb-4 inline-block">
                            <?php esc_html_e('MISI PERPUSTAKAAN UMM', 'hello-elementor-child'); ?>
                        </span>
                        <ol class="space-y-3 mt-1">
                            <?php foreach ($misi_items as $index => $item) : ?>
                                <li class="text-xs sm:text-[13px] text-slate-700 leading-relaxed py-1.5 border-b border-slate-100 last:border-b-0">
                                    <?php echo esc_html($item); ?>
                                </li>
                            <?php endforeach; ?>
                        </ol>
                    </div>
                </div>
            </div>
        </div>
    </section>
    <!-- END: VisiMisiSection -->

    <!-- BEGIN: SejarahSection (Node 1721) -->
    <section class="w-full bg-slate-50/70 py-12 lg:py-16 border-b border-slate-100" data-purpose="about-sejarah">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
                <!-- Sejarah Text (Node 1723) -->
                <div class="lg:col-span-7 flex flex-col justify-center">
                    <span class="text-brand-red font-bold text-[11px] tracking-wider uppercase mb-2 inline-block">
                        <?php esc_html_e('SEJARAH & PERKEMBANGAN', 'hello-elementor-child'); ?>
                    </span>
                    <h2 class="text-xl sm:text-2xl font-bold text-slate-900 tracking-tight mb-4">
                        <?php esc_html_e('Transformasi Menuju Ekosistem Smart Library Modern', 'hello-elementor-child'); ?>
                    </h2>
                    <p class="text-xs sm:text-[13px] text-slate-600 leading-relaxed mb-4">
                        <?php esc_html_e('Seiring dengan berdirinya Universitas Muhammadiyah Malang pada tahun 1964, Perpustakaan UMM terus bertumbuh dari unit layanan perpustakaan konvensional menjadi UPT Perpustakaan Pusat yang mengelola ratusan ribu koleksi.', 'hello-elementor-child'); ?>
                    </p>
                    <p class="text-xs sm:text-[13px] text-slate-600 leading-relaxed">
                        <?php esc_html_e('Kini berpusat di Gedung Perpustakaan Kampus III (Jl. Raya Tlogomas No. 246 Malang) seluas 3 lantai, perpustakaan telah mengimplementasikan otomatisasi penuh dengan teknologi RFID (Radio Frequency Identification), Self-Borrowing Station, Book Drop 24 Jam, serta katalog digital terpadu OPAC dan Repositori Institusi.', 'hello-elementor-child'); ?>
                    </p>
                </div>

                <!-- Sejarah Stat Cards (Node 1727) -->
                <div class="lg:col-span-5 grid grid-cols-2 gap-4" data-purpose="about-stats-grid">
                    <?php foreach ($sejarah_stats as $stat) : ?>
                        <div class="bg-white border border-slate-200 rounded-xl p-4 sm:p-5 shadow-sm flex flex-col justify-center">
                            <span class="text-xl sm:text-2xl font-bold text-brand-red leading-none">
                                <?php echo esc_html($stat['value']); ?>
                            </span>
                            <span class="text-xs sm:text-[13px] font-bold text-slate-800 mt-2">
                                <?php echo esc_html($stat['title']); ?>
                            </span>
                            <span class="text-[10px] sm:text-[11px] text-slate-500 mt-0.5">
                                <?php echo esc_html($stat['sub']); ?>
                            </span>
                        </div>
                    <?php endforeach; ?>
                </div>
            </div>
        </div>
    </section>
    <!-- END: SejarahSection -->

    <!-- BEGIN: BranchesSection (Node 1746) -->
    <section class="w-full bg-white py-12 lg:py-16 border-b border-slate-100" data-purpose="about-branches">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex flex-col sm:flex-row sm:items-end justify-between mb-8 gap-2">
                <div>
                    <h2 class="text-xl sm:text-2xl font-bold text-slate-900 tracking-tight">
                        <?php esc_html_e('Jaringan Lokasi & Unit Perpustakaan', 'hello-elementor-child'); ?>
                    </h2>
                    <p class="text-xs sm:text-sm text-slate-500 mt-1">
                        <?php esc_html_e('Tersebar di 3 kampus utama UMM untuk kemudahan akses', 'hello-elementor-child'); ?>
                    </p>
                </div>
            </div>

            <!-- Branches Grid (Node 1750) -->
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5" data-purpose="about-branches-grid">
                <?php foreach ($branches as $branch) : ?>
                    <div class="bg-[#f8fafc] border border-slate-200 rounded-2xl p-5 shadow-sm flex flex-col justify-between hover:shadow-md transition-shadow">
                        <div>
                            <span class="inline-block bg-[#faeaeb] text-brand-red text-[10px] font-bold px-2 py-0.5 rounded mb-3">
                                <?php echo esc_html($branch['badge']); ?>
                            </span>
                            <h3 class="text-[13px] sm:text-sm font-bold text-slate-900 mb-1.5 leading-snug">
                                <?php echo esc_html($branch['title']); ?>
                            </h3>
                            <div class="text-[11px] font-medium text-slate-600 mb-2.5">
                                <?php echo esc_html($branch['address']); ?>
                            </div>
                        </div>
                        <p class="text-[10px] sm:text-[11px] text-slate-500 leading-relaxed mt-2 pt-2 border-t border-slate-200/60">
                            <?php echo esc_html($branch['description']); ?>
                        </p>
                    </div>
                <?php endforeach; ?>
            </div>
        </div>
    </section>
    <!-- END: BranchesSection -->

    <!-- BEGIN: ThematicCornersSection (Node 1775) -->
    <section class="w-full bg-slate-50/70 py-12 lg:py-16 border-b border-slate-100" data-purpose="about-thematic-corners">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex flex-col sm:flex-row sm:items-end justify-between mb-8 gap-2">
                <div>
                    <h2 class="text-xl sm:text-2xl font-bold text-slate-900 tracking-tight">
                        <?php esc_html_e('Fasilitas Unggulan: International & Thematic Corners', 'hello-elementor-child'); ?>
                    </h2>
                    <p class="text-xs sm:text-sm text-slate-500 mt-1">
                        <?php esc_html_e('Kerja sama kemitraan global dan literasi kultural', 'hello-elementor-child'); ?>
                    </p>
                </div>
            </div>

            <!-- Corners Grid (Node 1779) -->
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4" data-purpose="about-corners-grid">
                <?php foreach ($thematic_corners as $corner) : ?>
                    <div class="bg-white border border-slate-200 rounded-xl p-3.5 flex items-center space-x-3.5 shadow-sm hover:border-slate-300 transition-colors">
                        <span class="text-xl sm:text-2xl flex-shrink-0" aria-hidden="true">
                            <?php echo esc_html($corner['icon']); ?>
                        </span>
                        <div class="min-w-0 flex-1">
                            <h3 class="text-xs sm:text-[13px] font-bold text-slate-800 truncate">
                                <?php echo esc_html($corner['title']); ?>
                            </h3>
                            <p class="text-[10px] sm:text-[11px] text-slate-500 truncate mt-0.5">
                                <?php echo esc_html($corner['partner']); ?>
                            </p>
                        </div>
                    </div>
                <?php endforeach; ?>
            </div>
        </div>
    </section>
    <!-- END: ThematicCornersSection -->

    <!-- BEGIN: LeadershipSection (Node 1822) -->
    <section class="w-full bg-white py-12 lg:py-16" data-purpose="about-leadership">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex flex-col sm:flex-row sm:items-end justify-between mb-8 gap-2">
                <div>
                    <h2 class="text-xl sm:text-2xl font-bold text-slate-900 tracking-tight">
                        <?php esc_html_e('Struktur Pimpinan & Divisi UPT Perpustakaan', 'hello-elementor-child'); ?>
                    </h2>
                    <p class="text-xs sm:text-sm text-slate-500 mt-1">
                        <?php esc_html_e('Pustakawan tersertifikasi dan tenaga fungsional profesional', 'hello-elementor-child'); ?>
                    </p>
                </div>
            </div>

            <!-- Team Grid (Node 1826) -->
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5" data-purpose="about-leadership-grid">
                <?php foreach ($leadership_team as $member) : ?>
                    <div class="bg-[#f8fafc] border border-slate-200 rounded-2xl p-5 shadow-sm flex flex-col justify-between hover:shadow-md transition-shadow">
                        <div>
                            <span class="inline-block bg-[#faeaeb] text-brand-red text-[10px] font-bold px-2 py-0.5 rounded mb-3">
                                <?php echo esc_html($member['badge']); ?>
                            </span>
                            <h3 class="text-sm font-bold text-slate-900 mb-2 leading-snug">
                                <?php echo esc_html($member['title']); ?>
                            </h3>
                        </div>
                        <p class="text-xs text-slate-500 leading-relaxed mt-2 pt-2 border-t border-slate-200/60">
                            <?php echo esc_html($member['description']); ?>
                        </p>
                    </div>
                <?php endforeach; ?>
            </div>
        </div>
    </section>
    <!-- END: LeadershipSection -->

</main>

<?php
get_footer();
