#!/usr/bin/env bash
set -e
export COMPOSE_PROJECT_NAME="${COMPOSE_PROJECT_NAME:-perpustakaan-umm}"

# Resolve script directory to repository/worktree root
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
cd "$ROOT_DIR"

echo "=== Menyiapkan Halaman Berita & Single Post Perpustakaan UMM ==="

# Pastikan container berjalan
docker compose up -d wordpress db

# Pastikan plugin & child theme aktif
docker compose run --rm wpcli wp theme activate hello-elementor-child || true
docker compose run --rm wpcli wp plugin activate elementor umm-library-core || true

# Seed Kategori dan Post Berita
docker compose run --rm wpcli wp eval '
// 1. Pastikan kategori ada
$categories = [
    "berita"     => "Berita",
    "pengumuman" => "Pengumuman",
    "agenda"     => "Agenda",
    "artikel"    => "Artikel",
];

$cat_ids = [];
foreach ($categories as $slug => $name) {
    $term = get_term_by("slug", $slug, "category");
    if (!$term) {
        $created = wp_insert_term($name, "category", ["slug" => $slug]);
        if (!is_wp_error($created)) {
            $cat_ids[$slug] = $created["term_id"];
            echo "Kategori created: $name ($slug)\n";
        }
    } else {
        $cat_ids[$slug] = $term->term_id;
    }
}

// Trash default hello-world post if present so only 10 curated news posts appear
$hello_post = get_page_by_path("hello-world", OBJECT, "post");
if ($hello_post) {
    wp_trash_post($hello_post->ID);
}

// 2. Definisi 10 Post FigCraft Node 1392
$posts_data = [
    [
        "title"        => "Workshop Mendeley untuk Penulisan Karya Ilmiah Mahasiswa Akhir",
        "slug"         => "workshop-mendeley-karya-ilmiah",
        "cat"          => "berita",
        "badge"        => "WORKSHOP",
        "thumb"        => "news-thumb-workshop.svg",
        "author"       => "Humas Perpus",
        "date"         => "2026-10-20 12:00:00",
        "display_date" => "20 Oktober 2026",
        "excerpt"      => "Pelatihan komprehensif teknik sitasi otomatis dan manajemen kepustakaan menggunakan Mendeley Reference Manager.",
        "content"      => "<p><strong>MALANG</strong> – UPT Perpustakaan Universitas Muhammadiyah Malang kembali menyelenggarakan kegiatan bimbingan teknis berkala bertajuk \"Optimalisasi Reference Manager Mendeley untuk Karya Ilmiah Berkualitas\". Acara yang dihelat pada (20/10) bertempat di Ruang Training Multimedia Lantai 3 Perpustakaan Pusat ini diikuti oleh lebih dari 150 mahasiswa tingkat akhir dari berbagai fakultas.</p><p>Kegiatan ini diinisiasi untuk memberikan pemahaman komprehensif bagi mahasiswa yang sedang menempuh tugas akhir, skripsi, maupun tesis agar memiliki kecakapan standar dalam mengelola kepustakaan digital, melakukan sitasi in-text yang konsisten, dan menyusun daftar pustaka otomatis sesuai standar internasional (APA 7th, IEEE, Harvard).</p><h3>Materi yang Dikupas Secara Mendalam:</h3><ul><li>Instalasi dan sinkronisasi Mendeley Reference Manager dengan Microsoft Word.</li><li>Pemanfaatan Mendeley Web Importer dari database ScienceDirect, Scopus, dan ProQuest.</li><li>Pengelompokan dokumen berdasarkan topik riset dan metadata tagging.</li><li>Otomatisasi format sitasi dan pengecekan silang daftar pustaka.</li></ul><p>Bagi sivitas akademika yang belum berkesempatan hadir, rekaman sesi workshop dan materi presentasi dapat diunduh melalui repositori daring perpustakaan pada portal resmi.</p>",
        "tags"         => ["Mendeley", "LiterasiInformasi", "KaryaIlmiah", "PerpustakaanUMM", "Bimtek2024"],
        "quote"        => "Ketepatan sitasi dan integritas akademik adalah fondasi reputasi karya ilmiah mahasiswa. Mendeley bukan sekadar alat bantu pengetikan, melainkan manajer pengetahuan yang mengamankan orisinalitas riset dari potensi plagiarisme tidak disengaja.",
        "caption"      => "Dokumentasi Workshop Literasi Informasi & Reference Manager — Ruang Training Kampus III UMM",
    ],
    [
        "title"        => "Perpanjangan Akses Database Internasional ProQuest & EBSCO 2024",
        "slug"         => "perpanjangan-akses-database-proquest-ebsco-2024",
        "cat"          => "pengumuman",
        "badge"        => "PENGUMUMAN",
        "thumb"        => "news-thumb-pengumuman.svg",
        "author"       => "Divisi E-Resources",
        "date"         => "2026-10-20 11:00:00",
        "display_date" => "18 Oktober 2026",
        "excerpt"      => "Sivitas akademika UMM dapat menikmati akses penuh jurnal ilmiah global dari jaringan kampus maupun remote access.",
        "content"      => "<p>Perpustakaan Universitas Muhammadiyah Malang secara resmi memperpanjang masa langganan pangkalan data jurnal internasional terkemuka ProQuest dan EBSCO Information Services untuk tahun akademik 2024.</p><p>Langkah ini merupakan komitmen berkelanjutan universitas dalam memfasilitasi kebutuhan riset mutakhir bagi dosen, peneliti, dan mahasiswa di seluruh program studi. Akses dapat dinikmati langsung melalui jaringan WiFi kampus UMM tanpa login tambahan, atau menggunakan fasilitas Remote Access portal perpustakaan saat berada di luar kampus.</p>",
        "tags"         => ["ProQuest", "EBSCO", "DatabaseJurnal", "EResources"],
        "quote"        => "Akses literatur bereputasi global adalah hak seluruh sivitas akademika guna mendorong publikasi berdaya saing internasional.",
        "caption"      => "Akses Database Jurnal Internasional Berlangganan UMM 2024",
    ],
    [
        "title"        => "Bimbingan Teknis Pemanfaatan AI untuk Penelusuran Sumber Riset",
        "slug"         => "bimbingan-teknis-pemanfaatan-ai-riset",
        "cat"          => "agenda",
        "badge"        => "AGENDA",
        "thumb"        => "news-thumb-agenda.svg",
        "author"       => "Pustakawan AI",
        "date"         => "2026-10-20 10:00:00",
        "display_date" => "25 Oktober 2026",
        "excerpt"      => "Sosialisasi integrasi kecerdasan buatan etis dalam mempercepat pencarian referensi literatur akademik.",
        "content"      => "<p>Dalam rangka merespons dinamika teknologi kecerdasan artifisial, Perpustakaan UMM mengundang seluruh mahasiswa untuk menghadiri Bimbingan Teknis \"Etika dan Teknik Prompting AI dalam Literature Review\".</p><p>Pelatihan ini mengupas penggunaan instrumen AI seperti Scopus AI, Elicit, dan Semantic Scholar untuk memetakan tren riset serta menemukan celah penelitian (research gap) tanpa mengorbankan integritas akademik.</p>",
        "tags"         => ["ArtificialIntelligence", "SmartLibrary", "Bimtek", "Riset"],
        "quote"        => "AI adalah akselerator pencarian wawasan, namun penalaran kritis peneliti tetap menjadi penentu kebenaran ilmiah.",
        "caption"      => "Bimbingan Teknis Pemanfaatan AI untuk Penelusuran Riset UMM",
        "agenda_date"     => "2026-10-25",
        "agenda_time"     => "09.00 - 12.00 WIB",
        "agenda_location" => "Ruang Training Perpustakaan",
    ],
    [
        "title"        => "Strategi Menembus Jurnal Bereputasi Internasional Terindeks Scopus",
        "slug"         => "strategi-menembus-jurnal-scopus",
        "cat"          => "artikel",
        "badge"        => "ARTIKEL",
        "thumb"        => "news-thumb-artikel.svg",
        "author"       => "Dr. Sulastri",
        "date"         => "2026-10-20 09:00:00",
        "display_date" => "15 Oktober 2026",
        "excerpt"      => "Ulasan praktis pemilihan jurnal sasaran, format penulisan IMRAD, dan penanganan revisi peer-review.",
        "content"      => "<p>Menulis artikel ilmiah yang lolos evaluasi ketat editor jurnal Q1/Q2 memerlukan strategi terencana sejak tahap perumusan novelty hingga korespondensi perbaikan naskah.</p><p>Artikel edukatif ini mengulas struktur standar IMRAD (Introduction, Methods, Results, and Discussion), cara memilih publisher kredibel, serta tips membalas reviewers comment secara diplomatis dan berbobot ilmiah.</p>",
        "tags"         => ["Scopus", "PublikasiIlmiah", "JurnalInternasional", "TipsAkademik"],
        "quote"        => "Kunci publikasi internasional bukan semata data rumit, melainkan narasi argumen yang kokoh dan metodologi yang transparan.",
        "caption"      => "Workshop Strategi Publikasi Ilmiah Terindeks Scopus UMM",
    ],
    [
        "title"        => "Kunjungan dan Bimtek Mahasiswa Overseas di Perpustakaan UMM",
        "slug"         => "kunjungan-bimtek-mahasiswa-overseas",
        "cat"          => "berita",
        "badge"        => "BERITA",
        "thumb"        => "news-thumb-workshop.svg",
        "author"       => "Admin",
        "date"         => "2026-10-20 08:00:00",
        "display_date" => "12 Oktober 2026",
        "excerpt"      => "Mahasiswa program internasional diperkenalkan pada ekosistem layanan literasi digital dan fasilitas perpustakaan.",
        "content"      => "<p>Sebanyak 35 mahasiswa asing program transfer kredit dari berbagai negara mengunjungi Perpustakaan Pusat Kampus III UMM. Kunjungan ini diisi dengan tur fasilitas modern, registrasi smart membership RFID, dan orientasi katalog multibahasa.</p>",
        "tags"         => ["InternationalStudents", "Overseas", "SmartLibrary", "UMMMalang"],
        "quote"        => "Perpustakaan UMM menyambut komunitas global dengan layanan inklusif berstandar internasional.",
        "caption" => "Kunjungan Mahasiswa Asing Overseas di Kampus III UMM",
    ],
    [
        "title"        => "Penyesuaian Jam Layanan Perpustakaan Selama Libur Nasional",
        "slug"         => "penyesuaian-jam-layanan-libur-nasional",
        "cat"          => "pengumuman",
        "badge"        => "PENGUMUMAN",
        "thumb"        => "news-thumb-pengumuman.svg",
        "author"       => "Tata Usaha",
        "date"         => "2026-10-20 07:00:00",
        "display_date" => "10 Oktober 2026",
        "excerpt"      => "Informasi jadwal buka operasional anjungan mandiri dan layanan sirkulasi perpustakaan kampus III.",
        "content"      => "<p>Diberitahukan kepada segenap pemustaka bahwa dalam rangka memperingati hari libur nasional, layanan luring konter sirkulasi dan ruang baca lantai 2-3 mengalami penyesuaian jadwal operasional. Layanan digital e-library, repositori, dan book drop tetap aktif 24 jam.</p>",
        "tags"         => ["Pengumuman", "JamLayanan", "LiburNasional"],
        "quote"        => "Layanan digital perpustakaan tetap siaga melayani kebutuhan akademik Anda tanpa henti.",
        "caption"      => "Jadwal Layanan Libur Nasional UPT Perpustakaan UMM",
    ],
    [
        "title"        => "Kelas Literasi Informasi: Manajemen Sitasi Efektif dengan Zotero",
        "slug"         => "kelas-literasi-informasi-zotero",
        "cat"          => "agenda",
        "badge"        => "AGENDA",
        "thumb"        => "news-thumb-agenda.svg",
        "author"       => "Tim Literasi",
        "date"         => "2026-10-20 06:00:00",
        "display_date" => "27 Oktober 2026",
        "excerpt"      => "Workshop berkala bagi mahasiswa baru dan tingkat akhir untuk memperkuat kompetensi penelusuran ilmiah.",
        "content"      => "<p>Zotero merupakan reference manager open-source yang sangat fleksibel dan andal. Kelas ini membekali mahasiswa keterampilan menyusun library riset, membuat catatan anotasi PDF, serta sinkronisasi grup kolaborasi penelitian.</p>",
        "tags"         => ["Zotero", "LiterasiInformasi", "ReferenceManager", "KelasPerpus"],
        "quote"        => "Manajemen referensi yang terstruktur menghemat separuh waktu penulisan karya ilmiah Anda.",
        "caption"      => "Kelas Literasi Informasi Reference Manager Zotero UMM",
        "agenda_date"     => "2026-10-27",
        "agenda_time"     => "09.00 - 11.00 WIB",
        "agenda_location" => "Ruang Literasi Informasi",
    ],
    [
        "title"        => "Etika Penggunaan Artificial Intelligence dalam Penyusunan Skripsi",
        "slug"         => "etika-penggunaan-ai-skripsi",
        "cat"          => "artikel",
        "badge"        => "ARTIKEL",
        "thumb"        => "news-thumb-artikel.svg",
        "author"       => "Farhan Ramadhan",
        "date"         => "2026-10-20 05:00:00",
        "display_date" => "08 Oktober 2026",
        "excerpt"      => "Panduan batas integritas akademik pemanfaatan generative AI agar bebas dari sanksi pelanggaran turnitin.",
        "content"      => "<p>Generative AI menawarkan kemudahan dalam merapikan gaya bahasa dan ideasi awal, namun penyalahgunaan seperti fabrikasi kutipan atau ghost-writing melanggar kode etik akademik. Artikel ini menyajikan pedoman deklarasi AI dan teknik verifikasi silang referensi primer.</p>",
        "tags"         => ["AIInEducation", "Turnitin", "EtikaAkademik", "Skripsi"],
        "quote"        => "Kejujuran intelektual adalah mahkota tertinggi seorang akademisi di era disrupsi digital.",
        "caption"      => "Sosialisasi Etika AI dalam Penyusunan Tugas Akhir Mahasiswa",
    ],
    [
        "title"        => "Pustakawan UMM Hadir Sebagai Pemateri Pengenalan Layanan di Pesmaba",
        "slug"         => "pustakawan-umm-pemateri-pesmaba",
        "cat"          => "berita",
        "badge"        => "BERITA",
        "thumb"        => "news-placeholder.svg",
        "author"       => "Humas Perpus",
        "date"         => "2026-10-20 04:00:00",
        "display_date" => "05 Oktober 2026",
        "excerpt"      => "Sosialisasi perdana fasilitas smart library kepada ribuan mahasiswa baru Universitas Muhammadiyah Malang.",
        "content"      => "<p>Tim pustakawan UMM memperkenalkan portal layanan perpustakaan digital, peminjaman mandiri berbasis kartu tanda mahasiswa (KTM) terintegrasi chip RFID, dan akses ribuan koleksi buku fisik maupun digital kepada mahasiswa baru pada pekan Pesmaba.</p>",
        "tags"         => ["Pesmaba", "MahasiswaBaru", "SmartLibrary", "UMM"],
        "quote"        => "Perpustakaan adalah jantung peradaban kampus tempat bibit intelektual mulai bertumbuh.",
        "caption"      => "Pustakawan UMM Mengisi Pengenalan Layanan di Pesmaba",
    ],
    [
        "title"        => "Tata Cara Bebas Pustaka Online Terintegrasi Wisuda Periode II",
        "slug"         => "tata-cara-bebas-pustaka-online-wisuda",
        "cat"          => "pengumuman",
        "badge"        => "PENGUMUMAN",
        "thumb"        => "news-thumb-pengumuman.svg",
        "author"       => "Layanan Pemustaka",
        "date"         => "2026-10-20 03:00:00",
        "display_date" => "01 Oktober 2026",
        "excerpt"      => "Syarat lengkap unggah mandiri tugas akhir di repository dan validasi bebas tanggungan perpustakaan.",
        "content"      => "<p>Calon wisudawan Periode II diwajibkan menyelesaikan verifikasi bebas pustaka secara online melalui portal sistem informasi perpustakaan. Syarat mencakup pelunasan pinjaman buku dan persetujuan unggah mandiri file naskah tugas akhir.</p>",
        "tags"         => ["BebasPustaka", "Wisuda", "Repository", "LayananOnline"],
        "quote"        => "Bebas tanggungan pustaka kini 100% online, cepat, dan terhubung langsung ke sistem wisuda universitas.",
        "caption"      => "Panduan Bebas Pustaka Online Terintegrasi Wisuda Periode II",
    ],
];

foreach ($posts_data as $p) {
    $existing = get_page_by_path($p["slug"], OBJECT, "post");
    if (!$existing) {
        $post_id = wp_insert_post([
            "post_title"   => $p["title"],
            "post_name"    => $p["slug"],
            "post_content" => $p["content"],
            "post_excerpt" => $p["excerpt"],
            "post_status"  => "publish",
            "post_type"    => "post",
            "post_date"    => $p["date"],
        ]);

        if (!is_wp_error($post_id)) {
            if (isset($cat_ids[$p["cat"]])) {
                wp_set_post_categories($post_id, [$cat_ids[$p["cat"]]]);
            }
            if (!empty($p["tags"])) {
                wp_set_post_tags($post_id, $p["tags"]);
            }
            update_post_meta($post_id, "_umm_news_badge", $p["badge"]);
            update_post_meta($post_id, "_umm_news_thumbnail", $p["thumb"]);
            update_post_meta($post_id, "_umm_news_author", $p["author"]);
            update_post_meta($post_id, "_umm_display_date", $p["display_date"]);
            update_post_meta($post_id, "_umm_quote_text", $p["quote"]);
            update_post_meta($post_id, "_umm_quote_author", "Kepala UPT Perpustakaan Universitas Muhammadiyah Malang");
            update_post_meta($post_id, "_umm_image_caption", $p["caption"]);
            if (!empty($p["agenda_date"])) {
                update_post_meta($post_id, "_umm_agenda_date", $p["agenda_date"]);
            }
            if (!empty($p["agenda_time"])) {
                update_post_meta($post_id, "_umm_agenda_time", $p["agenda_time"]);
            }
            if (!empty($p["agenda_location"])) {
                update_post_meta($post_id, "_umm_agenda_location", $p["agenda_location"]);
            }

            echo "Post seeded: " . $p["title"] . " (ID: $post_id)\n";
        }
    } else {
        wp_update_post([
            "ID"            => $existing->ID,
            "post_date"     => $p["date"],
            "post_date_gmt" => get_gmt_from_date($p["date"]),
        ]);
        if (isset($cat_ids[$p["cat"]])) {
            wp_set_post_categories($existing->ID, [$cat_ids[$p["cat"]]]);
        }
        if (!empty($p["tags"])) {
            wp_set_post_tags($existing->ID, $p["tags"]);
        }
        update_post_meta($existing->ID, "_umm_news_badge", $p["badge"]);
        update_post_meta($existing->ID, "_umm_news_thumbnail", $p["thumb"]);
        update_post_meta($existing->ID, "_umm_news_author", $p["author"]);
        update_post_meta($existing->ID, "_umm_display_date", $p["display_date"]);
        update_post_meta($existing->ID, "_umm_quote_text", $p["quote"]);
        update_post_meta($existing->ID, "_umm_image_caption", $p["caption"]);
        if (!empty($p["agenda_date"])) {
            update_post_meta($existing->ID, "_umm_agenda_date", $p["agenda_date"]);
        }
        if (!empty($p["agenda_time"])) {
            update_post_meta($existing->ID, "_umm_agenda_time", $p["agenda_time"]);
        }
        if (!empty($p["agenda_location"])) {
            update_post_meta($existing->ID, "_umm_agenda_location", $p["agenda_location"]);
        }
        echo "Post updated: " . $p["title"] . " (ID: " . $existing->ID . ")\n";
    }
}
'

# Pastikan halaman Berita ada dan menggunakan template page-berita.php
docker compose run --rm wpcli wp eval '
$page = get_page_by_path("berita");
if (!$page) {
    $id = wp_insert_post([
        "post_title"    => "Berita",
        "post_name"     => "berita",
        "post_status"   => "publish",
        "post_type"     => "page",
        "page_template" => "page-berita.php",
    ]);
    echo "Halaman Berita berhasil dibuat (ID: $id).\n";
} else {
    update_post_meta($page->ID, "_wp_page_template", "page-berita.php");
    echo "Halaman Berita sudah ada (ID: " . $page->ID . "). Template dipastikan page-berita.php.\n";
}
'

# Flush rewrite rules WordPress
docker compose run --rm wpcli wp rewrite flush --hard || true

# Verifikasi respons HTTP 200 pada /berita/
echo "=== Verifikasi Halaman Berita HTTP Status ==="
HTTP_CODE=$(python3 -c "import urllib.request; print(urllib.request.urlopen('http://localhost:48823/berita/').getcode())")
if [ "$HTTP_CODE" = "200" ]; then
    echo "✓ Halaman Berita (http://localhost:48823/berita/) merespons HTTP 200 OK."
else
    echo "✗ Gagal: Halaman Berita merespons HTTP $HTTP_CODE"
    exit 1
fi

# Verifikasi respons HTTP 200 pada single post
echo "=== Verifikasi Single Post HTTP Status ==="
SINGLE_CODE=$(python3 -c "import urllib.request; print(urllib.request.urlopen('http://localhost:48823/workshop-mendeley-karya-ilmiah/').getcode())")
if [ "$SINGLE_CODE" = "200" ]; then
    echo "✓ Single Post (http://localhost:48823/workshop-mendeley-karya-ilmiah/) merespons HTTP 200 OK."
else
    echo "✗ Gagal: Single Post merespons HTTP $SINGLE_CODE"
    exit 1
fi

echo "=== Setup Halaman Berita & Single Post Selesai! ==="
