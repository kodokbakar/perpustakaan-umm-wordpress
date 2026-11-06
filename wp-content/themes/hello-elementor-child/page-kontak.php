<?php
/**
 * Template Name: Halaman Kontak
 *
 * @package HelloElementorChild
 */

if (!defined('ABSPATH')) {
    exit;
}

get_header();

// Data definitions based on FigCraft Node 2077 and official data lib.umm.ac.id/id/contact
$hero_chips = [
    '💬 WhatsApp Hotline: +62 821 4377 7735',
    '✉ Email Resmi: infopus@umm.ac.id',
    '📍 Kampus III Jl. Raya Tlogomas No. 246 Malang',
];

$channels = [
    [
        'id'          => 'whatsapp',
        'title'       => 'WhatsApp Hotline',
        'value'       => '+62 821 4377 7735',
        'subtitle'    => 'Respon cepat chat pustakawan',
        'action_text' => 'Kirim Chat WhatsApp',
        'action_url'  => 'https://wa.me/6282143777735',
        'icon'        => 'fa-brands fa-whatsapp',
        'is_primary'  => true,
    ],
    [
        'id'          => 'email',
        'title'       => 'Email Pelayanan',
        'value'       => 'infopus@umm.ac.id',
        'subtitle'    => 'Pertanyaan resmi & verifikasi',
        'action_text' => 'Kirim Email Resmi',
        'action_url'  => 'mailto:infopus@umm.ac.id',
        'icon'        => 'fa-regular fa-envelope',
        'is_primary'  => false,
    ],
    [
        'id'          => 'telepon',
        'title'       => 'Telepon Kantor',
        'value'       => '+62 341 464318',
        'subtitle'    => 'Pesawat ext. 130 & 131',
        'action_text' => 'Hubungi Jam Kantor',
        'action_url'  => 'tel:+62341464318',
        'icon'        => 'fa-solid fa-phone',
        'is_primary'  => false,
    ],
    [
        'id'          => 'meja-referensi',
        'title'       => 'Meja Referensi',
        'value'       => 'Lantai 2 Kampus III',
        'subtitle'    => 'Konsultasi langsung di tempat',
        'action_text' => 'Petunjuk Lokasi Meja',
        'action_url'  => '#lokasi-kampus',
        'icon'        => 'fa-solid fa-users',
        'is_primary'  => false,
    ],
];

$operating_hours = [
    [
        'days'   => 'Senin – Jumat',
        'time'   => '08.00 – 18.00 WIB',
        'status' => 'Layanan penuh sirkulasi & referensi',
        'is_red' => false,
    ],
    [
        'days'   => 'Sabtu',
        'time'   => '08.00 – 12.00 WIB',
        'status' => 'Layanan sirkulasi & baca di tempat',
        'is_red' => false,
    ],
    [
        'days'   => 'Minggu & Libur Nasional',
        'time'   => 'Tutup',
        'status' => 'Book Drop & akses e-resources tetap aktif',
        'is_red' => true,
    ],
];

$branch_locations = [
    [
        'name'    => 'Perpustakaan Kampus II',
        'address' => 'Jl. Bendungan Sutami No. 188 Malang (Fakultas Kedokteran & FIKES)',
    ],
    [
        'name'    => 'Perpustakaan Pascasarjana',
        'address' => 'Gedung Kuliah Bersama (GKB) 4 Lt. 1, Kampus III Tlogomas',
    ],
    [
        'name'    => 'Perpustakaan Masjid AR Fachruddin',
        'address' => 'Kompleks Masjid AR Fachruddin Lantai 1, Kampus III UMM',
    ],
];
?>

<main id="content" class="site-main bg-[#fcfdfd] min-h-[calc(100vh-280px)] w-full max-w-full !max-w-none !p-0 !m-0" role="main" data-purpose="kontak-page">

    <!-- BEGIN: Contact Hero Banner (Node 2109) -->
    <section class="relative w-full max-w-full bg-gradient-to-r from-[#58040d] via-[#880816] to-[#58040d] py-14 sm:py-16 text-center text-white overflow-hidden" data-purpose="contact-hero">
        <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10 flex flex-col items-center justify-center space-y-3">
            <h1 class="text-2xl sm:text-[32px] font-bold text-white tracking-tight leading-tight">
                <?php esc_html_e('Hubungi & Kunjungi Perpustakaan UMM', 'hello-elementor-child'); ?>
            </h1>
            <p class="text-xs sm:text-sm text-red-200 max-w-2xl mx-auto font-normal">
                <?php esc_html_e('Kami siap membantu kebutuhan referensi, akses repositori, dan layanan akademik Anda melalui berbagai saluran resmi.', 'hello-elementor-child'); ?>
            </p>

            <!-- Status Badges / Contact Status Chips (Node 2113) -->
            <div class="flex flex-wrap items-center justify-center gap-2.5 sm:gap-3 pt-2" data-purpose="hero-contact-chips">
                <?php foreach ($hero_chips as $chip) : ?>
                    <span class="inline-flex items-center bg-white/12 rounded-full px-3.5 py-1 text-white text-[11px] font-medium tracking-normal backdrop-blur-sm border border-white/10">
                        <?php echo esc_html($chip); ?>
                    </span>
                <?php endforeach; ?>
            </div>
        </div>
    </section>
    <!-- END: Contact Hero Banner -->

    <!-- BEGIN: Contact Channels Section (Node 2120) -->
    <section class="w-full bg-white py-8 sm:py-10 border-b border-slate-100" data-purpose="contact-channels">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 sm:gap-6" data-purpose="channels-grid">
                <?php foreach ($channels as $channel) : ?>
                    <div class="flex flex-col justify-between p-5 rounded-2xl border transition-all duration-200 <?php echo $channel['is_primary'] ? 'bg-[#fef9f9] border-[#fee2e2]/90 shadow-sm' : 'bg-white border-slate-200 shadow-sm hover:border-slate-300'; ?>" data-channel="<?php echo esc_attr($channel['id']); ?>">
                        <div>
                            <div class="flex items-center space-x-3 mb-3">
                                <div class="w-9 h-9 rounded-full bg-[#faeaeb] text-brand-red flex items-center justify-center flex-shrink-0 text-base">
                                    <i class="<?php echo esc_attr($channel['icon']); ?>"></i>
                                </div>
                                <div>
                                    <span class="block text-[11px] font-medium text-slate-500 leading-tight"><?php echo esc_html($channel['title']); ?></span>
                                    <span class="block text-[13px] font-bold text-slate-900 leading-tight mt-0.5"><?php echo esc_html($channel['value']); ?></span>
                                </div>
                            </div>
                            <p class="text-[10px] text-slate-500 mb-4"><?php echo esc_html($channel['subtitle']); ?></p>
                        </div>
                        <a href="<?php echo esc_url($channel['action_url']); ?>" class="inline-flex items-center space-x-1.5 text-[11px] font-bold text-brand-crimson hover:text-brand-red transition-colors group">
                            <span><?php echo esc_html($channel['action_text']); ?></span>
                            <span class="inline-block transition-transform group-hover:translate-x-0.5">→</span>
                        </a>
                    </div>
                <?php endforeach; ?>
            </div>
        </div>
    </section>
    <!-- END: Contact Channels Section -->

    <!-- BEGIN: Contact Two-Col Container (Node 2166) -->
    <section class="w-full py-12 lg:py-16 bg-[#fcfdfd]" data-purpose="contact-main-container">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 lg:gap-10 items-start">

                <!-- Left Column: Message Form Card (Node 2167) -->
                <div class="lg:col-span-7 bg-white rounded-2xl border border-slate-200 p-6 sm:p-8 shadow-sm" data-purpose="contact-form-card">
                    <h2 class="text-lg sm:text-xl font-bold text-slate-900 mb-2">
                        <?php esc_html_e('Kirim Pesan, Pertanyaan & Saran', 'hello-elementor-child'); ?>
                    </h2>
                    <p class="text-xs text-slate-500 leading-relaxed mb-6">
                        <?php esc_html_e('Silakan isi formulir berikut jika memerlukan informasi khusus, konfirmasi repository, atau saran pengembangan layanan perpustakaan.', 'hello-elementor-child'); ?>
                    </p>

                    <!-- Feedback Alert Message -->
                    <div id="contact-feedback" class="hidden mb-5 p-3.5 rounded-xl text-xs font-medium" role="alert" aria-live="polite"></div>

                    <!-- Contact Form -->
                    <form id="kontak-form" action="<?php echo esc_url(rest_url('umm-lib/v1/contact')); ?>" method="post" class="space-y-4" data-purpose="contact-form" novalidate>
                        <!-- Row 1: Nama & Email/WA -->
                        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
                            <div>
                                <label for="contact-nama" class="block text-[11px] font-semibold text-slate-700 mb-1.5">
                                    <?php esc_html_e('Nama Lengkap *', 'hello-elementor-child'); ?>
                                </label>
                                <input type="text" id="contact-nama" name="nama" required class="w-full px-3.5 py-2.5 text-xs text-slate-900 bg-slate-50 border border-slate-200 rounded-lg focus:outline-none focus:ring-2 focus:ring-brand-red/20 focus:border-brand-red transition-all" placeholder="<?php esc_attr_e('Masukkan nama Anda', 'hello-elementor-child'); ?>">
                            </div>
                            <div>
                                <label for="contact-kontak" class="block text-[11px] font-semibold text-slate-700 mb-1.5">
                                    <?php esc_html_e('Email / No. WhatsApp *', 'hello-elementor-child'); ?>
                                </label>
                                <input type="text" id="contact-kontak" name="kontak" required class="w-full px-3.5 py-2.5 text-xs text-slate-900 bg-slate-50 border border-slate-200 rounded-lg focus:outline-none focus:ring-2 focus:ring-brand-red/20 focus:border-brand-red transition-all" placeholder="<?php esc_attr_e('email@umm.ac.id / 0812...', 'hello-elementor-child'); ?>">
                            </div>
                        </div>

                        <!-- Kategori Layanan -->
                        <div>
                            <label for="contact-kategori" class="block text-[11px] font-semibold text-slate-700 mb-1.5">
                                <?php esc_html_e('Kategori Layanan *', 'hello-elementor-child'); ?>
                            </label>
                            <select id="contact-kategori" name="kategori" required class="w-full px-3.5 py-2.5 text-xs text-slate-700 bg-slate-50 border border-slate-200 rounded-lg focus:outline-none focus:ring-2 focus:ring-brand-red/20 focus:border-brand-red transition-all">
                                <option value="" disabled selected><?php esc_html_e('Pilih Kategori (Bebas Pustaka, Turnitin, Sirkulasi, E-Resources...)', 'hello-elementor-child'); ?></option>
                                <option value="Bebas Pustaka Online">Bebas Pustaka Online</option>
                                <option value="Uji Kemiripan Turnitin">Uji Kemiripan Turnitin</option>
                                <option value="Sirkulasi & Peminjaman">Sirkulasi & Peminjaman</option>
                                <option value="Akses E-Journal & E-Book">Akses E-Journal & E-Book</option>
                                <option value="Bimbingan Teknis & Literasi">Bimbingan Teknis & Literasi</option>
                                <option value="Saran & Masukan Lainnya">Saran & Masukan Lainnya</option>
                            </select>
                        </div>

                        <!-- Subjek Pertanyaan -->
                        <div>
                            <label for="contact-subjek" class="block text-[11px] font-semibold text-slate-700 mb-1.5">
                                <?php esc_html_e('Subjek Pertanyaan *', 'hello-elementor-child'); ?>
                            </label>
                            <input type="text" id="contact-subjek" name="subjek" required class="w-full px-3.5 py-2.5 text-xs text-slate-900 bg-slate-50 border border-slate-200 rounded-lg focus:outline-none focus:ring-2 focus:ring-brand-red/20 focus:border-brand-red transition-all" placeholder="<?php esc_attr_e('Tuliskan subjek pertanyaan singkat', 'hello-elementor-child'); ?>">
                        </div>

                        <!-- Isi Pesan / Keterangan -->
                        <div>
                            <label for="contact-pesan" class="block text-[11px] font-semibold text-slate-700 mb-1.5">
                                <?php esc_html_e('Isi Pesan / Keterangan *', 'hello-elementor-child'); ?>
                            </label>
                            <textarea id="contact-pesan" name="pesan" rows="4" required class="w-full px-3.5 py-2.5 text-xs text-slate-900 bg-slate-50 border border-slate-200 rounded-lg focus:outline-none focus:ring-2 focus:ring-brand-red/20 focus:border-brand-red transition-all" placeholder="<?php esc_attr_e('Tuliskan rincian pesan atau nomor panggil naskah yang ditanyakan...', 'hello-elementor-child'); ?>"></textarea>
                        </div>

                        <!-- Button & Disclaimer Row -->
                        <div class="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 pt-2">
                            <span class="text-[11px] text-slate-400">
                                <?php esc_html_e('* Tanggapan resmi dikirimkan dalam 1x24 jam kerja.', 'hello-elementor-child'); ?>
                            </span>
                            <button type="submit" id="contact-submit-btn" class="w-full sm:w-auto inline-flex items-center justify-center space-x-2 bg-brand-crimson hover:bg-brand-red text-white text-xs font-semibold px-6 py-2.5 rounded-lg transition-colors shadow-sm disabled:opacity-50">
                                <span><?php esc_html_e('Kirim Pesan Sekarang', 'hello-elementor-child'); ?></span>
                                <i class="fa-solid fa-paper-plane text-xs"></i>
                            </button>
                        </div>
                    </form>
                </div>

                <!-- Right Column: Info Cards (Node 2197) -->
                <div class="lg:col-span-5 space-y-6" data-purpose="contact-info-column">

                    <!-- Card Jam Buka Layanan Tatap Muka (Node 2198) -->
                    <div class="bg-white rounded-2xl border border-slate-200 p-6 sm:p-7 shadow-sm" data-purpose="operating-hours-card">
                        <h3 class="text-sm sm:text-base font-bold text-slate-900 mb-4 pb-2 border-b border-slate-100 flex items-center space-x-2">
                            <i class="fa-regular fa-clock text-brand-red"></i>
                            <span><?php esc_html_e('Jam Buka Layanan Tatap Muka', 'hello-elementor-child'); ?></span>
                        </h3>
                        <div class="space-y-4">
                            <?php foreach ($operating_hours as $hour) : ?>
                                <div class="pb-3 border-b border-slate-100 last:border-b-0 last:pb-0">
                                    <div class="flex items-center justify-between text-xs font-bold">
                                        <span class="text-slate-800"><?php echo esc_html($hour['days']); ?></span>
                                        <span class="<?php echo $hour['is_red'] ? 'text-red-600' : 'text-brand-crimson'; ?>">
                                            <?php echo esc_html($hour['time']); ?>
                                        </span>
                                    </div>
                                    <p class="text-[10px] text-slate-500 mt-1"><?php echo esc_html($hour['status']); ?></p>
                                </div>
                            <?php endforeach; ?>
                        </div>
                    </div>

                    <!-- Card Kunjungan Pemustaka Luar UMM (Node 2215) -->
                    <div class="bg-slate-50 rounded-2xl border border-slate-200 p-6 sm:p-7 shadow-sm" data-purpose="visitor-policy-card">
                        <h3 class="text-sm sm:text-base font-bold text-slate-900 mb-3 flex items-center space-x-2">
                            <i class="fa-solid fa-id-card-clip text-brand-red"></i>
                            <span><?php esc_html_e('Kunjungan Pemustaka Luar UMM', 'hello-elementor-child'); ?></span>
                        </h3>
                        <p class="text-[11px] text-slate-600 leading-relaxed mb-3">
                            <?php esc_html_e('Perpustakaan UMM menerima kunjungan pemustaka dari universitas lain, alumni, dan masyarakat umum dengan ketentuan:', 'hello-elementor-child'); ?>
                        </p>
                        <ul class="text-[11px] text-slate-600 space-y-1.5 list-disc list-inside leading-relaxed">
                            <li><?php esc_html_e('Membawa KTP/KTM asli yang masih berlaku.', 'hello-elementor-child'); ?></li>
                            <li><?php esc_html_e('Mengisi buku tamu digital di anjungan lobi lantai 1.', 'hello-elementor-child'); ?></li>
                            <li><?php esc_html_e('Akses baca di tempat dan penelusuran katalog digital (layanan peminjaman khusus sivitas aktif UMM).', 'hello-elementor-child'); ?></li>
                        </ul>
                    </div>

                </div>

            </div>
        </div>
    </section>
    <!-- END: Contact Two-Col Container -->

    <!-- BEGIN: Lokasi & Panduan Akses Perpustakaan Kampus (Node 2218) -->
    <section id="lokasi-kampus" class="w-full bg-slate-50/70 py-12 lg:py-16 border-t border-slate-200" data-purpose="map-locations-section">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex flex-col md:flex-row md:items-center md:justify-between mb-8 pb-4 border-b border-slate-200 gap-2">
                <div>
                    <h2 class="text-xl sm:text-2xl font-bold text-slate-900 tracking-tight">
                        <?php esc_html_e('Lokasi & Panduan Akses Perpustakaan Kampus', 'hello-elementor-child'); ?>
                    </h2>
                    <p class="text-xs sm:text-sm text-slate-500 mt-1">
                        <?php esc_html_e('Gedung Pusat Kampus III dan 3 perpustakaan cabang', 'hello-elementor-child'); ?>
                    </p>
                </div>
            </div>

            <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
                <!-- Left: Google Map Visual Card (Node 2223) -->
                <div class="lg:col-span-7 bg-brand-crimson text-white rounded-2xl p-6 sm:p-7 shadow-sm flex flex-col justify-between overflow-hidden" data-purpose="central-library-map-card">
                    <div>
                        <h3 class="text-base sm:text-lg font-bold text-white mb-2 flex items-center space-x-2">
                            <span>📍</span>
                            <span><?php esc_html_e('Gedung Perpustakaan Pusat UMM (Kampus III)', 'hello-elementor-child'); ?></span>
                        </h3>
                        <p class="text-[11px] sm:text-xs text-red-100/90 leading-relaxed mb-5">
                            <?php esc_html_e('Jl. Raya Tlogomas No. 246, Babatan, Tegalgondo, Kec. Lowokwaru, Kota Malang, Jawa Timur 65144', 'hello-elementor-child'); ?>
                        </p>
                    </div>

                    <!-- Embed Google Map Iframe -->
                    <div class="w-full rounded-xl overflow-hidden bg-black/20 border border-white/20 mb-5">
                        <iframe src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3951.7547493208476!2d112.5970919!3d-7.920666199999999!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x2e7881f52488b62f%3A0x8497ab01269f607b!2sPerpustakaan%20Pusat%20UMM!5e0!3m2!1sid!2sid!4v1793623818597!5m2!1sid!2sid" width="100%" height="200" style="border:0;" class="w-full h-48 sm:h-56 rounded-lg border-0" allowfullscreen="" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" title="<?php esc_attr_e('Peta Lokasi Perpustakaan Pusat Kampus III UMM', 'hello-elementor-child'); ?>"></iframe>
                    </div>

                    <a href="https://share.google/SJ0TMT4hWGZQZVL6m" target="_blank" rel="noopener noreferrer" class="inline-flex items-center justify-center space-x-2 w-full sm:w-auto bg-white hover:bg-slate-100 text-brand-crimson font-bold text-xs px-5 py-2.5 rounded-lg transition-colors shadow-sm self-start">
                        <span><?php esc_html_e('Buka Petunjuk Arah Google Maps ↗', 'hello-elementor-child'); ?></span>
                    </a>
                </div>

                <!-- Right: 3 Branch Location Cards (Node 2229) -->
                <div class="lg:col-span-5 space-y-4" data-purpose="branches-stack">
                    <?php foreach ($branch_locations as $branch) : ?>
                        <div class="bg-white rounded-xl border border-slate-200 p-4 sm:p-5 shadow-sm hover:border-slate-300 transition-colors" data-purpose="branch-card">
                            <h4 class="text-xs sm:text-sm font-bold text-slate-900 mb-1 flex items-center space-x-2">
                                <i class="fa-solid fa-building-columns text-brand-red text-xs"></i>
                                <span><?php echo esc_html($branch['name']); ?></span>
                            </h4>
                            <p class="text-[10px] sm:text-[11px] text-slate-500 leading-relaxed">
                                <?php echo esc_html($branch['address']); ?>
                            </p>
                        </div>
                    <?php endforeach; ?>
                </div>
            </div>
        </div>
    </section>
    <!-- END: Lokasi & Panduan Akses Perpustakaan Kampus -->

</main>

<script>
document.addEventListener('DOMContentLoaded', function() {
    var form = document.getElementById('kontak-form');
    var feedback = document.getElementById('contact-feedback');
    var submitBtn = document.getElementById('contact-submit-btn');

    if (!form || !feedback || !submitBtn) return;

    form.addEventListener('submit', function(e) {
        e.preventDefault();

        var nama = form.querySelector('[name="nama"]').value.trim();
        var kontak = form.querySelector('[name="kontak"]').value.trim();
        var kategori = form.querySelector('[name="kategori"]').value.trim();
        var subjek = form.querySelector('[name="subjek"]').value.trim();
        var pesan = form.querySelector('[name="pesan"]').value.trim();

        if (!nama || !kontak || !kategori || !subjek || !pesan) {
            feedback.className = 'mb-5 p-3.5 rounded-xl text-xs font-medium bg-red-50 text-red-700 border border-red-200';
            feedback.textContent = 'Mohon lengkapi seluruh isian formulir yang bertanda bintang (*).';
            feedback.classList.remove('hidden');
            return;
        }

        var originalBtnContent = submitBtn.innerHTML;
        submitBtn.disabled = true;
        submitBtn.innerHTML = '<span>Mengirim pesan...</span>';

        fetch(form.action, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                nama: nama,
                kontak: kontak,
                kategori: kategori,
                subjek: subjek,
                pesan: pesan
            })
        })
        .then(function(res) {
            return res.json().then(function(data) {
                return { status: res.status, ok: res.ok, body: data };
            });
        })
        .then(function(result) {
            if (result.ok && result.body.success) {
                feedback.className = 'mb-5 p-3.5 rounded-xl text-xs font-medium bg-green-50 text-green-800 border border-green-200';
                feedback.textContent = result.body.message || 'Pesan Anda berhasil dikirim! Tim kami akan menindaklanjuti dalam 1x24 jam kerja.';
                feedback.classList.remove('hidden');
                form.reset();
            } else {
                feedback.className = 'mb-5 p-3.5 rounded-xl text-xs font-medium bg-red-50 text-red-700 border border-red-200';
                feedback.textContent = result.body.message || 'Terjadi kendala saat mengirim pesan. Silakan coba lagi.';
                feedback.classList.remove('hidden');
            }
        })
        .catch(function(err) {
            feedback.className = 'mb-5 p-3.5 rounded-xl text-xs font-medium bg-red-50 text-red-700 border border-red-200';
            feedback.textContent = 'Terjadi kesalahan jaringan. Silakan periksa koneksi Anda dan coba kembali.';
            feedback.classList.remove('hidden');
        })
        .finally(function() {
            submitBtn.disabled = false;
            submitBtn.innerHTML = originalBtnContent;
        });
    });
});
</script>

<?php
get_footer();
