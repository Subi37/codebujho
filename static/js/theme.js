// Dark/Light Mode Toggle, Sidebar Drawer, Module Accordions, Syllabus Filter & Request-a-Program Modal

(function () {
  // 1. Dark Mode Toggle
  const themeToggleBtn = document.getElementById('theme-toggle-btn');
  const sunIcon = document.getElementById('theme-icon-sun');
  const moonIcon = document.getElementById('theme-icon-moon');

  function syncThemeIcons() {
    const isDark = document.documentElement.classList.contains('dark');
    if (sunIcon && moonIcon) {
      sunIcon.classList.toggle('hidden', !isDark);
      moonIcon.classList.toggle('hidden', isDark);
    }
  }

  syncThemeIcons();

  if (themeToggleBtn) {
    themeToggleBtn.addEventListener('click', function () {
      const isDark = document.documentElement.classList.toggle('dark');
      localStorage.setItem('codexray-theme', isDark ? 'dark' : 'light');
      syncThemeIcons();
      window.dispatchEvent(new Event('codexray:theme-changed'));
    });
  }

  // 2. Mobile Sidebar Drawer & Desktop Collapse
  const sidebar = document.getElementById('syllabus-sidebar');
  const backdrop = document.getElementById('sidebar-backdrop');
  const mobileOpenBtn = document.getElementById('mobile-sidebar-open');
  const mobileCloseBtn = document.getElementById('mobile-sidebar-close');
  const desktopToggleBtn = document.getElementById('desktop-sidebar-toggle');

  function openMobileSidebar() {
    if (!sidebar || !backdrop) return;
    sidebar.classList.remove('-translate-x-full');
    backdrop.classList.remove('hidden');
    document.body.classList.add('overflow-hidden', 'lg:overflow-auto');
  }

  function closeMobileSidebar() {
    if (!sidebar || !backdrop) return;
    sidebar.classList.add('-translate-x-full');
    backdrop.classList.add('hidden');
    document.body.classList.remove('overflow-hidden', 'lg:overflow-auto');
  }

  if (mobileOpenBtn) mobileOpenBtn.addEventListener('click', openMobileSidebar);
  if (mobileCloseBtn) mobileCloseBtn.addEventListener('click', closeMobileSidebar);
  if (backdrop) backdrop.addEventListener('click', closeMobileSidebar);

  if (desktopToggleBtn && sidebar) {
    desktopToggleBtn.addEventListener('click', function () {
      const collapsed = sidebar.classList.toggle('lg:hidden');
      desktopToggleBtn.setAttribute('aria-expanded', String(!collapsed));
      setTimeout(function () {
        window.dispatchEvent(new Event('resize'));
      }, 150);
    });
  }

  // 3. Collapsible Module Sections inside Sidebar
  const moduleButtons = document.querySelectorAll('[data-module-toggle]');
  moduleButtons.forEach(function (btn) {
    btn.addEventListener('click', function () {
      const targetId = btn.getAttribute('data-module-toggle');
      const panel = document.getElementById(targetId);
      const chevron = btn.querySelector('[data-module-chevron]');
      if (!panel) return;
      const isHidden = panel.classList.toggle('hidden');
      btn.setAttribute('aria-expanded', String(!isHidden));
      if (chevron) {
        chevron.classList.toggle('rotate-90', !isHidden);
      }
    });
  });

  // 4. Syllabus Filter Dropdown (All, MAKAUT 1st/2nd Sem, B.Sc CS, Diploma)
  const syllabusSelect = document.getElementById('navbar-syllabus-filter');
  if (syllabusSelect) {
    syllabusSelect.addEventListener('change', function () {
      const val = syllabusSelect.value;
      const url = new URL(window.location.href);
      if (val && val !== 'All') {
        url.searchParams.set('tag', val);
      } else {
        url.searchParams.delete('tag');
      }
      window.location.href = url.toString();
    });
  }

  // 5. Request-a-Program Modal + AJAX Submission
  const requestModal = document.getElementById('request-topic-modal');
  const openModalBtns = document.querySelectorAll('[data-open-request-modal]');
  const closeModalBtns = document.querySelectorAll('[data-close-request-modal]');
  const requestForm = document.getElementById('request-topic-form');
  const requestFeedback = document.getElementById('request-topic-feedback');

  function openModal() {
    if (!requestModal) return;
    requestModal.classList.remove('hidden');
    if (requestFeedback) requestFeedback.classList.add('hidden');
    const nameInput = document.getElementById('request-topic-name');
    if (nameInput) setTimeout(function () { nameInput.focus(); }, 50);
  }

  function closeModal() {
    if (!requestModal) return;
    requestModal.classList.add('hidden');
  }

  openModalBtns.forEach(function (btn) {
    btn.addEventListener('click', openModal);
  });
  closeModalBtns.forEach(function (btn) {
    btn.addEventListener('click', closeModal);
  });

  if (requestModal) {
    requestModal.addEventListener('click', function (e) {
      if (e.target === requestModal) closeModal();
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && !requestModal.classList.contains('hidden')) {
        closeModal();
      }
    });
  }

  if (requestForm) {
    requestForm.addEventListener('submit', function (e) {
      e.preventDefault();
      const formData = new FormData(requestForm);
      fetch(requestForm.action, {
        method: 'POST',
        headers: { 'X-Requested-With': 'XMLHttpRequest' },
        body: formData,
      })
        .then(function (res) {
          return res.json().then(function (data) {
            return { ok: res.ok, data: data };
          });
        })
        .then(function (result) {
          if (!requestFeedback) return;
          requestFeedback.classList.remove('hidden');
          if (result.ok && result.data.ok) {
            requestFeedback.className =
              'rounded-xl border border-emerald-200 dark:border-emerald-800 bg-emerald-50 dark:bg-emerald-950/40 px-4 py-3 text-sm text-emerald-800 dark:text-emerald-200';
            requestFeedback.textContent = result.data.message;
            requestForm.reset();
          } else {
            requestFeedback.className =
              'rounded-xl border border-rose-200 dark:border-rose-800 bg-rose-50 dark:bg-rose-950/40 px-4 py-3 text-sm text-rose-800 dark:text-rose-200';
            requestFeedback.textContent = result.data.error || 'Could not submit request.';
          }
        })
        .catch(function () {
          requestForm.submit();
        });
    });
  }

  // --- No-Login Progress Tracker (localStorage) ---
  const PROGRESS_KEY = 'codexray-completed-topics';

  function loadCompletedSlugs() {
    try {
      const raw = localStorage.getItem(PROGRESS_KEY);
      const parsed = raw ? JSON.parse(raw) : [];
      return Array.isArray(parsed) ? parsed.filter(Boolean) : [];
    } catch (e) {
      return [];
    }
  }

  function saveCompletedSlugs(slugs) {
    try {
      const unique = Array.from(new Set(slugs));
      localStorage.setItem(PROGRESS_KEY, JSON.stringify(unique));
      return unique;
    } catch (e) {
      return slugs;
    }
  }

  function syncProgressUI() {
    const completed = loadCompletedSlugs();
    const completedSet = new Set(completed);

    // 1. Sidebar progress bar & navbar compact pill
    const doneCount = completedSet.size;
    const sidebarBox = document.getElementById('sidebar-progress-box');
    if (sidebarBox) {
      const total = parseInt(sidebarBox.getAttribute('data-total-topics') || '0', 10);
      const pct = total > 0 ? Math.min(100, Math.round((doneCount / total) * 100)) : 0;
      const textEl = document.getElementById('sidebar-progress-text');
      const pctEl = document.getElementById('sidebar-progress-pct');
      const barEl = document.getElementById('sidebar-progress-bar');
      if (textEl) textEl.textContent = 'Progress: ' + doneCount + ' / ' + total + ' Completed';
      if (pctEl) pctEl.textContent = pct + '%';
      if (barEl) barEl.style.width = pct + '%';
    }
    const navProgressEl = document.getElementById('navbar-progress-count');
    if (navProgressEl) {
      const navTotal = parseInt(navProgressEl.getAttribute('data-total-topics') || '0', 10);
      navProgressEl.textContent = doneCount + '/' + navTotal;
    }

    // 2. Sidebar topic checkmarks
    document.querySelectorAll('[data-sidebar-check]').forEach(function (badge) {
      const slug = badge.getAttribute('data-sidebar-check');
      if (slug && completedSet.has(slug)) {
        badge.classList.remove('hidden');
        badge.classList.add('inline-flex');
      } else {
        badge.classList.add('hidden');
        badge.classList.remove('inline-flex');
      }
    });

    // 3. Topic Detail "Mark as Completed ✓" button
    const markBtn = document.getElementById('mark-completed-btn');
    if (markBtn) {
      const slug = markBtn.getAttribute('data-topic-slug');
      const isDone = Boolean(slug && completedSet.has(slug));
      const labelEl = markBtn.querySelector('[data-complete-label]');
      markBtn.setAttribute('aria-pressed', isDone ? 'true' : 'false');
      if (isDone) {
        markBtn.classList.remove(
          'border-slate-300',
          'dark:border-slate-700',
          'bg-white',
          'dark:bg-slate-900',
          'text-slate-700',
          'dark:text-slate-200'
        );
        markBtn.classList.add(
          'border-emerald-500',
          'dark:border-emerald-500',
          'bg-emerald-600',
          'text-white',
          'shadow-sm'
        );
        if (labelEl) labelEl.textContent = 'Completed ✓';
      } else {
        markBtn.classList.remove(
          'border-emerald-500',
          'dark:border-emerald-500',
          'bg-emerald-600',
          'text-white',
          'shadow-sm'
        );
        markBtn.classList.add(
          'border-slate-300',
          'dark:border-slate-700',
          'bg-white',
          'dark:bg-slate-900',
          'text-slate-700',
          'dark:text-slate-200'
        );
        if (labelEl) labelEl.textContent = 'Mark as Completed ✓';
      }
    }

    // 4. Placement Sheet checkboxes & counter
    const sheetCountEl = document.getElementById('sheet-progress-count');
    const sheetBarEl = document.getElementById('sheet-progress-bar');
    const sheetCheckboxes = document.querySelectorAll('[data-progress-checkbox]');
    let sheetDone = 0;
    sheetCheckboxes.forEach(function (cb) {
      const slug = cb.getAttribute('data-progress-checkbox');
      const checked = Boolean(slug && completedSet.has(slug));
      cb.checked = checked;
      if (checked) sheetDone += 1;
      const row = cb.closest('[data-sheet-row]');
      if (row) {
        row.classList.toggle('bg-emerald-50/40', checked);
        row.classList.toggle('dark:bg-emerald-950/20', checked);
      }
    });
    if (sheetCountEl) {
      const sheetTotal = parseInt(sheetCountEl.getAttribute('data-sheet-total') || String(sheetCheckboxes.length), 10);
      const sheetPct = sheetTotal > 0 ? Math.min(100, Math.round((sheetDone / sheetTotal) * 100)) : 0;
      sheetCountEl.textContent = sheetDone + ' / ' + sheetTotal + ' Solved (' + sheetPct + '%)';
      if (sheetBarEl) sheetBarEl.style.width = sheetPct + '%';
    }
  }

  function toggleTopicCompletion(slug, forceState) {
    if (!slug) return;
    const list = loadCompletedSlugs();
    const idx = list.indexOf(slug);
    const shouldAdd = typeof forceState === 'boolean' ? forceState : idx === -1;
    if (shouldAdd && idx === -1) {
      list.push(slug);
    } else if (!shouldAdd && idx !== -1) {
      list.splice(idx, 1);
    }
    saveCompletedSlugs(list);
    if (shouldAdd && typeof window.CodeXRayRecordActivity === 'function') {
      window.CodeXRayRecordActivity();
    }
    syncProgressUI();
  }

  const markCompletedBtn = document.getElementById('mark-completed-btn');
  if (markCompletedBtn) {
    markCompletedBtn.addEventListener('click', function () {
      const slug = markCompletedBtn.getAttribute('data-topic-slug');
      toggleTopicCompletion(slug);
    });
  }

  document.querySelectorAll('[data-progress-checkbox]').forEach(function (cb) {
    cb.addEventListener('change', function () {
      const slug = cb.getAttribute('data-progress-checkbox');
      toggleTopicCompletion(slug, cb.checked);
    });
  });

  // Placement Sheet difficulty filters
  const sheetDiffFilters = document.getElementById('sheet-diff-filters');
  if (sheetDiffFilters) {
    const filterButtons = sheetDiffFilters.querySelectorAll('[data-sheet-diff]');
    const sheetRows = document.querySelectorAll('[data-sheet-row]');
    filterButtons.forEach(function (btn) {
      btn.addEventListener('click', function () {
        const chosen = btn.getAttribute('data-sheet-diff') || 'All';
        filterButtons.forEach(function (b) {
          const active = b === btn;
          b.setAttribute('aria-pressed', active ? 'true' : 'false');
          b.classList.toggle('bg-indigo-600', active);
          b.classList.toggle('text-white', active);
          b.classList.toggle('border-indigo-600', active);
          b.classList.toggle('bg-white', !active);
          b.classList.toggle('dark:bg-slate-900', !active);
          b.classList.toggle('text-slate-700', !active);
          b.classList.toggle('dark:text-slate-200', !active);
        });
        sheetRows.forEach(function (row) {
          const diff = row.getAttribute('data-difficulty') || '';
          row.classList.toggle('hidden', chosen !== 'All' && diff !== chosen);
        });
      });
    });
  }

  syncProgressUI();

  // --- Home Hero Auto-Playing RAM X-Ray Mini-Demo ---
  const heroMiniDemo = document.getElementById('hero-mini-demo');
  if (heroMiniDemo) {
    const miniSteps = [
      {
        line: 1,
        xVal: '10',
        pVal: '?',
        showP: false,
        pointArrow: false,
        caption: 'Line 1: int x = 10 allocates 4 bytes at 0x1004.',
        stdout: 'Waiting for printf...',
      },
      {
        line: 2,
        xVal: '10',
        pVal: '0x1004',
        showP: true,
        pointArrow: true,
        caption: 'Line 2: int *p = &x stores the address 0x1004 inside p.',
        stdout: 'p -> 0x1004',
      },
      {
        line: 3,
        xVal: '42',
        pVal: '0x1004',
        showP: true,
        pointArrow: true,
        caption: 'Line 3: *p = 42 dereferences 0x1004 and overwrites x with 42.',
        stdout: 'RAM[0x1004] = 42',
      },
      {
        line: 4,
        xVal: '42',
        pVal: '0x1004',
        showP: true,
        pointArrow: true,
        caption: 'Line 4: printf prints x = 42 directly from 0x1004.',
        stdout: 'x = 42',
      },
    ];

    let miniIdx = 0;
    let miniTimer = null;
    const toggleBtn = document.getElementById('mini-demo-toggle');
    const captionEl = document.getElementById('mini-demo-caption');
    const stdoutEl = document.getElementById('mini-demo-stdout');
    const valXEl = document.getElementById('mini-val-x');
    const valPEl = document.getElementById('mini-val-p');
    const cardXEl = document.getElementById('mini-card-x');
    const cardPEl = document.getElementById('mini-card-p');
    const svgEl = document.getElementById('mini-demo-svg');
    const lineEls = heroMiniDemo.querySelectorAll('[data-mini-line]');

    function drawMiniArrow(active) {
      if (!svgEl) return;
      const existing = svgEl.querySelector('path.mini-pointer-path');
      if (existing) existing.remove();
      if (!active || !cardXEl || !cardPEl) return;

      const stageRect = svgEl.parentElement.getBoundingClientRect();
      const fromRect = cardPEl.getBoundingClientRect();
      const toRect = cardXEl.getBoundingClientRect();
      if (!stageRect.width || !fromRect.width || !toRect.width) return;

      const startX = fromRect.left - stageRect.left;
      const startY = fromRect.top + fromRect.height / 2 - stageRect.top;
      const endX = toRect.right - stageRect.left + 4;
      const endY = toRect.top + toRect.height / 2 - stageRect.top;
      const midX = (startX + endX) / 2;

      const path = document.createElementNS('http://www.w3.org/2000/svg', 'path');
      path.setAttribute('class', 'mini-pointer-path');
      path.setAttribute('d', 'M ' + startX + ' ' + startY + ' C ' + midX + ' ' + (startY - 24) + ', ' + midX + ' ' + (endY - 24) + ', ' + endX + ' ' + endY);
      path.setAttribute('fill', 'none');
      path.setAttribute('stroke', '#f59e0b');
      path.setAttribute('stroke-width', '2.5');
      path.setAttribute('marker-end', 'url(#mini-arrow)');
      svgEl.appendChild(path);
    }

    function renderMiniStep(idx) {
      const s = miniSteps[idx];
      lineEls.forEach(function (el) {
        const lineNum = parseInt(el.getAttribute('data-mini-line') || '0', 10);
        const isActive = lineNum === s.line;
        el.classList.toggle('bg-indigo-500/25', isActive);
        el.classList.toggle('text-white', isActive);
        el.classList.toggle('font-semibold', isActive);
        el.classList.toggle('text-slate-300', !isActive);
      });
      if (valXEl) valXEl.textContent = s.xVal;
      if (valPEl) valPEl.textContent = s.pVal;
      if (cardXEl) {
        cardXEl.classList.toggle('ring-2', s.line === 1 || s.line === 3);
        cardXEl.classList.toggle('ring-indigo-400', s.line === 1 || s.line === 3);
      }
      if (cardPEl) {
        cardPEl.classList.toggle('opacity-45', !s.showP);
        cardPEl.classList.toggle('ring-2', s.line === 2);
        cardPEl.classList.toggle('ring-amber-400', s.line === 2);
      }
      if (captionEl) captionEl.textContent = s.caption;
      if (stdoutEl) stdoutEl.textContent = s.stdout;
      window.requestAnimationFrame(function () {
        drawMiniArrow(s.pointArrow);
      });
    }

    function startMiniLoop() {
      if (miniTimer) window.clearInterval(miniTimer);
      miniTimer = window.setInterval(function () {
        miniIdx = (miniIdx + 1) % miniSteps.length;
        renderMiniStep(miniIdx);
      }, 1800);
      if (toggleBtn) toggleBtn.textContent = 'Pause';
    }

    function stopMiniLoop() {
      if (miniTimer) {
        window.clearInterval(miniTimer);
        miniTimer = null;
      }
      if (toggleBtn) toggleBtn.textContent = 'Play';
    }

    if (toggleBtn) {
      toggleBtn.addEventListener('click', function () {
        if (miniTimer) stopMiniLoop();
        else startMiniLoop();
      });
    }

    window.addEventListener('resize', function () {
      drawMiniArrow(miniSteps[miniIdx].pointArrow);
    });

    renderMiniStep(0);
    startMiniLoop();
  }

  // --- No-Login Daily Streak Counter (localStorage) ---
  const STREAK_KEY = 'codexray-streak-data';

  function getLocalDateStr(offsetDays) {
    const d = new Date();
    if (offsetDays) d.setDate(d.getDate() + offsetDays);
    const y = d.getFullYear();
    const m = String(d.getMonth() + 1).padStart(2, '0');
    const day = String(d.getDate()).padStart(2, '0');
    return `${y}-${m}-${day}`;
  }

  function loadStreakData() {
    try {
      const raw = localStorage.getItem(STREAK_KEY);
      const parsed = raw ? JSON.parse(raw) : null;
      if (parsed && typeof parsed.streak === 'number') {
        return parsed;
      }
    } catch (e) {
      // ignore storage errors
    }
    return { streak: 0, lastActiveDate: '' };
  }

  function syncStreakUI() {
    const data = loadStreakData();
    const today = getLocalDateStr(0);
    const yesterday = getLocalDateStr(-1);
    let displayStreak = data.streak || 0;
    if (data.lastActiveDate && data.lastActiveDate !== today && data.lastActiveDate !== yesterday) {
      displayStreak = 0;
    }
    const textEl = document.getElementById('navbar-streak-text');
    if (textEl) {
      textEl.textContent = `${displayStreak} Day Streak`;
    }
  }

  window.CodeXRayRecordActivity = function () {
    const today = getLocalDateStr(0);
    const yesterday = getLocalDateStr(-1);
    const current = loadStreakData();
    let nextStreak = 1;

    if (current.lastActiveDate === today) {
      nextStreak = Math.max(1, current.streak || 1);
    } else if (current.lastActiveDate === yesterday) {
      nextStreak = (current.streak || 0) + 1;
    }

    try {
      localStorage.setItem(
        STREAK_KEY,
        JSON.stringify({ streak: nextStreak, lastActiveDate: today })
      );
    } catch (e) {
      // ignore storage errors
    }
    syncStreakUI();
    return nextStreak;
  };

  syncStreakUI();

  // --- Lightweight Dismissible Cookie & Privacy Notice Banner ---
  const COOKIE_CONSENT_KEY = 'codebujho-cookie-consent';
  const cookieBanner = document.getElementById('cookie-privacy-banner');
  const cookieAcceptBtn = document.getElementById('cookie-consent-accept');

  if (cookieBanner) {
    let accepted = false;
    try {
      accepted = localStorage.getItem(COOKIE_CONSENT_KEY) === 'accepted';
    } catch (e) {
      accepted = false;
    }
    if (!accepted) {
      cookieBanner.classList.remove('hidden');
    }
    if (cookieAcceptBtn) {
      cookieAcceptBtn.addEventListener('click', function () {
        try {
          localStorage.setItem(COOKIE_CONSENT_KEY, 'accepted');
        } catch (e) {
          // ignore storage errors
        }
        cookieBanner.classList.add('hidden');
      });
    }
  }
})();
