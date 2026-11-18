<?php
/**
 * Template Name: AI Library Chat Assistant
 * Description: Dedicated AI Library Chat Assistant Interface for Universitas Muhammadiyah Malang
 */

if (!defined('ABSPATH')) {
    exit;
}

get_header();
?>

<main id="content" class="site-main bg-[#f8fafc] min-h-[calc(100vh-280px)] w-full max-w-full !max-w-none !p-0 !m-0" role="main" data-purpose="ai-chat-app">

    <!-- Top App Header Bar (Node 2881) -->
    <header class="border-b border-slate-200 bg-white py-3 sm:py-3.5 px-4 sm:px-6 lg:px-8 shadow-xs" data-purpose="ai-chat-header">
        <div class="max-w-7xl mx-auto flex flex-col md:flex-row md:items-center justify-between gap-3">
            <!-- Left: Back Button & Title Box (Node 2882) -->
            <div class="flex items-center gap-3 sm:gap-4 flex-wrap">
                <a href="<?php echo esc_url(home_url('/ai-library/')); ?>" class="inline-flex items-center gap-2 bg-[#F8FAFC] hover:bg-slate-100 border border-slate-200 text-slate-700 text-xs font-semibold px-3 sm:px-3.5 py-2 rounded-lg transition-colors cursor-pointer" data-purpose="back-to-portal" title="<?php esc_attr_e('Kembali ke Portal AI Library', 'hello-elementor-child'); ?>">
                    <i class="fa-solid fa-arrow-left text-xs text-slate-600"></i>
                    <span><?php esc_html_e('Kembali ke Portal AI Library', 'hello-elementor-child'); ?></span>
                </a>
                <div class="flex flex-col">
                    <h1 class="text-sm sm:text-base font-bold text-slate-900 leading-tight">
                        <?php esc_html_e('UMM AI Chat Assistant', 'hello-elementor-child'); ?>
                    </h1>
                    <span class="text-[11px] text-slate-500 leading-tight">
                        <?php esc_html_e('Asisten Dialog Koleksi & Panduan Layanan', 'hello-elementor-child'); ?>
                    </span>
                </div>
            </div>

            <!-- Center: Status Badge (Node 2889) -->
            <div class="flex items-center justify-start md:justify-center">
                <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-[11px] font-medium bg-[#ECFDF5] text-[#059669] border border-emerald-100" data-purpose="chat-status-badge">
                    <span class="w-1.5 h-1.5 rounded-full bg-[#059669] animate-pulse"></span>
                    <span><?php esc_html_e('Terhubung ke OPAC & Repositori Resmi UMM', 'hello-elementor-child'); ?></span>
                </span>
            </div>

            <!-- Right: Action Buttons (Node 2891) -->
            <div class="flex items-center justify-end">
                <button type="button" id="btn-new-session" class="inline-flex items-center gap-1.5 bg-[#880816] hover:bg-[#AB1121] text-white text-xs font-semibold px-3.5 py-2 rounded-lg transition-colors shadow-xs cursor-pointer" data-purpose="btn-new-session">
                    <i class="fa-solid fa-plus text-xs"></i>
                    <span><?php esc_html_e('Sesi Baru', 'hello-elementor-child'); ?></span>
                </button>
            </div>
        </div>
    </header>

    <!-- Workspace 2-Col Container (Node 2895) -->
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-5 sm:py-6" data-purpose="ai-chat-workspace">
        <div class="flex flex-col lg:flex-row gap-5 lg:gap-6 items-stretch">

            <!-- Left Sidebar (Node 2896) -->
            <aside class="w-full lg:w-80 flex-shrink-0 bg-white rounded-2xl border border-slate-200/90 p-4 sm:p-5 shadow-xs flex flex-col justify-between" data-purpose="ai-chat-sidebar">
                <div class="flex flex-col space-y-5">
                    <!-- Sessions Top Header & List (Node 2897) -->
                    <div>
                        <h2 class="text-xs font-bold text-slate-800 uppercase tracking-wider mb-2.5">
                            <?php esc_html_e('Riwayat Sesi Percakapan', 'hello-elementor-child'); ?>
                        </h2>
                        <div id="chat-sessions-list" class="space-y-1.5" data-purpose="sidebar-sessions" role="tablist" aria-label="<?php esc_attr_e('Daftar Sesi Percakapan AI', 'hello-elementor-child'); ?>">
                            <!-- Rendered dynamically by JavaScript -->
                        </div>
                    </div>

                    <!-- Connected Knowledge Base (Node 2912) -->
                    <div>
                        <h2 class="text-xs font-bold text-slate-800 uppercase tracking-wider mb-2.5">
                            <?php esc_html_e('Basis Pengetahuan Terhubung', 'hello-elementor-child'); ?>
                        </h2>
                        <div class="space-y-1.5" data-purpose="sidebar-knowledge-base">
                            <div class="flex items-center gap-2 bg-[#F0FDF4] border border-[#DCFCE7] text-[#166534] text-[11px] font-medium px-2.5 py-2 rounded-lg">
                                <i class="fa-solid fa-circle-check text-[#16A34A] text-xs flex-shrink-0"></i>
                                <span><?php esc_html_e('Katalog OPAC Buku Fisik (Aktif)', 'hello-elementor-child'); ?></span>
                            </div>
                            <div class="flex items-center gap-2 bg-[#F0FDF4] border border-[#DCFCE7] text-[#166534] text-[11px] font-medium px-2.5 py-2 rounded-lg">
                                <i class="fa-solid fa-circle-check text-[#16A34A] text-xs flex-shrink-0"></i>
                                <span><?php esc_html_e('Repositori E-Theses UMM (Aktif)', 'hello-elementor-child'); ?></span>
                            </div>
                            <div class="flex items-center gap-2 bg-[#F0FDF4] border border-[#DCFCE7] text-[#166534] text-[11px] font-medium px-2.5 py-2 rounded-lg">
                                <i class="fa-solid fa-circle-check text-[#16A34A] text-xs flex-shrink-0"></i>
                                <span><?php esc_html_e('Database Jurnal Terlanggan (Aktif)', 'hello-elementor-child'); ?></span>
                            </div>
                            <div class="flex items-center gap-2 bg-[#F0FDF4] border border-[#DCFCE7] text-[#166534] text-[11px] font-medium px-2.5 py-2 rounded-lg">
                                <i class="fa-solid fa-circle-check text-[#16A34A] text-xs flex-shrink-0"></i>
                                <span><?php esc_html_e('Panduan Prosedur Perpus (Aktif)', 'hello-elementor-child'); ?></span>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Privacy Notice Footer Box (Node 2926) -->
                <div class="mt-6 pt-4 border-t border-slate-100" data-purpose="sidebar-privacy-notice">
                    <div class="bg-[#F8FAFC] border border-slate-200/90 rounded-xl p-3 text-[11px] text-slate-500 leading-relaxed">
                        <div class="flex items-start gap-2">
                            <i class="fa-solid fa-shield-halved text-slate-400 text-xs mt-0.5 flex-shrink-0"></i>
                            <span><?php esc_html_e('Privasi Terlindungi: Riwayat dialog sesi tidak dibagikan ke pihak ketiga dan mematuhi etika akademik UMM.', 'hello-elementor-child'); ?></span>
                        </div>
                    </div>
                </div>
            </aside>

            <!-- Right Active Thread Window (Node 2928) -->
            <section class="flex-1 w-full min-w-0 bg-white rounded-2xl border border-slate-200/90 p-4 sm:p-6 shadow-xs flex flex-col justify-between h-[680px] sm:h-[720px]" data-purpose="ai-chat-window" aria-label="<?php esc_attr_e('Jendela Percakapan Asisten AI', 'hello-elementor-child'); ?>">
                
                <!-- Messages Thread Container (Node 2929) -->
                <div id="chat-messages-container" class="flex-1 overflow-y-auto space-y-4 pr-1 sm:pr-2 mb-4 scroll-smooth" data-purpose="chat-messages-thread" role="log" aria-live="polite">
                    <!-- Messages will be rendered dynamically by JavaScript -->
                </div>

                <!-- Thread Bottom Area: Suggestions & Input Console (Node 2954) -->
                <div class="pt-2 border-t border-slate-100 flex flex-col gap-2.5 flex-shrink-0">
                    
                    <!-- Suggestions Chips Row (Node 2955) -->
                    <div id="chat-suggestions-container" class="flex flex-wrap items-center gap-1.5 sm:gap-2" data-purpose="chat-suggestions" aria-label="<?php esc_attr_e('Rekomendasi Pertanyaan Cepat', 'hello-elementor-child'); ?>">
                        <!-- Suggestions rendered dynamically -->
                    </div>

                    <!-- Input Console & Disclaimer (Node 2962 & 2967) -->
                    <div class="flex flex-col gap-1.5" data-purpose="chat-input-console">
                        <form id="chat-input-form" class="flex items-center bg-[#F8FAFC] border border-slate-300 rounded-xl px-3 sm:px-4 py-2 gap-2 sm:gap-3 focus-within:border-brand-red focus-within:ring-2 focus-within:ring-brand-red/20 transition-all shadow-xs">
                            <label for="chat-input-text" class="sr-only"><?php esc_html_e('Pesan Anda untuk Asisten AI', 'hello-elementor-child'); ?></label>
                            <input type="text" id="chat-input-text" class="w-full bg-transparent border-none outline-none text-xs sm:text-sm text-slate-800 placeholder-slate-400 focus:ring-0 focus:outline-none p-0" placeholder="<?php esc_attr_e('Ketik pertanyaan atau topik riset berikutnya di sini...', 'hello-elementor-child'); ?>" autocomplete="off">
                            <button type="submit" id="chat-send-btn" class="bg-[#880816] hover:bg-[#AB1121] text-white px-3.5 py-1.5 sm:px-4 sm:py-2 rounded-lg text-xs font-semibold flex items-center space-x-1.5 transition-colors flex-shrink-0 shadow-xs cursor-pointer">
                                <span><?php esc_html_e('Kirim', 'hello-elementor-child'); ?></span>
                                <i class="fa-solid fa-paper-plane text-[11px]"></i>
                            </button>
                        </form>
                        <p class="text-[10px] text-slate-400 text-left px-1 leading-normal">
                            <?php esc_html_e('AI Library UMM menyajikan informasi berbasis basis data resmi perpustakaan. Verifikasi sumber primer tetap diwajibkan untuk penulisan karya ilmiah.', 'hello-elementor-child'); ?>
                        </p>
                    </div>

                </div>
            </section>

        </div>
    </div>

</main>

<script>
document.addEventListener('DOMContentLoaded', function() {
    var messagesContainer = document.getElementById('chat-messages-container');
    var sessionsContainer = document.getElementById('chat-sessions-list');
    var suggestionsContainer = document.getElementById('chat-suggestions-container');
    var inputForm = document.getElementById('chat-input-form');
    var inputText = document.getElementById('chat-input-text');
    var btnNewSession = document.getElementById('btn-new-session');

    var defaultGreeting = <?php echo json_encode(__('Selamat datang di Asisten AI Perpustakaan UMM. Saya siap membantu Anda menelusuri koleksi skripsi, buku teks di rak perpustakaan, artikel jurnal ilmiah, serta prosedur layanan perpustakaan. Apa topik yang ingin Anda teliti hari ini?', 'hello-elementor-child')); ?>;

    // 4 Predefined Sessions from Blueprint & Node 2700
    var predefinedSessions = [
        {
            id: 0,
            key: 'iot',
            title: <?php echo json_encode(__('Pencarian Skripsi IoT Pertanian', 'hello-elementor-child')); ?>,
            query: <?php echo json_encode(__('Saya sedang menyusun skripsi tentang pemantauan tanaman hortikultura berbasis IoT. Apakah ada referensi skripsi serupa di repositori UMM dan bagaimana cara mengakses naskah lengkapnya?', 'hello-elementor-child')); ?>,
            response: <?php echo json_encode("Berdasarkan penelusuran pangkalan data UMM Institutional Repository, ditemukan tugas akhir yang sangat relevan dengan topik Anda:\n\n1. Rancang Bangun Sistem Monitoring Kelembaban Tanah Berbasis ESP32 pada Tanaman Cabai (Fakultas Teknik, 2023)\n   Nomor Panggil: ET-2023-0412 (Pembimbing: Ir. Budi Santoso, M.T.)\n\n2. Implementasi Sensor LoRa dan NodeMCU untuk Smart Agriculture di Lahan Hortikultura (Fakultas Pertanian-Peternakan, 2024)\n   Nomor Panggil: ET-2024-0188\n\nPanduan Akses Naskah Lengkap:\n• File PDF full-text dapat diunduh langsung menggunakan login SSO UMM di portal repositori.\n• Buku referensi pendukung IoT mikrokontroler tersedia di Perpustakaan Pusat Lantai 3 Rak Klasifikasi 004.6."); ?>,
            citations: [
                {
                    label: <?php echo json_encode(__('Buka Naskah di Repositori (ET-2023-0412)', 'hello-elementor-child')); ?>,
                    url: '<?php echo esc_url(home_url('/koleksi/')); ?>',
                    iconClass: 'fa-solid fa-arrow-up-right-from-square text-[#AB1121]',
                    btnClass: 'text-[#AB1121] hover:bg-red-50'
                },
                {
                    label: <?php echo json_encode(__('Panduan Layanan E-Theses UMM', 'hello-elementor-child')); ?>,
                    url: '<?php echo esc_url(home_url('/research-support/')); ?>',
                    iconClass: 'fa-regular fa-bookmark text-slate-600',
                    btnClass: 'text-slate-700 hover:bg-slate-100'
                }
            ],
            suggestions: [
                <?php echo json_encode(__('Buku teks IoT di Lantai 3', 'hello-elementor-child')); ?>,
                <?php echo json_encode(__('Cara perpanjang masa pinjam', 'hello-elementor-child')); ?>,
                <?php echo json_encode(__('Uji similaritas Turnitin', 'hello-elementor-child')); ?>
            ]
        },
        {
            id: 1,
            key: 'yudisium',
            title: <?php echo json_encode(__('Syarat Bebas Pustaka Yudisium', 'hello-elementor-child')); ?>,
            query: <?php echo json_encode(__('Bagaimana alur dan syarat pengurusan surat bebas perpustakaan untuk yudisium?', 'hello-elementor-child')); ?>,
            response: <?php echo json_encode("Syarat penerbitan Surat Bebas Pinjam Perpustakaan untuk Yudisium:\n\n1. Tidak memiliki tanggungan pinjaman buku fisik atau denda keterlambatan di seluruh perpustakaan cabang UMM.\n2. Telah mengunggah berkas softcopy skripsi/tesis (PDF cover, lembar pengesahan, naskah lengkap) di E-Theses UMM.\n3. Menyerahkan 1 eksemplar hardcopy skripsi yang telah dijilid ke Bagian Pengolahan Lantai 2.\n\nVerifikasi berlangsung maksimal 1x24 jam kerja secara online dan status bebas perpus akan langsung terintegrasi ke KRS/SIAP."); ?>,
            citations: [
                {
                    label: <?php echo json_encode(__('Layanan Bebas Perpustakaan Online', 'hello-elementor-child')); ?>,
                    url: '<?php echo esc_url(home_url('/layanan/')); ?>',
                    iconClass: 'fa-solid fa-arrow-up-right-from-square text-[#AB1121]',
                    btnClass: 'text-[#AB1121] hover:bg-red-50'
                },
                {
                    label: <?php echo json_encode(__('Prosedur Penyerahan Tugas Akhir', 'hello-elementor-child')); ?>,
                    url: '<?php echo esc_url(home_url('/research-support/')); ?>',
                    iconClass: 'fa-regular fa-file-pdf text-slate-600',
                    btnClass: 'text-slate-700 hover:bg-slate-100'
                }
            ],
            suggestions: [
                <?php echo json_encode(__('Format upload file E-Theses', 'hello-elementor-child')); ?>,
                <?php echo json_encode(__('Jadwal loket sirkulasi', 'hello-elementor-child')); ?>,
                <?php echo json_encode(__('Syarat sumbangan buku alumni', 'hello-elementor-child')); ?>
            ]
        },
        {
            id: 2,
            key: 'mendeley',
            title: <?php echo json_encode(__('Format Sitasi Mendeley UMM', 'hello-elementor-child')); ?>,
            query: <?php echo json_encode(__('Bagaimana format sitasi resmi yang digunakan di UMM dan cara mengintegrasikannya dengan Mendeley?', 'hello-elementor-child')); ?>,
            response: <?php echo json_encode("Pedoman Sitasi Resmi UMM mengacu pada format APA Style Edisi ke-7 (Sosial-Humaniora) dan IEEE (Sains-Teknologi).\n\nLangkah integrasi Mendeley:\n1. Di Mendeley Desktop / Reference Manager, pilih Citation Style: American Psychological Association 7th Edition atau IEEE.\n2. Pastikan kelengkapan metadata naskah (judul naskah, nama penulis tanpa gelar, tahun, volume/nomor, dan DOI).\n3. Gunakan plugin Mendeley Cite pada Microsoft Word atau Google Docs untuk menyisipkan in-text citation dan daftar pustaka otomatis."); ?>,
            citations: [
                {
                    label: <?php echo json_encode(__('Panduan Sitasi & Reference Manager', 'hello-elementor-child')); ?>,
                    url: '<?php echo esc_url(home_url('/research-support/')); ?>',
                    iconClass: 'fa-solid fa-arrow-up-right-from-square text-[#AB1121]',
                    btnClass: 'text-[#AB1121] hover:bg-red-50'
                },
                {
                    label: <?php echo json_encode(__('Konsultasi Pustakawan Referensi', 'hello-elementor-child')); ?>,
                    url: '<?php echo esc_url(home_url('/kontak/')); ?>',
                    iconClass: 'fa-regular fa-comment-dots text-slate-600',
                    btnClass: 'text-slate-700 hover:bg-slate-100'
                }
            ],
            suggestions: [
                <?php echo json_encode(__('Perbedaan APA vs IEEE', 'hello-elementor-child')); ?>,
                <?php echo json_encode(__('Cara memasukkan DOI ke Mendeley', 'hello-elementor-child')); ?>,
                <?php echo json_encode(__('Uji Turnitin skripsi UMM', 'hello-elementor-child')); ?>
            ]
        },
        {
            id: 3,
            key: 'jadwal',
            title: <?php echo json_encode(__('Jadwal Ruang Baca Lantai 3', 'hello-elementor-child')); ?>,
            query: <?php echo json_encode(__('Berapa jam operasional perpustakaan hari ini dan fasilitas apa saja yang ada di ruang baca lantai 3?', 'hello-elementor-child')); ?>,
            response: <?php echo json_encode("Jadwal Operasional Perpustakaan Pusat UMM Kampus III:\n\n• Senin – Kamis: 08.00 – 19.30 WIB\n• Jumat: 08.00 – 11.00 & 13.00 – 19.30 WIB\n• Sabtu: 08.00 – 13.00 WIB\n• Minggu & Hari Libur Nasional: Tutup\n\nFasilitas Ruang Baca Lantai 3:\n• Koleksi buku tandon, referensi skripsi cetak, dan jurnal ilmiah\n• Ruang diskusi kedap suara (dapat dibooking melalui layanan perpus)\n• Akses Wi-Fi kecepatan tinggi dan stopkontak di setiap workstation."); ?>,
            citations: [
                {
                    label: <?php echo json_encode(__('Booking Ruang Diskusi', 'hello-elementor-child')); ?>,
                    url: '<?php echo esc_url(home_url('/layanan/')); ?>',
                    iconClass: 'fa-solid fa-arrow-up-right-from-square text-[#AB1121]',
                    btnClass: 'text-[#AB1121] hover:bg-red-50'
                },
                {
                    label: <?php echo json_encode(__('Fasilitas & Denah Gedung', 'hello-elementor-child')); ?>,
                    url: '<?php echo esc_url(home_url('/tentang-kami/')); ?>',
                    iconClass: 'fa-regular fa-building text-slate-600',
                    btnClass: 'text-slate-700 hover:bg-slate-100'
                }
            ],
            suggestions: [
                <?php echo json_encode(__('Ketentuan pinjam ruang diskusi', 'hello-elementor-child')); ?>,
                <?php echo json_encode(__('Layanan fotokopi lantai 1', 'hello-elementor-child')); ?>,
                <?php echo json_encode(__('Perpanjang buku online', 'hello-elementor-child')); ?>
            ]
        }
    ];

    var activeSessionIndex = 0;
    var customSessions = [];

    function formatTime(date) {
        var d = date || new Date();
        var h = String(d.getHours()).padStart(2, '0');
        var m = String(d.getMinutes()).padStart(2, '0');
        return h + ':' + m + ' WIB';
    }

    // Helper: append AI greeting bubble
    function createGreetingNode(timeStr) {
        var wrapper = document.createElement('div');
        wrapper.className = 'flex flex-col gap-1.5';

        var sender = document.createElement('div');
        sender.className = 'flex items-center gap-2';

        var botIcon = document.createElement('i');
        botIcon.className = 'fa-solid fa-robot text-[#AB1121] text-xs';
        sender.appendChild(botIcon);

        var senderName = document.createElement('span');
        senderName.className = 'text-[11px] font-semibold text-slate-500';
        senderName.textContent = 'Asisten AI Perpustakaan UMM  •  ' + (timeStr || '10:15 WIB');
        sender.appendChild(senderName);

        var bubble = document.createElement('div');
        bubble.className = 'bg-[#F8FAFC] border border-slate-200 rounded-tr-2xl rounded-br-2xl rounded-bl-2xl rounded-tl-sm p-3.5 sm:p-4 text-xs sm:text-[13px] text-slate-800 leading-relaxed max-w-3xl shadow-xs';
        bubble.textContent = defaultGreeting;

        wrapper.appendChild(sender);
        wrapper.appendChild(bubble);
        return wrapper;
    }

    // Helper: append user message bubble
    function createUserNode(text, timeStr) {
        var wrapper = document.createElement('div');
        wrapper.className = 'flex flex-col gap-1.5 items-end';

        var sender = document.createElement('div');
        sender.className = 'flex items-center gap-2';

        var senderName = document.createElement('span');
        senderName.className = 'text-[11px] font-semibold text-slate-500 text-right';
        senderName.textContent = 'Mahasiswa UMM (Akun SSO)  •  ' + (timeStr || formatTime());
        sender.appendChild(senderName);

        var bubble = document.createElement('div');
        bubble.className = 'bg-[#880816] text-white rounded-tl-2xl rounded-bl-2xl rounded-br-2xl rounded-tr-sm p-3.5 text-xs sm:text-[13px] leading-relaxed max-w-2xl shadow-xs';
        bubble.textContent = text;

        wrapper.appendChild(sender);
        wrapper.appendChild(bubble);
        return wrapper;
    }

    // Helper: append AI response bubble with citation buttons
    function createAINode(text, citations, timeStr) {
        var wrapper = document.createElement('div');
        wrapper.className = 'flex flex-col gap-1.5';

        var sender = document.createElement('div');
        sender.className = 'flex items-center gap-2';

        var botIcon = document.createElement('i');
        botIcon.className = 'fa-solid fa-robot text-[#AB1121] text-xs';
        sender.appendChild(botIcon);

        var senderName = document.createElement('span');
        senderName.className = 'text-[11px] font-semibold text-slate-500';
        senderName.textContent = 'Asisten AI Perpustakaan UMM  •  ' + (timeStr || formatTime());
        sender.appendChild(senderName);

        var bubble = document.createElement('div');
        bubble.className = 'bg-[#F8FAFC] border border-slate-200 rounded-tr-2xl rounded-br-2xl rounded-bl-2xl rounded-tl-sm p-3.5 sm:p-4 text-xs sm:text-[13px] text-slate-800 leading-relaxed max-w-3xl shadow-xs';

        var textContent = document.createElement('div');
        textContent.className = 'whitespace-pre-line leading-relaxed';
        textContent.textContent = text;
        bubble.appendChild(textContent);

        if (Array.isArray(citations) && citations.length > 0) {
            var citationContainer = document.createElement('div');
            citationContainer.className = 'flex flex-wrap items-center gap-2 mt-3 pt-3 border-t border-slate-200/80';
            citationContainer.setAttribute('data-purpose', 'chat-citation-actions');

            citations.forEach(function(cit) {
                var btn = document.createElement('a');
                btn.href = cit.url;
                btn.className = 'inline-flex items-center gap-1.5 bg-white border border-slate-300 text-xs font-semibold px-3 py-1.5 rounded-lg transition-colors shadow-xs ' + (cit.btnClass || 'text-slate-700 hover:bg-slate-50');

                var icon = document.createElement('i');
                icon.className = cit.iconClass || 'fa-solid fa-arrow-up-right-from-square text-xs';
                btn.appendChild(icon);

                var span = document.createElement('span');
                span.textContent = cit.label;
                btn.appendChild(span);

                citationContainer.appendChild(btn);
            });

            bubble.appendChild(citationContainer);
        }

        wrapper.appendChild(sender);
        wrapper.appendChild(bubble);
        return wrapper;
    }

    // Helper: typing simulation indicator
    function showTypingIndicator() {
        var indicator = document.createElement('div');
        indicator.id = 'chat-typing-indicator';
        indicator.className = 'flex items-center gap-2 py-1 px-1';

        var icon = document.createElement('i');
        icon.className = 'fa-solid fa-robot text-[#AB1121] text-xs';
        indicator.appendChild(icon);

        var label = document.createElement('span');
        label.className = 'text-[11px] font-medium text-slate-500 italic';
        label.textContent = 'Asisten AI sedang menyusun jawaban dari repositori...';
        indicator.appendChild(label);

        messagesContainer.appendChild(indicator);
        messagesContainer.scrollTop = messagesContainer.scrollHeight;
    }

    function removeTypingIndicator() {
        var el = document.getElementById('chat-typing-indicator');
        if (el) {
            el.remove();
        }
    }

    // Render suggestions chips
    function renderSuggestions(list) {
        suggestionsContainer.innerHTML = '';
        if (!Array.isArray(list) || list.length === 0) return;

        list.forEach(function(item) {
            var chip = document.createElement('button');
            chip.type = 'button';
            chip.className = 'bg-slate-100 hover:bg-red-50 hover:text-[#AB1121] hover:border-red-200 border border-transparent text-slate-700 text-[11px] font-medium px-2.5 py-1 rounded-md transition-all cursor-pointer shadow-2xs';
            chip.textContent = item;
            chip.addEventListener('click', function() {
                handleUserQuery(item);
            });
            suggestionsContainer.appendChild(chip);
        });
    }

    // Render sidebar session list
    function renderSidebarSessions() {
        sessionsContainer.innerHTML = '';

        // Predefined sessions
        predefinedSessions.forEach(function(session, idx) {
            var btn = document.createElement('button');
            btn.type = 'button';
            btn.className = 'w-full text-left flex items-center gap-2.5 px-3 py-2.5 rounded-xl border text-xs transition-all cursor-pointer ' + 
                (activeSessionIndex === idx ? 'bg-[#FEF2F2] border-[#FECACA] text-[#880816] font-semibold shadow-xs' : 'bg-[#F8FAFC] hover:bg-slate-50 border-[#F1F5F9] text-slate-700 font-medium');
            btn.setAttribute('data-session-index', idx);
            btn.setAttribute('role', 'tab');
            btn.setAttribute('aria-selected', activeSessionIndex === idx ? 'true' : 'false');

            var icon = document.createElement('i');
            icon.className = 'fa-regular fa-message text-xs flex-shrink-0 ' + (activeSessionIndex === idx ? 'text-[#AB1121]' : 'text-slate-400');
            btn.appendChild(icon);

            var titleSpan = document.createElement('span');
            titleSpan.className = 'truncate';
            titleSpan.textContent = session.title;
            btn.appendChild(titleSpan);

            btn.addEventListener('click', function() {
                switchSession(idx);
            });

            sessionsContainer.appendChild(btn);
        });

        // Custom sessions if any
        customSessions.forEach(function(session, cIdx) {
            var idx = predefinedSessions.length + cIdx;
            var btn = document.createElement('button');
            btn.type = 'button';
            btn.className = 'w-full text-left flex items-center gap-2.5 px-3 py-2.5 rounded-xl border text-xs transition-all cursor-pointer ' + 
                (activeSessionIndex === idx ? 'bg-[#FEF2F2] border-[#FECACA] text-[#880816] font-semibold shadow-xs' : 'bg-[#F8FAFC] hover:bg-slate-50 border-[#F1F5F9] text-slate-700 font-medium');
            btn.setAttribute('data-session-index', idx);
            btn.setAttribute('role', 'tab');
            btn.setAttribute('aria-selected', activeSessionIndex === idx ? 'true' : 'false');

            var icon = document.createElement('i');
            icon.className = 'fa-regular fa-message text-xs flex-shrink-0 ' + (activeSessionIndex === idx ? 'text-[#AB1121]' : 'text-slate-400');
            btn.appendChild(icon);

            var titleSpan = document.createElement('span');
            titleSpan.className = 'truncate';
            titleSpan.textContent = session.title;
            btn.appendChild(titleSpan);

            btn.addEventListener('click', function() {
                switchSession(idx);
            });

            sessionsContainer.appendChild(btn);
        });
    }

    // Switch active session
    function switchSession(index) {
        activeSessionIndex = index;
        renderSidebarSessions();
        messagesContainer.innerHTML = '';

        if (index < predefinedSessions.length) {
            var session = predefinedSessions[index];
            messagesContainer.appendChild(createGreetingNode('10:15 WIB'));
            messagesContainer.appendChild(createUserNode(session.query, '10:16 WIB'));
            messagesContainer.appendChild(createAINode(session.response, session.citations, '10:16 WIB'));
            renderSuggestions(session.suggestions);
        } else {
            var customIndex = index - predefinedSessions.length;
            var cSession = customSessions[customIndex];
            messagesContainer.appendChild(createGreetingNode(cSession.greetingTime || formatTime()));
            if (cSession.messages && cSession.messages.length > 0) {
                cSession.messages.forEach(function(msg) {
                    if (msg.type === 'user') {
                        messagesContainer.appendChild(createUserNode(msg.text, msg.time));
                    } else if (msg.type === 'ai') {
                        messagesContainer.appendChild(createAINode(msg.text, msg.citations, msg.time));
                    }
                });
            }
            renderSuggestions(cSession.suggestions || ['Cari skripsi lain', 'Panduan layanan UMM', 'Jadwal operasional']);
        }

        messagesContainer.scrollTop = messagesContainer.scrollHeight;
    }

    // Match or create contextual AI response for arbitrary query
    function generateAssistantResponse(query) {
        var q = (query || '').toLowerCase().trim();
        if (q.indexOf('iot') !== -1 || q.indexOf('pertanian') !== -1 || q.indexOf('cabai') !== -1 || q.indexOf('sensor') !== -1) {
            return {
                text: predefinedSessions[0].response,
                citations: predefinedSessions[0].citations
            };
        } else if (q.indexOf('yudisium') !== -1 || q.indexOf('bebas') !== -1 || q.indexOf('syarat') !== -1) {
            return {
                text: predefinedSessions[1].response,
                citations: predefinedSessions[1].citations
            };
        } else if (q.indexOf('mendeley') !== -1 || q.indexOf('sitasi') !== -1 || q.indexOf('apa') !== -1 || q.indexOf('referensi') !== -1) {
            return {
                text: predefinedSessions[2].response,
                citations: predefinedSessions[2].citations
            };
        } else if (q.indexOf('jadwal') !== -1 || q.indexOf('buka') !== -1 || q.indexOf('operasional') !== -1 || q.indexOf('jam') !== -1 || q.indexOf('lantai') !== -1) {
            return {
                text: predefinedSessions[3].response,
                citations: predefinedSessions[3].citations
            };
        } else {
            return {
                text: "Pertanyaan Anda mengenai '" + query + "' telah dicocokkan dengan katalog OPAC dan repositori E-Theses UMM.\n\nSistem merekomendasikan pencarian naskah primer di katalog koleksi digital atau menghubungi pustakawan referensi melalui layanan Research Support untuk pendampingan sitasi dan literatur ilmiah.",
                citations: [
                    {
                        label: <?php echo json_encode(__('Koleksi Digital UMM', 'hello-elementor-child')); ?>,
                        url: '<?php echo esc_url(home_url('/koleksi/')); ?>',
                        iconClass: 'fa-solid fa-arrow-up-right-from-square text-[#AB1121]',
                        btnClass: 'text-[#AB1121] hover:bg-red-50'
                    },
                    {
                        label: <?php echo json_encode(__('Layanan Research Support', 'hello-elementor-child')); ?>,
                        url: '<?php echo esc_url(home_url('/research-support/')); ?>',
                        iconClass: 'fa-regular fa-bookmark text-slate-600',
                        btnClass: 'text-slate-700 hover:bg-slate-100'
                    }
                ]
            };
        }
    }

    // Handle user query submission
    function handleUserQuery(queryText) {
        if (!queryText || !queryText.trim()) return;
        var cleanText = queryText.trim();

        // Append user message immediately
        var now = formatTime();
        messagesContainer.appendChild(createUserNode(cleanText, now));
        messagesContainer.scrollTop = messagesContainer.scrollHeight;

        // Show typing simulation
        showTypingIndicator();

        setTimeout(function() {
            removeTypingIndicator();
            var responseData = generateAssistantResponse(cleanText);
            messagesContainer.appendChild(createAINode(responseData.text, responseData.citations, formatTime()));
            messagesContainer.scrollTop = messagesContainer.scrollHeight;

            // If in custom session, track message history
            if (activeSessionIndex >= predefinedSessions.length) {
                var cIndex = activeSessionIndex - predefinedSessions.length;
                customSessions[cIndex].messages.push({ type: 'user', text: cleanText, time: now });
                customSessions[cIndex].messages.push({ type: 'ai', text: responseData.text, citations: responseData.citations, time: formatTime() });
            }
        }, 600);
    }

    // Reset to brand new session
    function startNewSession() {
        var newSessionId = customSessions.length + 1;
        var newSession = {
            id: 'custom-' + newSessionId,
            title: <?php echo json_encode(__('Percakapan Baru', 'hello-elementor-child')); ?> + ' #' + newSessionId,
            greetingTime: formatTime(),
            messages: [],
            suggestions: [
                <?php echo json_encode(__('Cari skripsi IoT pertanian di UMM', 'hello-elementor-child')); ?>,
                <?php echo json_encode(__('Syarat surat bebas perpustakaan yudisium', 'hello-elementor-child')); ?>,
                <?php echo json_encode(__('Panduan format sitasi Mendeley UMM', 'hello-elementor-child')); ?>
            ]
        };

        customSessions.push(newSession);
        switchSession(predefinedSessions.length + customSessions.length - 1);

        if (inputText) {
            inputText.value = '';
            inputText.focus();
        }
    }

    // Input form submit listener
    if (inputForm) {
        inputForm.addEventListener('submit', function(e) {
            e.preventDefault();
            if (inputText && inputText.value.trim()) {
                var text = inputText.value;
                inputText.value = '';
                handleUserQuery(text);
            }
        });
    }

    // "Sesi Baru" button listener
    if (btnNewSession) {
        btnNewSession.addEventListener('click', function() {
            startNewSession();
        });
    }

    // Initialize: check URL Query Param (e.g. ?q=... or ?prompt=...)
    var urlParams = new URLSearchParams(window.location.search);
    var initialQuery = urlParams.get('q') || urlParams.get('prompt');

    if (initialQuery && initialQuery.trim()) {
        var qLower = initialQuery.toLowerCase().trim();
        var matchedIndex = -1;

        if (qLower.indexOf('iot') !== -1 || qLower.indexOf('pertanian') !== -1 || qLower.indexOf('cabai') !== -1) {
            matchedIndex = 0;
        } else if (qLower.indexOf('yudisium') !== -1 || qLower.indexOf('bebas') !== -1 || qLower.indexOf('syarat') !== -1) {
            matchedIndex = 1;
        } else if (qLower.indexOf('mendeley') !== -1 || qLower.indexOf('sitasi') !== -1 || qLower.indexOf('apa') !== -1) {
            matchedIndex = 2;
        } else if (qLower.indexOf('jadwal') !== -1 || qLower.indexOf('operasional') !== -1 || qLower.indexOf('jam') !== -1) {
            matchedIndex = 3;
        }

        if (matchedIndex !== -1) {
            switchSession(matchedIndex);
        } else {
            // Create a custom session for the incoming prompt
            var incomingSession = {
                id: 'custom-incoming',
                title: initialQuery.length > 28 ? initialQuery.substring(0, 25) + '...' : initialQuery,
                greetingTime: formatTime(),
                messages: [],
                suggestions: [
                    <?php echo json_encode(__('Koleksi buku terkait', 'hello-elementor-child')); ?>,
                    <?php echo json_encode(__('Panduan sitasi Mendeley', 'hello-elementor-child')); ?>,
                    <?php echo json_encode(__('Jadwal operasional perpus', 'hello-elementor-child')); ?>
                ]
            };
            customSessions.push(incomingSession);
            switchSession(predefinedSessions.length);
            handleUserQuery(initialQuery);
        }
    } else {
        // Default to Session 0 (IoT Pertanian)
        switchSession(0);
    }
});
</script>

<?php
get_footer();
