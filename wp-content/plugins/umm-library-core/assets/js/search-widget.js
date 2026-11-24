document.addEventListener('DOMContentLoaded', function () {
  // ==========================================
  // 1. Hero Search Box (.umm-search-box)
  // ==========================================
  const containers = document.querySelectorAll('.umm-search-box');

  containers.forEach(box => {
    const tabs = box.querySelectorAll('.umm-search-tab');
    const input = box.querySelector('.umm-search-input');
    const submitBtn = box.querySelector('.umm-search-submit');
    const resultsContainer = box.querySelector('.umm-search-results');
    const pills = box.querySelectorAll('.umm-keyword-pill');
    let activeType = 'all';
    let debounceTimer = null;
    let abortController = null;

    const placeholders = {
      all: 'Cari buku, repositori skripsi, e-journal UMM...',
      book: 'Cari judul buku, pengarang, nomor panggil (OPAC)...',
      repository: 'Cari judul skripsi, tesis, repositori institusi UMM...',
      journal: 'Cari e-journal dan artikel ilmiah UMM...'
    };

    tabs.forEach(tab => {
      tab.addEventListener('click', () => {
        tabs.forEach(t => {
          t.classList.remove('active', 'bg-white/20', 'text-white');
          t.classList.add('bg-white/10', 'text-white/80');
        });
        tab.classList.add('active', 'bg-white/20', 'text-white');
        tab.classList.remove('bg-white/10', 'text-white/80');
        activeType = tab.dataset.type || 'all';
        if (input && placeholders[activeType]) {
          input.placeholder = placeholders[activeType];
        }
        if (input && input.value.trim().length > 0) {
          executeSearch();
        }
      });
    });

    // Popular keyword pills click
    pills.forEach(pill => {
      pill.addEventListener('click', (e) => {
        e.preventDefault();
        const kw = pill.dataset.keyword || pill.textContent.trim();
        if (input) {
          input.value = kw;
          executeSearch();
        }
      });
    });

    const escapeHtml = (str) => {
      if (!str) return '';
      const div = document.createElement('div');
      div.textContent = str;
      return div.innerHTML;
    };

    const getFullSearchUrl = (q) => {
      let url = `/?s=${encodeURIComponent(q)}&post_type=library_collection`;
      if (activeType && activeType !== 'all') {
        url += `&collection_type=${encodeURIComponent(activeType)}`;
      }
      return url;
    };

    const redirectToFullSearch = () => {
      if (!input) return;
      const q = input.value.trim();
      if (q) {
        window.location.href = getFullSearchUrl(q);
      } else {
        input.focus();
      }
    };

    const executeSearch = async () => {
      if (!input || !resultsContainer) return;
      const q = input.value.trim();
      if (!q) {
        resultsContainer.classList.add('hidden');
        resultsContainer.innerHTML = '';
        return;
      }

      if (abortController) {
        abortController.abort();
      }
      abortController = new AbortController();

      resultsContainer.classList.remove('hidden');
      resultsContainer.style.display = 'block';
      resultsContainer.innerHTML = '<div style="padding:16px;text-align:center;color:#6B7280;font-size:13px;">Mencari koleksi perpustakaan...</div>';

      try {
        const res = await fetch(`/wp-json/umm-lib/v1/search?q=${encodeURIComponent(q)}&type=${encodeURIComponent(activeType)}`, {
          signal: abortController.signal
        });
        if (!res.ok) throw new Error('API error');
        const data = await res.json();

        if (!data.results || data.results.length === 0) {
          resultsContainer.innerHTML = '<div style="padding:16px;text-align:center;color:#6B7280;font-size:13px;">Koleksi tidak ditemukan. Coba kata kunci lain atau gunakan layanan Ask Librarian.</div>';
          return;
        }

        let html = '';
        data.results.forEach(item => {
          const title = escapeHtml(item.title || '');
          const author = escapeHtml(item.author || '-');
          const year = escapeHtml(String(item.year || '-'));
          const availability = escapeHtml(item.availability || '-');
          const location = escapeHtml(item.location || '-');
          const callNumber = escapeHtml(item.call_number || '-');
          const link = encodeURI(item.link || '#');

          html += `
            <div class="umm-result-card p-3.5 border-b border-slate-100 hover:bg-slate-50 transition-colors">
              <div class="umm-result-title font-bold text-xs text-slate-800">
                <a href="${link}" target="_blank" rel="noopener noreferrer" class="hover:text-red-700 hover:underline transition-colors">${title}</a>
              </div>
              <div class="umm-result-meta text-[11px] text-slate-500 mt-1 flex flex-wrap items-center gap-x-2">
                <span><strong>Penulis:</strong> ${author}</span>
                <span>•</span>
                <span><strong>Tahun:</strong> ${year}</span>
                <span>•</span>
                <span><strong>Panggil:</strong> ${callNumber}</span>
                <span>•</span>
                <span class="text-emerald-600 font-semibold">${availability}</span>
                <span>•</span>
                <span>${location}</span>
              </div>
            </div>
          `;
        });

        // "Lihat semua" link in quick results
        const fullUrl = getFullSearchUrl(q);
        html += `
          <div class="p-3 bg-slate-50 border-t border-slate-100 text-center">
            <a href="${fullUrl}" class="umm-view-all-link inline-flex items-center text-xs font-semibold text-brand-crimson hover:text-brand-red transition-colors">
              <span>Lihat semua hasil untuk "${escapeHtml(q)}" &rarr;</span>
            </a>
          </div>
        `;

        resultsContainer.innerHTML = html;
      } catch (err) {
        if (err.name === 'AbortError') return;
        resultsContainer.innerHTML = '<div style="padding:16px;text-align:center;color:#C8102E;font-size:13px;">Layanan pencarian sedang dalam pemeliharaan. Silakan coba beberapa saat lagi.</div>';
      }
    };

    if (submitBtn) {
      submitBtn.addEventListener('click', (e) => {
        e.preventDefault();
        redirectToFullSearch();
      });
    }

    if (input) {
      input.addEventListener('keydown', (e) => {
        if (e.key === 'Enter') {
          e.preventDefault();
          redirectToFullSearch();
        } else if (e.key === 'Escape') {
          resultsContainer.classList.add('hidden');
          resultsContainer.style.display = 'none';
        }
      });

      input.addEventListener('input', () => {
        clearTimeout(debounceTimer);
        debounceTimer = setTimeout(() => {
          if (input.value.trim().length >= 2) {
            executeSearch();
          } else if (input.value.trim().length === 0) {
            resultsContainer.classList.add('hidden');
            resultsContainer.style.display = 'none';
            resultsContainer.innerHTML = '';
          }
        }, 250);
      });
    }

    // Dismiss results on click outside
    document.addEventListener('click', (e) => {
      if (!box.contains(e.target)) {
        resultsContainer.classList.add('hidden');
        resultsContainer.style.display = 'none';
      }
    });
  });

  // ==========================================
  // 2. Header Search Popover & Autocomplete
  // ==========================================
  (function initHeaderSearch() {
    const toggleBtn = document.getElementById('header-search-toggle') || document.querySelector('button.p-2.text-slate-500');
    const popover = document.getElementById('header-search-popover');
    if (!toggleBtn || !popover) return;

    const form = document.getElementById('header-search-form');
    const input = document.getElementById('header-search-input');
    const submitBtn = document.getElementById('header-search-submit');
    const resultsContainer = document.getElementById('header-search-results');

    // In-memory client cache (Map) + Debounce + AbortController
    const headerCache = new Map();
    let debounceTimer = null;
    let abortController = null;

    const escapeHtml = (str) => {
      if (!str) return '';
      const div = document.createElement('div');
      div.textContent = str;
      return div.innerHTML;
    };

    const getFullSearchUrl = (q) => {
      return `/?s=${encodeURIComponent(q)}&post_type=library_collection`;
    };

    const openPopover = () => {
      popover.classList.remove('hidden');
      popover.style.display = 'block';
      toggleBtn.setAttribute('aria-expanded', 'true');
      setTimeout(() => {
        if (input) input.focus();
      }, 50);
    };

    const closePopover = () => {
      popover.classList.add('hidden');
      popover.style.display = 'none';
      toggleBtn.setAttribute('aria-expanded', 'false');
      if (resultsContainer) {
        resultsContainer.classList.add('hidden');
        resultsContainer.innerHTML = '';
      }
    };

    const isPopoverOpen = () => !popover.classList.contains('hidden') && popover.style.display !== 'none';

    toggleBtn.addEventListener('click', (e) => {
      e.stopPropagation();
      if (isPopoverOpen()) {
        closePopover();
      } else {
        openPopover();
      }
    });

    popover.addEventListener('click', (e) => {
      e.stopPropagation();
    });

    // Dismiss on click outside
    document.addEventListener('click', (e) => {
      if (isPopoverOpen() && !popover.contains(e.target) && !toggleBtn.contains(e.target)) {
        closePopover();
      }
    });

    // Dismiss on Esc key
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && isPopoverOpen()) {
        closePopover();
        toggleBtn.focus();
      }
    });

    const renderRecommendations = (query, items) => {
      if (!resultsContainer) return;
      const fullUrl = getFullSearchUrl(query);

      if (!items || items.length === 0) {
        resultsContainer.classList.remove('hidden');
        resultsContainer.innerHTML = `
          <div class="p-3 text-center text-xs text-slate-500">
            Koleksi tidak ditemukan untuk "<strong>${escapeHtml(query)}</strong>".
          </div>
          <div class="p-2 bg-slate-50 border-t border-slate-100 text-center">
            <a href="${fullUrl}" class="inline-flex items-center text-xs font-semibold text-brand-crimson hover:underline">
              <span>Buka halaman pencarian lengkap &rarr;</span>
            </a>
          </div>
        `;
        return;
      }

      let html = '<div class="divide-y divide-slate-100">';
      items.slice(0, 5).forEach((item) => {
        const title = escapeHtml(item.title || '');
        const author = escapeHtml(item.author || '-');
        const year = escapeHtml(String(item.year || '-'));
        const availability = escapeHtml(item.availability || '');
        const itemLink = item.link && item.link !== '#' ? item.link : fullUrl;

        html += `
          <a href="${itemLink}" class="header-rec-item block p-2.5 hover:bg-slate-50 transition-colors text-left group cursor-pointer">
            <div class="text-xs font-semibold text-slate-800 group-hover:text-brand-crimson transition-colors line-clamp-1">
              ${title}
            </div>
            <div class="text-[11px] text-slate-500 mt-0.5 flex items-center space-x-2">
              <span>${author}</span>
              <span>•</span>
              <span>${year}</span>
              ${availability ? `<span class="text-emerald-600 font-medium">• ${availability}</span>` : ''}
            </div>
          </a>
        `;
      });
      html += '</div>';

      // "Lihat semua" footer link
      html += `
        <div class="p-2.5 bg-slate-50 border-t border-slate-100 text-center">
          <a href="${fullUrl}" class="header-see-all-btn inline-flex items-center text-xs font-semibold text-brand-crimson hover:text-brand-red transition-colors">
            <span>Lihat semua hasil untuk "${escapeHtml(query)}" &rarr;</span>
          </a>
        </div>
      `;

      resultsContainer.innerHTML = html;
      resultsContainer.classList.remove('hidden');
    };

    const fetchRecommendations = async (query) => {
      const cacheKey = query.toLowerCase().trim();
      // Check in-memory cache
      if (headerCache.has(cacheKey)) {
        renderRecommendations(query, headerCache.get(cacheKey));
        return;
      }

      if (abortController) {
        abortController.abort();
      }
      abortController = new AbortController();

      resultsContainer.classList.remove('hidden');
      resultsContainer.innerHTML = `
        <div class="p-3 text-center text-xs text-slate-400">
          <i class="fa-solid fa-spinner fa-spin mr-1.5"></i> Mencari rekomendasi...
        </div>
      `;

      try {
        const res = await fetch(`/wp-json/umm-lib/v1/search?q=${encodeURIComponent(query)}&type=all`, {
          signal: abortController.signal
        });
        if (!res.ok) throw new Error('API error');
        const data = await res.json();
        const results = data.results || [];
        // Store in in-memory cache
        headerCache.set(cacheKey, results);
        renderRecommendations(query, results);
      } catch (err) {
        if (err.name === 'AbortError') return;
        resultsContainer.innerHTML = `
          <div class="p-3 text-center text-xs text-slate-400">Gagal memuat rekomendasi.</div>
        `;
      }
    };

    if (input) {
      input.addEventListener('input', () => {
        clearTimeout(debounceTimer);
        const q = input.value.trim();
        if (q.length < 2) {
          if (resultsContainer) {
            resultsContainer.classList.add('hidden');
            resultsContainer.innerHTML = '';
          }
          return;
        }
        // 250ms debounce
        debounceTimer = setTimeout(() => {
          fetchRecommendations(q);
        }, 250);
      });
    }

    const submitHeaderSearch = (e) => {
      if (e) e.preventDefault();
      if (!input) return;
      const q = input.value.trim();
      if (q) {
        window.location.href = getFullSearchUrl(q);
      } else {
        input.focus();
      }
    };

    if (form) {
      form.addEventListener('submit', submitHeaderSearch);
    }
    if (submitBtn) {
      submitBtn.addEventListener('click', submitHeaderSearch);
    }
  })();

  // ==========================================
  // 3. Featured Collections Carousel (.fc-carousel-prev / .fc-carousel-next)
  // ==========================================
  function initFeaturedCollectionsCarousel() {
    const sections = document.querySelectorAll('[data-purpose="featured-collections"]');
    sections.forEach(function (sec) {
      if (sec.dataset.carouselInitialized === 'true') return;
      sec.dataset.carouselInitialized = 'true';

      const track = sec.querySelector('[data-purpose="featured-collections-track"]');
      const prevBtn = sec.querySelector('.fc-carousel-prev');
      const nextBtn = sec.querySelector('.fc-carousel-next');

      if (!track || !prevBtn || !nextBtn) return;

      const updateButtonsState = function () {
        const scrollLeft = track.scrollLeft;
        const maxScrollLeft = track.scrollWidth - track.clientWidth;

        const atStart = scrollLeft <= 2;
        const atEnd = scrollLeft >= maxScrollLeft - 2;

        prevBtn.disabled = atStart;
        nextBtn.disabled = atEnd;
      };

      const getScrollAmount = function () {
        const card = track.querySelector('.snap-start');
        if (card) {
          const style = window.getComputedStyle(track);
          const gap = parseFloat(style.gap || style.columnGap || 16) || 16;
          return card.offsetWidth + gap;
        }
        return 280;
      };

      prevBtn.addEventListener('click', function (e) {
        e.preventDefault();
        track.scrollBy({ left: -getScrollAmount(), behavior: 'smooth' });
      });

      nextBtn.addEventListener('click', function (e) {
        e.preventDefault();
        track.scrollBy({ left: getScrollAmount(), behavior: 'smooth' });
      });

      track.addEventListener('scroll', updateButtonsState, { passive: true });
      window.addEventListener('resize', updateButtonsState, { passive: true });

      // Run initial check
      updateButtonsState();
    });
  }

  initFeaturedCollectionsCarousel();

  // Elementor frontend hook support
  if (typeof jQuery !== 'undefined') {
    jQuery(window).on('elementor/frontend/init', function () {
      if (window.elementorFrontend && window.elementorFrontend.hooks) {
        window.elementorFrontend.hooks.addAction('frontend/element_ready/umm_featured_collections.default', function () {
          initFeaturedCollectionsCarousel();
        });
      }
    });
  }
});
