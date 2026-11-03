<?php
if (!defined('ABSPATH')) {
    exit;
}
?>
<!-- BEGIN: MainFooter -->
<footer class="mt-auto bg-brand-crimson text-white pt-12 pb-8 border-t border-brand-dark" data-purpose="site-footer">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <!-- Footer Grid: 5 Columns -->
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-8 pb-10 border-b border-white/10 text-xs">
            <!-- Column 1: Institution Info & Socials -->
            <div class="lg:col-span-1" id="tentang-kami">
                <div class="flex items-center space-x-2">
                    <img class="w-8 h-8 flex-shrink-0 object-contain" src="<?php echo esc_url(get_stylesheet_directory_uri() . '/assets/images/logo-umm.svg'); ?>" alt="<?php esc_attr_e('Logo Perpustakaan Universitas Muhammadiyah Malang', 'hello-elementor-child'); ?>" width="32" height="32">
                    <div>
                        <h5 class="text-sm font-black uppercase leading-none">PERPUSTAKAAN</h5>
                        <p class="text-[9px] font-medium text-red-200 mt-0.5">UNIVERSITAS MUHAMMADIYAH MALANG</p>
                    </div>
                </div>
                <p class="mt-4 text-[11px] text-red-100/80 leading-relaxed font-light">
                    Pusat sumber belajar dan penelitian yang mendukung Tri Dharma Perguruan Tinggi.
                </p>
                <div class="mt-4 flex items-center space-x-3 text-sm text-red-200">
                    <a class="hover:text-white transition-colors" href="#" title="Facebook"><i class="fa-brands fa-facebook-f"></i></a>
                    <a class="hover:text-white transition-colors" href="#" title="Instagram"><i class="fa-brands fa-instagram"></i></a>
                    <a class="hover:text-white transition-colors" href="#" title="YouTube"><i class="fa-brands fa-youtube"></i></a>
                    <a class="hover:text-white transition-colors" href="#" title="TikTok"><i class="fa-brands fa-tiktok"></i></a>
                </div>
            </div>

            <!-- Column 2: Jam Layanan -->
            <div>
                <h5 class="font-bold text-white text-xs mb-3">Jam Layanan</h5>
                <div class="space-y-2 text-[11px] text-red-100 font-light">
                    <div>
                        <p class="font-medium text-white">Senin - Jumat</p>
                        <p class="text-red-200">08.00 – 18.00 WIB</p>
                    </div>
                    <div>
                        <p class="font-medium text-white">Sabtu</p>
                        <p class="text-red-200">08.00 – 12.00 WIB</p>
                    </div>
                    <div>
                        <p class="font-medium text-white">Minggu &amp; Hari Libur Nasional</p>
                        <p class="text-red-200">Tutup</p>
                    </div>
                </div>
            </div>

            <!-- Column 3: Informasi -->
            <div>
                <h5 class="font-bold text-white text-xs mb-3">Informasi</h5>
                <ul class="space-y-2 text-[11px] text-red-100 font-light">
                    <li><a class="hover:underline hover:text-white" href="#">Panduan Pengguna</a></li>
                    <li><a class="hover:underline hover:text-white" href="#">Tata Tertib</a></li>
                    <li><a class="hover:underline hover:text-white" href="#">Kebijakan Privasi</a></li>
                    <li><a class="hover:underline hover:text-white" href="#">Sitemap</a></li>
                </ul>
            </div>

            <!-- Column 4: Kontak Kami -->
            <div id="kontak">
                <h5 class="font-bold text-white text-xs mb-3">Kontak Kami</h5>
                <div class="space-y-2.5 text-[11px] text-red-100 font-light">
                    <p class="flex items-start space-x-2">
                        <i class="fa-solid fa-location-dot mt-0.5 text-xs text-red-300"></i>
                        <span>Jl. Raya Tlogomas No. 246 Malang Jawa Timur 65144</span>
                    </p>
                    <p class="flex items-center space-x-2">
                        <i class="fa-brands fa-whatsapp text-xs text-red-300"></i>
                        <a href="https://wa.me/6282143777735" target="_blank" rel="noopener noreferrer" class="hover:underline hover:text-white transition-colors" title="Hubungi via WhatsApp">+62 821 4377 7735</a>
                    </p>
                    <p class="flex items-center space-x-2">
                        <i class="fa-solid fa-envelope text-xs text-red-300"></i>
                        <span>infopus@umm.ac.id</span>
                    </p>
                </div>
            </div>

            <!-- Column 5: Lokasi Map Box -->
            <div>
                <h5 class="font-bold text-white text-xs mb-3">Lokasi</h5>
                <div class="rounded-lg overflow-hidden bg-white/10 border border-white/20 p-1 group">
                    <iframe src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3951.7547493208476!2d112.5970919!3d-7.920666199999999!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x2e7881f52488b62f%3A0x8497ab01269f607b!2sPerpustakaan%20Pusat%20UMM!5e0!3m2!1sid!2sid!4v1793623818597!5m2!1sid!2sid" width="100%" height="120" style="border:0;" class="w-full h-28 sm:h-32 rounded border-0" allowfullscreen="" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" title="<?php esc_attr_e('Peta Lokasi Perpustakaan Pusat UMM', 'hello-elementor-child'); ?>"></iframe>
                    <a class="mt-2 block w-full py-1.5 text-center bg-brand-dark hover:bg-black/30 rounded text-[10px] font-bold tracking-wide transition-colors" href="https://share.google/SJ0TMT4hWGZQZVL6m" target="_blank" rel="noopener noreferrer">
                        Lihat di Google Maps
                    </a>
                </div>
            </div>
        </div>

        <!-- Copyright Sub-footer -->
        <div class="pt-6 flex flex-col sm:flex-row items-center justify-between text-[11px] text-red-200/80">
            <p>© 2024 Perpustakaan Universitas Muhammadiyah Malang. All rights reserved.</p>
            <p class="mt-2 sm:mt-0 font-light">Supporting Learning, Research and Innovation</p>
        </div>
    </div>
</footer>
<!-- END: MainFooter -->

<?php wp_footer(); ?>
</body>
</html>
