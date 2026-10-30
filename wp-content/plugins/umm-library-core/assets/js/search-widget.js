document.addEventListener('DOMContentLoaded', function () {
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
        resultsContainer.innerHTML = html;
      } catch (err) {
        if (err.name === 'AbortError') return;
        resultsContainer.innerHTML = '<div style="padding:16px;text-align:center;color:#C8102E;font-size:13px;">Layanan pencarian sedang dalam pemeliharaan. Silakan coba beberapa saat lagi.</div>';
      }
    };

    if (submitBtn) {
      submitBtn.addEventListener('click', (e) => {
        e.preventDefault();
        executeSearch();
      });
    }

    if (input) {
      input.addEventListener('keydown', (e) => {
        if (e.key === 'Enter') {
          e.preventDefault();
          executeSearch();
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
        }, 350);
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
});
