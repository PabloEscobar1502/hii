// ==UserScript==
// @name         Palo Alto Quiz AI Study & Apply Assistant
// @namespace    local.paloalto.quiz.ai.assistant
// @version      1.0.0
// @description  Error-resilient Moodle quiz scanner, AI prompt/JSON exporter, answer applier, and verify mode (never submits).
// @match        https://paloaltonetworksacademy.net/mod/quiz/attempt.php*
// @match        https://paloaltonetworksacademy.net/mod/quiz/review.php*
// @run-at       document-idle
// @grant        GM_getValue
// @grant        GM_setValue
// @grant        GM_deleteValue
// ==/UserScript==

(function () {
  'use strict';

  const HOST_ID = 'pa-quiz-ai-assistant-host';
  const MAX_PAGES = 300;
  const NAV_DELAY_MS = 450;
  const BLOCKED_NAV_RE = /\b(submit|finish|complete|grade|score|end|turn\s*in|check|verify|finali[sz]e)\b/i;
  const STATE_CLASSES = new Set([
    'que', 'notyetanswered', 'answered', 'notanswered', 'complete', 'incomplete',
    'deferredfeedback', 'adaptive', 'adaptivenopenalty', 'interactive', 'immediatefeedback',
    'correct', 'partiallycorrect', 'incorrect', 'manualgraded', 'readonly',
    'flagged', 'notflagged', 'requiresgrading', 'invalidanswer'
  ]);

  if (document.getElementById(HOST_ID)) return;
  const isTop = window.top === window.self;
  const hasQuizDom = (doc) => Boolean(doc.querySelector('.que, #mod_quiz_navblock'));
  if (!isTop && !hasQuizDom(document)) return;

  const initParams = new URLSearchParams(location.search);
  const attemptKey = initParams.get('attempt') || initParams.get('cmid') || 'default';
  const cmidKey = initParams.get('cmid') || attemptKey;
  const STORAGE_KEY = `pa_quiz_ai_assistant:${location.pathname}:${attemptKey}`;
  const LAST_SCAN_KEY = `pa_quiz_ai_last_scan:${cmidKey}`;
  const hasGM = typeof GM_getValue === 'function' && typeof GM_setValue === 'function';

  let stopRequested = false;
  let navTimer = null;

  function defaultState() {
    return {
      mode: 'idle', // 'idle' | 'scan' | 'apply' | 'verify'
      paused: false,
      completed: false,
      questions: [],
      seenKeys: [],
      duplicatesSkipped: 0,
      expectedQuestions: null,
      pagesVisited: [],
      notes: [],
      debugLogs: [],
      answerMap: {}, // { [questionNumber]: string[] }
      answerTextMap: {}, // { [norm(questionText)]: string[] }
      applyStats: { applied: 0, skippedCorrect: 0, unmatched: [] }
    };
  }

  function loadState() {
    try {
      const raw = hasGM ? GM_getValue(STORAGE_KEY, null) : sessionStorage.getItem(STORAGE_KEY);
      if (raw) {
        const parsed = typeof raw === 'string' ? JSON.parse(raw) : raw;
        return { ...defaultState(), ...parsed };
      }
    } catch (_) {}
    return defaultState();
  }

  function saveState(state) {
    try {
      const s = JSON.stringify(state);
      if (hasGM) GM_setValue(STORAGE_KEY, s);
      else sessionStorage.setItem(STORAGE_KEY, s);
      return true;
    } catch (_) {
      return false;
    }
  }

  function saveLastScanMap(questions) {
    try {
      const qMap = {};
      for (const q of questions || []) {
        if (q.questionNumber != null && q.questionText) {
          qMap[String(q.questionNumber)] = q.questionText;
        }
      }
      const s = JSON.stringify(qMap);
      if (hasGM) GM_setValue(LAST_SCAN_KEY, s);
      else sessionStorage.setItem(LAST_SCAN_KEY, s);
    } catch (_) {}
  }

  function loadLastScanMap() {
    try {
      const raw = hasGM ? GM_getValue(LAST_SCAN_KEY, null) : sessionStorage.getItem(LAST_SCAN_KEY);
      if (raw) return typeof raw === 'string' ? JSON.parse(raw) : raw;
    } catch (_) {}
    return {};
  }

  function addDebug(state, msg) {
    const ts = new Date().toISOString().slice(11, 23);
    const line = `[${ts}] ${msg}`;
    console.log('[QuizAI]', line);
    if (state) {
      if (!Array.isArray(state.debugLogs)) state.debugLogs = [];
      state.debugLogs.push(line);
      if (state.debugLogs.length > 200) state.debugLogs = state.debugLogs.slice(-200);
    }
  }

  function clearState() {
    try {
      if (hasGM && typeof GM_deleteValue === 'function') GM_deleteValue(STORAGE_KEY);
      else sessionStorage.removeItem(STORAGE_KEY);
    } catch (_) {}
  }

  function getAccessibleDocs() {
    const docs = [document];
    for (const frame of document.querySelectorAll('iframe')) {
      try {
        if (frame.contentDocument && frame.contentDocument.body) docs.push(frame.contentDocument);
      } catch (_) {}
    }
    return docs;
  }

  function isVisible(el) {
    if (!el || !el.isConnected) return false;
    const style = window.getComputedStyle(el);
    if (style.display === 'none' || style.visibility === 'hidden' || style.opacity === '0') return false;
    const rect = el.getBoundingClientRect();
    return rect.width > 0 && rect.height > 0;
  }

  function extractText(root, excludeSelectors = []) {
    if (!root) return '';
    const clone = root.cloneNode(true);
    for (const sel of excludeSelectors) clone.querySelectorAll(sel).forEach((n) => n.remove());
    clone.querySelectorAll('script, style, .accesshide').forEach((n) => n.remove());
    clone.querySelectorAll('br').forEach((br) => br.replaceWith('\n'));
    const blockTags = new Set(['P', 'DIV', 'LI', 'TR', 'H1', 'H2', 'H3', 'H4', 'H5', 'H6', 'PRE', 'BLOCKQUOTE']);
    const walk = (node) => {
      let out = '';
      for (const child of node.childNodes) {
        if (child.nodeType === Node.TEXT_NODE) out += child.nodeValue;
        else if (child.nodeType === Node.ELEMENT_NODE) {
          const inner = walk(child);
          if (blockTags.has(child.tagName)) out += (out && !out.endsWith('\n') ? '\n' : '') + inner + '\n';
          else if (child.tagName === 'TD' || child.tagName === 'TH') out += inner + '\t';
          else out += inner;
        }
      }
      return out;
    };
    return walk(clone).replace(/\r\n/g, '\n').replace(/\n{3,}/g, '\n\n').trim();
  }

  function resolveUrl(rawUrl, doc) {
    try { return new URL(rawUrl, doc.baseURI || location.href).href; } catch (_) { return rawUrl; }
  }

  function extractImages(container, locationTag, doc, excludeEl = null) {
    if (!container) return [];
    const results = [];
    const seen = new Set();
    const addImg = (item) => {
      const k = `${item.location}|${item.src}`;
      if (!item.src || seen.has(k)) return;
      seen.add(k);
      results.push(item);
    };
    for (const img of container.querySelectorAll('img')) {
      if ((excludeEl && excludeEl.contains(img)) || !isVisible(img)) continue;
      const rawSrc = img.currentSrc || img.getAttribute('src') || '';
      if (rawSrc) addImg({ location: locationTag, src: resolveUrl(rawSrc, doc), alt: (img.getAttribute('alt') || '').trim() });
    }
    for (const svg of container.querySelectorAll('svg')) {
      if ((excludeEl && excludeEl.contains(svg)) || !isVisible(svg)) continue;
      const r = svg.getBoundingClientRect();
      if ((r.width <= 16 && r.height <= 16) || !svg.querySelector('path, rect, circle, ellipse, polygon, polyline, line, image')) continue;
      try {
        addImg({ location: locationTag, src: 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(new XMLSerializer().serializeToString(svg)), alt: (svg.getAttribute('aria-label') || '').trim() });
      } catch (_) {}
    }
    for (const el of [container, ...container.querySelectorAll('*')]) {
      if (excludeEl && excludeEl.contains(el)) continue;
      const bg = window.getComputedStyle(el).backgroundImage;
      if (!bg || bg === 'none') continue;
      const m = bg.match(/url\(["']?([^"')]+)["']?\)/i);
      if (m && m[1] && !m[1].startsWith('data:image/svg+xml,%3Csvg')) {
        addImg({ location: locationTag, src: resolveUrl(m[1], doc), alt: '' });
      }
    }
    return results;
  }

  function detectQuestionType(que) {
    const classes = [...que.classList].filter((c) => !STATE_CLASSES.has(c));
    if (classes.includes('truefalse')) return 'true_false';
    if (classes.includes('multichoice')) {
      return que.querySelector('.answer input[type="checkbox"]') ? 'multiple_select' : 'single_choice';
    }
    if (classes.some((c) => ['match', 'gapselect', 'multianswer'].includes(c)) || que.querySelector('.answer select')) return 'matching_or_dropdown';
    if (classes.some((c) => ['ddwtos', 'ddimageortext', 'ddmarker'].includes(c)) || que.querySelector('.draghome, .dropzone')) return 'drag_and_drop';
    if (classes.some((c) => ['shortanswer', 'numerical', 'essay'].includes(c)) || que.querySelector('.answer input[type="text"], .answer input[type="number"], .answer textarea')) return 'text_input';
    if (que.querySelector('.answer input[type="checkbox"]')) return 'multiple_select';
    if (que.querySelector('.answer input[type="radio"]')) return 'single_choice';
    return 'unknown';
  }

  function splitLabelAndText(row) {
    const numEl = row.querySelector('.answernumber');
    let label = numEl ? numEl.textContent.trim() : null;
    let text = extractText(row, numEl ? ['.answernumber'] : []);
    if (!label && text) {
      const m = text.match(/^([a-zA-Z0-9]+[.)])\s*\n([\s\S]+)$/);
      if (m) { label = m[1].trim(); text = m[2].trim(); }
    }
    return { label, text };
  }

  function parseChoicesAndSelected(que, qType, doc) {
    const choices = [];
    const currentSelected = [];
    const answerEl = que.querySelector('.content .answer') || que.querySelector('.answer');
    if (!answerEl) return { choices, currentSelected };

    if (qType === 'matching_or_dropdown') {
      const selects = answerEl.querySelectorAll('select');
      for (const select of selects) {
        const opts = [...select.options].map((o) => o.text.trim()).filter(Boolean);
        const selOpt = select.options[select.selectedIndex];
        if (selOpt && selOpt.value && selOpt.text.trim() && !/^choose/i.test(selOpt.text.trim())) {
          currentSelected.push(selOpt.text.trim());
        }
        const row = select.closest('tr');
        const promptCell = row ? row.querySelector('td.text, th, td:first-child') : null;
        const promptTxt = promptCell ? extractText(promptCell) : '';
        choices.push({ label: null, text: promptTxt ? `${promptTxt} -> [${opts.join(' | ')}]` : `[${opts.join(' | ')}]`, images: [] });
      }
      return { choices, currentSelected };
    }

    if (qType === 'text_input') {
      const inp = answerEl.querySelector('input[type="text"], input[type="number"], textarea');
      if (inp && inp.value.trim()) currentSelected.push(inp.value.trim());
      return { choices, currentSelected };
    }

    const rowNodes = answerEl.querySelectorAll(':scope > div');
    const items = rowNodes.length ? rowNodes : answerEl.querySelectorAll('label');
    for (const row of items) {
      const { label, text } = splitLabelAndText(row);
      const imgs = extractImages(row, 'choice', doc);
      const inp = row.querySelector('input[type="radio"], input[type="checkbox"]');
      if (inp && inp.checked) currentSelected.push(text || label || 'checked');
      if (text || imgs.length) choices.push({ label, text, images: imgs });
    }
    return { choices, currentSelected };
  }

  function detectExpectedQuestions(docs, collected) {
    let maxNav = 0;
    let navCount = 0;
    for (const doc of docs) {
      const btns = doc.querySelectorAll('#mod_quiz_navblock .qn_buttons .qnbutton, #mod_quiz_navblock a[data-quiz-page], #mod_quiz_navblock span.qnbutton');
      if (btns.length > navCount) navCount = btns.length;
      for (const b of btns) {
        const m = b.textContent.match(/\b(\d+)\b/);
        if (m) maxNav = Math.max(maxNav, parseInt(m[1], 10));
      }
      const counter = (doc.body?.innerText || '').match(/Question\s+\d+\s+of\s+(\d+)/i);
      if (counter) maxNav = Math.max(maxNav, parseInt(counter[1], 10));
    }
    let maxCollected = 0;
    for (const q of collected) {
      if (typeof q.questionNumber === 'number') maxCollected = Math.max(maxCollected, q.questionNumber);
    }
    const best = Math.max(maxNav, navCount, maxCollected);
    return best > 0 ? best : null;
  }

  const norm = (s) =>
    (s || '')
      .replace(/[\u2018\u2019]/g, "'")
      .replace(/[\u201c\u201d]/g, '"')
      .toLowerCase()
      .replace(/\s+/g, ' ')
      .trim();
  const normLabel = (s) => norm(s).replace(/[.):\s]+$/g, '');

  function hashSig(str) {
    let h1 = 0x811c9dc5;
    let h2 = 0x9e3779b9;
    for (let i = 0; i < str.length; i++) {
      const c = str.charCodeAt(i);
      h1 = Math.imul(h1 ^ c, 0x01000193) >>> 0;
      h2 = Math.imul(h2 ^ c, 0x85ebca6b) >>> 0;
    }
    return `${h1.toString(36)}_${h2.toString(36)}_${str.length}`;
  }

  function extractCurrentPageQuestions(state, includeSelected) {
    const docs = getAccessibleDocs();
    for (const doc of docs) {
      const host = doc.getElementById(HOST_ID);
      for (const que of doc.querySelectorAll('.que')) {
        if (host && host.contains(que)) continue;
        try {
          const noEl = que.querySelector('.info .no') || que.querySelector('.info .qno');
          const questionLabel = noEl ? noEl.textContent.trim() : null;
          const numMatch = questionLabel ? questionLabel.match(/(\d+)/) : null;
          const questionNumber = numMatch ? parseInt(numMatch[1], 10) : null;
          const questionType = detectQuestionType(que);
          const qTextEl = que.querySelector('.content .qtext') || que.querySelector('.qtext');
          const questionText = extractText(qTextEl);
          const { choices, currentSelected } = parseChoicesAndSelected(que, questionType, doc);

          const answerEl = que.querySelector('.content .answer') || que.querySelector('.answer');
          const qImgs = [
            ...extractImages(qTextEl, 'question', doc),
            ...extractImages(que.querySelector('.content .ablock'), 'question', doc, answerEl)
          ];
          const images = [];
          const imgSeen = new Set();
          for (const im of [...qImgs, ...choices.flatMap((c) => c.images)]) {
            const k = `${im.location}|${im.src}`;
            if (!imgSeen.has(k)) { imgSeen.add(k); images.push(im); }
          }

          const sig = hashSig(`${questionNumber ?? ''}|${norm(questionText)}|${choices.map((c) => norm(c.text)).join('||')}`);
          if (state.seenKeys.includes(sig)) {
            state.duplicatesSkipped += 1;
            continue;
          }
          state.seenKeys.push(sig);
          const record = { questionNumber, questionLabel, questionType, questionText, choices, images };
          if (includeSelected) record.currentSelected = currentSelected;
          state.questions.push(record);
        } catch (err) {
          state.notes.push(`Skipped malformed question on ${location.href}: ${err.message}`);
        }
      }
    }

    const expected = detectExpectedQuestions(docs, state.questions);
    if (expected != null) state.expectedQuestions = Math.max(state.expectedQuestions || 0, expected);
    const pageId = new URLSearchParams(location.search).get('page') ?? '0';
    if (!state.pagesVisited.includes(pageId)) state.pagesVisited.push(pageId);
    return docs;
  }

  // --- Answer Application (Never Submits) ---
  function matchTarget(targetStr, label, text) {
    const t = norm(targetStr);
    if (!t) return false;
    const nt = norm(text);
    const nl = normLabel(label);
    const tl = normLabel(targetStr);
    if (nt && t === nt) return true;
    if (nl && tl && tl === nl) return true;
    // Strip leading "a. " or "b) " from target if AI included it
    const stripped = t.replace(/^[a-z0-9]+[.)]\s+/i, '');
    if (nt && stripped && stripped === nt) return true;
    return false;
  }

  function applyAnswersOnCurrentPage(state, docs) {
    const map = state.answerMap || {};
    const textMap = state.answerTextMap || {};
    for (const doc of docs) {
      const host = doc.getElementById(HOST_ID);
      for (const que of doc.querySelectorAll('.que')) {
        if (host && host.contains(que)) continue;
        try {
          const noEl = que.querySelector('.info .no') || que.querySelector('.info .qno');
          const m = noEl ? noEl.textContent.match(/(\d+)/) : null;
          const qNum = m ? String(parseInt(m[1], 10)) : null;
          const qTextEl = que.querySelector('.content .qtext') || que.querySelector('.qtext');
          const qTextNorm = norm(extractText(qTextEl));
          const targets = (qTextNorm && textMap[qTextNorm]) || (qNum ? map[qNum] : null);
          if (!targets || !targets.length) continue;

          const qType = detectQuestionType(que);
          const answerEl = que.querySelector('.content .answer') || que.querySelector('.answer');
          if (!answerEl) continue;

          if (qType === 'text_input') {
            const inp = answerEl.querySelector('input[type="text"], input[type="number"], textarea');
            if (inp) {
              const want = String(targets[0]);
              if (inp.value.trim() === want.trim()) {
                state.applyStats.skippedCorrect += 1;
              } else {
                inp.value = want;
                inp.dispatchEvent(new Event('input', { bubbles: true }));
                inp.dispatchEvent(new Event('change', { bubbles: true }));
                state.applyStats.applied += 1;
              }
            }
            continue;
          }

          if (qType === 'matching_or_dropdown') {
            const selects = [...answerEl.querySelectorAll('select')];
            let changedAny = false;
            let matchedAny = false;
            selects.forEach((sel, idx) => {
              const want = targets[idx] ?? targets[0];
              if (!want) return;
              const opt = [...sel.options].find((o) => norm(o.text) === norm(want));
              if (opt) {
                matchedAny = true;
                if (sel.value !== opt.value) {
                  sel.value = opt.value;
                  sel.dispatchEvent(new Event('change', { bubbles: true }));
                  changedAny = true;
                }
              }
            });
            if (changedAny) state.applyStats.applied += 1;
            else if (matchedAny) state.applyStats.skippedCorrect += 1;
            else state.applyStats.unmatched.push(Number(qNum));
            continue;
          }

          const rowNodes = answerEl.querySelectorAll(':scope > div');
          const items = [...(rowNodes.length ? rowNodes : answerEl.querySelectorAll('label'))];
          const matchedInputs = [];
          const allInputs = [];

          for (const row of items) {
            const inp = row.querySelector('input[type="radio"], input[type="checkbox"]');
            if (!inp) continue;
            allInputs.push(inp);
            const { label, text } = splitLabelAndText(row);
            if (targets.some((t) => matchTarget(t, label, text))) {
              matchedInputs.push(inp);
            }
          }

          if (!matchedInputs.length) {
            state.applyStats.unmatched.push(Number(qNum));
            continue;
          }

          if (qType === 'multiple_select') {
            let changed = false;
            for (const inp of allInputs) {
              const shouldCheck = matchedInputs.includes(inp);
              if (Boolean(inp.checked) !== shouldCheck) {
                inp.click();
                if (Boolean(inp.checked) !== shouldCheck) {
                  inp.checked = shouldCheck;
                  inp.dispatchEvent(new Event('input', { bubbles: true }));
                  inp.dispatchEvent(new Event('change', { bubbles: true }));
                }
                changed = true;
              }
            }
            if (changed) state.applyStats.applied += 1;
            else state.applyStats.skippedCorrect += 1;
          } else {
            const targetInp = matchedInputs[0];
            if (targetInp.checked) {
              state.applyStats.skippedCorrect += 1;
            } else {
              targetInp.click();
              if (!targetInp.checked) {
                targetInp.checked = true;
                targetInp.dispatchEvent(new Event('input', { bubbles: true }));
                targetInp.dispatchEvent(new Event('change', { bubbles: true }));
              }
              state.applyStats.applied += 1;
            }
          }
        } catch (err) {
          state.notes.push(`Apply error on ${location.href}: ${err.message}`);
        }
      }
    }
  }

  // --- Safe Pagination (Never Submits) ---
  function isControlDisabled(el) {
    if (!el || el.disabled || el.getAttribute('aria-disabled') === 'true') return true;
    if (/\b(disabled|blocked|locked)\b/i.test(el.className || '')) return true;
    const href = el.getAttribute('href');
    if (el.tagName === 'A' && (!href || href.trim() === '#' || href.trim().toLowerCase().startsWith('javascript:'))) return true;
    return false;
  }

  function isSafeNavTarget(el) {
    if (!el || !isVisible(el) || isControlDisabled(el)) return false;
    if (el.tagName === 'INPUT' && (el.type || '').toLowerCase() === 'submit') return false;
    if (el.tagName === 'BUTTON' && (el.getAttribute('type') || 'submit').toLowerCase() === 'submit') return false;
    if (el.classList.contains('endtestlink') || (el.getAttribute('href') || '').includes('summary.php')) return false;
    const meta = [el.textContent, el.getAttribute('aria-label'), el.getAttribute('title'), el.id, el.getAttribute('name'), el.className].filter(Boolean).join(' ');
    return !BLOCKED_NAV_RE.test(meta);
  }

  function findFirstPageLink(docs) {
    const urlPage = parseInt(new URLSearchParams(location.search).get('page') || '0', 10);
    for (const doc of docs) {
      const thisPageBtn = doc.querySelector('#mod_quiz_navblock .qnbutton.thispage[data-quiz-page]');
      const currentPage = thisPageBtn ? parseInt(thisPageBtn.getAttribute('data-quiz-page'), 10) : urlPage;
      if (currentPage <= 0) return null;
      const p0 = doc.querySelector(
        '#mod_quiz_navblock a[data-quiz-page="0"], #mod_quiz_navblock a[href*="page=0"], #mod_quiz_navblock .qn_buttons a.qnbutton'
      );
      if (isSafeNavTarget(p0)) return p0;
    }
    return null;
  }

  function findNextSafeLink(docs) {
    const urlPage = parseInt(new URLSearchParams(location.search).get('page') || '0', 10);
    for (const doc of docs) {
      const thisPageBtn = doc.querySelector('#mod_quiz_navblock .qnbutton.thispage[data-quiz-page]');
      const currentPage = thisPageBtn ? parseInt(thisPageBtn.getAttribute('data-quiz-page'), 10) : urlPage;

      const exactNext = doc.querySelector(`#mod_quiz_navblock a[data-quiz-page="${currentPage + 1}"]`);
      if (isSafeNavTarget(exactNext)) return exactNext;

      const candidates = [...doc.querySelectorAll('#mod_quiz_navblock a[data-quiz-page], #mod_quiz_navblock a[href*="page="]')]
        .map((a) => {
          let p = parseInt(a.getAttribute('data-quiz-page') || '', 10);
          if (Number.isNaN(p)) {
            try { p = parseInt(new URL(a.href, doc.baseURI || location.href).searchParams.get('page') || '', 10); } catch (_) {}
          }
          return { el: a, p };
        })
        .filter(({ el, p }) => !Number.isNaN(p) && p > currentPage && isSafeNavTarget(el))
        .sort((a, b) => a.p - b.p);
      if (candidates.length) return candidates[0].el;

      const fallback = [...doc.querySelectorAll('a, button[type="button"]')].find((el) => {
        if (!isSafeNavTarget(el)) return false;
        return /^(next(\s+page)?|›|»)$/i.test((el.textContent || el.getAttribute('aria-label') || '').trim());
      });
      if (fallback) return fallback;

      const moodleNext = doc.querySelector('input.mod_quiz-next-nav[name="next"], button.mod_quiz-next-nav[name="next"]');
      if (moodleNext && isVisible(moodleNext) && !isControlDisabled(moodleNext)) {
        const label = (moodleNext.value || moodleNext.textContent || '').trim();
        if (/^next\b/i.test(label) && !BLOCKED_NAV_RE.test(label)) return moodleNext;
      }
    }
    return null;
  }

  function computeReport(state) {
    const numbered = state.questions.map((q) => q.questionNumber).filter((n) => typeof n === 'number' && !Number.isNaN(n));
    const presentSet = new Set(numbered);
    const expected = state.expectedQuestions || (numbered.length ? Math.max(...numbered) : state.questions.length);
    const missing = [];
    if (expected) {
      for (let i = 1; i <= expected; i++) if (!presentSet.has(i)) missing.push(i);
    }
    return {
      totalCollected: state.questions.length,
      expectedQuestions: expected || null,
      duplicatesSkipped: state.duplicatesSkipped,
      missingQuestionNumbers: missing,
      notes: state.notes
    };
  }

  function buildExportPayload(state) {
    const sorted = state.questions
      .map((q, idx) => ({ q, idx }))
      .sort((a, b) => {
        const an = typeof a.q.questionNumber === 'number' ? a.q.questionNumber : Number.MAX_SAFE_INTEGER;
        const bn = typeof b.q.questionNumber === 'number' ? b.q.questionNumber : Number.MAX_SAFE_INTEGER;
        return an !== bn ? an - bn : a.idx - b.idx;
      })
      .map(({ q }) => q);
    const titleEl = document.querySelector('h1, h2, .page-header-headings h1');
    return {
      exportedAt: new Date().toISOString(),
      sourceUrl: location.href,
      quizTitle: titleEl ? titleEl.textContent.trim() : document.title.trim(),
      report: computeReport(state),
      questions: sorted
    };
  }

  function parseAiAnswerJson(rawText, scanQuestions = []) {
    let cleaned = rawText.trim();
    const fence = cleaned.match(/```(?:json)?\s*([\s\S]*?)```/i);
    if (fence) cleaned = fence[1].trim();
    let parsed;
    try {
      parsed = JSON.parse(cleaned);
    } catch (_) {
      const ansIdx = cleaned.lastIndexOf('{"answers"');
      const start = ansIdx !== -1 ? ansIdx : cleaned.lastIndexOf('{');
      const end = cleaned.lastIndexOf('}');
      if (start !== -1 && end > start) {
        parsed = JSON.parse(cleaned.slice(start, end + 1));
      } else {
        throw new Error('Could not find valid JSON object.');
      }
    }
    const map = {};
    const textMap = {};
    const numToText = { ...loadLastScanMap() };
    for (const q of scanQuestions) {
      if (q.questionNumber != null && q.questionText) numToText[String(q.questionNumber)] = q.questionText;
    }
    const toArr = (v) => (Array.isArray(v) ? v.map(String) : v != null ? [String(v)] : []);
    const addEntry = (qNum, qText, vals) => {
      const arr = toArr(vals);
      if (!arr.length) return;
      if (qNum != null) {
        const k = String(qNum);
        map[k] = arr;
        const resolvedText = qText || numToText[k];
        if (resolvedText) textMap[norm(resolvedText)] = arr;
      } else if (qText) {
        textMap[norm(qText)] = arr;
      }
    };

    if (Array.isArray(parsed)) {
      for (const item of parsed) {
        if (item && (item.questionNumber != null || item.questionText)) {
          if (item.status && norm(item.status) === 'correct' && !item.selected && !item.answer && !item.answers) continue;
          const vals = item.selected ?? item.answers ?? item.answer;
          if (vals != null) addEntry(item.questionNumber, item.questionText, vals);
        }
      }
    } else if (parsed && typeof parsed === 'object') {
      const list = parsed.answers || parsed.changes || parsed.questions;
      if (Array.isArray(list)) {
        for (const item of list) {
          if (item && (item.questionNumber != null || item.questionText)) {
            if (item.status && norm(item.status) === 'correct' && !item.newAnswer && !item.corrected) continue;
            const vals = item.corrected ?? item.newAnswer ?? item.selected ?? item.answers ?? item.answer;
            if (vals != null) addEntry(item.questionNumber, item.questionText, vals);
          }
        }
      } else {
        for (const [k, v] of Object.entries(parsed)) {
          const m = k.match(/(\d+)/);
          if (m) addEntry(m[1], null, v);
        }
      }
    }
    return { map, textMap };
  }

  // --- Shadow DOM UI ---
  const host = document.createElement('div');
  host.id = HOST_ID;
  const shadow = host.attachShadow({ mode: 'open' });
  shadow.innerHTML = `
    <style>
      .panel {
        position: fixed; right: 14px; bottom: 14px; z-index: 2147483647;
        width: 340px; background: #16191f; color: #f1f3f5;
        border: 1px solid #343a46; border-radius: 10px;
        box-shadow: 0 10px 28px rgba(0,0,0,0.45);
        font: 12px/1.4 system-ui, -apple-system, sans-serif; padding: 12px;
      }
      .panel.minimized { width: auto; padding: 6px 10px; }
      .panel.minimized .body { display: none; }
      .panel.minimized .hdr { margin-bottom: 0; gap: 8px; }
      .hdr { display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px; }
      .hdr-actions { display: flex; align-items: center; gap: 4px; }
      .title { font-weight: 700; font-size: 13px; }
      .icon-btn { background: none; border: none; color: #adb5bd; cursor: pointer; font-size: 16px; line-height: 1; padding: 0 4px; }
      .icon-btn:hover { color: #fff; }
      .status { color: #8ce99a; font-weight: 600; margin-bottom: 4px; }
      .stats { color: #ced4da; margin-bottom: 8px; white-space: pre-line; font-size: 11px; }
      .warn { color: #ffd43b; }
      .row { display: flex; gap: 6px; flex-wrap: wrap; margin-bottom: 6px; }
      button.btn {
        flex: 1; min-width: 72px; padding: 6px 8px; border-radius: 6px;
        border: 1px solid #495057; background: #2b303a; color: #f8f9fa;
        cursor: pointer; font-weight: 600; font-size: 11px;
      }
      button.btn.primary { background: #228be6; border-color: #228be6; }
      button.btn.accent { background: #2f9e44; border-color: #2f9e44; }
      button.btn.verify { background: #ae3ec9; border-color: #ae3ec9; }
      button.btn:disabled { opacity: 0.45; cursor: not-allowed; }
      textarea {
        width: 100%; box-sizing: border-box; height: 74px; resize: vertical;
        background: #0f1116; color: #e9ecef; border: 1px solid #3b4252;
        border-radius: 6px; padding: 6px; font: 11px/1.35 ui-monospace, monospace;
        margin-bottom: 6px;
      }
    </style>
    <div class="panel" id="panelEl">
      <div class="hdr">
        <span class="title">Quiz AI Study & Apply</span>
        <div class="hdr-actions">
          <button class="icon-btn" id="minBtn" title="Minimize">−</button>
          <button class="icon-btn" id="closeBtn" title="Close">×</button>
        </div>
      </div>
      <div class="body">
        <div class="status" id="statusEl">Idle</div>
        <div class="stats" id="statsEl">Ready.</div>
        <div class="row">
          <button class="btn primary" id="scanBtn">Scan</button>
          <button class="btn primary" id="hideScanBtn">Hide & Scan</button>
          <button class="btn" id="pauseBtn" disabled>Pause</button>
          <button class="btn" id="stopBtn" disabled>Stop</button>
        </div>
        <div class="row">
          <button class="btn" id="dlBtn" disabled>Download</button>
          <button class="btn" id="copyBtn" disabled>Copy JSON</button>
          <button class="btn" id="copyAiBtn" disabled>Copy for AI</button>
        </div>
        <div class="row">
          <button class="btn verify" id="verifyBtn">Verify Mode</button>
          <button class="btn accent" id="applyBtn">Apply Answers</button>
          <button class="btn" id="autoHideBtn">Auto-Hide: OFF</button>
          <button class="btn" id="copyDbgBtn">Copy Debug</button>
        </div>
        <textarea id="pasteBox" placeholder="Paste AI JSON answers here (supports large 50-60+ question JSONs)..."></textarea>
      </div>
    </div>
  `;
  document.body.appendChild(host);

  const panelEl = shadow.getElementById('panelEl');
  const minBtn = shadow.getElementById('minBtn');
  const statusEl = shadow.getElementById('statusEl');
  const statsEl = shadow.getElementById('statsEl');
  const scanBtn = shadow.getElementById('scanBtn');
  const hideScanBtn = shadow.getElementById('hideScanBtn');
  const pauseBtn = shadow.getElementById('pauseBtn');
  const stopBtn = shadow.getElementById('stopBtn');
  const dlBtn = shadow.getElementById('dlBtn');
  const copyBtn = shadow.getElementById('copyBtn');
  const copyAiBtn = shadow.getElementById('copyAiBtn');
  const verifyBtn = shadow.getElementById('verifyBtn');
  const applyBtn = shadow.getElementById('applyBtn');
  const autoHideBtn = shadow.getElementById('autoHideBtn');
  const copyDbgBtn = shadow.getElementById('copyDbgBtn');
  const pasteBox = shadow.getElementById('pasteBox');
  const closeBtn = shadow.getElementById('closeBtn');

  async function copyToClipboard(text, btn, okLabel = 'Copied!') {
    let ok = false;
    try { await navigator.clipboard.writeText(text); ok = true; } catch (_) {
      const ta = document.createElement('textarea');
      ta.value = text; ta.style.position = 'fixed'; ta.style.opacity = '0';
      shadow.appendChild(ta); ta.select();
      try { ok = document.execCommand('copy'); } catch (__) {}
      ta.remove();
    }
    if (ok && btn) {
      const prev = btn.textContent;
      btn.textContent = okLabel;
      setTimeout(() => { btn.textContent = prev; }, 1600);
    }
  }

  function renderUI(state, label) {
    const rep = computeReport(state);
    const active = state.mode !== 'idle';
    const paused = active && state.paused;
    statusEl.textContent = label || (paused ? `Paused (${state.mode})` : active ? `Running (${state.mode})...` : state.completed ? 'Completed' : 'Idle');
    const expStr = rep.expectedQuestions != null ? ` / ${rep.expectedQuestions}` : '';
    const missStr = rep.missingQuestionNumbers.length ? `Missing: ${rep.missingQuestionNumbers.join(', ')}` : 'Missing: none';
    const applyStr = (state.applyStats.applied || state.applyStats.skippedCorrect || state.applyStats.unmatched.length)
      ? `\nApplied: ${state.applyStats.applied} | Already OK: ${state.applyStats.skippedCorrect}` +
        (state.applyStats.unmatched.length ? ` | Unmatched Qs: ${state.applyStats.unmatched.join(', ')}` : '')
      : '';
    const lastDbg = state.debugLogs && state.debugLogs.length ? `\nLog: ${state.debugLogs[state.debugLogs.length - 1]}` : '';
    statsEl.textContent = `Collected: ${rep.totalCollected}${expStr} | Dupes: ${rep.duplicatesSkipped}\n${missStr}${applyStr}${lastDbg}`;
    statsEl.classList.toggle('warn', rep.missingQuestionNumbers.length > 0 || state.applyStats.unmatched.length > 0);
    scanBtn.disabled = active;
    hideScanBtn.disabled = active;
    verifyBtn.disabled = active;
    applyBtn.disabled = active;
    pauseBtn.disabled = !active;
    pauseBtn.textContent = paused ? 'Resume' : 'Pause';
    stopBtn.disabled = !active;
    dlBtn.disabled = state.questions.length === 0;
    copyBtn.disabled = state.questions.length === 0;
    copyAiBtn.disabled = state.questions.length === 0;
  }

  function buildAiPrompt(payload, isVerify) {
    if (isVerify) {
      return (
        'You are verifying my currently selected answers on a Palo Alto Networks quiz.\n' +
        '1. Re-read every question, all choices, and `currentSelected`.\n' +
        '2. Double-check every single answer carefully.\n' +
        '3. Output ONLY valid JSON containing ONLY the questions that need to be changed (omit ones already correct) in this exact format:\n' +
        '{"answers":[{"questionNumber":1,"selected":["exact choice text"]}]}\n\n' +
        JSON.stringify(payload, null, 2)
      );
    }
    return (
      'You are answering a Palo Alto Networks study quiz. Double-check every single question carefully before answering.\n' +
      'Output ONLY valid JSON (no markdown explanation outside JSON) in this exact format:\n' +
      '{"answers":[{"questionNumber":1,"selected":["exact choice text"]}]}\n' +
      '(For multiple_select, include all correct choice texts in "selected".)\n\n' +
      JSON.stringify(payload, null, 2)
    );
  }

  function finishRun(state, note) {
    const prevMode = state.mode;
    if (note && !state.notes.includes(note)) state.notes.push(note);
    state.mode = 'idle';
    state.paused = false;
    state.completed = true;
    saveState(state);
    renderUI(state, 'Completed');
    if (prevMode === 'verify' && state.questions.length > 0) {
      copyToClipboard(buildAiPrompt(buildExportPayload(state), true), verifyBtn, 'Verify Copied!');
    }
  }

  function getTargetPageNumber(targetEl) {
    if (!targetEl) return null;
    const attr = targetEl.getAttribute('data-quiz-page');
    if (attr != null && attr !== '') {
      const n = parseInt(attr, 10);
      if (!Number.isNaN(n)) return n;
    }
    if (targetEl.href) {
      try {
        const p = parseInt(new URL(targetEl.href, location.href).searchParams.get('page') || '', 10);
        if (!Number.isNaN(p)) return p;
      } catch (_) {}
    }
    const cur = parseInt(new URLSearchParams(location.search).get('page') || '0', 10);
    return Number.isNaN(cur) ? 1 : cur + 1;
  }

  async function saveApplyForm(docs, targetPage, state) {
    for (const doc of docs) {
      const form = doc.querySelector('#responseform');
      if (!form) continue;
      const fd = new FormData(form);
      // Never trigger quiz finish/submit; only save current page answers and move to targetPage.
      fd.delete('finishattempt');
      fd.delete('next');
      if (targetPage != null) {
        fd.set('nextpage', String(targetPage));
      }
      const moodleNext = doc.querySelector('input.mod_quiz-next-nav[name="next"], button.mod_quiz-next-nav[name="next"]');
      if (moodleNext && targetPage != null) {
        const label = (moodleNext.value || moodleNext.textContent || '').trim();
        if (/^next\b/i.test(label) && !BLOCKED_NAV_RE.test(label)) {
          fd.set('next', label);
        }
      }
      const action = form.getAttribute('action') || location.href;
      const method = (form.getAttribute('method') || 'POST').toUpperCase();
      addDebug(state, `POST ${action} (nextpage=${targetPage}, next=${fd.get('next') || 'none'})`);
      const resp = await fetch(action, {
        method,
        body: fd,
        credentials: 'same-origin'
      });
      return resp;
    }
    addDebug(state, 'WARN: #responseform not found on page');
    return null;
  }

  function swapPageDom(nextDoc, nextUrl, state) {
    const nextMain = nextDoc.querySelector('#region-main, [role="main"], #page-content');
    const curMain = document.querySelector('#region-main, [role="main"], #page-content');
    if (!nextMain || !curMain) {
      addDebug(state, `ERR: swapPageDom missing container (nextMain=${Boolean(nextMain)}, curMain=${Boolean(curMain)})`);
      return false;
    }
    if (nextUrl && nextUrl !== location.href) {
      history.pushState({}, '', nextUrl);
    }
    if (nextDoc.title) document.title = nextDoc.title;
    curMain.replaceWith(document.importNode(nextMain, true));
    const nextNav = nextDoc.querySelector('#mod_quiz_navblock, .block_quiz_navblock');
    const curNav = document.querySelector('#mod_quiz_navblock, .block_quiz_navblock');
    if (nextNav && curNav) {
      curNav.replaceWith(document.importNode(nextNav, true));
    }
    return true;
  }

  function fallbackNativeNavigate(targetEl, opts, state) {
    if (opts.saveForm) {
      const form = document.querySelector('#responseform');
      if (form) {
        const targetPage = targetEl ? getTargetPageNumber(targetEl) : parseInt(new URLSearchParams(location.search).get('page') || '0', 10);
        let np = form.querySelector('input[name="nextpage"]');
        if (!np) {
          np = document.createElement('input');
          np.type = 'hidden';
          np.name = 'nextpage';
          form.appendChild(np);
        }
        np.value = String(targetPage);
        addDebug(state, `Fallback native form.submit() -> nextpage=${targetPage}`);
        saveState(state);
        form.submit();
        return true;
      }
    }
    if (targetEl) {
      addDebug(state, `Fallback native targetEl.click()`);
      saveState(state);
      targetEl.click();
      return true;
    }
    return false;
  }

  async function navigateWithoutFlash(targetEl, opts = {}) {
    if (stopRequested) return;
    const cur = loadState();
    if (cur.mode === 'idle' || cur.paused) return;

    try {
      let resp = null;
      let targetPage = null;
      if (opts.saveForm) {
        targetPage = targetEl ? getTargetPageNumber(targetEl) : parseInt(new URLSearchParams(location.search).get('page') || '0', 10);
        resp = await saveApplyForm(opts.docs || getAccessibleDocs(), targetPage, cur);
        if (resp && resp.ok && targetEl && targetEl.tagName === 'A' && targetEl.href && !opts.finishAfterSave) {
          const landedPage = parseInt(new URL(resp.url, location.href).searchParams.get('page') || '0', 10);
          if (landedPage !== targetPage) {
            addDebug(cur, `POST saved (landed page=${landedPage}), following GET ${targetEl.href}`);
            resp = await fetch(targetEl.href, { credentials: 'same-origin' });
          }
        }
      }

      if (!resp) {
        if (!targetEl) {
          finishRun(cur, 'Navigation stopped: no form or next link found.');
          return;
        }
        if (targetEl.tagName === 'A' && targetEl.href) {
          addDebug(cur, `GET ${targetEl.href}`);
          resp = await fetch(targetEl.href, { credentials: 'same-origin' });
        } else {
          const form = targetEl.closest('form');
          if (!form) { fallbackNativeNavigate(targetEl, opts, cur); return; }
          const fd = new FormData(form);
          if (targetEl.name) fd.set(targetEl.name, targetEl.value || 'Next page');
          const action = form.getAttribute('action') || location.href;
          addDebug(cur, `POST ${action} via ${targetEl.name || 'button'}`);
          resp = await fetch(action, {
            method: (form.getAttribute('method') || 'POST').toUpperCase(),
            body: fd,
            credentials: 'same-origin'
          });
        }
      }

      addDebug(cur, `Response status=${resp ? resp.status : 'null'} url=${resp ? resp.url : 'none'}`);
      if (!resp || !resp.ok) {
        saveState(cur);
        if (!fallbackNativeNavigate(targetEl, opts, cur)) {
          finishRun(cur, `Navigation failed (HTTP ${resp ? resp.status : 'unknown'}).`);
        }
        return;
      }

      const html = await resp.text();
      const nextDoc = new DOMParser().parseFromString(html, 'text/html');

      if (stopRequested) return;
      const latest = loadState();
      if (latest.mode === 'idle' || latest.paused) return;
      latest.debugLogs = cur.debugLogs;

      if (!swapPageDom(nextDoc, resp.url, latest)) {
        saveState(latest);
        if (!fallbackNativeNavigate(targetEl, opts, latest)) {
          finishRun(latest, 'DOM swap failed and no fallback navigation available.');
        }
        return;
      }

      saveState(latest);

      if (opts.finishAfterSave) {
        const rep = computeReport(latest);
        finishRun(latest, rep.missingQuestionNumbers.length ? 'No further safe pagination links; remaining questions may be locked.' : null);
        return;
      }

      runStep();
    } catch (err) {
      addDebug(cur, `ERR navigateWithoutFlash: ${err && err.message ? err.message : String(err)}`);
      saveState(cur);
      if (!stopRequested && !fallbackNativeNavigate(targetEl, opts, cur)) {
        finishRun(cur, `Navigation error: ${err && err.message ? err.message : String(err)}`);
      }
    }
  }

  function runStep() {
    if (stopRequested) return;
    const state = loadState();
    if (state.mode === 'idle' || state.paused) return;

    const curPage = new URLSearchParams(location.search).get('page') ?? '0';
    addDebug(state, `runStep mode=${state.mode} page=${curPage}`);
    renderUI(state);
    const docs = extractCurrentPageQuestions(state, state.mode === 'verify');
    if (state.mode === 'apply') {
      const before = `${state.applyStats.applied}/${state.applyStats.skippedCorrect}/${state.applyStats.unmatched.length}`;
      applyAnswersOnCurrentPage(state, docs);
      const after = `${state.applyStats.applied}/${state.applyStats.skippedCorrect}/${state.applyStats.unmatched.length}`;
      addDebug(state, `apply page=${curPage} stats(A/OK/U): ${before} -> ${after}`);
    }

    if (state.mode === 'scan' || state.mode === 'verify') {
      saveLastScanMap(state.questions);
    }

    if (!saveState(state)) {
      finishRun(state, 'Storage limit reached while saving.');
      return;
    }
    renderUI(state);

    if (state.pagesVisited.length >= MAX_PAGES) {
      finishRun(state, `Reached safety page cap (${MAX_PAGES}).`);
      return;
    }

    const nextLink = findNextSafeLink(docs);
    if (!nextLink) {
      if (state.mode === 'apply') {
        // Save the final page's answers to Moodle's server without finishing the attempt.
        navTimer = setTimeout(() => {
          navigateWithoutFlash(null, { saveForm: true, docs, finishAfterSave: true });
        }, NAV_DELAY_MS);
        return;
      }
      const rep = computeReport(state);
      finishRun(state, rep.missingQuestionNumbers.length ? 'No further safe pagination links; remaining questions may be locked.' : null);
      return;
    }

    navTimer = setTimeout(() => {
      navigateWithoutFlash(nextLink, { saveForm: state.mode === 'apply', docs });
    }, NAV_DELAY_MS);
  }

  function startMode(mode, extra = {}) {
    stopRequested = false;
    const s = { ...defaultState(), mode, paused: false, ...extra };
    saveState(s);
    const firstLink = findFirstPageLink(getAccessibleDocs());
    if (firstLink) {
      renderUI(s, `Jumping to page 1 (${mode})...`);
      navTimer = setTimeout(() => { navigateWithoutFlash(firstLink); }, 200);
      return;
    }
    runStep();
  }

  scanBtn.addEventListener('click', () => startMode('scan'));

  hideScanBtn.addEventListener('click', () => {
    setAutoHide(true);
    startMode('scan');
  });

  verifyBtn.addEventListener('click', () => startMode('verify'));

  applyBtn.addEventListener('click', () => {
    let parsed;
    try {
      const currentState = loadState();
      parsed = parseAiAnswerJson(pasteBox.value, currentState.questions);
      if (!Object.keys(parsed.map).length && !Object.keys(parsed.textMap).length) {
        throw new Error('No question answers found in JSON.');
      }
    } catch (err) {
      statusEl.textContent = `Invalid JSON: ${err.message}`;
      return;
    }
    startMode('apply', { answerMap: parsed.map, answerTextMap: parsed.textMap });
  });

  pauseBtn.addEventListener('click', () => {
    const s = loadState();
    if (s.mode === 'idle') return;
    if (!s.paused) {
      stopRequested = true;
      if (navTimer) clearTimeout(navTimer);
      s.paused = true;
      saveState(s);
      renderUI(s);
    } else {
      stopRequested = false;
      s.paused = false;
      saveState(s);
      renderUI(s);
      runStep();
    }
  });

  stopBtn.addEventListener('click', () => {
    stopRequested = true;
    if (navTimer) clearTimeout(navTimer);
    const s = loadState();
    s.mode = 'idle';
    s.paused = false;
    saveState(s);
    renderUI(s, 'Stopped');
  });

  dlBtn.addEventListener('click', () => {
    const json = JSON.stringify(buildExportPayload(loadState()), null, 2);
    const url = URL.createObjectURL(new Blob([json], { type: 'application/json' }));
    const a = document.createElement('a');
    a.href = url;
    a.download = `paloalto-quiz-${new Date().toISOString().slice(0, 10)}.json`;
    shadow.appendChild(a); a.click(); a.remove();
    URL.revokeObjectURL(url);
  });

  copyBtn.addEventListener('click', () => {
    const json = JSON.stringify(buildExportPayload(loadState()), null, 2);
    copyToClipboard(json, copyBtn, 'Copied!');
  });

  copyAiBtn.addEventListener('click', () => {
    const payload = buildExportPayload(loadState());
    copyToClipboard(buildAiPrompt(payload, false), copyAiBtn, 'Copied AI Prompt!');
  });

  copyDbgBtn.addEventListener('click', () => {
    const s = loadState();
    const dbg = [
      `url=${location.href}`,
      `mode=${s.mode} paused=${s.paused} completed=${s.completed}`,
      `questions=${s.questions.length} pagesVisited=${JSON.stringify(s.pagesVisited)}`,
      `applyStats=${JSON.stringify(s.applyStats)}`,
      `notes=${JSON.stringify(s.notes)}`,
      '--- logs ---',
      ...(s.debugLogs || [])
    ].join('\n');
    copyToClipboard(dbg, copyDbgBtn, 'Debug Copied!');
  });

  const MIN_KEY = 'pa_quiz_ai_minimized';
  const AUTO_HIDE_KEY = 'pa_quiz_ai_autohide';
  let autoHide = false;
  let capsTimer = null;

  function setMinimized(flag) {
    panelEl.classList.toggle('minimized', flag);
    minBtn.textContent = flag ? '+' : '−';
    minBtn.title = flag ? 'Expand' : 'Minimize';
    try {
      sessionStorage.setItem(MIN_KEY, flag ? '1' : '0');
    } catch (_) {}
  }

  function setAutoHide(flag) {
    autoHide = Boolean(flag);
    autoHideBtn.textContent = autoHide ? 'Auto-Hide: ON' : 'Auto-Hide: OFF';
    host.style.display = autoHide ? 'none' : 'block';
    try {
      sessionStorage.setItem(AUTO_HIDE_KEY, autoHide ? '1' : '0');
    } catch (_) {}
  }

  try {
    if (sessionStorage.getItem(MIN_KEY) === '1') setMinimized(true);
    if (sessionStorage.getItem(AUTO_HIDE_KEY) === '1') setAutoHide(true);
  } catch (_) {}

  minBtn.addEventListener('click', () => {
    setMinimized(!panelEl.classList.contains('minimized'));
  });

  autoHideBtn.addEventListener('click', () => {
    setAutoHide(!autoHide);
  });

  window.addEventListener('keydown', (e) => {
    if (!autoHide) return;
    if (e.code === 'CapsLock' && !e.repeat && !capsTimer) {
      capsTimer = setTimeout(() => {
        capsTimer = null;
        if (autoHide) host.style.display = 'block';
      }, 500);
    }
  }, true);

  window.addEventListener('keyup', (e) => {
    if (e.code !== 'CapsLock') return;
    if (capsTimer) { clearTimeout(capsTimer); capsTimer = null; }
    if (autoHide) host.style.display = 'none';
  }, true);

  window.addEventListener('blur', () => {
    if (capsTimer) { clearTimeout(capsTimer); capsTimer = null; }
    if (autoHide) host.style.display = 'none';
  });

  closeBtn.addEventListener('click', () => {
    stopRequested = true;
    if (navTimer) clearTimeout(navTimer);
    if (capsTimer) { clearTimeout(capsTimer); capsTimer = null; }
    try {
      sessionStorage.removeItem(MIN_KEY);
      sessionStorage.removeItem(AUTO_HIDE_KEY);
    } catch (_) {}
    clearState();
    host.remove();
  });

  const initial = loadState();
  renderUI(initial);
  if (initial.mode !== 'idle' && !initial.paused) runStep();
})();
