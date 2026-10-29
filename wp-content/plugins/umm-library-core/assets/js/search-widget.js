document.addEventListener('DOMContentLoaded', function () {
  const containers = document.querySelectorAll('.umm-search-box');

  containers.forEach(box => {
    const tabs = box.querySelectorAll('.umm-search-tab');
    const input = box.querySelector('.umm-search-input');
    const submitBtn = box.querySelector('.umm-search-submit');
    const resultsContainer = box.querySelector('.umm-search-results');
    let activeType = 'all';

    const placeholders = {
      all: 'Cari buku, repositori skripsi, e-journal UMM...',
      book: 'Cari judul buku, pengarang, nomor panggil (OPAC)...',
      repository: 'Cari judul skripsi, tesis, repositori institusi UMM...',
      journal: 'Cari e-journal dan artikel ilmiah UMM...'
    };

    tabs.forEach(tab => {
      tab.addEventListener('click', () => {
        tabs.forEach(t => t.classList.remove('active'));
        tab.classList.add('active');
        activeType = tab.dataset.type || 'all';
        if (input && placeholders[activeType]) {
          input.placeholder = placeholders[activeType];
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
      resultsContainer.style.display = 'block';
      resultsContainer.innerHTML = '<div style="padding:16px;text-align:center;color:#6B7280;">Mencari koleksi perpustakaan...</div>';

      try {
        const res = await fetch(`/wp-json/umm-lib/v1/search?q=${encodeURIComponent(q)}&type=${encodeURIComponent(activeType)}`);
        if (!res.ok) throw new Error('API error');
        const data = await res.json();

        if (!data.results || data.results.length === 0) {
          resultsContainer.innerHTML = '<div style="padding:16px;text-align:center;color:#6B7280;">Koleksi tidak ditemukan. Coba kata kunci lain atau gunakan layanan Ask Librarian.</div>';
          return;
        }

        let html = '';
        data.results.forEach(item => {
          const title = escapeHtml(item.title || '');
          const author = escapeHtml(item.author || '-');
          const year = escapeHtml(String(item.year || '-'));
          const availability = escapeHtml(item.availability || '-');
          const location = escapeHtml(item.location || '-');
          const link = encodeURI(item.link || '#');

          html += `
            <div class="umm-result-card">
              <div class="umm-result-title"><a href="${link}" target="_blank" rel="noopener noreferrer">${title}</a></div>
              <div class="umm-result-meta">
                <span><strong>Penulis:</strong> ${author}</span> | 
                <span><strong>Tahun:</strong> ${year}</span> | 
                <span><strong>Status:</strong> ${availability}</span> | 
                <span><strong>Lokasi:</strong> ${location}</span>
              </div>
            </div>
          `;
        });
        resultsContainer.innerHTML = html;
      } catch (err) {
        resultsContainer.innerHTML = '<div style="padding:16px;text-align:center;color:#C8102E;">Layanan pencarian sedang dalam pemeliharaan. Silakan coba beberapa saat lagi.</div>';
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
        }
      });
    }
  });
});
