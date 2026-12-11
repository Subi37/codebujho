// Fast Navbar Instant Search Dropdown (supports C & C++ and Error Decoder badges)

(function () {
  const input = document.getElementById('navbar-search-input');
  const dropdown = document.getElementById('navbar-search-dropdown');
  const resultsList = document.getElementById('navbar-search-results');

  if (!input || !dropdown || !resultsList) return;

  let debounceTimer = null;
  let activeController = null;

  function hideDropdown() {
    dropdown.classList.add('hidden');
  }

  function renderResults(items, query) {
    resultsList.innerHTML = '';
    if (!items || items.length === 0) {
      const emptyEl = document.createElement('div');
      emptyEl.className = 'px-4 py-3 text-sm text-slate-500 dark:text-slate-400';
      emptyEl.textContent = `No topics found for "${query}". Press Enter for full search.`;
      resultsList.appendChild(emptyEl);
      dropdown.classList.remove('hidden');
      return;
    }

    items.forEach(function (item) {
      const link = document.createElement('a');
      link.href = item.url;
      link.className =
        'flex items-center justify-between gap-3 px-4 py-2.5 text-sm hover:bg-sky-50 dark:hover:bg-slate-800/80 transition-colors border-b border-slate-100 dark:border-slate-800 last:border-b-0';

      const left = document.createElement('div');
      left.className = 'min-w-0';

      const title = document.createElement('div');
      title.className = 'font-medium text-slate-800 dark:text-slate-100 truncate';
      title.textContent = item.title;

      const mod = document.createElement('div');
      mod.className = 'text-xs text-slate-500 dark:text-slate-400 truncate';
      mod.textContent = `${item.language_name} • ${item.module}`;

      left.appendChild(title);
      left.appendChild(mod);

      const badges = document.createElement('div');
      badges.className = 'flex items-center gap-1.5 shrink-0';

      const langBadge = document.createElement('span');
      langBadge.className =
        item.language_slug === 'cpp'
          ? 'rounded bg-indigo-100 dark:bg-indigo-900/50 text-indigo-700 dark:text-indigo-300 px-1.5 py-0.5 text-[10px] font-bold'
          : 'rounded bg-slate-200 dark:bg-slate-700 text-slate-700 dark:text-slate-200 px-1.5 py-0.5 text-[10px] font-bold';
      langBadge.textContent = item.language_name;

      const typeBadge = document.createElement('span');
      typeBadge.className =
        item.content_type === 'Error Decoder'
          ? 'rounded-full bg-rose-100 dark:bg-rose-900/40 text-rose-700 dark:text-rose-300 px-2 py-0.5 text-[11px] font-semibold'
          : item.content_type === 'Lab Program'
          ? 'rounded-full bg-emerald-100 dark:bg-emerald-900/40 text-emerald-700 dark:text-emerald-300 px-2 py-0.5 text-[11px] font-semibold'
          : 'rounded-full bg-sky-100 dark:bg-sky-900/40 text-sky-700 dark:text-sky-300 px-2 py-0.5 text-[11px] font-semibold';
      typeBadge.textContent = item.content_type;

      badges.appendChild(langBadge);
      badges.appendChild(typeBadge);

      link.appendChild(left);
      link.appendChild(badges);
      resultsList.appendChild(link);
    });

    dropdown.classList.remove('hidden');
  }

  input.addEventListener('input', function () {
    const query = input.value.trim();
    clearTimeout(debounceTimer);

    if (query.length < 2) {
      hideDropdown();
      return;
    }

    debounceTimer = setTimeout(function () {
      if (activeController) activeController.abort();
      activeController = new AbortController();

      fetch(`/api/search/?q=${encodeURIComponent(query)}`, {
        signal: activeController.signal,
      })
        .then(function (res) {
          return res.json();
        })
        .then(function (data) {
          renderResults(data.results || [], query);
        })
        .catch(function (err) {
          if (err.name !== 'AbortError') hideDropdown();
        });
    }, 180);
  });

  input.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') hideDropdown();
  });

  document.addEventListener('click', function (e) {
    if (!dropdown.contains(e.target) && e.target !== input) {
      hideDropdown();
    }
  });
})();
