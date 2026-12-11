// CodeXRay Lab: C & C++ Syntax Highlighter, RAM Memory X-Ray Visualizer, Web Audio Pop, Keyboard Shortcuts, Language Toggle, Quiz & Viva Accordion

(function () {
  // ---------------------------------------------------------------------------
  // 1. Language Toggle ("English / সহজ বাংলা") - Zero Reload
  // ---------------------------------------------------------------------------
  const langToggleBtn = document.getElementById('lang-toggle-btn');
  const langBadgeEn = document.getElementById('lang-pill-en');
  const langBadgeBn = document.getElementById('lang-pill-bn');
  const panelEn = document.getElementById('explanation-english');
  const panelBn = document.getElementById('explanation-bengali');
  let activeExplainLang = 'en';
  let onExplainLangChange = null;

  if (langToggleBtn && panelEn && panelBn) {
    let currentLang = langToggleBtn.getAttribute('data-active-lang') === 'bn' ? 'bn' : 'en';
    activeExplainLang = currentLang;

    function applyLanguage(lang) {
      currentLang = lang;
      activeExplainLang = lang;
      if (lang === 'bn') {
        panelEn.classList.add('hidden');
        panelBn.classList.remove('hidden');
        if (langBadgeEn && langBadgeBn) {
          langBadgeEn.classList.remove('bg-sky-600', 'text-white', 'shadow-sm');
          langBadgeEn.classList.add('text-slate-600', 'dark:text-slate-300');
          langBadgeBn.classList.add('bg-emerald-600', 'text-white', 'shadow-sm');
          langBadgeBn.classList.remove('text-slate-600', 'dark:text-slate-300');
        }
      } else {
        panelBn.classList.add('hidden');
        panelEn.classList.remove('hidden');
        if (langBadgeBn && langBadgeEn) {
          langBadgeBn.classList.remove('bg-emerald-600', 'text-white', 'shadow-sm');
          langBadgeBn.classList.add('text-slate-600', 'dark:text-slate-300');
          langBadgeEn.classList.add('bg-sky-600', 'text-white', 'shadow-sm');
          langBadgeEn.classList.remove('text-slate-600', 'dark:text-slate-300');
        }
      }
      langToggleBtn.setAttribute('data-active-lang', lang);
      if (typeof onExplainLangChange === 'function') {
        onExplainLangChange(lang);
      }
    }

    langToggleBtn.addEventListener('click', function () {
      applyLanguage(currentLang === 'en' ? 'bn' : 'en');
    });
  }

  // ---------------------------------------------------------------------------
  // 2. College Lab & Viva Q&A Accordion
  // ---------------------------------------------------------------------------
  const vivaButtons = document.querySelectorAll('[data-viva-toggle]');
  vivaButtons.forEach(function (btn) {
    btn.addEventListener('click', function () {
      const targetId = btn.getAttribute('data-viva-toggle');
      const answerEl = document.getElementById(targetId);
      const chevron = btn.querySelector('[data-viva-chevron]');
      if (!answerEl) return;
      const isHidden = answerEl.classList.toggle('hidden');
      btn.setAttribute('aria-expanded', String(!isHidden));
      if (chevron) chevron.classList.toggle('rotate-180', !isHidden);
    });
  });

  // ---------------------------------------------------------------------------
  // 3. Interactive "Predict the Output" 3-Question Mini-Quiz
  // ---------------------------------------------------------------------------
  const quizDataEl = document.getElementById('topic-quiz-data');
  const quizListEl = document.getElementById('quiz-questions-list');
  const quizScoreBadge = document.getElementById('quiz-score-badge');
  const quizResetBtn = document.getElementById('quiz-reset-btn');

  if (quizDataEl && quizListEl) {
    let quizItems = [];
    try {
      quizItems = JSON.parse(quizDataEl.textContent) || [];
    } catch (e) {
      quizItems = [];
    }

    const userAnswers = {};

    function updateScoreBadge() {
      if (!quizScoreBadge) return;
      const total = quizItems.length;
      let correct = 0;
      quizItems.forEach(function (q, idx) {
        if (userAnswers[idx] === q.correct_index) correct += 1;
      });
      quizScoreBadge.textContent = `Score: ${correct} / ${total}`;
    }

    function renderQuiz() {
      quizListEl.innerHTML = '';
      if (!Array.isArray(quizItems) || quizItems.length === 0) return;

      quizItems.forEach(function (q, qIdx) {
        const card = document.createElement('div');
        card.className =
          'rounded-xl border border-slate-200 dark:border-slate-800 bg-slate-50/60 dark:bg-slate-800/40 p-4';

        const qTitle = document.createElement('div');
        qTitle.className = 'font-semibold text-sm sm:text-base text-slate-900 dark:text-white mb-3 whitespace-pre-line';
        qTitle.textContent = `Q${qIdx + 1}. ${q.question}`;
        card.appendChild(qTitle);

        const optionsGrid = document.createElement('div');
        optionsGrid.className = 'grid grid-cols-1 sm:grid-cols-2 gap-2.5';

        const expBox = document.createElement('div');
        expBox.className = 'hidden mt-3 rounded-lg px-3 py-2 text-xs sm:text-sm font-medium border';

        const options = Array.isArray(q.options) ? q.options : [];
        const optButtons = [];

        options.forEach(function (optText, optIdx) {
          const btn = document.createElement('button');
          btn.type = 'button';
          btn.className =
            'text-left rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-900 hover:border-sky-400 dark:hover:border-sky-600 px-3.5 py-2.5 text-xs sm:text-sm font-mono text-slate-800 dark:text-slate-200 transition-all';
          const prefix = String.fromCharCode(65 + optIdx);
          btn.textContent = `${prefix}. ${optText}`;

          btn.addEventListener('click', function () {
            if (userAnswers[qIdx] !== undefined) return;
            userAnswers[qIdx] = optIdx;
            const isCorrect = optIdx === q.correct_index;

            optButtons.forEach(function (b, bIdx) {
              b.disabled = true;
              b.classList.remove('hover:border-sky-400', 'dark:hover:border-sky-600');
              if (bIdx === q.correct_index) {
                b.className =
                  'text-left rounded-xl border-2 border-emerald-500 bg-emerald-50 dark:bg-emerald-950/50 px-3.5 py-2.5 text-xs sm:text-sm font-mono font-bold text-emerald-800 dark:text-emerald-200';
              } else if (bIdx === optIdx && !isCorrect) {
                b.className =
                  'text-left rounded-xl border-2 border-rose-500 bg-rose-50 dark:bg-rose-950/50 px-3.5 py-2.5 text-xs sm:text-sm font-mono font-bold text-rose-800 dark:text-rose-200';
              } else {
                b.classList.add('opacity-60');
              }
            });

            expBox.classList.remove('hidden');
            if (isCorrect) {
              expBox.className =
                'mt-3 rounded-lg px-3 py-2 text-xs sm:text-sm font-medium border border-emerald-200 dark:border-emerald-800 bg-emerald-50 dark:bg-emerald-950/40 text-emerald-800 dark:text-emerald-200';
              expBox.textContent = `Correct! ${q.explanation || ''}`;
              if (typeof window.CodeXRayRecordActivity === 'function') {
                window.CodeXRayRecordActivity();
              }
            } else {
              expBox.className =
                'mt-3 rounded-lg px-3 py-2 text-xs sm:text-sm font-medium border border-rose-200 dark:border-rose-800 bg-rose-50 dark:bg-rose-950/40 text-rose-800 dark:text-rose-200';
              expBox.textContent = `Not quite. ${q.explanation || ''}`;
            }
            updateScoreBadge();
          });

          optButtons.push(btn);
          optionsGrid.appendChild(btn);
        });

        card.appendChild(optionsGrid);
        card.appendChild(expBox);
        quizListEl.appendChild(card);
      });

      updateScoreBadge();
    }

    if (quizResetBtn) {
      quizResetBtn.addEventListener('click', function () {
        Object.keys(userAnswers).forEach(function (k) {
          delete userAnswers[k];
        });
        renderQuiz();
      });
    }

    renderQuiz();
  }

  // ---------------------------------------------------------------------------
  // 4. Web Audio API Subtle Step Click / Pop Sound + Mute Toggle
  // ---------------------------------------------------------------------------
  const muteBtn = document.getElementById('viz-mute-btn');
  const iconSoundOn = document.getElementById('viz-sound-on');
  const iconSoundOff = document.getElementById('viz-sound-off');
  let isMuted = localStorage.getItem('codexray-sound-muted') === 'true';
  let audioCtx = null;

  function syncMuteUI() {
    if (iconSoundOn && iconSoundOff && muteBtn) {
      iconSoundOn.classList.toggle('hidden', isMuted);
      iconSoundOff.classList.toggle('hidden', !isMuted);
      muteBtn.setAttribute('aria-pressed', String(isMuted));
      muteBtn.title = isMuted ? 'Unmute step sound' : 'Mute step sound';
    }
  }
  syncMuteUI();

  if (muteBtn) {
    muteBtn.addEventListener('click', function () {
      isMuted = !isMuted;
      localStorage.setItem('codexray-sound-muted', String(isMuted));
      syncMuteUI();
    });
  }

  function playStepSound(kind) {
    if (isMuted) return;
    const AudioContextClass = window.AudioContext || window.webkitAudioContext;
    if (!AudioContextClass) return;
    try {
      if (!audioCtx) audioCtx = new AudioContextClass();
      if (audioCtx.state === 'suspended') audioCtx.resume();

      const now = audioCtx.currentTime;
      const osc = audioCtx.createOscillator();
      const gain = audioCtx.createGain();

      osc.type = 'sine';
      const startFreq = kind === 'prev' ? 420 : kind === 'reset' ? 320 : 540;
      const endFreq = kind === 'prev' ? 240 : kind === 'reset' ? 190 : 290;
      osc.frequency.setValueAtTime(startFreq, now);
      osc.frequency.exponentialRampToValueAtTime(endFreq, now + 0.045);

      gain.gain.setValueAtTime(0.04, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.05);

      osc.connect(gain);
      gain.connect(audioCtx.destination);
      osc.start(now);
      osc.stop(now + 0.055);
    } catch (err) {
      // Ignore audio restrictions silently
    }
  }

  // ---------------------------------------------------------------------------
  // 5. C & C++ Syntax Highlighter + RAM Memory X-Ray Visualizer
  // ---------------------------------------------------------------------------
  const codeDataEl = document.getElementById('topic-code-data');
  const visualDataEl = document.getElementById('topic-visual-data');
  const codeContainer = document.getElementById('code-lines-container');

  if (!codeDataEl || !visualDataEl || !codeContainer) return;

  let rawCode = '';
  let visualConfig = { steps: [] };
  try {
    rawCode = JSON.parse(codeDataEl.textContent) || '';
    visualConfig = JSON.parse(visualDataEl.textContent) || { steps: [] };
  } catch (err) {
    console.error('Failed to parse visualizer payload:', err);
  }

  const rawSteps = Array.isArray(visualConfig.steps) ? visualConfig.steps : [];

  function normalizeSteps(inputSteps) {
    let prevValues = new Map();
    return inputSteps.map(function (s, idx) {
      const rawVars = Array.isArray(s.variables)
        ? s.variables
        : Array.isArray(s.ram_blocks)
        ? s.ram_blocks
        : [];
      const nextValues = new Map();

      const stepCondition = String(s.condition || '');
      const stepExp = String(s.explanation || '');

      const variables = rawVars.map(function (v) {
        const name = v.name !== undefined ? v.name : v.var_name || '';
        const address = v.address || '0x----';
        const type = v.type || 'var';
        const value = v.value !== undefined ? v.value : '?';
        let pointsTo = v.points_to !== undefined ? v.points_to : null;
        if (!pointsTo) {
          const nextMatch = String(value).match(/next:\s*(0x[0-9a-fA-F]+)/i);
          if (nextMatch) pointsTo = nextMatch[1];
        }
        const isPointer =
          typeof v.is_pointer === 'boolean'
            ? v.is_pointer
            : Boolean(pointsTo) || String(type).includes('*') || String(type).includes('&');

        const key = `${address}::${name}`;
        const prevVal = prevValues.has(key) ? prevValues.get(key) : null;
        nextValues.set(key, String(value));

        let state = v.state;
        if (!state) {
          const valLower = String(value).toLowerCase();
          if (valLower.includes('crash') || valLower.includes('segfault') || valLower.includes('error')) {
            state = 'error';
          } else if (valLower.includes('dangling') || valLower.includes('leaked') || valLower.includes('freed') || valLower.includes('deleted')) {
            state = 'dangling';
          } else if (prevVal === null) {
            state = 'created';
          } else if (prevVal !== String(value)) {
            state = 'updated';
          } else if (
            name &&
            ((stepCondition && stepCondition.includes(name)) ||
              (/compare|check|read|dereference/i.test(stepExp) && stepExp.includes(name)))
          ) {
            state = 'read';
          } else {
            state = 'idle';
          }
        } else if (state === 'dereferenced' || state === 'active') {
          state = 'read';
        }

        return {
          name: name,
          type: type,
          value: value,
          prev_value: prevVal,
          address: address,
          bytes: v.bytes || null,
          capacity: v.capacity || null,
          size: v.size || null,
          state: state,
          is_pointer: isPointer,
          points_to: pointsTo,
        };
      });

      prevValues = nextValues;
      const lineNum = s.line !== undefined ? s.line : s.active_line;
      return {
        step_number: s.step_number || idx + 1,
        line: lineNum,
        title: s.title || (lineNum ? `Step ${s.step_number || idx + 1} (Line ${lineNum})` : ''),
        explanation: s.explanation || '',
        condition: s.condition || '',
        output: s.output !== undefined ? s.output : s.console_output || '',
        variables: variables,
      };
    });
  }

  let steps = normalizeSteps(rawSteps);
  const defaultSteps = steps.slice();

  function escapeHtml(str) {
    return str
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  const KEYWORDS = new Set([
    'for', 'while', 'do', 'if', 'else', 'switch', 'case', 'default',
    'break', 'continue', 'return', 'sizeof', 'struct', 'union', 'enum',
    'typedef', 'const', 'static', 'extern', 'goto',
    // C++ keywords
    'class', 'public', 'private', 'protected', 'namespace', 'using',
    'new', 'delete', 'nullptr', 'true', 'false', 'template', 'typename',
    'virtual', 'override', 'this', 'try', 'catch', 'throw', 'inline',
    'friend', 'operator', 'explicit', 'constexpr', 'noexcept'
  ]);
  const TYPES = new Set([
    'int', 'float', 'double', 'char', 'void', 'long', 'short',
    'unsigned', 'signed', 'bool', 'auto', 'size_t',
    // C++ STL & standard symbols
    'string', 'vector', 'map', 'set', 'pair', 'std', 'cout', 'cin', 'endl', 'FILE'
  ]);

  function highlightLine(line) {
    const trimmed = line.trimStart();
    if (trimmed.startsWith('#')) {
      return `<span class="c-pre">${escapeHtml(line)}</span>`;
    }

    const tokenRegex = /(\/\/.*$|\/\*.*?\*\/|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|\b0x[0-9a-fA-F]+\b|\b\d+(?:\.\d+)?\b|\b[A-Za-z_][A-Za-z0-9_]*\b)/g;
    let result = '';
    let lastIndex = 0;
    let match;

    while ((match = tokenRegex.exec(line)) !== null) {
      if (match.index > lastIndex) {
        result += escapeHtml(line.slice(lastIndex, match.index));
      }
      const token = match[0];
      const escaped = escapeHtml(token);

      if (token.startsWith('//') || token.startsWith('/*')) {
        result += `<span class="c-cmt">${escaped}</span>`;
      } else if (token.startsWith('"') || token.startsWith("'")) {
        result += `<span class="c-str">${escaped}</span>`;
      } else if (/^(0x[0-9a-fA-F]+|\d+(?:\.\d+)?)$/.test(token)) {
        result += `<span class="c-num">${escaped}</span>`;
      } else if (KEYWORDS.has(token)) {
        result += `<span class="c-kw">${escaped}</span>`;
      } else if (TYPES.has(token)) {
        result += `<span class="c-type">${escaped}</span>`;
      } else {
        const nextChar = line[match.index + token.length];
        if (nextChar === '(') {
          result += `<span class="c-fn">${escaped}</span>`;
        } else {
          result += escaped;
        }
      }
      lastIndex = tokenRegex.lastIndex;
    }

    if (lastIndex < line.length) {
      result += escapeHtml(line.slice(lastIndex));
    }
    return result || '&nbsp;';
  }

  // Render C/C++ lines with line numbers
  const codeLines = rawCode.replace(/\r\n/g, '\n').split('\n');
  codeContainer.innerHTML = '';
  const lineElements = {};

  codeLines.forEach(function (lineText, index) {
    const lineNum = index + 1;
    const row = document.createElement('div');
    row.className = 'code-line';
    row.setAttribute('data-line', String(lineNum));

    const arrowSpan = document.createElement('span');
    arrowSpan.className = 'code-line-arrow select-none';
    arrowSpan.textContent = '▶';

    const numSpan = document.createElement('span');
    numSpan.className = 'code-line-num';
    numSpan.textContent = String(lineNum);

    const codeSpan = document.createElement('span');
    codeSpan.className = 'flex-1 whitespace-pre text-slate-800 dark:text-slate-100';
    codeSpan.innerHTML = highlightLine(lineText);

    row.appendChild(arrowSpan);
    row.appendChild(numSpan);
    row.appendChild(codeSpan);
    codeContainer.appendChild(row);
    lineElements[lineNum] = row;
  });

  // Copy Code Button
  const copyCodeBtn = document.getElementById('copy-code-btn');
  if (copyCodeBtn) {
    copyCodeBtn.addEventListener('click', function () {
      navigator.clipboard.writeText(rawCode).then(function () {
        const label = copyCodeBtn.querySelector('[data-copy-label]');
        if (label) {
          const prev = label.textContent;
          label.textContent = 'Copied!';
          setTimeout(function () {
            label.textContent = prev;
          }, 1500);
        }
      });
    });
  }

  // Share on WhatsApp Link
  const whatsappBtn = document.getElementById('share-whatsapp-btn');
  if (whatsappBtn) {
    const topicTitle = whatsappBtn.getAttribute('data-topic-title') || document.title;
    const shareText = `Check out this interactive dry-run & memory lesson on CodeBujho: ${topicTitle} — ${window.location.href}`;
    whatsappBtn.href = `https://wa.me/?text=${encodeURIComponent(shareText)}`;
  }

  // Visualizer DOM References
  const ramStage = document.getElementById('ram-stage');
  const ramGrid = document.getElementById('ram-memory-grid');
  const svgOverlay = document.getElementById('pointer-svg-overlay');
  const orbFxLayer = document.getElementById('orb-fx-layer');
  const showPointerAddresses = Boolean(ramStage && ramStage.getAttribute('data-show-addresses') === 'true');
  const stepBadge = document.getElementById('viz-step-badge');
  const stepExplanation = document.getElementById('viz-step-explanation');
  const listenBtn = document.getElementById('viz-listen-btn');
  const consoleOutput = document.getElementById('viz-console-output');

  const focusModeBtn = document.getElementById('focus-mode-btn');
  const dryRunToggleBtn = document.getElementById('dry-run-toggle-btn');
  const dryRunPanel = document.getElementById('dry-run-panel');
  const dryRunChevron = document.getElementById('dry-run-chevron');
  const dryRunThead = document.getElementById('dry-run-thead');
  const dryRunTbody = document.getElementById('dry-run-tbody');
  const dryRunCountEl = document.getElementById('dry-run-count');
  const dryRunCopyBtn = document.getElementById('dry-run-copy-btn');

  const prevBtn = document.getElementById('viz-prev-btn');
  const nextBtn = document.getElementById('viz-next-btn');
  const playBtn = document.getElementById('viz-play-btn');
  const resetBtn = document.getElementById('viz-reset-btn');
  const speedSlider = document.getElementById('viz-speed-slider');
  const speedLabel = document.getElementById('viz-speed-label');

  let currentStep = 0;
  let lastRenderedStepIndex = -1;
  let isPlaying = false;
  let playTimer = null;
  let speed = speedSlider ? parseFloat(speedSlider.value) || 1 : 1;
  const dryRunTraceMap = new Map();

  function stopSpeechGuide() {
    if ('speechSynthesis' in window) {
      window.speechSynthesis.cancel();
    }
    if (listenBtn) {
      listenBtn.setAttribute('aria-pressed', 'false');
      const lbl = listenBtn.querySelector('[data-listen-label]');
      if (lbl) lbl.textContent = 'Listen';
    }
  }

  function resetDryRunTable() {
    dryRunTraceMap.clear();
    if (dryRunTbody) dryRunTbody.innerHTML = '';
    if (dryRunThead) dryRunThead.innerHTML = '';
    if (dryRunCountEl) dryRunCountEl.textContent = '(0 rows)';
  }

  function recordDryRunStep(step, variables) {
    if (!dryRunTbody || !dryRunThead) return;
    const sNum = step.step_number || currentStep + 1;
    const varMap = {};
    const orderedNames = [];
    variables.forEach(function (v) {
      const nm = String(v.name || '').trim();
      if (!nm) return;
      varMap[nm] = String(v.value ?? '?');
      orderedNames.push(nm);
    });
    dryRunTraceMap.set(sNum, {
      stepNumber: sNum,
      line: step.line || '-',
      varMap: varMap,
      orderedNames: orderedNames,
      output: step.output ? String(step.output).trim() : '',
    });

    const allVarCols = [];
    const seen = new Set();
    const sortedRows = Array.from(dryRunTraceMap.values()).sort(function (a, b) {
      return a.stepNumber - b.stepNumber;
    });
    sortedRows.forEach(function (row) {
      row.orderedNames.forEach(function (nm) {
        if (!seen.has(nm)) {
          seen.add(nm);
          allVarCols.push(nm);
        }
      });
    });

    dryRunThead.innerHTML =
      '<tr>' +
      '<th class="px-2.5 py-1.5 font-bold">Step</th>' +
      '<th class="px-2 py-1.5 font-bold">Line</th>' +
      allVarCols.map(function (col) { return `<th class="px-2.5 py-1.5 font-bold">${escapeHtml(col)}</th>`; }).join('') +
      '<th class="px-2.5 py-1.5 font-bold">Console</th>' +
      '</tr>';

    dryRunTbody.innerHTML = sortedRows
      .map(function (row) {
        const isCurr = row.stepNumber === sNum;
        const cells = allVarCols
          .map(function (col) {
            const val = row.varMap[col] !== undefined ? row.varMap[col] : '—';
            return `<td class="px-2.5 py-1.5">${escapeHtml(val)}</td>`;
          })
          .join('');
        return (
          `<tr class="${isCurr ? 'bg-sky-50/80 dark:bg-sky-950/30 font-semibold' : ''}">` +
          `<td class="px-2.5 py-1.5 font-bold text-sky-700 dark:text-sky-300">Step ${row.stepNumber}</td>` +
          `<td class="px-2 py-1.5 text-slate-500">L${row.line}</td>` +
          cells +
          `<td class="px-2.5 py-1.5 text-emerald-700 dark:text-emerald-300">${escapeHtml(row.output || '—')}</td>` +
          '</tr>'
        );
      })
      .join('');

    if (dryRunCountEl) {
      const n = sortedRows.length;
      dryRunCountEl.textContent = `(${n} row${n === 1 ? '' : 's'})`;
    }
  }

  function animateDataFlowOrbs(step, variables) {
    if (!orbFxLayer || !ramStage || !ramGrid) return;
    orbFxLayer.innerHTML = '';

    const cards = Array.from(ramGrid.querySelectorAll('[data-ram-card]'));
    if (cards.length < 2) return;

    const changedVars = variables.filter(function (v) {
      return (
        (v.prev_value !== null &&
          v.prev_value !== undefined &&
          String(v.prev_value) !== String(v.value)) ||
        v.state === 'updated'
      );
    });

    const activeLineText = step.line && codeLines[step.line - 1] ? codeLines[step.line - 1] : '';
    const flows = [];

    if (changedVars.length >= 2) {
      // Swap or dual-update flow: fly orb between swapped/updated boxes
      const cA = cards.find(function (c) { return c.getAttribute('data-varname') === changedVars[0].name; });
      const cB = cards.find(function (c) { return c.getAttribute('data-varname') === changedVars[1].name; });
      if (cA && cB && cA !== cB) {
        flows.push({ from: cA, to: cB });
        flows.push({ from: cB, to: cA });
      }
    } else if (changedVars.length === 1 || variables.some(function (v) { return v.state === 'created'; })) {
      const destVar =
        changedVars[0] ||
        variables.find(function (v) { return v.state === 'created'; });
      const destCard = destVar
        ? cards.find(function (c) { return c.getAttribute('data-varname') === destVar.name; })
        : null;

      if (destCard) {
        let sourceVars = [];
        const eqIdx = activeLineText.indexOf('=');
        const rhs = eqIdx !== -1 ? activeLineText.slice(eqIdx + 1) : '';
        if (rhs) {
          sourceVars = variables.filter(function (v) {
            if (!v.name || v.name === destVar.name) return false;
            const base = String(v.name).split('[')[0];
            return rhs.includes(v.name) || (base.length > 0 && new RegExp('\\b' + base.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '\\b').test(rhs));
          });
        }
        if (sourceVars.length === 0 && step.explanation) {
          sourceVars = variables.filter(function (v) {
            if (!v.name || v.name === destVar.name) return false;
            return step.explanation.includes(v.name);
          });
        }
        sourceVars.slice(0, 2).forEach(function (sv) {
          const sCard = cards.find(function (c) { return c.getAttribute('data-varname') === sv.name; });
          if (sCard && sCard !== destCard) {
            flows.push({ from: sCard, to: destCard });
          }
        });
      }
    }

    if (flows.length === 0) return;

    const stageRect = ramStage.getBoundingClientRect();
    if (!stageRect.width || !stageRect.height) return;

    flows.forEach(function (flow) {
      const fRect = flow.from.getBoundingClientRect();
      const tRect = flow.to.getBoundingClientRect();
      const startX = fRect.left + fRect.width / 2 - stageRect.left;
      const startY = fRect.top + fRect.height / 2 - stageRect.top;
      const endX = tRect.left + tRect.width / 2 - stageRect.left;
      const endY = tRect.top + tRect.height / 2 - stageRect.top;

      const orb = document.createElement('div');
      orb.className = 'tiffin-flying-orb';
      orb.style.left = startX + 'px';
      orb.style.top = startY + 'px';
      orbFxLayer.appendChild(orb);

      if (typeof orb.animate === 'function') {
        const anim = orb.animate(
          [
            { left: startX + 'px', top: startY + 'px', opacity: 1, transform: 'translate(-50%, -50%) scale(1)' },
            { left: ((startX + endX) / 2) + 'px', top: (Math.min(startY, endY) - 22) + 'px', opacity: 1, transform: 'translate(-50%, -50%) scale(1.25)' },
            { left: endX + 'px', top: endY + 'px', opacity: 0.15, transform: 'translate(-50%, -50%) scale(0.85)' },
          ],
          { duration: 540, easing: 'cubic-bezier(0.22, 1, 0.36, 1)', fill: 'forwards' }
        );
        anim.onfinish = function () {
          orb.remove();
          flow.to.classList.add('tiffin-arrived-glow');
        };
      } else {
        setTimeout(function () { orb.remove(); }, 400);
      }
    });
  }

  function drawPointerArrows(variables) {
    if (!svgOverlay || !ramStage || !ramGrid || !showPointerAddresses) return;

    const defs = svgOverlay.querySelector('defs');
    svgOverlay.innerHTML = '';
    if (defs) svgOverlay.appendChild(defs);

    const stageRect = ramStage.getBoundingClientRect();
    if (stageRect.width === 0 || stageRect.height === 0) return;

    svgOverlay.setAttribute('viewBox', `0 0 ${stageRect.width} ${stageRect.height}`);
    svgOverlay.setAttribute('width', String(stageRect.width));
    svgOverlay.setAttribute('height', String(stageRect.height));

    const cards = Array.from(ramGrid.querySelectorAll('[data-ram-card]'));

    variables.forEach(function (v) {
      if (!v.is_pointer || !v.points_to) return;

      const sourceCard = cards.find(function (c) {
        return c.getAttribute('data-varname') === v.name;
      });
      const targetCard = cards.find(function (c) {
        return (
          c.getAttribute('data-address') === v.points_to ||
          c.getAttribute('data-varname') === v.points_to
        );
      });

      if (!sourceCard || !targetCard || sourceCard === targetCard) return;

      const sRect = sourceCard.getBoundingClientRect();
      const tRect = targetCard.getBoundingClientRect();

      let startX, startY, endX, endY, ctrl1X, ctrl1Y, ctrl2X, ctrl2Y;

      const sameRow = Math.abs(sRect.top - tRect.top) < sRect.height * 0.6;
      if (sameRow) {
        startX = sRect.left + sRect.width * 0.5 - stageRect.left;
        startY = sRect.top - stageRect.top;
        endX = tRect.left + tRect.width * 0.5 - stageRect.left;
        endY = tRect.top - stageRect.top - 5;
        const arcPeakY = Math.max(22, Math.min(startY, endY) - 42);
        ctrl1X = startX;
        ctrl1Y = arcPeakY;
        ctrl2X = endX;
        ctrl2Y = arcPeakY;
      } else {
        startX = sRect.left + sRect.width * 0.5 - stageRect.left;
        startY = sRect.top - stageRect.top;
        endX = tRect.left + tRect.width * 0.5 - stageRect.left;
        endY = tRect.bottom - stageRect.top + 4;
        if (sRect.top < tRect.top) {
          startY = sRect.bottom - stageRect.top;
          endY = tRect.top - stageRect.top - 4;
        }
        ctrl1X = startX + 36;
        ctrl1Y = (startY + endY) / 2;
        ctrl2X = endX + 36;
        ctrl2Y = (startY + endY) / 2;
      }

      const path = document.createElementNS('http://www.w3.org/2000/svg', 'path');
      path.setAttribute(
        'd',
        `M ${startX} ${startY} C ${ctrl1X} ${ctrl1Y}, ${ctrl2X} ${ctrl2Y}, ${endX} ${endY}`
      );
      path.setAttribute('class', 'cxray-arrow-flow');
      path.setAttribute('fill', 'none');
      path.setAttribute('stroke', '#f59e0b');
      path.setAttribute('stroke-width', '2.5');
      path.setAttribute('stroke-dasharray', '6 4');
      path.setAttribute('marker-end', 'url(#cxray-arrowhead)');
      svgOverlay.appendChild(path);

      const targetName = targetCard.getAttribute('data-varname') || '';
      const targetAddr = targetCard.getAttribute('data-address') || String(v.points_to || '');
      const cleanName = targetName.replace(/\(.*\)/, '').trim();
      const targetDesc = cleanName && targetAddr && targetAddr !== '0x----'
        ? `${cleanName} (${targetAddr})`
        : targetAddr || cleanName;
      const labelText = `➔ ${targetDesc}`;

      const labelGroup = document.createElementNS('http://www.w3.org/2000/svg', 'g');
      const pill = document.createElementNS('http://www.w3.org/2000/svg', 'rect');
      const pillW = Math.min(236, Math.max(60, labelText.length * 6.8 + 18));
      const rawLabelX = (startX + 3 * ctrl1X + 3 * ctrl2X + endX) / 8;
      const rawLabelY = (startY + 3 * ctrl1Y + 3 * ctrl2Y + endY) / 8;
      const labelX = Math.max(pillW / 2 + 8, Math.min(stageRect.width - pillW / 2 - 8, rawLabelX));
      const labelY = Math.max(16, Math.min(stageRect.height - 16, rawLabelY));
      pill.setAttribute('x', String(labelX - pillW / 2));
      pill.setAttribute('y', String(labelY - 11));
      pill.setAttribute('width', String(pillW));
      pill.setAttribute('height', '22');
      pill.setAttribute('rx', '11');
      pill.setAttribute('fill', '#f59e0b');
      pill.setAttribute('stroke', '#78350f');
      pill.setAttribute('stroke-width', '1');

      const txt = document.createElementNS('http://www.w3.org/2000/svg', 'text');
      txt.setAttribute('x', String(labelX));
      txt.setAttribute('y', String(labelY + 4));
      txt.setAttribute('text-anchor', 'middle');
      txt.setAttribute('fill', '#0f172a');
      txt.setAttribute('font-size', '10.5');
      txt.setAttribute('font-weight', '700');
      txt.setAttribute('font-family', 'JetBrains Mono, monospace');
      txt.textContent = labelText;

      labelGroup.appendChild(pill);
      labelGroup.appendChild(txt);
      svgOverlay.appendChild(labelGroup);
    });
  }

  function translateCommentaryToBengali(text) {
    let out = String(text || '');
    const rules = [
      [/\bCreated variable\b/gi, 'নতুন ভেরিয়েবল তৈরি হলো'],
      [/\bInitialize array\b/gi, 'অ্যারে শুরু করা হলো (Initialize)'],
      [/\bInitialize\b/gi, 'শুরু করা হলো (Initialize)'],
      [/\bUpdated value\b/gi, 'মান আপডেট হলো'],
      [/\bCondition\b/gi, 'শর্ত (Condition)'],
      [/\bis TRUE\b/gi, 'সত্য (TRUE)'],
      [/\bis FALSE\b/gi, 'মিথ্যা (FALSE)'],
      [/\bTRUE\b/g, 'সত্য (TRUE)'],
      [/\bFALSE\b/g, 'মিথ্যা (FALSE)'],
      [/\bEntering loop body\b/gi, 'লুপের ভেতরে প্রবেশ করছে'],
      [/\bLoop finished\b/gi, 'লুপ শেষ হলো'],
      [/\bexits loop\b/gi, 'লুপ থেকে বের হলো'],
      [/\bPrinted output\b/gi, 'আউটপুট প্রিন্ট হলো'],
      [/\bprints\b/gi, 'প্রিন্ট করে'],
      [/\bCompare\b/gi, 'তুলনা করছে'],
      [/\bSwapped\b/gi, 'অদল-বদল (Swap) হলো'],
      [/\bswap needed\b/gi, 'Swap প্রয়োজন'],
      [/\balready ordered\b/gi, 'আগে থেকেই সাজানো'],
      [/\bAllocate\b/gi, 'মেমোরি বরাদ্দ হলো'],
      [/\bdereferences address\b/gi, 'অ্যাড্রেস ডিরিফারেন্স (*) করে পড়ছে'],
      [/\bpoints to\b/gi, 'পয়েন্ট করছে'],
      [/\bSorted\b/gi, 'সাজানো সম্পন্ন'],
      [/\bcomplete!\b/gi, 'সম্পন্ন!'],
      [/\bfound at index\b/gi, 'পাওয়া গেছে ইনডেক্সে'],
      [/\bnot found\b/gi, 'খুঁজে পাওয়া যায়নি'],
      [/\bin contiguous RAM\b/gi, 'পাশাপাশি RAM ব্লকে'],
      [/\bin RAM\b/gi, 'RAM-এ'],
    ];
    rules.forEach(function (pair) {
      out = out.replace(pair[0], pair[1]);
    });
    return out;
  }

  function buildPlainOneLineExplanation(step, lang) {
    const isBn = lang === 'bn';
    const raw = String(step.explanation || '').trim();
    const cond = step.condition ? String(step.condition).trim() : '';
    let base = raw || `Executing line ${step.line || '-'}`;
    if (cond && !base.toUpperCase().includes(cond.toUpperCase())) {
      base = `${cond} → ${base}`;
    }
    return isBn ? translateCommentaryToBengali(base) : base;
  }

  const TIFFIN_THEMES = [
    { border: 'border-sky-300 dark:border-sky-700', bg: 'bg-sky-50/80 dark:bg-sky-950/35', header: 'bg-sky-500/15 text-sky-800 dark:text-sky-200' },
    { border: 'border-violet-300 dark:border-violet-700', bg: 'bg-violet-50/80 dark:bg-violet-950/35', header: 'bg-violet-500/15 text-violet-800 dark:text-violet-200' },
    { border: 'border-teal-300 dark:border-teal-700', bg: 'bg-teal-50/80 dark:bg-teal-950/35', header: 'bg-teal-500/15 text-teal-800 dark:text-teal-200' },
    { border: 'border-indigo-300 dark:border-indigo-700', bg: 'bg-indigo-50/80 dark:bg-indigo-950/35', header: 'bg-indigo-500/15 text-indigo-800 dark:text-indigo-200' },
  ];

  function renderStep(index) {
    if (steps.length === 0) {
      if (stepBadge) stepBadge.textContent = 'No steps';
      if (stepExplanation) {
        stepExplanation.textContent = 'No animation steps configured for this topic yet.';
      }
      return;
    }

    const prevRendered = lastRenderedStepIndex;
    currentStep = Math.max(0, Math.min(index, steps.length - 1));
    lastRenderedStepIndex = currentStep;
    const step = steps[currentStep];
    stopSpeechGuide();

    Object.values(lineElements).forEach(function (el) {
      el.classList.remove('is-active');
    });
    if (step.line && lineElements[step.line]) {
      const activeRow = lineElements[step.line];
      activeRow.classList.add('is-active');
      activeRow.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
    }

    if (stepBadge) stepBadge.textContent = `Step ${currentStep + 1} / ${steps.length}`;
    const isBnMode = activeExplainLang === 'bn';

    if (stepExplanation) {
      stepExplanation.textContent = buildPlainOneLineExplanation(step, activeExplainLang);
      stepExplanation.classList.toggle('font-bengali', isBnMode);
    }

    const variables = Array.isArray(step.variables) ? step.variables : [];
    if (ramGrid) {
      const hasWideValue = variables.some(function (v) {
        return String(v.value ?? '').length > 5;
      });
      ramGrid.className =
        showPointerAddresses || hasWideValue
          ? 'relative z-10 grid grid-cols-1 sm:grid-cols-2 gap-5'
          : 'relative z-10 grid grid-cols-2 sm:grid-cols-3 gap-4';

      ramGrid.innerHTML = '';
      if (variables.length === 0) {
        const empty = document.createElement('div');
        empty.className =
          'col-span-full rounded-2xl border border-dashed border-slate-300 dark:border-slate-700 p-6 text-center text-sm text-slate-500 dark:text-slate-400';
        empty.textContent = 'No storage boxes created yet at this line.';
        ramGrid.appendChild(empty);
      } else {
        variables.forEach(function (v, idx) {
          const card = document.createElement('div');
          card.setAttribute('data-ram-card', 'true');
          card.setAttribute('data-varname', v.name || '');
          card.setAttribute('data-address', v.address || '');

          const hasValueChanged =
            v.prev_value !== null &&
            v.prev_value !== undefined &&
            String(v.prev_value) !== String(v.value);

          let state = v.state || 'idle';
          if (hasValueChanged && state !== 'error' && state !== 'overflow' && state !== 'dangling' && state !== 'leak') {
            state = 'updated';
          }

          const palette = TIFFIN_THEMES[idx % TIFFIN_THEMES.length];
          let borderClasses = `${palette.border} ${palette.bg}`;
          let headerPillClass = palette.header;

          if (state === 'error' || state === 'overflow') {
            borderClasses = 'border-rose-500 bg-rose-50/90 dark:bg-rose-950/45 ram-card-updated ring-2 ring-rose-500/35';
            headerPillClass = 'bg-rose-500/20 text-rose-800 dark:text-rose-200';
          } else if (state === 'dangling' || state === 'leak') {
            borderClasses = 'border-orange-500 bg-orange-50/90 dark:bg-orange-950/45 ram-card-updated ring-2 ring-orange-500/35';
            headerPillClass = 'bg-orange-500/20 text-orange-800 dark:text-orange-200';
          } else if (state === 'created') {
            borderClasses = 'border-emerald-400 dark:border-emerald-500 bg-emerald-50/85 dark:bg-emerald-950/35 ram-card-updated ring-2 ring-emerald-400/30';
            headerPillClass = 'bg-emerald-500/20 text-emerald-800 dark:text-emerald-200';
          } else if (state === 'updated') {
            borderClasses = 'border-amber-400 dark:border-yellow-500 bg-amber-50/90 dark:bg-amber-950/40 ram-card-pulse-yellow ring-2 ring-yellow-400/50';
            headerPillClass = 'bg-amber-500/25 text-amber-900 dark:text-amber-100';
          }

          card.className = `tiffin-box-card relative z-10 rounded-2xl border-2 px-3 py-2.5 shadow-sm transition-all duration-200 flex flex-col items-center text-center min-w-0 ${borderClasses}`;

          const addressRow = showPointerAddresses
            ? `<span data-ram-address class="mt-1.5 font-mono text-[11px] font-bold text-slate-500 dark:text-slate-400">${escapeHtml(String(v.address || '0x----'))}</span>`
            : '';

          const deltaBadge = hasValueChanged
            ? `<span data-value-delta class="mt-1 inline-flex items-center rounded-md bg-yellow-300/90 dark:bg-yellow-500/30 border border-yellow-500/70 px-1.5 py-0.5 font-mono text-[10px] font-extrabold text-yellow-950 dark:text-yellow-100 whitespace-nowrap">${escapeHtml(String(v.prev_value))} &rarr; ${escapeHtml(String(v.value))}</span>`
            : '';

          const valStr = String(v.value ?? '?');
          const valSizeClass = valStr.length > 12 ? 'text-xs sm:text-sm' : valStr.length > 6 ? 'text-sm sm:text-base' : 'text-lg sm:text-xl';
          const valOverflowClass = valStr.length > 16 ? 'overflow-x-auto custom-scrollbar' : 'overflow-hidden';

          card.innerHTML = `
            <div class="w-full flex items-center justify-center rounded-lg px-2 py-1 mb-2 font-mono text-xs font-extrabold tracking-wide ${headerPillClass}">
              <span class="truncate">${escapeHtml(String(v.name || ''))}</span>
            </div>
            <div class="tiffin-value-box w-full rounded-xl bg-white/95 dark:bg-slate-900/90 border border-slate-200/80 dark:border-slate-700/80 px-2 py-1.5 font-mono ${valSizeClass} font-extrabold text-slate-900 dark:text-white whitespace-nowrap ${valOverflowClass}">
              ${escapeHtml(valStr)}
            </div>
            ${deltaBadge}
            ${addressRow}
          `;
          ramGrid.appendChild(card);
        });
      }

      requestAnimationFrame(function () {
        if (showPointerAddresses) {
          drawPointerArrows(variables);
        }
        if (prevRendered !== -1 && prevRendered !== currentStep) {
          animateDataFlowOrbs(step, variables);
        }
      });
    }

    if (consoleOutput) {
      consoleOutput.textContent = step.output ? String(step.output) : '(no console output at this step)';
    }

    recordDryRunStep(step, variables);

    if (prevBtn) prevBtn.disabled = currentStep === 0;
    if (nextBtn) nextBtn.disabled = currentStep === steps.length - 1;
  }

  function stopAutoPlay() {
    isPlaying = false;
    if (playTimer) {
      clearInterval(playTimer);
      playTimer = null;
    }
    if (playBtn) {
      const label = playBtn.querySelector('[data-play-label]');
      if (label) label.textContent = 'Auto Play';
      playBtn.setAttribute('aria-pressed', 'false');
    }
  }

  function startAutoPlay() {
    if (steps.length <= 1) return;
    if (currentStep >= steps.length - 1) {
      renderStep(0);
    }
    isPlaying = true;
    if (playBtn) {
      const label = playBtn.querySelector('[data-play-label]');
      if (label) label.textContent = 'Pause';
      playBtn.setAttribute('aria-pressed', 'true');
    }
    const intervalMs = Math.round(1600 / speed);
    if (playTimer) clearInterval(playTimer);
    playTimer = setInterval(function () {
      if (currentStep < steps.length - 1) {
        playStepSound('next');
        renderStep(currentStep + 1);
      } else {
        stopAutoPlay();
      }
    }, intervalMs);
  }

  function goPrev() {
    if (currentStep <= 0) return;
    stopAutoPlay();
    playStepSound('prev');
    renderStep(currentStep - 1);
  }

  function goNext() {
    if (currentStep >= steps.length - 1) return;
    stopAutoPlay();
    playStepSound('next');
    renderStep(currentStep + 1);
  }

  function togglePlay() {
    if (isPlaying) {
      stopAutoPlay();
    } else {
      playStepSound('next');
      startAutoPlay();
    }
  }

  if (prevBtn) prevBtn.addEventListener('click', goPrev);
  if (nextBtn) nextBtn.addEventListener('click', goNext);
  if (resetBtn) {
    resetBtn.addEventListener('click', function () {
      stopAutoPlay();
      playStepSound('reset');
      resetDryRunTable();
      lastRenderedStepIndex = -1;
      renderStep(0);
    });
  }
  if (playBtn) playBtn.addEventListener('click', togglePlay);

  if (speedSlider) {
    speedSlider.addEventListener('input', function () {
      speed = parseFloat(speedSlider.value) || 1;
      if (speedLabel) speedLabel.textContent = `${speed.toFixed(2).replace(/\.00$/, '.0').replace(/(\.\d)0$/, '$1')}x`;
      if (isPlaying) startAutoPlay();
    });
  }

  // --- Free Audio Voice Guide (Web Speech API) ---
  if (listenBtn) {
    listenBtn.addEventListener('click', function () {
      if (!('speechSynthesis' in window) || !stepExplanation) return;
      const text = stepExplanation.textContent.trim();
      if (!text) return;
      window.speechSynthesis.cancel();
      const utter = new SpeechSynthesisUtterance(text);
      utter.lang = activeExplainLang === 'bn' ? 'bn-IN' : 'en-US';
      utter.rate = 0.96;
      const lbl = listenBtn.querySelector('[data-listen-label]');
      listenBtn.setAttribute('aria-pressed', 'true');
      if (lbl) lbl.textContent = 'Speaking...';
      utter.onend = function () {
        listenBtn.setAttribute('aria-pressed', 'false');
        if (lbl) lbl.textContent = 'Listen';
      };
      utter.onerror = function () {
        listenBtn.setAttribute('aria-pressed', 'false');
        if (lbl) lbl.textContent = 'Listen';
      };
      window.speechSynthesis.speak(utter);
    });
  }

  // --- Distraction-Free Focus Mode (⛶) + Esc Key ---
  function setFocusMode(enabled) {
    document.body.classList.toggle('codexray-focus-mode', enabled);
    if (focusModeBtn) {
      focusModeBtn.setAttribute('aria-pressed', enabled ? 'true' : 'false');
      const lbl = focusModeBtn.querySelector('[data-focus-label]');
      if (lbl) lbl.textContent = enabled ? 'Exit Focus Mode (Esc)' : 'Focus Mode';
    }
    requestAnimationFrame(function () {
      const step = steps[currentStep];
      if (showPointerAddresses && step && Array.isArray(step.variables)) {
        drawPointerArrows(step.variables);
      }
    });
  }

  if (focusModeBtn) {
    focusModeBtn.addEventListener('click', function () {
      setFocusMode(!document.body.classList.contains('codexray-focus-mode'));
    });
  }

  // --- Collapsible Exam Dry-Run Table ---
  if (dryRunToggleBtn && dryRunPanel) {
    dryRunToggleBtn.addEventListener('click', function () {
      const willOpen = dryRunPanel.classList.contains('hidden');
      dryRunPanel.classList.toggle('hidden', !willOpen);
      dryRunToggleBtn.setAttribute('aria-expanded', willOpen ? 'true' : 'false');
      if (dryRunChevron) dryRunChevron.classList.toggle('rotate-180', willOpen);
      if (dryRunCopyBtn) dryRunCopyBtn.classList.toggle('hidden', !willOpen);
    });
  }

  if (dryRunCopyBtn && dryRunThead && dryRunTbody) {
    dryRunCopyBtn.addEventListener('click', function () {
      const headers = Array.from(dryRunThead.querySelectorAll('th')).map(function (th) { return th.textContent.trim(); });
      const rows = Array.from(dryRunTbody.querySelectorAll('tr')).map(function (tr) {
        return Array.from(tr.querySelectorAll('td')).map(function (td) { return td.textContent.trim(); }).join('\t');
      });
      const tsv = [headers.join('\t')].concat(rows).join('\n');
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(tsv).then(function () {
          const prev = dryRunCopyBtn.textContent;
          dryRunCopyBtn.textContent = 'Copied!';
          setTimeout(function () { dryRunCopyBtn.textContent = prev; }, 1400);
        });
      }
    });
  }

  // Keyboard Shortcuts: Left Arrow (Prev), Right Arrow (Next), Spacebar (Play/Pause), Esc (Exit Focus Mode)
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && document.body.classList.contains('codexray-focus-mode')) {
      e.preventDefault();
      setFocusMode(false);
      return;
    }
    const target = e.target;
    const tag = target ? target.tagName : '';
    if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT' || (target && target.isContentEditable)) {
      return;
    }
    if (e.key === 'ArrowLeft') {
      e.preventDefault();
      goPrev();
    } else if (e.key === 'ArrowRight') {
      e.preventDefault();
      goNext();
    } else if (e.code === 'Space' || e.key === ' ') {
      e.preventDefault();
      togglePlay();
    }
  });

  window.addEventListener('resize', function () {
    const step = steps[currentStep];
    if (showPointerAddresses && step && Array.isArray(step.variables)) {
      drawPointerArrows(step.variables);
    }
  });

  // --- Custom Input Sandbox for Sorting & Searching ---
  const sandboxPanel = document.getElementById('custom-sandbox-panel');
  if (sandboxPanel) {
    const mode = sandboxPanel.getAttribute('data-sandbox-mode');
    const arrayInput = document.getElementById('sandbox-array-input');
    const targetInput = document.getElementById('sandbox-target-input');
    const runBtn = document.getElementById('sandbox-run-btn');
    const defaultBtn = document.getElementById('sandbox-default-btn');
    const errorEl = document.getElementById('sandbox-error-msg');

    function showSandboxError(msg) {
      if (!errorEl) return;
      if (msg) {
        errorEl.textContent = msg;
        errorEl.classList.remove('hidden');
      } else {
        errorEl.textContent = '';
        errorEl.classList.add('hidden');
      }
    }

    function parseArrayInput(rawText) {
      const parts = String(rawText || '')
        .split(/[\s,]+/)
        .map(function (s) { return s.trim(); })
        .filter(Boolean);
      if (parts.length < 2 || parts.length > 8) {
        return { error: 'Enter 2 to 8 integers separated by commas (e.g., 45, 12, 89, 5, 23).' };
      }
      const nums = [];
      for (let i = 0; i < parts.length; i += 1) {
        if (!/^-?\d+$/.test(parts[i])) {
          return { error: 'Invalid number "' + parts[i] + '". Use whole integers only.' };
        }
        const n = parseInt(parts[i], 10);
        if (n < -999 || n > 999) {
          return { error: 'Keep numbers between -999 and 999 so RAM blocks stay crisp.' };
        }
        nums.push(n);
      }
      return { nums: nums };
    }

    function arrayRamBlocks(arr, namePrefix, highlightIndices, updatedIndices) {
      const hi = new Set(highlightIndices || []);
      const up = new Set(updatedIndices || []);
      return arr.map(function (val, idx) {
        const addr = '0x' + (0x1000 + idx * 4).toString(16).toUpperCase();
        let st = 'idle';
        if (up.has(idx)) st = 'updated';
        else if (hi.has(idx)) st = 'created';
        return {
          address: addr,
          var_name: namePrefix + '[' + idx + ']',
          type: 'int',
          value: String(val),
          state: st,
        };
      });
    }

    function buildBubbleSteps(arr) {
      const a = arr.slice();
      const out = [];
      let sNum = 1;
      out.push({
        step_number: sNum++,
        active_line: 4,
        explanation: 'Initialize array a[' + a.length + '] = {' + a.join(', ') + '} in contiguous RAM.',
        ram_blocks: arrayRamBlocks(a, 'a', [], []),
        console_output: '',
      });
      for (let i = 0; i < a.length - 1; i += 1) {
        for (let j = 0; j < a.length - i - 1; j += 1) {
          const cmpBlocks = arrayRamBlocks(a, 'a', [j, j + 1], []);
          cmpBlocks.push({ address: '0x1040', var_name: 'pass', type: 'int', value: String(i + 1), state: 'idle' });
          cmpBlocks.push({ address: '0x1044', var_name: 'j', type: 'int', value: String(j), state: 'updated' });
          const willSwap = a[j] > a[j + 1];
          out.push({
            step_number: sNum++,
            active_line: 7,
            explanation: 'Compare a[' + j + '] (' + a[j] + ') > a[' + (j + 1) + '] (' + a[j + 1] + ') -> ' + (willSwap ? 'TRUE (swap needed)' : 'FALSE (already ordered)'),
            ram_blocks: cmpBlocks,
            console_output: '',
          });
          if (willSwap) {
            const tmp = a[j];
            a[j] = a[j + 1];
            a[j + 1] = tmp;
            const swapBlocks = arrayRamBlocks(a, 'a', [], [j, j + 1]);
            swapBlocks.push({ address: '0x1048', var_name: 'tmp', type: 'int', value: String(tmp), state: 'updated' });
            out.push({
              step_number: sNum++,
              active_line: 8,
              explanation: 'Swapped a[' + j + '] and a[' + (j + 1) + '] using tmp = ' + tmp + '.',
              ram_blocks: swapBlocks,
              console_output: '',
            });
          }
        }
      }
      out.push({
        step_number: sNum++,
        active_line: 12,
        explanation: 'Bubble Sort complete! Sorted array printed to console.',
        ram_blocks: arrayRamBlocks(a, 'a', Array.from(a.keys()), []),
        console_output: 'Sorted: ' + a.join(' '),
      });
      return out;
    }

    function buildSelectionSteps(arr) {
      const a = arr.slice();
      const out = [];
      let sNum = 1;
      out.push({
        step_number: sNum++,
        active_line: 4,
        explanation: 'Initialize array a[' + a.length + '] = {' + a.join(', ') + '} in RAM.',
        ram_blocks: arrayRamBlocks(a, 'a', [], []),
        console_output: '',
      });
      for (let i = 0; i < a.length - 1; i += 1) {
        let minIdx = i;
        for (let j = i + 1; j < a.length; j += 1) {
          if (a[j] < a[minIdx]) minIdx = j;
        }
        const scanBlocks = arrayRamBlocks(a, 'a', [i, minIdx], []);
        scanBlocks.push({ address: '0x1040', var_name: 'i', type: 'int', value: String(i), state: 'idle' });
        scanBlocks.push({ address: '0x1044', var_name: 'min_idx', type: 'int', value: String(minIdx), state: 'updated' });
        out.push({
          step_number: sNum++,
          active_line: 8,
          explanation: 'Pass i=' + i + ': minimum in unsorted suffix is a[' + minIdx + '] = ' + a[minIdx] + '.',
          ram_blocks: scanBlocks,
          console_output: '',
        });
        if (minIdx !== i) {
          const tmp = a[i];
          a[i] = a[minIdx];
          a[minIdx] = tmp;
          out.push({
            step_number: sNum++,
            active_line: 10,
            explanation: 'Swapped a[' + i + '] and a[' + minIdx + '] -> ' + a[i] + ' locked in sorted prefix.',
            ram_blocks: arrayRamBlocks(a, 'a', [], [i, minIdx]),
            console_output: '',
          });
        }
      }
      out.push({
        step_number: sNum++,
        active_line: 12,
        explanation: 'Selection Sort finished! Sorted array printed.',
        ram_blocks: arrayRamBlocks(a, 'a', Array.from(a.keys()), []),
        console_output: 'Sorted: ' + a.join(' '),
      });
      return out;
    }

    function buildInsertionSteps(arr) {
      const a = arr.slice();
      const out = [];
      let sNum = 1;
      out.push({
        step_number: sNum++,
        active_line: 4,
        explanation: 'Initialize array a[' + a.length + '] = {' + a.join(', ') + '}. Index 0 is trivially sorted.',
        ram_blocks: arrayRamBlocks(a, 'a', [0], []),
        console_output: '',
      });
      for (let i = 1; i < a.length; i += 1) {
        const key = a[i];
        const pickBlocks = arrayRamBlocks(a, 'a', [i], []);
        pickBlocks.push({ address: '0x1040', var_name: 'key', type: 'int', value: String(key), state: 'created' });
        out.push({
          step_number: sNum++,
          active_line: 6,
          explanation: 'Pick key = a[' + i + '] (' + key + ') to insert into the sorted left portion.',
          ram_blocks: pickBlocks,
          console_output: '',
        });
        let j = i - 1;
        while (j >= 0 && a[j] > key) {
          a[j + 1] = a[j];
          const shiftBlocks = arrayRamBlocks(a, 'a', [], [j + 1]);
          shiftBlocks.push({ address: '0x1040', var_name: 'key', type: 'int', value: String(key), state: 'idle' });
          shiftBlocks.push({ address: '0x1044', var_name: 'j', type: 'int', value: String(j), state: 'updated' });
          out.push({
            step_number: sNum++,
            active_line: 8,
            explanation: 'Since ' + a[j] + ' > key (' + key + '), shift a[' + j + '] right to a[' + (j + 1) + '].',
            ram_blocks: shiftBlocks,
            console_output: '',
          });
          j -= 1;
        }
        a[j + 1] = key;
        const insBlocks = arrayRamBlocks(a, 'a', [], [j + 1]);
        insBlocks.push({ address: '0x1040', var_name: 'key', type: 'int', value: String(key), state: 'idle' });
        out.push({
          step_number: sNum++,
          active_line: 10,
          explanation: 'Insert key = ' + key + ' at index ' + (j + 1) + '.',
          ram_blocks: insBlocks,
          console_output: '',
        });
      }
      out.push({
        step_number: sNum++,
        active_line: 12,
        explanation: 'Insertion Sort complete! All elements placed in ascending order.',
        ram_blocks: arrayRamBlocks(a, 'a', Array.from(a.keys()), []),
        console_output: 'Sorted: ' + a.join(' '),
      });
      return out;
    }

    function buildLinearSteps(arr, target) {
      const a = arr.slice();
      const out = [];
      let sNum = 1;
      let foundIdx = -1;
      const initBlocks = arrayRamBlocks(a, 'arr', [], []);
      initBlocks.push({ address: '0x1040', var_name: 'key', type: 'int', value: String(target), state: 'created' });
      initBlocks.push({ address: '0x1044', var_name: 'pos', type: 'int', value: '-1', state: 'created' });
      out.push({
        step_number: sNum++,
        active_line: 4,
        explanation: 'Initialize arr[' + a.length + '] and target key = ' + target + ', pos = -1.',
        ram_blocks: initBlocks,
        console_output: '',
      });
      for (let i = 0; i < a.length; i += 1) {
        const isMatch = a[i] === target;
        const stepBlocks = arrayRamBlocks(a, 'arr', isMatch ? [] : [i], isMatch ? [i] : []);
        stepBlocks.push({ address: '0x1040', var_name: 'i', type: 'int', value: String(i), state: 'updated' });
        stepBlocks.push({ address: '0x1044', var_name: 'key', type: 'int', value: String(target), state: 'idle' });
        out.push({
          step_number: sNum++,
          active_line: 7,
          explanation: 'Check arr[' + i + '] (' + a[i] + ') == ' + target + ' -> ' + (isMatch ? 'MATCH!' : 'not equal'),
          ram_blocks: stepBlocks,
          console_output: '',
        });
        if (isMatch) {
          foundIdx = i;
          const foundBlocks = arrayRamBlocks(a, 'arr', [], [i]);
          foundBlocks.push({ address: '0x1044', var_name: 'pos', type: 'int', value: String(i), state: 'updated' });
          out.push({
            step_number: sNum++,
            active_line: 8,
            explanation: 'Found key ' + target + ' at index ' + i + '! Store pos = ' + i + ' and break.',
            ram_blocks: foundBlocks,
            console_output: 'Found at index ' + i,
          });
          break;
        }
      }
      if (foundIdx === -1) {
        out.push({
          step_number: sNum++,
          active_line: 12,
          explanation: 'Reached end of array. Key ' + target + ' was not found (pos = -1).',
          ram_blocks: arrayRamBlocks(a, 'arr', [], []),
          console_output: 'Not Found (-1)',
        });
      }
      return out;
    }

    function buildBinarySteps(arr, target) {
      const a = arr.slice().sort(function (x, y) { return x - y; });
      if (arrayInput) arrayInput.value = a.join(', ');
      const out = [];
      let sNum = 1;
      let low = 0;
      let high = a.length - 1;
      let foundIdx = -1;

      const initBlocks = arrayRamBlocks(a, 'arr', [], []);
      initBlocks.push({ address: '0x1040', var_name: 'key', type: 'int', value: String(target), state: 'created' });
      initBlocks.push({ address: '0x1044', var_name: 'low', type: 'int', value: String(low), state: 'created' });
      initBlocks.push({ address: '0x1048', var_name: 'high', type: 'int', value: String(high), state: 'created' });
      out.push({
        step_number: sNum++,
        active_line: 5,
        explanation: 'Sorted input for Binary Search: {' + a.join(', ') + '}. Search window low=' + low + ', high=' + high + '.',
        ram_blocks: initBlocks,
        console_output: '',
      });

      while (low <= high) {
        const mid = Math.floor((low + high) / 2);
        const cmpBlocks = arrayRamBlocks(a, 'arr', [low, high], [mid]);
        cmpBlocks.push({ address: '0x1044', var_name: 'low', type: 'int', value: String(low), state: 'idle' });
        cmpBlocks.push({ address: '0x1048', var_name: 'mid', type: 'int', value: String(mid), state: 'updated' });
        cmpBlocks.push({ address: '0x104C', var_name: 'high', type: 'int', value: String(high), state: 'idle' });
        if (a[mid] === target) {
          foundIdx = mid;
          out.push({
            step_number: sNum++,
            active_line: 8,
            explanation: 'mid = ' + mid + ': arr[' + mid + '] (' + a[mid] + ') == key (' + target + ') -> FOUND!',
            ram_blocks: cmpBlocks,
            console_output: 'Found at index ' + mid,
          });
          break;
        } else if (a[mid] < target) {
          out.push({
            step_number: sNum++,
            active_line: 9,
            explanation: 'mid = ' + mid + ': arr[' + mid + '] (' + a[mid] + ') < ' + target + ' -> discard left half, set low = ' + (mid + 1) + '.',
            ram_blocks: cmpBlocks,
            console_output: '',
          });
          low = mid + 1;
        } else {
          out.push({
            step_number: sNum++,
            active_line: 10,
            explanation: 'mid = ' + mid + ': arr[' + mid + '] (' + a[mid] + ') > ' + target + ' -> discard right half, set high = ' + (mid - 1) + '.',
            ram_blocks: cmpBlocks,
            console_output: '',
          });
          high = mid - 1;
        }
      }

      if (foundIdx === -1) {
        out.push({
          step_number: sNum++,
          active_line: 12,
          explanation: 'low (' + low + ') > high (' + high + '). Target ' + target + ' is not in the array.',
          ram_blocks: arrayRamBlocks(a, 'arr', [], []),
          console_output: 'Not Found (-1)',
        });
      }
      return out;
    }

    if (runBtn) {
      runBtn.addEventListener('click', function () {
        const parsed = parseArrayInput(arrayInput ? arrayInput.value : '');
        if (parsed.error) {
          showSandboxError(parsed.error);
          return;
        }
        let targetVal = 0;
        if (targetInput) {
          const rawTarget = String(targetInput.value || '').trim();
          if (!/^-?\d+$/.test(rawTarget)) {
            showSandboxError('Enter a valid integer target to search for.');
            return;
          }
          targetVal = parseInt(rawTarget, 10);
        }
        showSandboxError('');
        let generated = [];
        if (mode === 'bubble') generated = buildBubbleSteps(parsed.nums);
        else if (mode === 'selection') generated = buildSelectionSteps(parsed.nums);
        else if (mode === 'insertion') generated = buildInsertionSteps(parsed.nums);
        else if (mode === 'linear') generated = buildLinearSteps(parsed.nums, targetVal);
        else if (mode === 'binary') generated = buildBinarySteps(parsed.nums, targetVal);
        if (!generated.length) return;

        stopAutoPlay();
        steps = normalizeSteps(generated);
        resetDryRunTable();
        lastRenderedStepIndex = -1;
        playStepSound('next');
        renderStep(0);
        startAutoPlay();
      });
    }

    if (defaultBtn) {
      defaultBtn.addEventListener('click', function () {
        showSandboxError('');
        if (arrayInput) arrayInput.value = '45, 12, 89, 5, 23';
        if (targetInput) targetInput.value = '23';
        stopAutoPlay();
        steps = defaultSteps.slice();
        resetDryRunTable();
        lastRenderedStepIndex = -1;
        playStepSound('reset');
        renderStep(0);
      });
    }
  }

  // --- "Fix This Bug!" Interactive Debugging Challenge ---
  const bugSection = document.getElementById('bug-challenge-section');
  const bugDataEl = document.getElementById('topic-bug-data');
  const bugEditor = document.getElementById('bug-code-editor');
  const bugHintBtn = document.getElementById('bug-hint-btn');
  const bugResetBtn = document.getElementById('bug-reset-btn');
  const bugCheckBtn = document.getElementById('bug-check-btn');
  const bugHintBox = document.getElementById('bug-hint-box');
  const bugFeedback = document.getElementById('bug-feedback');
  const bugStatusBadge = document.getElementById('bug-status-badge');
  const bugConfettiBox = document.getElementById('bug-confetti-container');

  if (bugSection && bugEditor) {
    let bugPayload = {};
    try {
      bugPayload = bugDataEl ? JSON.parse(bugDataEl.textContent) || {} : {};
    } catch (e) {
      bugPayload = {};
    }

    function buildFallbackBugChallenge(sourceText) {
      const lines = String(sourceText || '')
        .replace(/\r\n/g, '\n')
        .split('\n')
        .map(function (ln) { return ln.trimEnd(); })
        .filter(function (ln) { return ln.trim().length > 0 && !ln.trim().startsWith('#'); });

      // Pick a 2-4 line window containing == or a trailing semicolon statement
      for (let i = 0; i < lines.length; i += 1) {
        if (lines[i].includes('==')) {
          const snippet = lines.slice(Math.max(0, i - 1), i + 2).join('\n');
          const broken = snippet.replace('==', '=');
          const expected = lines[i].trim();
          return {
            broken_code: broken,
            hint: "Check the condition! Single '=' assigns values instead of comparing them with '=='.",
            expected_fix_substring: expected,
          };
        }
      }
      for (let i = 0; i < lines.length; i += 1) {
        const trimmed = lines[i].trim();
        if (trimmed.endsWith(';') && !trimmed.startsWith('return') && trimmed.length >= 6) {
          const start = Math.max(0, i - 1);
          const windowLines = lines.slice(start, Math.min(lines.length, start + 3));
          const brokenLines = windowLines.map(function (ln) {
            return ln.trim() === trimmed ? ln.replace(/;\s*$/, '') : ln;
          });
          return {
            broken_code: brokenLines.join('\n'),
            hint: "One statement is missing its ending semicolon ';'. Look closely at the lines!",
            expected_fix_substring: trimmed,
          };
        }
      }
      return {
        broken_code: 'int count = 5\nprintf("%d", count);',
        hint: "Add the missing semicolon ';' at the end of 'int count = 5'.",
        expected_fix_substring: 'int count = 5;',
      };
    }

    if (!bugPayload || !bugPayload.broken_code) {
      bugPayload = buildFallbackBugChallenge(rawCode);
    }

    bugEditor.value = bugPayload.broken_code;

    if (bugHintBox && bugPayload.hint) {
      bugHintBox.textContent = `Hint: ${bugPayload.hint}`;
    }

    if (bugHintBtn && bugHintBox) {
      bugHintBtn.addEventListener('click', function () {
        bugHintBox.classList.toggle('hidden');
      });
    }

    if (bugResetBtn) {
      bugResetBtn.addEventListener('click', function () {
        bugEditor.value = bugPayload.broken_code;
        bugSection.classList.remove('ring-2', 'ring-emerald-500', 'border-emerald-500');
        if (bugFeedback) bugFeedback.classList.add('hidden');
        if (bugStatusBadge) {
          bugStatusBadge.textContent = 'Unsolved';
          bugStatusBadge.className = 'rounded-full bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 px-3 py-1 text-xs font-bold';
        }
      });
    }

    function launchConfetti() {
      if (!bugConfettiBox) return;
      bugConfettiBox.innerHTML = '';
      const colors = ['#10b981', '#0ea5e9', '#f59e0b', '#ec4899', '#8b5cf6'];
      for (let i = 0; i < 24; i += 1) {
        const piece = document.createElement('span');
        piece.className = 'bug-confetti-piece';
        piece.style.left = `${8 + Math.random() * 84}%`;
        piece.style.top = `${Math.random() * 25}%`;
        piece.style.backgroundColor = colors[i % colors.length];
        piece.style.setProperty('--tx', `${Math.round((Math.random() - 0.5) * 140)}px`);
        piece.style.setProperty('--ty', `${Math.round(90 + Math.random() * 140)}px`);
        piece.style.setProperty('--rot', `${Math.round(180 + Math.random() * 360)}deg`);
        bugConfettiBox.appendChild(piece);
      }
      setTimeout(function () {
        if (bugConfettiBox) bugConfettiBox.innerHTML = '';
      }, 1100);
    }

    if (bugCheckBtn) {
      bugCheckBtn.addEventListener('click', function () {
        const userCode = String(bugEditor.value || '');
        const normalizeWs = function (s) {
          return s.replace(/\s+/g, ' ').trim();
        };
        const expected = String(bugPayload.expected_fix_substring || '');
        const brokenNorm = normalizeWs(bugPayload.broken_code || '');
        const userNorm = normalizeWs(userCode);
        const expectedNorm = normalizeWs(expected);

        const isChanged = userNorm !== brokenNorm;
        const hasFix =
          expectedNorm.length > 0 &&
          (userCode.includes(expected) || userNorm.includes(expectedNorm));

        if (bugFeedback) bugFeedback.classList.remove('hidden');

        if (isChanged && hasFix) {
          bugSection.classList.remove('border-rose-200', 'dark:border-rose-900/60');
          bugSection.classList.add('border-emerald-500', 'ring-2', 'ring-emerald-400/50');
          if (bugStatusBadge) {
            bugStatusBadge.textContent = 'Fixed ✓';
            bugStatusBadge.className = 'rounded-full bg-emerald-600 text-white px-3 py-1 text-xs font-bold shadow-sm';
          }
          if (bugFeedback) {
            bugFeedback.className =
              'mt-3 rounded-xl border border-emerald-300 dark:border-emerald-700 bg-emerald-50 dark:bg-emerald-950/40 px-3.5 py-2.5 text-xs sm:text-sm font-bold text-emerald-800 dark:text-emerald-200';
            bugFeedback.textContent = 'Awesome job! Bug fixed cleanly and your daily streak has been updated.';
          }
          playStepSound('next');
          launchConfetti();
          if (typeof window.CodeXRayRecordActivity === 'function') {
            window.CodeXRayRecordActivity();
          }
        } else {
          bugSection.classList.remove('border-emerald-500', 'ring-2', 'ring-emerald-400/50');
          if (bugFeedback) {
            bugFeedback.className =
              'mt-3 rounded-xl border border-rose-200 dark:border-rose-800 bg-rose-50 dark:bg-rose-950/40 px-3.5 py-2.5 text-xs sm:text-sm font-bold text-rose-800 dark:text-rose-200';
            bugFeedback.textContent = 'Not quite fixed yet! Click "Show Hint" if you want a clue.';
          }
        }
      });
    }
  }

  onExplainLangChange = function () {
    renderStep(currentStep);
  };

  renderStep(0);
})();
