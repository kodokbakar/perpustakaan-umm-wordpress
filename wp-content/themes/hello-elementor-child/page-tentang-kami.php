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

// Data definition for Tentang Kami based on FigCraft Node 1663 and Official Data lib.umm.ac.id
$hero_badges = [
    '🏆 Akreditasi A (Unggul) Perpustakaan Nasional RI',
    '🏛 Luas 5.586,72 m² di 4 Lokasi Kampus',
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
        'value' => '5.586,72 m²',
        'title' => 'Total Luas Gedung',
        'sub'   => '4 Lokasi Layanan Terpadu',
    ],
    [
        'value' => 'Akreditasi A',
        'title' => 'Perpusnas RI',
        'sub'   => 'No. Sertifikat: 0011 O/LAP.PT/XI.2019',
    ],
    [
        'value' => 'Juara Favorit',
        'title' => 'Librarian Awards',
        'sub'   => 'East Java Academic Librarian 2020',
    ],
];

$history_milestones = [
    [
        'year'  => '1964',
        'title' => 'Berdiri Bersama UMM',
        'desc'  => 'Perpustakaan dirintis bersamaan dengan berdirinya Universitas Muhammadiyah Malang.',
    ],
    [
        'year'  => '1986',
        'title' => 'Penataan Standar PT',
        'desc'  => 'Penataan dan standardisasi layanan perpustakaan perguruan tinggi secara komprehensif.',
    ],
    [
        'year'  => '1993',
        'title' => 'Relokasi Kampus III',
        'desc'  => 'Relokasi ke Kampus III Tlogomas menjadi pusat layanan terpadu gedung 3 lantai.',
    ],
    [
        'year'  => '2002–sekarang',
        'title' => 'Otomasi LASer & myUMM',
        'desc'  => 'Otomasi LASer dikembangkan oleh MDLRG, sistem OPAC mandiri, RFID, dan myUMM Library.',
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
        'title'   => 'American Corner & EducationUSA',
        'partner' => 'Kedutaan Besar AS & EducationUSA',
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

$staff_pimpinan = [
    [
        'role'  => 'Kepala Perpustakaan',
        'name'  => 'Asykaria Purwaningsih, S.IIP',
        'badge' => 'Pimpinan',
    ],
    [
        'role'  => 'Sekretaris Perpustakaan',
        'name'  => 'Dian Puspitasari, S.AP',
        'badge' => 'Pimpinan',
    ],
];

$staff_kaur = [
    [
        'role'  => 'Kaur Referensi, Pelatihan, & Humas',
        'name'  => 'Melati Purba Bestari, S.Sos',
        'badge' => 'Kepala Urusan',
    ],
    [
        'role'  => 'Kaur Digital Library',
        'name'  => 'Moh. Zawawi, A.Md, S.I.Pust',
        'badge' => 'Kepala Urusan',
    ],
    [
        'role'  => 'Kaur Perpustakaan Masjid AR Fachruddin',
        'name'  => 'Retno Widiyastuti Ika Wijaya, M.IP',
        'badge' => 'Kepala Urusan',
    ],
    [
        'role'  => 'Kaur Perpustakaan Kampus 2',
        'name'  => 'Nurhadin, A.Md',
        'badge' => 'Kepala Urusan',
    ],
    [
        'role'  => 'Kaur Sirkulasi Perpustakaan Pusat',
        'name'  => 'Arif Yuni Ismanto, ST',
        'badge' => 'Kepala Urusan',
    ],
    [
        'role'  => 'Kaur Pengolahan Perpustakaan Pusat',
        'name'  => 'Fachrina Aprilia, S.AP',
        'badge' => 'Kepala Urusan',
    ],
];

$staff_profesional = [
    'Agung Shofiyulloh Salya, S.Si',
    'Lucky Rais Irawan, S.IP',
    'Syahruly Nizar Albigaeri, S.IP',
    'Moch. Afifi',
    'DNA Iftinan, S.A.P., M.A.',
    'Umi Chasanah, S.Sos',
    'Rafikasari Sri Widya Warsa',
    'Deni Siswanto',
    'Didik Hariyanto',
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
            <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
                <!-- Sejarah Text & Milestones (Node 1723) -->
                <div class="lg:col-span-7 flex flex-col justify-center">
                    <span class="text-brand-red font-bold text-[11px] tracking-wider uppercase mb-2 inline-block">
                        <?php esc_html_e('SEJARAH & PERKEMBANGAN', 'hello-elementor-child'); ?>
                    </span>
                    <h2 class="text-xl sm:text-2xl font-bold text-slate-900 tracking-tight mb-4">
                        <?php esc_html_e('Transformasi Menuju Ekosistem Smart Library Modern', 'hello-elementor-child'); ?>
                    </h2>
                    <p class="text-xs sm:text-[13px] text-slate-600 leading-relaxed mb-4">
                        <?php esc_html_e('Perpustakaan Universitas Muhammadiyah Malang berdiri bersamaan dengan lahirnya UMM pada tahun 1964. Dalam perkembangannya, perpustakaan melalui berbagai tonggak sejarah penting: penataan standar perpustakaan perguruan tinggi pada tahun 1986, relokasi gedung ke Kampus III Tlogomas pada tahun 1993, hingga modernisasi berkelanjutan pada 2002–sekarang dengan implementasi sistem otomasi LASer yang dikembangkan oleh MDLRG, katalog terpadu OPAC, dan myUMM Library.', 'hello-elementor-child'); ?>
                    </p>
                    <p class="text-xs sm:text-[13px] text-slate-600 leading-relaxed mb-4">
                        <?php esc_html_e('Saat ini UPT Perpustakaan memiliki total luas gedung 5.586,72 m² yang terdistribusi di 4 lokasi (Kampus III Tlogomas, Kampus II Sutami, Pascasarjana GKB 4, dan Masjid AR Fachruddin). Perpustakaan UMM telah meraih Akreditasi Nilai A dari Perpustakaan Nasional RI (No. Sertifikat: 0011 O/LAP.PT/XI.2019) dan Juara Favorit East Java Academic Librarian Awards 2020.', 'hello-elementor-child'); ?>
                    </p>

                    <!-- History Milestones -->
                    <div class="mt-4 pt-4 border-t border-slate-200/80" data-purpose="about-history-milestones">
                        <h3 class="text-xs font-bold text-slate-800 uppercase tracking-wider mb-3">
                            <?php esc_html_e('Tonggak Sejarah & Perkembangan (Milestones)', 'hello-elementor-child'); ?>
                        </h3>
                        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3" data-purpose="about-milestones-grid">
                            <?php foreach ($history_milestones as $milestone) : ?>
                                <div class="bg-white border border-slate-200 rounded-xl p-3 shadow-xs flex flex-col justify-between">
                                    <div class="flex items-center space-x-2 mb-1">
                                        <span class="inline-block bg-[#faeaeb] text-brand-red text-[10px] font-bold px-2 py-0.5 rounded">
                                            <?php echo esc_html($milestone['year']); ?>
                                        </span>
                                        <h4 class="text-xs font-bold text-slate-900 truncate">
                                            <?php echo esc_html($milestone['title']); ?>
                                        </h4>
                                    </div>
                                    <p class="text-[11px] text-slate-500 leading-relaxed">
                                        <?php echo esc_html($milestone['desc']); ?>
                                    </p>
                                </div>
                            <?php endforeach; ?>
                        </div>
                    </div>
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
                        <?php esc_html_e('Total luas gedung 5.586,72 m² terdistribusi di 4 lokasi (Kampus III Tlogomas, Kampus II Sutami, Pascasarjana GKB 4, Masjid AR Fachruddin)', 'hello-elementor-child'); ?>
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
                        <?php esc_html_e('Kerja sama kemitraan global dan literasi kultural di 8 International & Thematic Corners', 'hello-elementor-child'); ?>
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
                        <?php esc_html_e('Struktur Organisasi & Tim Pengelola Perpustakaan', 'hello-elementor-child'); ?>
                    </h2>
                    <p class="text-xs sm:text-sm text-slate-500 mt-1">
                        <?php esc_html_e('Pustakawan tersertifikasi dan tenaga fungsional profesional UPT Perpustakaan UMM', 'hello-elementor-child'); ?>
                    </p>
                </div>
            </div>

            <!-- Leadership & Staff Directory -->
            <div class="space-y-10" data-purpose="about-leadership-grid">
                <!-- Pimpinan Section -->
                <div>
                    <h3 class="text-xs font-bold text-brand-red uppercase tracking-wider mb-4 flex items-center gap-2">
                        <span class="w-2 h-2 rounded-full bg-brand-red inline-block"></span>
                        <?php esc_html_e('Pimpinan Perpustakaan', 'hello-elementor-child'); ?>
                    </h3>
                    <div class="grid grid-cols-1 sm:grid-cols-2 gap-5" data-purpose="about-leadership-pimpinan-grid">
                        <?php foreach ($staff_pimpinan as $pimpinan) : ?>
                            <div class="bg-gradient-to-br from-[#fef8f8] to-white border border-red-100 rounded-2xl p-5 sm:p-6 shadow-sm flex items-center space-x-4 hover:shadow-md transition-shadow">
                                <div class="w-12 h-12 rounded-xl bg-brand-red text-white flex items-center justify-center font-bold text-lg flex-shrink-0 shadow-sm" aria-hidden="true">
                                    <?php echo esc_html(mb_substr($pimpinan['name'], 0, 1)); ?>
                                </div>
                                <div class="min-w-0 flex-1">
                                    <span class="inline-block bg-[#faeaeb] text-brand-red text-[10px] font-bold px-2 py-0.5 rounded mb-1">
                                        <?php echo esc_html($pimpinan['badge']); ?>
                                    </span>
                                    <h4 class="text-sm sm:text-base font-bold text-slate-900 leading-snug truncate">
                                        <?php echo esc_html($pimpinan['name']); ?>
                                    </h4>
                                    <p class="text-xs font-medium text-slate-600 mt-0.5">
                                        <?php echo esc_html($pimpinan['role']); ?>
                                    </p>
                                </div>
                            </div>
                        <?php endforeach; ?>
                    </div>
                </div>

                <!-- Kepala Urusan (Kaur) Section -->
                <div>
                    <h3 class="text-xs font-bold text-slate-700 uppercase tracking-wider mb-4 flex items-center gap-2">
                        <span class="w-2 h-2 rounded-full bg-slate-400 inline-block"></span>
                        <?php esc_html_e('Kepala Urusan (Kaur)', 'hello-elementor-child'); ?>
                    </h3>
                    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4 sm:gap-5" data-purpose="about-leadership-kaur-grid">
                        <?php foreach ($staff_kaur as $kaur) : ?>
                            <div class="bg-[#f8fafc] border border-slate-200 rounded-2xl p-5 shadow-sm flex flex-col justify-between hover:shadow-md transition-shadow">
                                <div>
                                    <span class="inline-block bg-slate-100 text-slate-600 text-[10px] font-bold px-2 py-0.5 rounded mb-2">
                                        <?php echo esc_html($kaur['badge']); ?>
                                    </span>
                                    <h4 class="text-xs sm:text-sm font-bold text-slate-900 mb-1 leading-snug">
                                        <?php echo esc_html($kaur['name']); ?>
                                    </h4>
                                </div>
                                <p class="text-[11px] sm:text-xs text-slate-600 font-medium leading-relaxed mt-2 pt-2 border-t border-slate-200/60">
                                    <?php echo esc_html($kaur['role']); ?>
                                </p>
                            </div>
                        <?php endforeach; ?>
                    </div>
                </div>

                <!-- Staf Profesional Section -->
                <div>
                    <h3 class="text-xs font-bold text-slate-700 uppercase tracking-wider mb-4 flex items-center gap-2">
                        <span class="w-2 h-2 rounded-full bg-slate-400 inline-block"></span>
                        <?php esc_html_e('Staf Profesional', 'hello-elementor-child'); ?>
                    </h3>
                    <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-3" data-purpose="about-leadership-staf-grid">
                        <?php foreach ($staff_profesional as $staf) : ?>
                            <div class="bg-white border border-slate-200 rounded-xl px-4 py-3 shadow-xs flex items-center space-x-3 hover:border-slate-300 transition-colors">
                                <span class="w-7 h-7 rounded-lg bg-slate-100 text-slate-500 flex items-center justify-center text-xs font-bold flex-shrink-0" aria-hidden="true">
                                    👤
                                </span>
                                <span class="text-xs font-semibold text-slate-800 truncate">
                                    <?php echo esc_html($staf); ?>
                                </span>
                            </div>
                        <?php endforeach; ?>
                    </div>
                </div>
            </div>
        </div>
    </section>
    <!-- END: LeadershipSection -->

</main>

<?php
get_footer();
