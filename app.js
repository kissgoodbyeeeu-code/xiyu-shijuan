(() => {
'use strict';
const L = 'ABCDEFG', CN = '一二三四五六七八九十', LV = ['A1', 'A2', 'B1', 'B2'], PER = 18;
const $ = s => document.querySelector(s);
const app = $('#app');
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const strip = s => String(s ?? '').replace(/<br\s*\/?>/g, '\n').replace(/<[^>]+>/g, '');
const norm = s => (s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[.,;!¡?¿]/g, '').trim();
/* 填空比对：大小写/标点/空格不计；重音要对，只错重音得一半 */
const fnorm = s => (s || '').normalize('NFC').toLowerCase().replace(/[.,;:!¡?¿«»"“”()]/g, ' ').replace(/[’']/g, "'").replace(/\s+/g, ' ').trim();
function fcmp(a, w, first) {
  const x = fnorm(a), y = fnorm(w); if (!x) return 0;
  const ok = v => v === y || (first && y[0] + v === y);
  if (ok(x)) return 1;
  const dx = norm(x).replace(/\s+/g, ' '), dy = norm(y).replace(/\s+/g, ' ');
  return dx === dy || (first && dy[0] + dx === dy) ? .5 : 0;
}
const choice = t => ['mc', 'cloze', 'reading', 'seven'].includes(t);

/* ---------- storage ---------- */
const DB = 'sx1';
let S; try { S = JSON.parse(localStorage.getItem(DB)) || {}; } catch { S = {}; }
S.rec ??= {}; S.wrong ??= {}; S.words ??= {}; S.set ??= {}; S.set.model ??= 'deepseek-flash'; S.lv ??= 'A2';
let onSaved = null;
const save = () => { try { localStorage.setItem(DB, JSON.stringify(S)); } catch { toast('存储空间不足，部分数据没保存'); } onSaved?.(); };
let saveT; const saveSoon = () => { clearTimeout(saveT); saveT = setTimeout(save, 400); };
const imgKey = (pid, l) => `img:${pid}:${l}`;
const getImg = (pid, l) => { try { return localStorage.getItem(imgKey(pid, l)); } catch { return null; } };
function toast(t) { document.querySelectorAll('.toast').forEach(x => x.remove()); const d = document.createElement('div'); d.className = 'toast'; d.textContent = t; document.body.appendChild(d); setTimeout(() => d.classList.add('out'), 2400); setTimeout(() => d.remove(), 2800); }

/* ---------- local key-value store (updates + downloaded audio) ---------- */
const KV = (() => {
  let dbp;
  const open = () => dbp ??= new Promise((ok, no) => { const r = indexedDB.open('sxkv', 1); r.onupgradeneeded = () => { r.result.createObjectStore('up'); r.result.createObjectStore('aud'); }; r.onsuccess = () => ok(r.result); r.onerror = () => no(r.error); });
  const tx = async (st, mode, f) => { const db = await open(); return new Promise((ok, no) => { const t = db.transaction(st, mode), req = f(t.objectStore(st)); t.oncomplete = () => ok(req?.result); t.onerror = () => no(t.error); }); };
  return { get: (st, k) => tx(st, 'readonly', s => s.get(k)), put: (st, k, v) => tx(st, 'readwrite', s => s.put(v, k)), del: (st, k) => tx(st, 'readwrite', s => s.delete(k)), keys: st => tx(st, 'readonly', s => s.getAllKeys()) };
})();
/* hot update: files changed since this build are kept in IndexedDB and win over the built-in copies */
const BOOT = window.__BOOT || { v: 0, over: null };
async function getFile(path) {
  const o = BOOT.over;
  if (o && o.files && path in o.files) { try { const t = await KV.get('up', path); if (t != null) return t; } catch {} }
  const r = await fetch(path); if (!r.ok) throw new Error(path + ' ' + r.status); return r.text();
}

/* ---------- papers ---------- */
let INDEX = null; const PC = {};
const getIndex = async () => INDEX ??= JSON.parse(await getFile('papers/index.json'));
const getPaper = async id => PC[id] ??= JSON.parse(await getFile(`papers/${id}.json`));
/* papers v2 shuffled the options; remap answers saved under the old order */
function migRec(P, R) {
  if (P.ver !== 2 || R.v === 2) return false;
  const remap = (k, perm) => { const a = R.ans?.[k]; if (typeof a === 'number') R.ans[k] = perm.indexOf(a); if (R.ex) delete R.ex[k]; };
  P.sections.forEach((s, si) => {
    if (s.type === 'mc' || s.type === 'cloze') s.items.forEach((q, i) => q.p && remap(`${si}-${i}`, q.p));
    if (s.type === 'reading') s.passages.forEach((p, pi) => p.items.forEach((q, i) => q.p && remap(`${si}-${pi}-${i}`, q.p)));
    if (s.type === 'seven' && s.p) s.items.forEach((_, i) => remap(`${si}-${i}`, s.p));
  });
  R.v = 2; return true;
}
async function migrateAll() {
  let ch = false;
  for (const [id, r] of Object.entries(S.rec)) { if (r.v === 2) continue; try { if (migRec(await getPaper(id), r)) ch = true; } catch {} }
  if (ch) save();
  return ch;
}
function index(P) {
  const K = [], KM = {}; let n = 0;
  P.sections.forEach((s, si) => {
    const add = (k, q, x = {}) => { const o = { k, si, s, q, num: ++n, ...x }; K.push(o); KM[k] = o; };
    if (s.type === 'mc' || s.type === 'cloze') s.items.forEach((q, i) => add(`${si}-${i}`, q));
    if (s.type === 'reading') s.passages.forEach((p, pi) => p.items.forEach((q, i) => add(`${si}-${pi}-${i}`, q, { pi })));
    if (s.type === 'seven') s.items.forEach((q, i) => add(`${si}-${i}`, { ...q, o: s.options }));
    if (s.type === 'vocab') s.words.forEach((w, i) => add(`${si}-${i}`, { w }));
    if (s.type === 'wordbank' || s.type === 'qa') s.items.forEach((q, i) => add(`${si}-${i}`, q));
    if (s.type === 'essay') s.num = ++n;
  });
  return { K, KM };
}
const rightTxt = o => choice(o.s.type) ? L[o.q.a] : o.s.type === 'vocab' ? o.q.w : [].concat(o.q.a)[0];
const yourTxt = (o, r) => { const a = r.ans?.[o.k]; if (a == null || a === '') return '未作答'; return choice(o.s.type) ? L[a] : a; };
const blankText = (s, si, numOf, cur) => strip(s.text.join('\n')).replace(/\{(\d+)\}/g, (_, d) => { const n = numOf(`${si}-${d}`); return `${si}-${d}` === cur ? `【${n}】` : `(${n})`; });
function qText(P, KM, o, r) {
  const s = o.s, t = s.type, num = k => KM[k]?.num;
  const x = { id: o.k, num: o.num, section: s.title, correct: rightTxt(o), student: yourTxt(o, r) };
  if (choice(t)) x.options = o.q.o.map((v, i) => L[i] + '. ' + strip(v));
  if (t === 'mc' || t === 'reading' || t === 'wordbank' || t === 'qa') x.question = strip(o.q.s);
  if (t === 'cloze' || t === 'seven' || t === 'vocab') x.context = blankText(s, o.si, num, o.k);
  if (t === 'reading') x.passage = strip(s.passages[o.pi].body.join('\n'));
  if (t === 'vocab') x.firstLetter = o.q.w[0];
  if (t === 'wordbank') x.bank = s.bank;
  if (t === 'qa') x.passage = strip(s.body.join('\n'));
  return x;
}
function qShort(o) {
  const s = o.s, t = s.type;
  if (t === 'mc' || t === 'reading') return (o.q.s || '').replace('___', '<span class="ul"></span>') + '<br><small>' + o.q.o.map((v, i) => `${L[i]}. ${v}`).join('　') + '</small>';
  if (t === 'cloze') return `完形第 ${o.num} 空：` + o.q.o.map((v, i) => `${L[i]}. ${v}`).join('　');
  if (t === 'seven') return `七选五第 ${o.num} 空`;
  if (t === 'vocab') return `词汇运用：首字母 ${esc(o.q.w[0])}`;
  return esc(o.q.s).replace('___', '<span class="ul"></span>');
}

/* ---------- AI ---------- */
async function ai(messages) {
  if (!S.set.key) throw new Error('请先在「设置」里填写 DeepSeek API key');
  const send = extra => fetch('https://api.deepseek.com/chat/completions', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', Authorization: 'Bearer ' + S.set.key },
    body: JSON.stringify({ model: S.set.model || 'deepseek-flash', messages, temperature: 0.3, stream: false, response_format: { type: 'json_object' }, ...extra })
  });
  let r = await send({ thinking: { type: 'disabled' } });
  if (r.status === 400) r = await send({});
  if (!r.ok) { let m = ''; try { m = (await r.json()).error?.message || ''; } catch {} throw new Error(`DeepSeek 请求失败（${r.status}）${m ? '：' + m : ''}`); }
  const j = await r.json(); const c = j.choices?.[0]?.message?.content || '';
  try { return JSON.parse(c); } catch { const m = c.match(/\{[\s\S]*\}/); if (m) return JSON.parse(m[0]); throw new Error('AI 返回的格式不对，请再试一次'); }
}

/* ---------- router ---------- */
let P = null, R = null, K = [], KM = {}, uz = 1, tick = null, t0 = 0, ft = 0, fi = 0, xf = 'bad', xk = null, aiBusy = false, armed = false;
window.addEventListener('hashchange', route);
let booted = false;
/* page transitions: the old page is pinned in place until the new one is ready, then they cross over */
const TABV = { home: 0, learn: 1, teach: 2, vocab: 3, ck: 4, settings: 5 };
const vDepth = v => v in TABV ? 0 : ['paper', 'study', 'vlist', 'ckb', 'ckp', 'ckc', 'unit', 'wu', 'vt', 'tprac', 'trev'].includes(v) ? 2 : 1;
let lastHash = null, navSt = [], navMO = null; const navY = {}; history.scrollRestoration = 'manual';
function navDir(prev, cur) {
  const v = h => h.slice(1).split('/')[0], a = prev && v(prev), b = v(cur);
  if (!prev) { navSt = [cur]; return 'boot'; }
  if (b in TABV) { navSt = [cur]; return a in TABV ? (TABV[b] > TABV[a] ? 'tabr' : 'tabl') : 'back'; }
  if (navSt[navSt.length - 2] === cur) { navSt.pop(); return 'back'; }
  const back = vDepth(b) < vDepth(a); if (back) navSt.length = Math.max(1, navSt.length - 1); navSt.push(cur);
  return back ? 'back' : b === 'paper' ? 'zoom' : 'fwd';
}
function pinOld(el) {
  if (!el || el.dataset.pin) return; const r = el.getBoundingClientRect(), hd = el.querySelector(':scope>.top'), h0 = hd?.getBoundingClientRect().top;
  Object.assign(el.style, { position: 'fixed', top: r.top + 'px', left: r.left + 'px', width: r.width + 'px', margin: 0 }); el.dataset.pin = 1;
  if (hd) { const d = h0 - hd.getBoundingClientRect().top; if (d) { hd.style.position = 'relative'; hd.style.top = d + 'px'; } }
}
function enterView(old, dir, gv) {
  const nw = app.firstElementChild; applyAp(); if (!nw || nw === old) return;
  const flat = document.body.matches('.inchat,.inpaper') || !nw.classList.contains('view');
  if (dir !== 'fwd' && dir !== 'back' && dir !== 'zoom') { if (dir !== 'boot') nw.classList.add('quick'); } else nw.classList.add('nost');
  if (dir === 'boot') return;
  if (old && old.classList.contains('view') && !old.classList.contains('paperload')) { document.querySelectorAll('.ghost').forEach(x => x.remove()); const g = document.createElement('div'); g.className = 'ghost out-' + dir; g.style.cssText = gv; g.appendChild(old); app.after(g); setTimeout(() => g.remove(), 240); }
  const c = 'go-' + (flat ? 'fade' : dir); nw.classList.add('go', c); const end = e => { if (e.target !== nw) return; nw.classList.remove('go', c); nw.removeEventListener('animationend', end); }; nw.addEventListener('animationend', end); setTimeout(() => nw.classList.remove('go', c), 700);
}
async function route() {
  const [v, arg] = (location.hash.slice(1) || 'home').split('/'), hash = location.hash || '#home', same = hash === lastHash, dir = same ? '' : navDir(lastHash, hash), old = app.firstElementChild; if (!same && lastHash) navY[lastHash] = scrollY; lastHash = hash;
  apHome = v === 'home';
  const cs = getComputedStyle(document.documentElement), gv = `--glass:${cs.getPropertyValue('--glass')};--glass2:${cs.getPropertyValue('--glass2')};--mute:${cs.getPropertyValue('--mute')}`;
  navMO?.disconnect(); navMO = new MutationObserver(() => { navMO.disconnect(); if (same) app.firstElementChild?.classList.add('still'); else { enterView(old, dir, gv); if (dir === 'back' && navY[hash]) scrollTo(0, navY[hash]); } }); navMO.observe(app, { childList: true });
  if (!same) pinOld(old);
  leavePaper();
  document.body.classList.toggle('inpaper', v === 'paper');
  if (document.body.classList.contains('inchat')) tRemember();
  tMicStop();
  document.body.classList.toggle('inchat', v === 'tchat' || (['tclass', 'tscene'].includes(v) && arg === 'go'));
  const tv = v === 'paper' ? 'home' : (v === 'unit' || v === 'vt' || v === 'wu' || v === 'les') ? 'learn' : v === 'wall' ? 'settings' : ['vocab', 'vlib', 'vlist', 'study'].includes(v) ? 'words' : ['ck', 'cku', 'ckme', 'ckb', 'ckp', 'ckc'].includes(v) ? 'ck' : ['teach', 'tchat', 'tprac', 'trev', 'tclass', 'tscene', 'tplan', 'tme', 'tnotes'].includes(v) ? 'wrong' : v, tn = { home: 0, learn: 1, wrong: 2, words: 3, settings: 4 }[tv] ?? 0;
  document.querySelectorAll('.tabbar a').forEach(a => a.classList.toggle('on', a.dataset.t === tv));
  $('#tind').style.transform = `translateX(${tn * 100}%)`;
  if (!same) scrollTo(0, 0);
  try {
    if (v === 'paper') await openPaper(arg);
    else if (v === 'learn') await vLearn();
    else if (v === 'unit') await vUnit(arg);
    else if (v === 'vt') await vVocabTheme(arg);
    else if (v === 'wu') await vWordUnit(arg);
    else if (v === 'les') await vLesson(arg);
    else if (v === 'wrong') await vWrong();
    else if (v === 'teach') await vTeach();
    else if (v === 'tchat') await vChat();
    else if (v === 'tprac') await vPrac(arg);
    else if (v === 'trev') await vPrac('', 'rev');
    else if (v === 'ck') await vCk();
    else if (v === 'cku') await vCkUnit(arg);
    else if (v === 'ckme') vCkMe();
    else if (['ckb', 'ckp', 'ckc'].includes(v)) await vCkRun(v[2], arg ? decodeURIComponent(arg) : '');
    else if (v === 'tclass') await vClass(arg);
    else if (v === 'tscene') await vScene(arg);
    else if (v === 'tplan') await vPlan();
    else if (v === 'tme') vMe();
    else if (v === 'tnotes') vNotes();
    else if (v === 'words') vWords();
    else if (v === 'vocab') await vVocab();
    else if (v === 'vlib') await vLib(arg);
    else if (v === 'vlist') await vList(arg);
    else if (v === 'study') await vStudy(arg);
    else if (v === 'settings') vSettings();
    else if (v === 'wall') await vWall();
    else await vHome();
  } catch (e) { app.innerHTML = `<div class="empty view">加载失败：${esc(e.message)}</div>`; }
  if (!booted) { booted = true; setTimeout(() => $('#splash').classList.add('out'), RM ? 0 : Math.max(0, 1500 - performance.now())); }
}
/* press feedback. iOS only fires :active when a touch listener exists, and a quick tap is too short to see, so hold it a moment */
document.addEventListener('touchstart', () => {}, { passive: true });
const PRS = 'button,a[href],summary,label.wt,[data-go],[data-open],.press,.vrow,.book,.pnode,.tsay';
let pdn = null;
document.addEventListener('pointerdown', e => { const el = e.target.closest?.(PRS); if (!el || el.disabled) return; const x = pdn = { el, on: 0 }; x.tm = setTimeout(() => { x.on = performance.now(); el.classList.add('dn'); }, e.pointerType === 'touch' ? 35 : 0); }, { passive: true, capture: true });
const pUp = cancel => () => { const x = pdn; pdn = null; if (!x) return; clearTimeout(x.tm); if (!x.on) { if (cancel) return; x.on = performance.now(); x.el.classList.add('dn'); } setTimeout(() => x.el.classList.remove('dn'), cancel ? 0 : Math.max(0, 120 - (performance.now() - x.on))); };
document.addEventListener('pointerup', pUp(false), { passive: true, capture: true }); document.addEventListener('pointercancel', pUp(true), { passive: true, capture: true });
/* segmented controls: slide the pill, even when the page is redrawn by the click */
const SGS = '.seg3,.tseg,.seg2', sgOn = g => g?.querySelector('[aria-pressed=true],.on');
document.addEventListener('click', e => {
  const b = e.target.closest?.('button'), g = b?.closest(SGS); if (!g || RM) return; const all = [...document.querySelectorAll(SGS)], i = all.indexOf(g), o = sgOn(g); if (!o || o === b) return;
  const gr = g.getBoundingClientRect(), r = o.getBoundingClientRect(), x0 = r.left - gr.left, w0 = r.width, tx = o.textContent; let n = 0;
  const f = () => {
    const g2 = document.querySelectorAll(SGS)[i], c = sgOn(g2); if (!c || c.textContent === tx) { if (n++ < 30) requestAnimationFrame(f); return; }
    const q = g2.getBoundingClientRect(), z = c.getBoundingClientRect(), p = document.createElement('span'); p.className = 'segp'; Object.assign(p.style, { left: z.left - q.left + 'px', top: z.top - q.top + 'px', width: z.width + 'px', height: z.height + 'px', borderRadius: getComputedStyle(c).borderRadius });
    g2.classList.add('flip'); g2.prepend(p); const an = p.animate([{ transform: `translateX(${x0 - (z.left - q.left)}px) scaleX(${w0 / z.width})` }, { transform: 'none' }], { duration: 300, easing: 'cubic-bezier(.3,1.25,.45,1)' });
    an.onfinish = an.oncancel = () => { p.remove(); g2.classList.remove('flip'); };
  };
  requestAnimationFrame(f);
}, true);
const setLv = l => document.documentElement.style.setProperty('--lv', `var(--${l})`);

/* ---------- icons, motion, appearance ---------- */
const I = {
  back: '<path d="M15 18l-6-6 6-6"/>', lock: '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
  flame: '<path d="M12 2c1 3.5 5 5.5 5 10a5 5 0 0 1-10 0c0-2 1-3.5 2-4.5 0 2 1 3 2 3 0-3-1-5 1-8.5z" fill="currentColor" stroke="none"/>',
  play: '<path d="M8 5l11 7-11 7z" fill="currentColor" stroke="none"/>', vol: '<path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z"/><path d="M15.5 9a4 4 0 0 1 0 6M18 6.5a7.5 7.5 0 0 1 0 11"/>', stop: '<rect x="6.5" y="6.5" width="11" height="11" rx="2" fill="currentColor" stroke="none"/>', pause: '<path d="M8 5.5v13M16 5.5v13" stroke-width="3"/>', clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
  check: '<path d="M5 12.5l4.5 4.5L19 7.5"/>', trash: '<path d="M4 7h16M10 11v6M14 11v6M6 7l1 13h10l1-13M9 7V4h6v3"/>',
  copy: '<rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3"/>',
  key: '<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3"/>', cpu: '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
  image: '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="M21 16l-5-5-9 9"/>', moon: '<path d="M20 14.5A8 8 0 0 1 9.5 4 8 8 0 1 0 20 14.5z"/>',
  drop: '<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/>', desk: '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
  plug: '<path d="M9 2v6M15 2v6M7 8h10v4a5 5 0 0 1-10 0zM12 17v5"/>', spark: '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/>',
  plus: '<path d="M12 5v14M5 12h14"/>', book: '<path d="M4 5.5C4 4.7 4.7 4 5.5 4H11v16H5.5C4.7 20 4 19.3 4 18.5zM13 4h5.5c.8 0 1.5.7 1.5 1.5v13c0 .8-.7 1.5-1.5 1.5H13z"/>',
  bookmark: '<path d="M6.5 3h11c.8 0 1.5.7 1.5 1.5V21l-7-4.2L5 21V4.5C5 3.7 5.7 3 6.5 3z"/>', star: '<path d="M12 3.2l2.6 5.4 5.9.8-4.3 4.1 1 5.9L12 16.6l-5.2 2.8 1-5.9L3.5 9.4l5.9-.8z"/>',
  x: '<path d="M6 6l12 12M18 6L6 18"/>', edit: '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>', chev: '<path d="M9 18l6-6-6-6"/>', crop: '<path d="M6 2v14a2 2 0 0 0 2 2h14M2 6h14a2 2 0 0 1 2 2v14"/>', layers: '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>', sync: '<path d="M20 11a8 8 0 0 0-14.5-4.5L4 8M4 4v4h4M4 13a8 8 0 0 0 14.5 4.5L20 16M20 20v-4h-4"/>', down: '<path d="M6 9l6 6 6-6"/>'
};
const ic = (n, cls = 'i') => `<svg class="${cls}" viewBox="0 0 24 24">${I[n]}</svg>`;
const hap = (s = 'LIGHT') => { try { window.Capacitor?.Plugins?.Haptics?.impact({ style: s }); } catch {} };
const hapOk = () => { try { window.Capacitor?.Plugins?.Haptics?.notification({ type: 'SUCCESS' }); } catch {} };
const rmq = matchMedia('(prefers-reduced-motion: reduce)');
let RM = false;
S.set.motion ??= 'auto';
function applyMotion() { RM = S.set.motion === 'less' || (S.set.motion === 'auto' && rmq.matches); document.documentElement.dataset.motion = RM ? 'less' : 'full'; }
applyMotion(); rmq.addEventListener?.('change', applyMotion);
const pad2 = n => String(n).padStart(2, '0');
const today = () => { const d = new Date(); return `${d.getFullYear()}-${pad2(d.getMonth() + 1)}-${pad2(d.getDate())}`; };
S.days ??= {};
const markDay = () => { const t = today(); if (!S.days[t]) { S.days[t] = 1; saveSoon(); } };
function streak() {
  const d = new Date(); let n = 0;
  const key = x => `${x.getFullYear()}-${pad2(x.getMonth() + 1)}-${pad2(x.getDate())}`;
  if (!S.days[key(d)]) d.setDate(d.getDate() - 1);
  while (S.days[key(d)]) { n++; d.setDate(d.getDate() - 1); }
  return n;
}
function countUp(root) {
  root.querySelectorAll('[data-count]').forEach(el => {
    const to = +el.dataset.count; if (RM || !to) { el.textContent = el.dataset.count; return; }
    const st = performance.now();
    const f = t => { const p = Math.max(0, Math.min(1, (t - st) / 900)); el.textContent = Math.round(to * (1 - (1 - p) ** 3)); if (p < 1) requestAnimationFrame(f); };
    requestAnimationFrame(f);
  });
}
function confetti() {
  if (RM) return;
  const c = $('#confetti'), x = c.getContext('2d'), dpr = devicePixelRatio || 1;
  c.width = innerWidth * dpr; c.height = innerHeight * dpr; x.scale(dpr, dpr);
  const cols = ['#ff4f9a', '#3a8dff', '#ffd23f', '#22b58a', '#8b5cf6', '#ff6a4d'];
  const ps = Array.from({ length: 140 }, () => ({ x: innerWidth / 2, y: innerHeight * .55, vx: (Math.random() - .5) * 14, vy: -Math.random() * 15 - 6, r: Math.random() * 6 + 4, a: Math.random() * 6, va: (Math.random() - .5) * .3, c: cols[Math.random() * cols.length | 0] }));
  const st = performance.now();
  const f = t => {
    x.clearRect(0, 0, innerWidth, innerHeight);
    ps.forEach(p => { p.vy += .42; p.vx *= .99; p.x += p.vx; p.y += p.vy; p.a += p.va; x.save(); x.translate(p.x, p.y); x.rotate(p.a); x.fillStyle = p.c; x.fillRect(-p.r / 2, -p.r / 4, p.r, p.r / 2); x.restore(); });
    if (t - st < 2600) requestAnimationFrame(f); else x.clearRect(0, 0, innerWidth, innerHeight);
  };
  requestAnimationFrame(f);
}
const stars = (() => { let s = 7, r = () => (s = (s * 9301 + 49297) % 233280) / 233280, o = []; for (let i = 0; i < 46; i++) { const z = (r() * 1.6 + .6).toFixed(1); o.push(`radial-gradient(${z}px ${z}px at ${(r() * 100).toFixed(1)}% ${(r() * 70).toFixed(1)}%,#fff 50%,transparent 51%)`); } return o.join(','); })();
const BG = {
  cloud: { n: '云白', s: 'light', v: 'radial-gradient(at 0% 0%,#dfe9ff 0,transparent 45%),radial-gradient(at 100% 10%,#ffe1ec 0,transparent 40%),radial-gradient(at 50% 100%,#e3f7f1 0,transparent 50%),#f6f7fb' },
  cream: { n: '奶油纸', s: 'light', v: 'radial-gradient(at 12% 8%,#ffe0bd 0,transparent 45%),radial-gradient(at 92% 18%,#ffd0de 0,transparent 42%),radial-gradient(at 40% 100%,#d6eaff 0,transparent 55%),#fbf6ee' },
  sakura: { n: '樱花', s: 'light', v: 'radial-gradient(at 18% 0%,#ffb9d4 0,transparent 50%),radial-gradient(at 100% 38%,#ffd6b3 0,transparent 45%),radial-gradient(at 0% 100%,#e6d1ff 0,transparent 55%),#fff0f6' },
  mint: { n: '薄荷苏打', s: 'light', v: 'radial-gradient(at 8% 8%,#b2f2d8 0,transparent 50%),radial-gradient(at 92% 28%,#c4e6ff 0,transparent 45%),radial-gradient(at 50% 100%,#fff1a8 0,transparent 55%),#eefaf5' },
  lilac: { n: '雾紫', s: 'light', v: 'radial-gradient(at 0% 0%,#d4c6ff 0,transparent 52%),radial-gradient(at 100% 22%,#ffcdee 0,transparent 45%),radial-gradient(at 60% 100%,#c4e3ff 0,transparent 58%),#f4f0ff' },
  sea: { n: '海盐', s: 'light', v: 'radial-gradient(at 80% 0%,#a9dcff 0,transparent 50%),radial-gradient(at 0% 40%,#d3f5ff 0,transparent 45%),radial-gradient(at 70% 100%,#fff0d6 0,transparent 55%),#eef7ff' },
  sunset: { n: '晚霞', s: 'dark', v: 'radial-gradient(at 15% 0%,#ff8a5c 0,transparent 48%),radial-gradient(at 95% 12%,#ff3f8e 0,transparent 45%),radial-gradient(at 40% 100%,#3b1f7a 0,transparent 65%),#24123d' },
  night: { n: '夜空', s: 'dark', v: stars + ',radial-gradient(at 85% 0%,#4b3a9a 0,transparent 55%),linear-gradient(180deg,#0a0d2a,#1a1745 62%,#3a2554)' },
  ink: { n: '墨黑', s: 'dark', v: 'radial-gradient(at 85% 0%,#2c2a40 0,transparent 50%),radial-gradient(at 0% 100%,#1f2a3a 0,transparent 50%),#111116' }
};
S.ap ??= { bg: 'cloud', blur: 0, dim: 20, theme: 'auto', desk: true };
S.ap.ui ??= 'glass'; S.ap.where ??= 'home';
let apHome = !/^#(?!home)./.test(location.hash);
const wallOn = () => S.ap.where === 'all' || apHome;
{ const b = document.createElement('div'); b.id = 'bgb'; document.body.prepend(b); }
if (S.ap.photo) { try { localStorage.setItem('sxbg', S.ap.photo); delete S.ap.photo; save(); } catch {} }
let PHOTO = null; try { PHOTO = localStorage.getItem('sxbg'); } catch {}
let apLast = '';
function applyAp() {
  const a = S.ap, b = BG[a.bg] || BG.cloud, photo = a.bg === 'photo' && PHOTO, el = $('#bgl');
  const on = wallOn(), bgv = photo ? 'photo' : a.bg; el.style.opacity = on ? '' : 0; $('#bgv').style.opacity = on ? '' : 0;
  if (bgv !== apLast) { el.style.background = photo ? `center / cover no-repeat url("${PHOTO}")` : b.v; apLast = bgv; }
  const bl = photo ? +a.blur || 0 : 0; el.style.setProperty('--blur', bl + 'px'); el.classList.toggle('blr', bl > 0);
  $('#bgv').style.setProperty('--dim', photo ? a.dim / 100 : 0);
  const th = a.theme !== 'auto' ? a.theme : photo ? null : b.s;
  const root = document.documentElement;
  if (th) { if (root.dataset.theme !== th) root.dataset.theme = th; } else delete root.dataset.theme;
  root.dataset.ui = on ? a.ui : 'glass';
  root.dataset.photo = photo && on ? '1' : '';
  root.dataset.plain = on ? '' : '1';
  document.body.classList.toggle('nodesk', !a.desk);
}
const PHR = [['¡Ánimo!', '加油！'], ['Poco a poco se va lejos.', '一步一步，走得更远。'], ['Más vale tarde que nunca.', '迟做总比不做好。'], ['El que la sigue, la consigue.', '坚持就能成功。'], ['Querer es poder.', '有志者事竟成。'], ['La práctica hace al maestro.', '熟能生巧。'], ['Cada día un poco mejor.', '每天进步一点点。'], ['A mal tiempo, buena cara.', '坏天气也要笑脸相迎。'], ['Sueña en grande.', '把梦做大。'], ['Paso a paso.', '一步一步来。'], ['Hoy es un buen día para aprender.', '今天是学习的好日子。'], ['Donde hay ganas, hay camino.', '有心就有路。'], ['El saber no ocupa lugar.', '知识不占地方，多学无妨。'], ['Nunca es tarde para aprender.', '学习永远不嫌晚。'], ['Mañana será otro día.', '明天又是新的一天。'], ['Vísteme despacio, que tengo prisa.', '欲速则不达。'], ['Hablando se entiende la gente.', '有话好好说。'], ['Con paciencia se gana el cielo.', '有耐心就能成功。'], ['No hay mal que por bien no venga.', '塞翁失马，焉知非福。'], ['Quien no arriesga, no gana.', '不入虎穴，焉得虎子。']];
const LVN = { A1: '入门', A2: '基础', B1: '进阶', B2: '高阶' };

/* ---------- home ---------- */
const MES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'];
const DIA = ['domingo', 'lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado'];
const lvSeg = (cur, attr) => `<div class="lvseg glass" style="--x:${LV.indexOf(cur)}"><span class="ind" style="background:var(--${cur})"></span>${LV.map(l => `<button ${attr}="${l}" aria-pressed="${l === cur}"><b>${l}</b><small>${LVN[l]}</small></button>`).join('')}</div>`;
function slideLv(seg, l, attr) {
  const i = LV.indexOf(l), ind = seg.querySelector('.ind');
  seg.style.setProperty('--x', i); ind.style.background = `var(--${l})`;
  seg.querySelectorAll(`[${attr}]`).forEach(b => b.setAttribute('aria-pressed', b.getAttribute(attr) === l));
}
async function swapIn(el, html, dir) {
  if (RM) { el.innerHTML = html; return; }
  el.classList.remove('sw-in-l', 'sw-in-r'); el.classList.add(dir > 0 ? 'sw-out-l' : 'sw-out-r');
  await new Promise(r => setTimeout(r, 160));
  el.innerHTML = html; el.classList.remove('sw-out-l', 'sw-out-r'); void el.offsetWidth; el.classList.add(dir > 0 ? 'sw-in-l' : 'sw-in-r');
}
const pName = p => p.les ? `第${CNN[p.les]}单元 · 第 ${p.li} 张` : `第 ${p.no} 卷`;
const pNo = p => p.les ? `${p.les}-${p.li}` : pad2(p.no);
async function shelfHtml(lv) {
  const idx = await getIndex(), list = (idx[lv] || []).map(p => ({ ...p, level: lv }));
  const ld = await getLearn(lv);
  if (ld.course) return courseShelf(lv, list, ld.course);
  const books = [];
  for (let i = 1; i <= PER; i++) {
    const p = list.find(x => x.no === i), no = pad2(i);
    if (!p) { books.push(`<div class="book lock" style="--c:var(--${lv});--n:${i}"><span class="no">${no}</span><h3>${ic('lock')}待出题</h3></div>`); continue; }
    const r = S.rec[p.id];
    let foot;
    if (r?.done && r.sc) foot = `<span class="score">${r.sc.tot}</span><span class="stx">${ic('check')}已完成</span>`;
    else if (r && Object.keys(r.ans || {}).length) { const n = index(await getPaper(p.id)).K.length, a = Object.values(r.ans).filter(v => v !== '' && v != null).length; foot = `<div class="bar" style="--w:${a / n * 100}%"></div><span class="stx">${ic('clock')}进行中 ${a}/${n}</span>`; }
    else { const need = (p.units || []).filter(u => !learned(u)).length; foot = `<span class="stx">${need ? `${ic('book')}先学 ${need} 个知识点` : '未开始'}</span>`; }
    books.push(`<button class="book" style="--c:var(--${lv});--n:${i}" data-open="${esc(p.id)}"><span class="th">${esc(p.theme)}</span><span class="no">${no}</span><h3>${esc(p.title)}</h3><span class="fc2">${esc(p.focus || '')}</span>${foot}</button>`);
  }
  const done = list.filter(p => S.rec[p.id]?.done).length;
  return `<div class="sec-h"><h2>${lv} 练习册</h2><span>已出 ${list.length} / ${PER} · 完成 ${done}</span></div><div class="shelf">${books.join('')}</div>`;
}
async function bookHtml(p, lv, i) {
  const r = S.rec[p.id];
  let foot;
  if (r?.done && r.sc) foot = `<span class="score">${r.sc.tot}</span><span class="stx">${ic('check')}已完成</span>`;
  else if (r && Object.keys(r.ans || {}).length) { const n = index(await getPaper(p.id)).K.length, a = Object.values(r.ans).filter(v => v !== '' && v != null).length; foot = `<div class="bar" style="--w:${a / n * 100}%"></div><span class="stx">${ic('clock')}进行中 ${a}/${n}</span>`; }
  else { const need = (p.units || []).filter(u => !learned(u)).length; foot = `<span class="stx">${need ? `${ic('book')}建议先学 ${need} 个语法` : '未开始'}</span>`; }
  return `<button class="book" style="--c:var(--${lv});--n:${i}" data-open="${esc(p.id)}"><span class="th">${esc(p.theme)}</span><span class="no">${pNo(p)}</span><h3>${esc(p.title)}</h3><span class="fc2">${esc(p.focus || '')}</span>${foot}</button>`;
}
async function courseShelf(lv, list, course) {
  const done = list.filter(p => S.rec[p.id]?.done).length; let i = 0, out = '';
  for (const c of course) {
    const ps = c.p.map(id => list.find(p => p.id === id)).filter(Boolean), dn = ps.filter(p => S.rec[p.id]?.done).length;
    const books = []; for (const p of ps) books.push(await bookHtml(p, lv, ++i));
    out += `<button class="lesh" data-les="${lv}-${c.n}"><b>第${CNN[c.n]}单元</b><span>${esc(c.title)} · ${esc(c.zh)}</span><em>${dn}/${ps.length}</em>${ic('chev')}</button><div class="shelf">${books.join('')}</div>`;
  }
  return `<div class="sec-h"><h2>${lv} 单元试卷</h2><span>学完一个单元，做这个单元的 3 张卷 · 完成 ${done}/${list.length}</span></div>${out}`;
}
async function vHome() {
  const idx = await getIndex(), lv = S.lv; setLv(lv);
  const all = LV.flatMap(l => (idx[l] || []).map(p => ({ ...p, level: l })));
  const doneAll = all.map(p => S.rec[p.id]).filter(r => r?.done && r.sc);
  const avg = doneAll.length ? Math.round(doneAll.reduce((a, r) => a + r.sc.tot, 0) / doneAll.length) : 0;
  const now = new Date(), h = now.getHours(), greet = h < 12 ? ['早上好', '¡Buenos días!'] : h < 19 ? ['下午好', '¡Buenas tardes!'] : ['晚上好', '¡Buenas noches!'];
  const doy = Math.floor((now - new Date(now.getFullYear(), 0, 0)) / 864e5), ph = PHR[doy % PHR.length];
  await getWords(lv);
  const ld = await getLearn(lv), nu = ld.units.find(u => !learned(u.id)), ln = ld.units.filter(u => learned(u.id)).length;
  let hp = all.find(p => p.id === S.last && !S.rec[p.id]?.done) || all.find(p => p.level === lv && !S.rec[p.id]?.done) || all.find(p => !S.rec[p.id]?.done), hero;
  if (hp) {
    const n = index(await getPaper(hp.id)).K.length, r = S.rec[hp.id], a = r ? Object.values(r.ans || {}).filter(v => v !== '' && v != null).length : 0, f = a / n;
    const need = (hp.units || []).filter(u => !learned(u)).length;
    hero = `<button class="hero press" style="--lv:var(--${hp.level})" data-open="${esc(hp.id)}">
      <div class="hp"><small>${ic(a ? 'clock' : 'spark')}${a ? '上次做到这里' : '下一张推荐'}</small><h3>${hp.level} ${pName(hp)}<br>${esc(hp.title)}</h3><p>${need && !a ? `考前建议先学 ${need} 个语法点` : esc(hp.focus || '')}</p><span class="go">${ic('play')}${a ? '继续作答' : '开始作答'}</span></div>
      <div class="hstack"><span></span><span></span><div class="ring"><svg viewBox="0 0 84 84"><circle class="bgc" cx="42" cy="42" r="36"/><circle class="fgc" cx="42" cy="42" r="36" data-f="${f}"/></svg><b>${Math.round(f * 100)}%</b></div></div></button>`;
  } else hero = `<div class="hero"><div class="hp"><small>${ic('check')}全部完成</small><h3>已出的卷子都做完啦</h3><p>新卷子上线后会出现在书架上</p></div></div>`;
  const kc = {};
  for (const e of Object.values(S.wrong)) { try { const p = await getPaper(e.pid), x = S.rec[e.pid]?.ex?.[e.k] || p.explain?.[e.k]; const t = x?.kp?.[0]; if (t) kc[t] = (kc[t] || 0) + 1; } catch {} }
  const weak = Object.entries(kc).sort((a, b) => b[1] - a[1]).slice(0, 4);
  app.innerHTML = `<div class="view">
  <header class="hd"><div class="day st"><b>${now.getDate()}</b><span><i>${DIA[now.getDay()]}</i>${MES[now.getMonth()]}</span></div><div class="gr st" style="--i:1"><h1>${greet[0]}</h1><small>${greet[1]}</small></div></header>
  <div class="wrapc">
    <div class="st" style="--i:1">${hero}</div>
    <div class="bento">
      ${ld.course ? (() => { const st = ld.course.map(c => lesStat(lv, c)), k = st.findIndex(x => !x.done), c = ld.course[k], dn = st.filter(x => x.done).length;
        return `<button class="glass bt b-learn st press" style="--i:2" data-go="${c ? `#les/${lv}-${c.n}` : '#learn'}"><span class="bi" style="background:var(--lv)">${ic('book')}</span><b>${c ? `第${CNN[c.n]}单元 · ${esc(c.title)}` : `${lv} 全部学完`}</b><small>${c ? `学到这里 · ${Math.round(st[k].f * 100)}% · ` : ''}${lv} 单元 ${dn}/${ld.course.length}</small><i style="--w:${dn / ld.course.length * 100}%"></i></button>`; })()
      : `<button class="glass bt b-learn st press" style="--i:2" data-go="#learn"><span class="bi" style="background:var(--lv)">${ic('book')}</span><b>${nu ? esc(nu.title) : '本级知识点已学完'}</b><small>${nu ? '下一课 · ' : ''}${lv} 已掌握 ${ln}/${ld.units.length}</small><i style="--w:${ln / ld.units.length * 100}%"></i></button>`}
      <div class="glass bt b-streak st" style="--i:3"><span class="bi" style="background:#ff7a1a">${ic('flame')}</span><b data-count="${streak()}">0</b><small>连续天数</small></div>
      <div class="glass bt b-avg st" style="--i:4"><span class="bi" style="background:#8b5cf6">${ic('spark')}</span><b data-count="${avg}">0</b><small>平均分 · 完成 ${doneAll.length}</small></div>
      <button class="glass bt b-wrong st press" style="--i:5" data-go="#wrong"><span class="bi" style="background:var(--red)">${ic('bookmark')}</span><b data-count="${Object.keys(S.wrong).length}">0</b><small>${weak.length ? '最弱：' + esc(weak[0][0]) : '错题'}</small></button>
      <button class="glass bt b-words st press" style="--i:6" data-go="#words"><span class="bi" style="background:#e0a400">${ic('star')}</span><b data-count="${Object.keys(S.words).length}">0</b><small>生词本</small></button>
      <div class="glass bt b-phrase st" style="--i:7"><span class="qq2">“</span><b>${ph[0]}</b><small>${ph[1]}</small></div>
    </div>
    <div class="sec-h"><h2>等级</h2><span>${LVN[lv]}</span></div>
    ${lvSeg(lv, 'data-lv')}
    <div id="lvdyn">${await shelfHtml(lv)}</div>
  </div></div>`;
  countUp(app); ringGo();
}
async function switchHomeLv(l) {
  const old = LV.indexOf(S.lv); if (l === S.lv) return;
  S.lv = l; save(); setLv(l); hap();
  slideLv(document.querySelector('.lvseg'), l, 'data-lv');
  const h = document.querySelector('.sec-h span');
  await swapIn($('#lvdyn'), await shelfHtml(l), LV.indexOf(l) - old);
}

/* ---------- learn ---------- */
const LC = {};
const getLearn = async lv => LC[lv] ??= JSON.parse(await getFile(`learn/${lv.toLowerCase()}.json`));
S.learn ??= {};
const unitLv = id => id.slice(0, 2).toUpperCase();
async function unitById(id) { const d = await getLearn(unitLv(id)); const i = d.units.findIndex(u => u.id === id); return { d, u: d.units[i], i }; }
async function papersFor(uid) { const idx = await getIndex(); return LV.flatMap(l => (idx[l] || []).filter(p => (p.units || []).includes(uid)).map(p => ({ ...p, level: l }))); }
const learned = id => !!S.learn[id]?.done;

async function learnDyn(lv) {
  const d = await getLearn(lv), idx = await getIndex();
  const n = d.units.filter(u => learned(u.id)).length, f = n / d.units.length;
  const wn = d.vocab.reduce((a, t) => a + t.w.length, 0), ws = Object.keys(S.words).filter(k => k.startsWith('L|' + lv + '|')).length;
  const next = d.units.find(u => !learned(u.id));
  const used = {}; LV.forEach(l => (idx[l] || []).forEach(p => (p.units || []).forEach(u => (used[u] ??= []).push((l === lv ? '' : l + ' ') + p.no))));
  return `<div class="glass lprog"><div class="ring sm"><svg viewBox="0 0 84 84"><circle class="bgc" cx="42" cy="42" r="36"/><circle class="fgc" cx="42" cy="42" r="36" data-f="${f}"/></svg><b>${n}<small>/${d.units.length}</small></b></div>
    <div class="lp-t"><b>${lv} ${LVN[lv]}</b><span>已掌握 ${n} 个知识点 · 词汇 ${wn} 个，已收藏 ${ws}</span>${next ? `<button class="sbtn pri" data-unit="${next.id}">${ic('play')}${n ? '继续' : '开始'}：${esc(next.title)}</button>` : `<span style="color:var(--green)">${ic('check')} 全部掌握，去做卷子吧</span>`}</div></div>
  <div class="sec-h"><h2>学习路线</h2><span>学完再去做卷子</span></div>
  <div class="path">${d.units.map((u, i) => { const ok = learned(u.id), nx = next && u.id === next.id; return `<button class="pnode${ok ? ' ok' : ''}${nx ? ' nx' : ''}" data-unit="${u.id}" style="--i:${i}">
    <span class="dot2">${ok ? ic('check') : pad2(i + 1)}</span>
    <span class="glass pc2"><b>${esc(u.title)}</b><i>${esc(u.es)}</i><span class="um"><em>${esc(u.cat)}</em>${(used[u.id] || []).map(x => `<em class="pp2">卷 ${x}</em>`).join('')}${nx ? '<em class="nx2">下一课</em>' : ''}</span></span></button>`; }).join('')}</div>
  <div class="sec-h"><h2>主题词汇</h2><span>${wn} 个词</span></div>
  <div class="vgrid">${d.vocab.map((t, i) => { const c = t.w.filter((_, j) => S.words[`L|${lv}|${i}|${j}`]).length; return `<button class="vcard press" style="--h:${i * 47}" data-vt="${lv}-${i}"><b>${esc(t.th)}</b><span>${t.w.length} 个词</span><i style="--w:${c / t.w.length * 100}%"></i><small>${c ? `已收藏 ${c}` : '点开学习'}</small></button>`; }).join('')}</div>`;
}
/* ---------- course (单元) ---------- */
const wuOk = (lv, n) => (S.wu[`${lv}-${n}`]?.best || 0) >= 80;
function lesStat(lv, c) {
  const g = c.g.filter(learned).length, p = c.p.filter(id => S.rec[id]?.done).length, t = wuOk(lv, c.n), gn = c.g.length;
  return { g, p, t, done: t && g === gn && p === c.p.length, f: ((t ? 1 : 0) + (gn ? g / gn : 1) + p / c.p.length) / 3 };
}
async function lessonOf(kind, id) {
  for (const lv of LV) { const d = await getLearn(lv); const c = d.course?.find(c => (kind === 'g' ? c.g : c.p).includes(id)); if (c) return { lv, c }; }
  return null;
}
async function courseDyn(lv, d) {
  const wd = await getWords(lv);
  const C = d.course, st = C.map(c => lesStat(lv, c)), n = st.filter(x => x.done).length, nx = C.find((c, i) => !st[i].done);
  const wn = d.vocab.reduce((a, t) => a + t.w.length, 0);
  return `<div class="glass lprog"><div class="ring sm"><svg viewBox="0 0 84 84"><circle class="bgc" cx="42" cy="42" r="36"/><circle class="fgc" cx="42" cy="42" r="36" data-f="${n / C.length}"/></svg><b>${n}<small>/${C.length}</small></b></div>
    <div class="lp-t"><b>${lv} ${LVN[lv]}</b><span>${esc(wd?.intro || '每个单元：课文 → 单词 → 语法 → 单元试卷')}</span>${nx ? `<button class="sbtn pri" data-les="${lv}-${nx.n}">${ic('play')}${st.some(x => x.t || x.g || x.p) ? '继续' : '开始'}：第${CNN[nx.n]}单元</button>` : `<span style="color:var(--green)">${ic('check')} ${lv} 全部学完！</span>`}</div></div>
  <div class="sec-h"><h2>单元</h2><span>课文 · 语法 · 3 张试卷</span></div>
  <div class="lesl">${C.map((c, i) => { const s2 = st[i], cur = nx && nx.n === c.n;
    return `<button class="glass lesc press${s2.done ? ' ok' : ''}${cur ? ' cur' : ''}" data-les="${lv}-${c.n}" style="--i:${i}">
      <span class="wnum"><small>Unidad</small><b>${c.n}</b></span>
      <span class="lsc"><em>第${CNN[c.n]}单元${cur ? ' · 学到这里' : ''}</em><b>${esc(c.title)}</b><i>${esc(c.zh)}</i>
        <span class="lsteps"><span class="${s2.t ? 'on' : ''}">${ic(s2.t ? 'check' : 'book')}课文</span>${c.g.length ? `<span class="${s2.g === c.g.length ? 'on' : ''}">${ic(s2.g === c.g.length ? 'check' : 'layers')}语法 ${s2.g}/${c.g.length}</span>` : `<span class="on">${ic('spark')}总复习</span>`}<span class="${s2.p === c.p.length ? 'on' : ''}">${ic(s2.p === c.p.length ? 'check' : 'edit')}试卷 ${s2.p}/${c.p.length}</span></span>
        <i class="lbar" style="--w:${s2.f * 100}%"></i></span>${s2.done ? `<span class="wok">${ic('check')}</span>` : ic('chev')}</button>`; }).join('')}</div>
  <div class="sec-h"><h2>拓展词汇</h2><span>${wn} 个词，按主题</span></div>
  <div class="vgrid">${d.vocab.map((t, i) => { const c = t.w.filter((_, j) => S.words[`L|${lv}|${i}|${j}`]).length; return `<button class="vcard press" style="--h:${i * 47}" data-vt="${lv}-${i}"><b>${esc(t.th)}</b><span>${t.w.length} 个词</span><i style="--w:${c / t.w.length * 100}%"></i><small>${c ? `已收藏 ${c}` : '点开学习'}</small></button>`; }).join('')}</div>`;
}
async function vLesson(key) {
  const [lv, n] = key.split('-'); setLv(lv);
  const d = await getLearn(lv), C = d.course || [], i = C.findIndex(c => c.n === +n), c = C[i];
  if (!c) { location.hash = '#learn'; return; }
  const wd = await getWords(lv), wu = wd?.units.find(u => u.n === c.n), st = lesStat(lv, c), best = S.wu[`${lv}-${c.n}`]?.best;
  const idx = await getIndex(), ps = c.p.map(id => (idx[lv] || []).find(p => p.id === id)).filter(Boolean).map(p => ({ ...p, level: lv }));
  const books = []; for (const [j, p] of ps.entries()) books.push(await bookHtml(p, lv, j + 1));
  const gs = c.g.map(id => d.units.find(u => u.id === id)).filter(Boolean);
  const prev = C[i - 1], next = C[i + 1];
  app.innerHTML = `<div class="view">
  <header class="top"><div class="row"><button class="back" data-go="#learn" aria-label="返回">${ic('back')}</button><span class="chip">${lv}</span><h1>第${CNN[c.n]}单元</h1></div></header>
  <div class="wrapc">
    <div class="uhero st"><em>Unidad ${c.n} · ${st.done ? '已学完' : Math.round(st.f * 100) + '%'}</em><h2>${esc(c.title)}</h2><i>${esc(c.zh)}</i></div>
    <div class="sec-h"><h2><span class="stepn">1</span>课文与单词</h2><span>读课文 → 记单词 → 自测 80 分过关</span></div>
    ${wu ? `<button class="glass wunit press${st.t ? ' ok' : ''} st" data-wu="${lv}-${c.n}" style="--i:1"><span class="wnum"><small>Texto</small><b>${wu.texts.length}</b></span><span class="wt2"><em>${wu.texts.map(t => esc((t.t.split('·')[1] || t.t).trim())).join(' / ')}</em><b>${esc(wu.title)}</b><span class="wm">${unitWords(wu).length} 个词${best != null ? ` · 自测 ${best} 分` : ''}</span></span>${st.t ? `<span class="wok">${ic('check')}</span>` : ic('chev')}</button>` : '<div class="glass empty2"><b>课文编写中</b></div>'}
    ${await (async () => { try { const D = await getDict(), us = D.entries.filter(e => e.l === lv && e.u === c.n), cs = us.filter(e => e.t === 'c'); if (!us.length) return '';
      const kn = cs.filter(e => vstate(e.k) === 3).length;
      return `<button class="glass wunit press st${kn === cs.length ? ' ok' : ''}" data-go="#vlist/${lv}-${c.n}" style="--i:1;margin-top:10px"><span class="wnum"><small>Palabras</small><b>${cs.length}</b></span><span class="wt2"><em>本单元必备词</em><b>背单词</b><span class="wm">已掌握 ${kn}/${cs.length} · 拓展 ${us.length - cs.length}</span></span>${ic('chev')}</button>`; } catch { return ''; } })()}
    <div class="sec-h"><h2><span class="stepn">2</span>语法</h2><span>${gs.length ? `小测通过即掌握 · ${st.g}/${gs.length}` : '本单元是总复习'}</span></div>
    ${gs.length ? '' : `<div class="glass empty2 st" style="--i:2"><b>没有新语法</b><span>本单元复习前面所有单元的内容，可以回到前面的语法点查漏补缺</span></div>`}
    <div class="glass list st" style="--i:2"${gs.length ? '' : ' hidden'}>${gs.map(u => `<button class="row rowbtn" data-unit="${u.id}"><span class="ic" style="background:${learned(u.id) ? 'var(--green)' : 'var(--lv)'}">${ic(learned(u.id) ? 'check' : 'layers')}</span><span class="lb">${esc(u.title)}<small>${esc(u.es)}${learned(u.id) ? ' · 已掌握' : ''}</small></span>${ic('chev')}</button>`).join('')}</div>
    ${await (async () => { try { const C = await getCk(), u = `${lv}-${c.n}`; if (!C.us.includes(u)) return ''; const x = ckUnit(C, u); return `<div class="sec-h"><h2><span class="stepn">3</span>表达</h2><span>把学过的说出来</span></div><button class="glass wunit press st${x.done ? ' ok' : ''}" data-go="#cku/${u}" style="--i:2"><span class="wnum"><small>Frases</small><b>${x.b.length}</b></span><span class="wt2"><em>固定搭配 · 句型替换 · 组合</em><b>${x.n ? `认得 ${x.n}/${x.b.length}，替换练过 ${x.q}/${x.p.length}` : '先练说，再做卷子'}</b></span>${ic('chev')}</button>`; } catch { return ''; } })()}
    <div class="sec-h"><h2><span class="stepn">${lv < 'B' ? 4 : 3}</span>单元试卷</h2><span>完成 ${st.p}/${ps.length}</span></div>
    <div class="shelf st" style="--i:3">${books.join('')}</div>
    <div class="unav">${prev ? `<button class="sbtn" data-les="${lv}-${prev.n}">${ic('back')}第${CNN[prev.n]}单元</button>` : '<span></span>'}${next ? `<button class="sbtn" data-les="${lv}-${next.n}">第${CNN[next.n]}单元${ic('chev')}</button>` : ''}</div>
  </div></div>`;
}
async function vLearn() {
  const lv = S.lv; setLv(lv);
  S.ltab ??= 'k';
  const d0 = await getLearn(lv);
  if (d0.course) {
    app.innerHTML = `<div class="view"><header class="ph"><div class="tt"><small>Aprender</small><h1>学习</h1></div></header><div class="wrapc">
    <div class="st" style="--i:1">${lvSeg(lv, 'data-llv')}</div>
    <div id="ldyn" class="st" style="--i:2">${await learnTabHtml(lv)}</div></div></div>`;
    ringGo(); return;
  }
  app.innerHTML = `<div class="view"><header class="ph"><div class="tt"><small>Aprender</small><h1>学习</h1></div></header><div class="wrapc">
  <div class="seg2 glass st" id="ltab" style="--n:2;--x:${S.ltab === 'w' ? 1 : 0}"><span class="ind"></span><button data-ltab="k" aria-pressed="${S.ltab !== 'w'}">知识点</button><button data-ltab="w" aria-pressed="${S.ltab === 'w'}">课文单词</button></div>
  <div class="st" style="--i:1">${lvSeg(lv, 'data-llv')}</div>
  <div id="ldyn" class="st" style="--i:2">${await learnTabHtml(lv)}</div></div></div>`;
  ringGo();
}
async function switchLearnLv(l) {
  const old = LV.indexOf(S.lv); if (l === S.lv) return;
  if (!!(await getLearn(l)).course !== !!(await getLearn(S.lv)).course) { S.lv = l; save(); setLv(l); hap(); return vLearn(); }
  S.lv = l; save(); setLv(l); hap();
  slideLv(document.querySelector('.lvseg'), l, 'data-llv');
  await swapIn($('#ldyn'), await learnTabHtml(l), LV.indexOf(l) - old); ringGo();
}
const learnTabHtml = async lv => { const d = await getLearn(lv); return d.course ? courseDyn(lv, d) : S.ltab === 'w' ? wordsDyn(lv) : learnDyn(lv); };
async function switchLTab(t) {
  if (S.ltab === t) return; const dir = t === 'w' ? 1 : -1; S.ltab = t; save(); hap();
  const sg = $('#ltab'); sg.style.setProperty('--x', t === 'w' ? 1 : 0); sg.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', b.dataset.ltab === t));
  await swapIn($('#ldyn'), await learnTabHtml(S.lv), dir); ringGo();
}

/* ---------- textbook vocabulary (课文单词) ---------- */
const WC = {};
const getWords = async lv => {
  if (lv in WC) return WC[lv];
  try { WC[lv] = JSON.parse(await getFile(`words/${lv.toLowerCase()}.json`)); } catch { WC[lv] = null; }
  const v = WC[lv]?.ver || 1; S.wuv ??= {};
  if (WC[lv] && (S.wuv[lv] || 1) !== v) { // texts were rewritten: keep starred words, retire old index-based keys and lesson scores
    for (const k of Object.keys(S.words)) if (k.startsWith(`U|${lv}|`)) { S.words['X' + k + '|' + (S.wuv[lv] || 1)] = S.words[k]; delete S.words[k]; }
    for (const k of Object.keys(S.wu)) if (k.startsWith(lv + '-')) delete S.wu[k];
    S.wuv[lv] = v; save();
  }
  return WC[lv];
};
const CNN = ['', '一', '二', '三', '四', '五', '六', '七', '八', '九', '十', '十一', '十二', '十三', '十四', '十五', '十六'];
S.wu ??= {};
const uKey = (lv, n, t, j) => `U|${lv}|${n}|${t}|${j}`;
const unitWords = u => u.texts.flatMap((t, ti) => t.w.map((w, j) => ({ w, ti, j })));
async function wordsDyn(lv) {
  const d = await getWords(lv);
  if (!d) return `<div class="glass empty2"><b>${lv} 课文单词正在编写中</b><span>先去学知识点，或者做做卷子吧</span></div>`;
  const tot = d.units.reduce((a, u) => a + unitWords(u).length, 0), got = Object.keys(S.words).filter(k => k.startsWith(`U|${lv}|`)).length;
  const done = d.units.filter(u => (S.wu[`${lv}-${u.n}`]?.best || 0) >= 80).length;
  return `<div class="glass lprog"><div class="ring sm"><svg viewBox="0 0 84 84"><circle class="bgc" cx="42" cy="42" r="36"/><circle class="fgc" cx="42" cy="42" r="36" data-f="${done / d.units.length}"/></svg><b>${done}<small>/${d.units.length}</small></b></div>
    <div class="lp-t"><b>${lv} 课文单词</b><span>${esc(d.intro || '')}</span><span>共 ${d.units.length} 个单元 · ${tot} 个词 · 已收藏 ${got}</span></div></div>
  <div class="sec-h"><h2>单元</h2><span>读课文 → 记单词 → 自测 80 分过关</span></div>
  <div class="wunits">${d.units.map((u, i) => { const st = S.wu[`${lv}-${u.n}`], n = unitWords(u).length, c = unitWords(u).filter(x => S.words[uKey(lv, u.n, x.ti, x.j)]).length, ok = (st?.best || 0) >= 80;
    return `<button class="glass wunit press${ok ? ' ok' : ''}" data-wu="${lv}-${u.n}" style="--i:${i}"><span class="wnum"><small>Unidad</small><b>${u.n}</b></span><span class="wt2"><em>第${CNN[u.n]}单元</em><b>${esc(u.title)}</b><i>${esc(u.zh)}</i><span class="wm">${u.texts.length} 篇课文 · ${n} 词${c ? ` · 收藏 ${c}` : ''}${st?.best != null ? ` · 自测 ${st.best} 分` : ''}</span></span>${ok ? `<span class="wok">${ic('check')}</span>` : ic('chev')}</button>`; }).join('')}</div>`;
}
let WQ = null;
async function vWordUnit(key) {
  const [lv, n] = key.split('-'); setLv(lv);
  const d = await getWords(lv); if (!d) { location.hash = '#learn'; return; }
  const i = d.units.findIndex(u => u.n === +n), u = d.units[i], prev = d.units[i - 1], next = d.units[i + 1];
  const all = unitWords(u).every(x => S.words[uKey(lv, u.n, x.ti, x.j)]), st = S.wu[`${lv}-${u.n}`];
  WQ = null;
  const backTo = (await getLearn(lv)).course ? `#les/${lv}-${u.n}` : '#learn';
  app.innerHTML = `<div class="view">
  <header class="top"><div class="row"><button class="back" data-go="${backTo}" aria-label="返回">${ic('back')}</button><span class="chip">${lv}</span><h1>第${CNN[u.n]}单元 · 课文</h1><button class="kbtn" data-trz aria-pressed="${!!S.trz}">${S.trz ? '隐藏中文' : '显示中文'}</button></div></header>
  <div class="wrapc${S.trz ? ' trz' : ''}" id="wuw">
    <div class="uhero st"><em>Unidad ${u.n} · ${unitWords(u).length} 个词</em><h2>${esc(u.title)}</h2><i>${esc(u.zh)}</i></div>
    ${u.texts.map((t, ti) => `
      <div class="sec-h"><h2>${esc(t.t.split('·')[0].trim())}</h2>${sayBtn(`data-sayall="t${ti}"`, ' 朗读')}<span>${esc(t.zh)}</span></div>
      <article class="glass ktext st" style="--i:${ti + 1}"><h3>${esc((t.t.split('·')[1] || t.t).trim())}</h3>
        ${t.p.map(p => { const m = p[0].match(/^([A-ZÁÉÍÓÚÑ][\wáéíóúñ]*(?: [A-ZÁÉÍÓÚÑ][\wáéíóúñ]*)?): (.*)$/); return `<p class="ktp say" data-sg="t${ti}">${m ? `<b class="spk">${esc(m[1])}</b>${esc(m[2])}` : esc(p[0])}<span class="kz">${esc(p[1])}</span></p>`; }).join('')}
      </article>
      <div class="glass wlist st" style="--i:${ti + 2}"><div class="wlh">${esc(t.t.split('·')[0].trim())} 词汇 <small>${t.w.length}</small></div>
        ${t.w.map((w, j) => { const k = uKey(lv, u.n, ti, j); return `<div class="wl"><b>${esc(w[0])}${sayW(w[0])}</b><em>${esc(w[1])}</em><span>${esc(w[2])}</span><button data-ustar="${k}" aria-pressed="${!!S.words[k]}" aria-label="收藏">${ic('star')}</button></div>`; }).join('')}
      </div>`).join('')}
    <button class="bigbtn${all ? ' done' : ''}" data-uall="${key}">${ic('star')} ${all ? '本单元单词已全部加入生词本' : '本单元单词全部加入生词本'}</button>
    <div class="sec-h"><h2>单元自测</h2><span>${st?.best != null ? `最好成绩 ${st.best} 分` : '10 题，80 分过关'}</span></div>
    <div id="wq"><button class="sbtn pri wqstart" data-wqs="${key}">${ic('play')} 开始自测</button></div>
    <div class="unav">${prev ? `<button class="sbtn" data-wu="${lv}-${prev.n}">${ic('back')}第${CNN[prev.n]}单元</button>` : '<span></span>'}${next ? `<button class="sbtn" data-wu="${lv}-${next.n}">第${CNN[next.n]}单元${ic('chev')}</button>` : ''}</div>
  </div></div>`;
}
function shuffle(a) { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
async function startWQ(key) {
  const [lv, n] = key.split('-'), d = await getWords(lv), u = d.units.find(x => x.n === +n);
  const pool = unitWords(u).map(x => x.w), qs = shuffle(pool).slice(0, 10).map((w, i) => {
    const toEs = i % 2 === 0, others = shuffle(pool.filter(x => x !== w)).slice(0, 3);
    const opts = shuffle([w, ...others]);
    return { q: toEs ? w[2] : w[0], hint: toEs ? '选出对应的西语' : '选出中文意思', opts: opts.map(o => toEs ? o[0] : o[2]), a: opts.indexOf(w), w };
  });
  WQ = { key, qs, i: 0, ok: 0 }; renderWQ();
}
function renderWQ(picked) {
  const box = $('#wq'); if (!box || !WQ) return;
  const { qs, i } = WQ;
  if (i >= qs.length) {
    const sc = Math.round(WQ.ok / qs.length * 100), [lv, n] = WQ.key.split('-'), k = `${lv}-${n}`, old = S.wu[k]?.best ?? -1;
    S.wu[k] = { best: Math.max(old, sc), t: Date.now() }; save(); markDay();
    if (sc >= 80) { hapOk(); confetti(); }
    box.innerHTML = `<div class="glass wqres"><b>${sc}<small>分</small></b><span>${sc >= 80 ? '过关！本单元单词记得很牢' : '再读一遍课文和词表，然后再试一次'}</span><button class="sbtn pri" data-wqs="${WQ.key}">${ic('play')} 再测一次</button></div>`;
    return;
  }
  const q = qs[i];
  box.innerHTML = `<div class="glass wqc"><div class="wqh"><span>${i + 1} / ${qs.length}</span><span>${q.hint}</span></div><p class="wqq">${esc(q.q)}</p>
    <div class="uqo">${q.opts.map((o, k) => `<button data-wqa="${k}" class="${picked != null ? (k === q.a ? 'rt' : k === picked ? 'wr' : '') : ''}" ${picked != null ? 'disabled' : ''}>${esc(o)}</button>`).join('')}</div>
    ${picked != null ? `<p class="uqe ${picked === q.a ? 'ok' : ''}">${esc(q.w[0])}（${esc(q.w[1])}）＝ ${esc(q.w[2])}</p><button class="sbtn pri" data-wqn>${i + 1 < qs.length ? '下一题' : '看成绩'}${ic('chev')}</button>` : ''}</div>`;
}
async function toggleUStar(k, force) {
  const [, lv, n, ti, j] = k.split('|'), d = await getWords(lv), u = d.units.find(x => x.n === +n), t = u.texts[+ti], w = t.w[+j];
  if (S.words[k] && force !== true) delete S.words[k]; else S.words[k] = { w: w[0], pos: w[1], zh: w[2], eg: `第${CNN[u.n]}单元 · ${u.title}`, pid: lv, t: Date.now() };
  save();
}
function ringGo() { requestAnimationFrame(() => requestAnimationFrame(() => app.querySelectorAll('.fgc').forEach(c => c.style.strokeDashoffset = 226 * (1 - c.dataset.f)))); }

const renderBlock = b => b.h ? `<h3 class="bh">${esc(b.h)}</h3>`
  : b.p ? `<p class="bp">${esc(b.p)}</p>`
  : b.t ? `<div class="tbw"><table class="lt${b.t[0].length > 2 ? ' k' : ''}">${b.t.map((r, i) => `<tr>${r.map(c => i === 0 ? `<th>${esc(c)}</th>` : `<td>${esc(c)}</td>`).join('')}</tr>`).join('')}</table></div>`
  : b.ex ? `<div class="exl">${b.ex.map(e => `<div><b class="say">${esc(e[0])}</b><span>${esc(e[1])}</span></div>`).join('')}</div>`
  : b.tip ? `<div class="ltip"><b>易错提醒</b>${esc(b.tip)}</div>` : '';
let uq = {};
async function vUnit(id) {
  const { d, u, i } = await unitById(id); setLv(d.level);
  const pps = await papersFor(id), prev = d.units[i - 1], next = d.units[i + 1];
  uq = S.learn[id]?.ans ? { ...S.learn[id].ans } : {};
  const lo = await lessonOf('g', id);
  app.innerHTML = `<div class="view">
  <header class="top"><div class="row"><button class="back" data-go="${lo ? `#les/${lo.lv}-${lo.c.n}` : '#learn'}" aria-label="返回">${ic('back')}</button><span class="chip">${d.level}</span><h1>${lo ? `第${CNN[lo.c.n]}单元 · 语法` : `知识点 ${i + 1} / ${d.units.length}`}</h1>${learned(id) ? `<span class="kbtn" style="color:var(--green);background:light-dark(#eafaf1,#173023)">${ic('check')} 已掌握</span>` : ''}</div></header>
  <div class="wrapc">
    <div class="uhero st"><em>${esc(u.cat)}</em><h2>${esc(u.title)}</h2><i>${esc(u.es)}</i><div class="usum"><b>一句话总结</b>${esc(u.sum)}</div></div>
    <div class="glass ubody st" style="--i:1">${u.body.map(renderBlock).join('')}</div>
    <div class="sec-h"><h2>小测</h2><span id="uqs"></span></div>
    <div id="uq">${u.q.map((q, j) => uqHtml(u, q, j)).join('')}</div>
    ${pps.length ? `<div class="sec-h"><h2>考这个知识点的卷子</h2></div><div class="glass list">${pps.map(p => `<button class="row rowbtn" data-open="${esc(p.id)}"><span class="ic" style="background:var(--${p.level})">${ic('book')}</span><span class="lb">${p.level} ${pName(p)} · ${esc(p.title)}<small>${S.rec[p.id]?.done ? '已完成 · ' + S.rec[p.id].sc.tot + ' 分' : '去做卷子检验一下'}</small></span>${ic('chev')}</button>`).join('')}</div>` : ''}
    <button class="bigbtn${learned(id) ? ' done' : ''}" data-ldone="${id}">${learned(id) ? ic('check') + ' 已掌握（点一下取消）' : ic('check') + ' 学完了，标记为掌握'}</button>
    <div class="unav">${prev ? `<button class="sbtn" data-unit="${prev.id}">${ic('back')}${esc(prev.title)}</button>` : '<span></span>'}${next ? `<button class="sbtn" data-unit="${next.id}">${esc(next.title)}${ic('chev')}</button>` : ''}</div>
  </div></div>`;
  uqScore(u);
}
const seedPerm = (str, n) => { let h = 2166136261; for (const ch of str) h = Math.imul(h ^ ch.charCodeAt(0), 16777619); const a = [...Array(n).keys()]; for (let i = n - 1; i > 0; i--) { h = Math.imul(h ^ (h >>> 15), 2246822507) >>> 0; const r = h % (i + 1); [a[i], a[r]] = [a[r], a[i]]; } return a; };
const uqHtml = (u, q, j) => { const a = uq[j]; return `<div class="glass uqi st" style="--i:${j + 2}"><p>${j + 1}. ${esc(q.s)}</p><div class="uqo">${seedPerm(u.id + '#' + j, q.o.length).map(k => [q.o[k], k]).map(([o, k]) => `<button data-uq="${u.id}|${j}|${k}" class="${a != null ? (k === q.a ? 'rt' : k === a ? 'wr' : '') : ''}" ${a != null ? 'disabled' : ''}>${esc(o)}</button>`).join('')}</div>${a != null ? `<p class="uqe ${a === q.a ? 'ok' : ''}">${a === q.a ? '答对了！' : '正确答案：' + esc(q.o[q.a]) + '。'}${esc(q.e)}</p>` : ''}</div>`; };
function uqScore(u) { const n = Object.keys(uq).length, c = Object.entries(uq).filter(([j, a]) => u.q[j].a === a).length; const el = $('#uqs'); if (el) el.textContent = n ? `${c} / ${u.q.length} 正确` : `${u.q.length} 题`; return { n, c }; }
async function answerUq(uid, j, k) {
  const { u } = await unitById(uid); if (uq[j] != null) return;
  uq[j] = k; const ok = u.q[j].a === k; ok ? hapOk() : hap('HEAVY');
  const box = document.querySelectorAll('.uqi')[j]; box.outerHTML = uqHtml(u, u.q[j], j);
  const { n, c } = uqScore(u);
  S.learn[uid] = { ...(S.learn[uid] || {}), ans: { ...uq } };
  if (n === u.q.length && c >= Math.ceil(u.q.length * 2 / 3) && !learned(uid)) { S.learn[uid].done = true; toast('小测通过，已标记为掌握'); setTimeout(confetti, 200); markDay(); vUnit(uid); }
  save();
}
async function vVocabTheme(key) {
  const [lv, i] = [key.split('-')[0], +key.split('-')[1]]; setLv(lv);
  const d = await getLearn(lv), t = d.vocab[i];
  const all = t.w.every((_, j) => S.words[`L|${lv}|${i}|${j}`]);
  app.innerHTML = `<div class="view">
  <header class="top"><div class="row"><button class="back" data-go="#learn" aria-label="返回">${ic('back')}</button><span class="chip">${lv}</span><h1>主题词汇</h1></div></header>
  <div class="wrapc"><div class="uhero st"><em>${t.w.length} 个词</em><h2>${esc(t.th)}</h2><i>Vocabulario</i></div>
  <button class="bigbtn${all ? ' done' : ''}" data-vall="${key}" style="margin:14px 0">${ic('star')} ${all ? '已全部加入生词本' : '全部加入生词本'}</button>
  ${t.w.map((w, j) => { const k = `L|${lv}|${i}|${j}`; return `<div class="glass wd st" style="--i:${Math.min(j + 1, 12)}"><b>${esc(w[0])}<small>${esc(w[1])}</small>${sayW(w[0])}</b><span class="zh">${esc(w[2])}</span><i class="say">${esc(w[3])}</i><button data-lstar="${k}" aria-pressed="${!!S.words[k]}" aria-label="收藏">${ic('star')}</button></div>`; }).join('')}
  </div></div>`;
}
async function toggleLStar(k, force) {
  const [, lv, i, j] = k.split('|'), w = (await getLearn(lv)).vocab[+i].w[+j];
  if (S.words[k] && force !== true) delete S.words[k]; else S.words[k] = { w: w[0], pos: w[1], zh: w[2], eg: w[3], pid: lv, t: Date.now() };
  save();
}

/* ---------- wrong book ---------- */
let wk = '全部';
async function vWrong() {
  setLv(S.lv);
  const ents = Object.values(S.wrong).sort((a, b) => b.t - a.t), rows = [];
  for (const e of ents) {
    let p; try { p = await getPaper(e.pid); } catch { continue; }
    const o = index(p).KM[e.k]; if (!o) continue;
    const r = S.rec[e.pid] || { ans: {} }, x = r.ex?.[e.k] || p.explain?.[e.k];
    rows.push({ e, p, o, r, x, kp: x?.kp?.[0] || o.s.title });
  }
  const cnt = {}; rows.forEach(w => cnt[w.kp] = (cnt[w.kp] || 0) + 1);
  const keys = ['全部', ...Object.keys(cnt).sort((a, b) => cnt[b] - cnt[a])];
  if (!keys.includes(wk)) wk = '全部';
  const show = rows.filter(w => wk === '全部' || w.kp === wk);
  app.innerHTML = `<div class="view"><header class="ph"><div class="tt"><small>Mis errores</small><h1>错题本</h1></div><a class="sbtn" href="#teach">${ic('chat')}老师</a><div class="streak" style="color:var(--red)">${ic('bookmark')}<span data-count="${rows.length}">0</span></div></header><div class="wrapc">
  ${rows.length ? `<div class="filt">${keys.map(k => `<button data-wk="${esc(k)}" aria-pressed="${k === wk}">${esc(k)}<em>${k === '全部' ? rows.length : cnt[k]}</em></button>`).join('')}</div>` : ''}
  ${rows.length ? show.map(({ e, p, o, r, x, kp }, i) => `<div class="glass item st" style="--i:${Math.min(i, 8)};--c:var(--${p.level})" data-row="${esc(p.id + '|' + o.k)}">
    <div class="src"><span><span class="tg">${p.level}</span>　${pName(p)} · 第 ${o.num} 题 · ${esc(o.s.title)}</span><b>${esc(kp)}</b></div>
    <div class="mini">${qShort(o)}</div>
    <div class="ans"><span class="y">${ic('x')}你的 ${esc(yourTxt(o, r))}</span><span class="r">${ic('check')}正确 ${esc(rightTxt(o))}</span></div>
    ${x || o.q.e ? `<details><summary>${ic('down')}看讲解</summary><p>${esc(x?.t || o.q.e)}</p></details>` : ''}
    <div class="acts"><a class="sbtn" href="#paper/${esc(p.id)}">${ic('book')}打开试卷</a><button class="sbtn" data-unw="${esc(p.id + '|' + o.k)}">${ic('check')}已掌握</button><button class="sbtn" data-ask="${esc(`${p.level} ${pName(p)} 第 ${o.num} 题（${o.s.title}）\n${qPlain(o, p).slice(0, 300)}\n我的答案：${ansT(o, r.ans?.[o.k])}\n正确答案：${rightTxt(o)}\n我为什么错了？`)}">${ic('chat')}问老师</button></div></div>`).join('')
    : `<div class="empty st">${ic('bookmark')}<b style="color:var(--ink);font-size:17px">还没有错题</b>做完一张卷子，错的题会自动收进这里，按知识点归类。</div>`}
  </div></div>`;
  countUp(app);
}

/* ---------- word book ---------- */
let wm = 'list', fcI = 0;
function vWords() {
  setLv(S.lv);
  const ws = Object.entries(S.words).sort((a, b) => (a[1].k || 0) - (b[1].k || 0) || b[1].t - a[1].t);
  const known = ws.filter(w => w[1].k).length;
  let body;
  if (!ws.length) body = `<div class="empty st">${ic('star')}<b style="color:var(--ink);font-size:17px">生词本还是空的</b>交卷后打开「考点·词汇」，点 ★ 把重点词收进来。</div>`;
  else if (wm === 'list') body = ws.map(([k, w], i) => `<div class="glass wd st" style="--i:${Math.min(i, 10)}"><b>${esc(w.w)}<small>${esc(w.pos)}</small>${sayW(w.w)}</b><span class="zh">${esc(w.zh)}</span><i class="say">${esc(w.eg)}</i><button data-unstar="${esc(k)}" aria-label="移出生词本">${ic('x')}</button></div>`).join('');
  else {
    fcI = fcI % ws.length; const [k, w] = ws[fcI];
    body = `<div class="fcard" id="fcard"><div class="in" data-flip><div class="f"><div><b>${esc(w.w)}</b><small>${esc(w.pos)}${w.k ? ' · 已记住' : ''}</small>${sayW(w.w)}</div><span class="hint">点卡片翻面</span></div><div class="b glass"><div><span class="zh">${esc(w.zh)}</span><i>${esc(w.eg)}</i></div><span class="hint" style="color:var(--mute)">点卡片翻回去</span></div></div></div>
    <div class="fnav2"><button class="no" data-fc="0">${ic('x')}还不熟</button><button class="yes" data-fc="1" data-k="${esc(k)}">${ic('check')}记住了</button></div><p class="fcount">${fcI + 1} / ${ws.length} · 已记住 ${known}</p>`;
  }
  app.innerHTML = `<div class="view"><header class="ph"><div class="tt"><small>Mi vocabulario</small><h1>生词本</h1></div><div class="streak" style="color:#e0a400">${ic('star')}<span data-count="${ws.length}">0</span></div></header><div class="wrapc">
  ${ws.length ? `<div class="seg2 glass" style="--n:2;--x:${wm === 'list' ? 0 : 1}"><span class="ind"></span><button data-wm="list" aria-pressed="${wm === 'list'}">列表</button><button data-wm="cards" aria-pressed="${wm === 'cards'}">卡片复习</button></div>` : ''}
  ${body}</div></div>`;
  countUp(app);
}

/* ---------- settings ---------- */
const setOpen = {};
function vSettings(still) {
  setLv(S.lv);
  const y = scrollY, m = S.tch.me, done = Object.values(S.rec).filter(r => r.done), avg = done.length ? Math.round(done.reduce((n, r) => n + (r.sc?.tot || 0), 0) / done.length) : 0, lrn = Object.keys(S.srs).length + Object.keys(S.ck.srs).length;
  const seg = (k, cur, opts) => `<div class="seg3">${opts.map(([v, n]) => `<button data-sset="${k}|${v}" aria-pressed="${String(cur) === String(v)}">${n}</button>`).join('')}</div>`;
  const row = (icn, col, t, sub, right, o = {}) => `<${o.go ? `a href="${o.go}"` : 'div'} class="srow${o.col ? ' col' : ''}">${icn ? `<span class="sic" style="--c:${col}">${ic(icn)}</span>` : ''}<span class="slb"><b>${t}</b>${sub ? `<small>${sub}</small>` : ''}</span>${right || ''}${o.go ? ic('chev', 'i sgo') : ''}</${o.go ? 'a' : 'div'}>`;
  const grp = (t, rows, note) => `<section class="sgrp st"><h2>${t}</h2><div class="glass slist">${rows}</div>${note ? `<p>${note}</p>` : ''}</section>`;
  const fold = (id, icn, col, t, sub, ok, body) => `<details class="sfold" data-fold="${id}" ${setOpen[id] ?? !ok ? 'open' : ''}><summary class="srow"><span class="sic" style="--c:${col}">${ic(icn)}</span><span class="slb"><b>${t}</b><small>${sub}</small></span><span class="sst ${ok ? 'ok' : ''}">${ok ? '已开启' : '未设置'}</span>${ic('down', 'i sgo')}</summary><div class="sin">${body}</div></details>`;
  const key = !!S.set.key, th = PHOTO && S.ap.bg === 'photo';
  app.innerHTML = `<div class="view setv${still ? ' still' : ''}"><header class="ph"><div class="tt"><small>Ajustes</small><h1>设置</h1></div></header><div class="wrapc">
  <div class="glass scardp st"><div class="sp1"><span class="sava">${esc((m.nick || 'Ñ').slice(0, 1))}</span><span class="slb"><b>${esc(m.nick || '你好')}</b><small>正在学 ${S.lv} ${LVN[S.lv]}</small></span><a class="sbtn" href="#tme">编辑</a></div>
    <div class="sp3"><div><b>${streak()}</b><small>连续天数</small></div><div><b>${done.length}</b><small>做完的卷子</small></div><div><b>${avg || '–'}</b><small>平均分</small></div><div><b>${lrn}</b><small>词和句块</small></div></div></div>
  ${grp('学习', row('cap', '#22b58a', '当前等级', '', seg('lv', S.lv, LV.map(l => [l, l])))
    + row('star', '#e0a400', '每天新单词', '', seg('daily', S.vset.daily, [5, 10, 20, 30].map(n => [n, n])))
    + row('swap', '#3a8dff', '每天新搭配', '', seg('ck', S.ck.daily, [3, 5, 10].map(n => [n, n])))
    + row('cal', '#ff6a4d', '学习计划', S.tch.plan ? `${tDay(tFromIso(S.tch.plan.end))} 前学完 ${S.tch.plan.goal}` : '还没有排', '', { go: '#tplan' })
    + row('tune', '#8b5cf6', '老师设置', [m.style, m.len].filter(Boolean).join(' · ') || '语气、讲法和记忆', '', { go: '#tme' }))}
  ${grp('外观', row('image', '#ff4f9a', '壁纸', S.ap.bg === 'photo' ? '我的照片' : (BG[S.ap.bg] || BG.cloud).n, `<span class="wthumb" id="sth"></span>`, { go: '#wall' })
    + row('layers', '#30b0c7', '壁纸显示在', '', seg('where', S.ap.where, [['home', '只在主页'], ['all', '所有页面']]))
    + row('moon', '#5856d6', '深浅色', '', seg('theme', S.ap.theme, [['auto', '自动'], ['light', '浅色'], ['dark', '深色']]))
    + row('spark', '#ff9f0a', '动画效果', '', seg('motion', S.set.motion, [['auto', '跟随系统'], ['full', '开'], ['less', '减弱']])), rmq.matches && S.set.motion === 'auto' ? '你的手机开了「减弱动态效果」，所以现在动画是减弱的。想看完整动画就选「开」。' : '')}
  ${grp('朗读', row('vol', '#34c759', '语速', '', `<div class="seg3">${[[0.75, '慢'], [1, '正常'], [1.25, '快']].map(([k, n]) => `<button data-spd2="${k}" aria-pressed="${S.set.spd === k}">${n}</button>`).join('')}</div>`)
    + row('play', '#0a84ff', '点句子朗读', '点课文里的任意一句就读出来', `<input type="checkbox" class="sw" id="saytap" ${S.set.tap ? 'checked' : ''} aria-label="点句子朗读">`)
    + row('book', '#af52de', '点词查词', '点课文和阅读里的词，弹出释义', `<input type="checkbox" class="sw" id="vlook" ${S.set.look ? 'checked' : ''} aria-label="点词查词">`))}
  ${grp('服务', fold('ai', 'key', '#3a8dff', 'DeepSeek', key ? '批改、讲解和老师都在用' : '填写后才能批改和问老师', key,
      `<label class="sfd"><span>API key</span><input id="k" type="password" value="${esc(S.set.key || '')}" placeholder="sk-…" autocomplete="off" autocapitalize="off" spellcheck="false"></label>
       <label class="sfd"><span>模型</span><input id="md" type="text" value="${esc(S.set.model || 'deepseek-flash')}" autocomplete="off" autocapitalize="off" spellcheck="false"></label>
       <button class="sbtn swide" id="testai">测试连接</button><p class="msg" id="msg"></p>`)
    + (SY.token ? fold('sync', 'sync', '#34c759', '手机和电脑同步', `<span id="sstate">${syncState()}</span>`, true,
      `<p class="snote">同步做题记录、错题、单词、句块、老师的记忆和计划。壁纸、外观和 API key 每台设备单独设置。</p><div class="s2"><button class="sbtn pri" id="ghnow">立即同步</button><button class="sbtn sred" id="ghoff">关闭同步</button></div>`)
    : fold('sync', 'sync', '#8e8e93', '手机和电脑同步', '用 GitHub 令牌，两边填同一个', false,
      `<label class="sfd"><span>令牌</span><input id="ghtok" type="password" placeholder="ghp_…" autocomplete="off" autocapitalize="off" spellcheck="false"></label><div class="s2"><button class="sbtn" id="ghurl">复制获取链接</button><button class="sbtn pri" id="ghgo">连接</button></div><p class="snote">在浏览器登录 GitHub，打开链接，拉到底点 Generate token，把生成的令牌粘贴到上面。只勾选 <b>gist</b> 一项。</p><p class="msg" id="smsg"></p>`)))}
  ${grp('App', row('again', '#5856d6', '版本', '<span id="upst"></span>', `<button class="sbtn" id="upnow">检查更新</button>`)
    + row('copy', '#30b0c7', '备份数据', '复制后粘贴到备忘录保存', `<button class="sbtn" id="copyback">复制</button>`)
    + row('trash', '#ff3b30', '清空做题记录', '分数、错题和打卡，清空后找不回来', `<button class="sbtn sred" id="clearrec">清空</button>`))}
  <p class="about">西语试卷 · 新内容和修复会自动更新</p></div></div>`;
  const t = $('#sth'); if (t) t.style.background = bgCss();
  paintUp();
  if (still) scrollTo(0, y);
}
document.addEventListener('toggle', e => { const d = e.target; if (d.dataset?.fold && d.isConnected) setOpen[d.dataset.fold] = d.open; }, true);
document.addEventListener('click', e => {
  const b = e.target.closest?.('[data-sset]'); if (!b) return; const [k, v] = b.dataset.sset.split('|'); hap();
  if (k === 'lv') { S.lv = v; S.vset.lv = v; } else if (k === 'daily') S.vset.daily = +v; else if (k === 'ck') S.ck.daily = +v; else if (k === 'motion') { S.set.motion = v; applyMotion(); } else S.ap[k] = v;
  save(); applyAp(); if (location.hash === '#wall') vWall(true); else vSettings(true);
});

/* ---------- wallpapers ---------- */
const idb = (() => {
  let dbp;
  const open = () => dbp ??= new Promise((ok, no) => { const r = indexedDB.open('sxwall', 1); r.onupgradeneeded = () => r.result.createObjectStore('w', { keyPath: 'id' }); r.onsuccess = () => ok(r.result); r.onerror = () => no(r.error); });
  const tx = async (mode, f) => { const db = await open(); return new Promise((ok, no) => { const t = db.transaction('w', mode), req = f(t.objectStore('w')); t.oncomplete = () => ok(req?.result); t.onerror = () => no(t.error); }); };
  return { all: () => tx('readonly', s => s.getAll()), put: v => tx('readwrite', s => s.put(v)), del: id => tx('readwrite', s => s.delete(id)) };
})();
let WALLS = null;
async function walls() {
  if (WALLS) return WALLS;
  try { WALLS = (await idb.all()).sort((a, b) => b.t - a.t); } catch { WALLS = []; }
  if (!WALLS.length && PHOTO && !S.ap.migrated) { const w = { id: 'w' + Date.now(), t: Date.now(), orig: PHOTO, out: PHOTO, thumb: await thumbOf(PHOTO), mode: 'crop', z: 1, x: 0, y: 0, blur: S.ap.blur || 0, dim: S.ap.dim ?? 20 }; WALLS = [w]; try { await idb.put(w); } catch {} S.ap.pid = w.id; S.ap.migrated = 1; save(); }
  return WALLS;
}
if (!PHOTO && S.ap?.bg === 'photo' && S.ap.pid) setTimeout(() => walls().then(ws => { const w = ws.find(x => x.id === S.ap.pid); if (w) { PHOTO = w.out; apLast = ''; applyAp(); } }), 0);
async function thumbOf(src, w = 240) {
  const img = new Image(); await new Promise((ok, no) => { img.onload = ok; img.onerror = no; img.src = src; });
  const c = document.createElement('canvas'), s = w / img.naturalWidth; c.width = w; c.height = Math.round(img.naturalHeight * s);
  c.getContext('2d').drawImage(img, 0, 0, c.width, c.height); return c.toDataURL('image/jpeg', .8);
}
const curWall = () => S.ap.bg === 'photo' ? (WALLS || []).find(w => w.id === S.ap.pid) : null;
function bgCss() { const b = BG[S.ap.bg]; return S.ap.bg === 'photo' && PHOTO ? `center / cover no-repeat url("${PHOTO}")` : (b || BG.cream).v; }
async function useWall(w) {
  S.ap.bg = 'photo'; S.ap.pid = w.id; S.ap.blur = w.blur || 0; S.ap.dim = w.dim ?? 20;
  PHOTO = w.out; try { localStorage.setItem('sxbg', PHOTO); } catch { try { localStorage.removeItem('sxbg'); } catch {} }
  apLast = ''; save(); applyAp();
}
let wtab = null, wSaveT;
const wallSaveSoon = w => { clearTimeout(wSaveT); wSaveT = setTimeout(() => idb.put(w).catch(() => {}), 400); };
function prevPaint() {
  const p = $('#wprev'); if (!p) return;
  const photo = S.ap.bg === 'photo' && PHOTO; p.classList.toggle('clear', S.ap.ui === 'clear'); p.classList.toggle('glassy', S.ap.ui !== 'clear');
  p.querySelector('.wpb').style.background = bgCss();
  p.querySelector('.wpb').style.filter = `blur(${photo ? S.ap.blur * .55 : 0}px)`;
  p.querySelector('.wpv').style.setProperty('--dim', photo ? S.ap.dim / 100 : 0);
}
async function vWall(still) {
  setLv(S.lv);
  const ws = await walls(), a = S.ap, cw = curWall(), y = scrollY;
  wtab ??= a.bg === 'photo' ? 'mine' : 'preset';
  const seg = (attr, cur, opts) => `<div class="seg3">${opts.map(([k, n]) => `<button ${attr}="${k}" aria-pressed="${cur === k}">${n}</button>`).join('')}</div>`;
  const name = a.bg === 'photo' ? '我的照片' : (BG[a.bg] || BG.cream).n;
  app.innerHTML = `<div class="view${still ? ' still' : ''}">
  <header class="top"><div class="row"><button class="back" data-go="#settings" aria-label="返回">${ic('back')}</button><h1>壁纸与外观</h1></div></header>
  <div class="wrapc">
    <div class="wstage st"><div class="wprev" id="wprev"><div class="wpb"></div><div class="wpv"></div>
      <div class="wpu"><div class="wps"><span>9:41</span><span>●●●</span></div><div class="wpd"><b>15</b><span>martes<br>diciembre</span></div>
      <div class="wph"></div><div class="wpg"><i class="glass"></i><i class="glass"></i><i class="glass"></i><i class="glass"></i></div><div class="wpt"></div></div></div>
      <div class="wmeta"><b>${esc(name)}</b><span>${a.ui === 'clear' ? '全透明卡片' : '毛玻璃卡片'} · ${{ auto: '自动', light: '浅色', dark: '深色' }[a.theme]}</span></div></div>
    <div class="seg2 glass st" style="--n:2;--x:${wtab === 'preset' ? 0 : 1};--i:1"><span class="ind"></span><button data-wtab="preset" aria-pressed="${wtab === 'preset'}">预设</button><button data-wtab="mine" aria-pressed="${wtab === 'mine'}">我的照片 ${ws.length ? `<em class="cnt">${ws.length}</em>` : ''}</button></div>
    ${wtab === 'preset'
      ? `<div class="wgrid st" style="--i:2">${Object.entries(BG).map(([k, b]) => `<button class="wt${a.bg === k ? ' on' : ''}" data-bg="${k}" style="background:${b.v}"><span class="wn" style="color:${b.s === 'dark' ? '#fff' : '#222'}">${b.n}</span>${a.bg === k ? `<span class="wck">${ic('check')}</span>` : ''}</button>`).join('')}</div>`
      : `<div class="wgrid st" style="--i:2"><label class="wt wadd">${ic('plus')}<span>添加照片</span><small>可存多张</small><input type="file" accept="image/*" data-bgup></label>
        ${ws.map(w => `<div class="wt${cw && cw.id === w.id ? ' on' : ''}" style="background:center/cover url(&quot;${w.thumb}&quot;)"><button class="wsel" data-wsel="${w.id}" aria-label="使用这张"></button>${cw && cw.id === w.id ? `<span class="wck">${ic('check')}</span>` : ''}<span class="wtag">${w.mode === 'fit' ? '自适应' : '裁剪'}</span><button class="wact" data-wedit="${w.id}" aria-label="编辑">${ic('crop')}</button><button class="wact wdel" data-wdel="${w.id}" aria-label="删除">${ic('trash')}</button></div>`).join('')}</div>
        ${ws.length ? '' : `<p class="xn" style="margin-top:12px">照片只保存在这台手机上，可以存多张随时切换</p>`}`}
    ${cw ? `<p class="grp">照片调整</p><div class="glass list st" style="--i:3">
      <div class="row"><span class="ic" style="background:#5ac8fa">${ic('drop')}</span><span class="lb">模糊</span><input type="range" min="0" max="30" value="${a.blur}" data-ap="blur"><span class="val">${a.blur}</span></div>
      <div class="row"><span class="ic" style="background:#8e8e93">${ic('image')}</span><span class="lb">遮罩<small>让文字更清楚</small></span><input type="range" min="0" max="70" value="${a.dim}" data-ap="dim"><span class="val">${a.dim}%</span></div>
      <button class="row rowbtn" data-wedit="${cw.id}"><span class="ic" style="background:#ff9f0a">${ic('crop')}</span><span class="lb">重新裁剪 / 自适应<small>从原图重新调整</small></span>${ic('chev')}</button></div>` : ''}
    <p class="grp">界面</p>
    <div class="glass list st" style="--i:4">
      <div class="row"><span class="ic" style="background:#0a84ff">${ic('layers')}</span><span class="lb">卡片风格<small>${a.ui === 'clear' ? '完整看到壁纸' : '文字更清楚'}</small></span>${seg('data-uis', a.ui, [['glass', '毛玻璃'], ['clear', '全透明']])}</div>
      <div class="row"><span class="ic" style="background:#5856d6">${ic('moon')}</span><span class="lb">外观</span>${seg('data-th', a.theme, [['auto', '自动'], ['light', '浅色'], ['dark', '深色']])}</div>
      <div class="row"><span class="ic" style="background:#30b0c7">${ic('image')}</span><span class="lb">壁纸显示在</span><div class="seg3">${[['home', '只在主页'], ['all', '所有页面']].map(([k, n]) => `<button data-sset="where|${k}" aria-pressed="${a.where === k}">${n}</button>`).join('')}</div></div>
      ${a.where === 'all' ? `<div class="row"><span class="ic" style="background:#34c759">${ic('desk')}</span><span class="lb">做题时也显示壁纸<small>只在试卷纸外面</small></span><input type="checkbox" class="sw" data-desk ${a.desk ? 'checked' : ''}></div>` : ''}
    </div>
  </div></div>`;
  prevPaint();
  if (still) scrollTo(0, y);
}
async function addWall(file) {
  try {
    const url = URL.createObjectURL(file), img = new Image();
    await new Promise((ok, no) => { img.onload = ok; img.onerror = no; img.src = url; });
    const sc = Math.min(1, 4096 / Math.max(img.naturalWidth, img.naturalHeight), Math.sqrt(16e6 / (img.naturalWidth * img.naturalHeight))), c = document.createElement('canvas');
    c.width = Math.round(img.naturalWidth * sc); c.height = Math.round(img.naturalHeight * sc);
    c.getContext('2d').drawImage(img, 0, 0, c.width, c.height); URL.revokeObjectURL(url);
    const orig = c.toDataURL('image/jpeg', .92);
    const r = await openCrop(orig, {}); if (!r) return;
    const w = { id: 'w' + Date.now(), t: Date.now(), orig, ...r, thumb: await thumbOf(r.out), blur: 0, dim: 8 };
    await idb.put(w); WALLS = [w, ...(WALLS || [])]; await useWall(w); wtab = 'mine'; hapOk(); vWall(true);
  } catch (e) { toast('照片保存失败，可能是存储空间不足'); }
}
async function editWall(id) {
  const w = (await walls()).find(x => x.id === id); if (!w) return;
  const r = await openCrop(w.orig, w); if (!r) return;
  Object.assign(w, r, { thumb: await thumbOf(r.out) }); await idb.put(w).catch(() => {});
  await useWall(w); hapOk(); vWall(true);
}
async function delWall(id, btn) {
  if (!btn.dataset.arm) { btn.dataset.arm = 1; btn.classList.add('arm'); hap('MEDIUM'); toast('再点一次删除这张壁纸'); setTimeout(() => { btn.dataset.arm = ''; btn.classList.remove('arm'); }, 3000); return; }
  await idb.del(id).catch(() => {}); WALLS = WALLS.filter(w => w.id !== id);
  if (S.ap.pid === id) { S.ap.bg = 'cream'; S.ap.pid = null; PHOTO = null; try { localStorage.removeItem('sxbg'); } catch {} apLast = ''; save(); applyAp(); }
  hap(); vWall(true);
}

/* crop: returns {mode, z, x, y, out} or null */
let CROP = null;
function openCrop(src, init) {
  return new Promise(async resolve => {
    const img = new Image();
    await new Promise((ok, no) => { img.onload = ok; img.onerror = no; img.src = src; });
    const W = img.naturalWidth, H = img.naturalHeight;
    const box = document.createElement('div'); box.id = 'crop';
    box.innerHTML = `<div class="cr-h"><button data-cr="cancel">取消</button><b>调整壁纸</b><button class="ok" data-cr="ok">完成</button></div>
      <div class="cr-st"><div class="cr-fr"><canvas class="cr-fit"></canvas><div class="cr-mock"><i></i><i></i><i></i></div></div></div>
      <div class="cr-f"><div class="seg3 cr-m"><button data-crm="crop" aria-pressed="true">裁剪</button><button data-crm="fit" aria-pressed="false">自适应</button></div>
      <div class="cr-zr"><span class="cr-z">${ic('image')}</span><input type="range" min="1" max="4" step="0.01" value="1" aria-label="缩放"><span class="cr-z" style="font-size:20px">${ic('image')}</span></div>
      <p class="cr-tip">单指拖动，双指或滑块缩放</p></div>`;
    document.body.appendChild(box);
    const st = box.querySelector('.cr-st'), fr = box.querySelector('.cr-fr'), rng = box.querySelector('input[type=range]');
    img.className = 'cr-img'; st.insertBefore(img, fr);
    await new Promise(r => requestAnimationFrame(r));
    const r = st.getBoundingClientRect(), ar = innerWidth / innerHeight;
    let fh = r.height * .88, fw = fh * ar; if (fw > r.width * .88) { fw = r.width * .88; fh = fw / ar; }
    fr.style.width = fw + 'px'; fr.style.height = fh + 'px';
    const base = Math.max(fw / W, fh / H);
    CROP = { img, W, H, fw, fh, base, z: init.z || 1, x: (init.x || 0) * fw, y: (init.y || 0) * fh, mode: 'crop', box, resolve };
    rng.value = CROP.z;
    const clamp = () => { const s = CROP.base * CROP.z, mx = (W * s - fw) / 2, my = (H * s - fh) / 2; CROP.x = Math.max(-mx, Math.min(mx, CROP.x)); CROP.y = Math.max(-my, Math.min(my, CROP.y)); };
    const draw = () => { clamp(); const s = CROP.base * CROP.z; img.style.width = W * s + 'px'; img.style.height = H * s + 'px'; img.style.transform = `translate(calc(-50% + ${CROP.x}px), calc(-50% + ${CROP.y}px))`; };
    draw();
    if (init.mode === 'fit') setCropMode('fit');
    const pts = new Map(); let d0 = 0, z0 = 1;
    st.addEventListener('pointerdown', e => { if (CROP.mode !== 'crop') return; e.preventDefault(); st.setPointerCapture(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]); box.classList.add('drag'); if (pts.size === 2) { const [a, b] = [...pts.values()]; d0 = Math.hypot(a[0] - b[0], a[1] - b[1]) || 1; z0 = CROP.z; } });
    st.addEventListener('pointermove', e => {
      if (!pts.has(e.pointerId)) return;
      const p = pts.get(e.pointerId);
      if (pts.size === 1) { CROP.x += e.clientX - p[0]; CROP.y += e.clientY - p[1]; }
      pts.set(e.pointerId, [e.clientX, e.clientY]);
      if (pts.size === 2) { const [a, b] = [...pts.values()]; CROP.z = Math.max(1, Math.min(4, z0 * Math.hypot(a[0] - b[0], a[1] - b[1]) / d0)); rng.value = CROP.z; }
      draw();
    });
    const up = e => { pts.delete(e.pointerId); if (!pts.size) box.classList.remove('drag'); };
    st.addEventListener('pointerup', up); st.addEventListener('pointercancel', up);
    rng.addEventListener('input', () => { CROP.z = +rng.value; draw(); });
  });
}
/* smooth blur without ctx.filter (WKWebView does not support it) */
function boxBlur(cv, r, passes = 3) {
  const g = cv.getContext('2d'), w = cv.width, h = cv.height, id = g.getImageData(0, 0, w, h), d = id.data, t = new Uint8ClampedArray(d.length);
  const pass = (src, dst, horiz) => {
    const n = horiz ? w : h, m = horiz ? h : w, div = 2 * r + 1;
    for (let j = 0; j < m; j++) {
      let s0 = 0, s1 = 0, s2 = 0;
      const idx = i => { i = i < 0 ? 0 : i >= n ? n - 1 : i; return (horiz ? j * w + i : i * w + j) * 4; };
      for (let i = -r; i <= r; i++) { const k = idx(i); s0 += src[k]; s1 += src[k + 1]; s2 += src[k + 2]; }
      for (let i = 0; i < n; i++) {
        const k = idx(i); dst[k] = s0 / div; dst[k + 1] = s1 / div; dst[k + 2] = s2 / div; dst[k + 3] = 255;
        const a = idx(i - r), b = idx(i + r + 1); s0 += src[b] - src[a]; s1 += src[b + 1] - src[a + 1]; s2 += src[b + 2] - src[a + 2];
      }
    }
  };
  for (let p = 0; p < passes; p++) { pass(d, t, true); pass(t, d, false); }
  g.putImageData(id, 0, 0);
}
function upscale(src, w, h) {
  let cur = src;
  while (cur.width * 2 < w || cur.height * 2 < h) {
    const n = document.createElement('canvas'); n.width = Math.min(w, cur.width * 2); n.height = Math.min(h, cur.height * 2);
    const g = n.getContext('2d'); g.imageSmoothingEnabled = true; g.imageSmoothingQuality = 'high'; g.drawImage(cur, 0, 0, n.width, n.height); cur = n;
  }
  return cur;
}
function fitCanvas(c, w, h) {
  const { img, W, H } = CROP; c.width = w; c.height = h;
  const x = c.getContext('2d'); x.imageSmoothingEnabled = true; x.imageSmoothingQuality = 'high';
  // 1) soft background: tiny cover-crop, heavy blur, smooth step upscale
  // the gaps continue the photo's own edge colours (stretched edge strips), then everything is blurred smooth
  const sm = document.createElement('canvas'); sm.width = 64; sm.height = Math.max(24, Math.round(64 * h / w));
  const sg = sm.getContext('2d'), k = Math.min(sm.width / W, sm.height / H), iw = W * k, ih = H * k, ox = (sm.width - iw) / 2, oy = (sm.height - ih) / 2;
  sg.imageSmoothingQuality = 'high';
  if (oy > 0.5) { const st = H * .06; sg.drawImage(img, 0, 0, W, st, ox, 0, iw, oy + 1); sg.drawImage(img, 0, H - st, W, st, ox, oy + ih - 1, iw, sm.height - oy - ih + 1); }
  if (ox > 0.5) { const st = W * .06; sg.drawImage(img, 0, 0, st, H, 0, oy, ox + 1, ih); sg.drawImage(img, W - st, 0, st, H, ox + iw - 1, oy, sm.width - ox - iw + 1, ih); }
  sg.drawImage(img, ox, oy, iw, ih);
  boxBlur(sm, 5, 3);
  x.drawImage(upscale(sm, w, h), 0, 0, w, h);
  // gentle tone so the photo stands out
  const tone = x.createLinearGradient(0, 0, 0, h); tone.addColorStop(0, 'rgba(0,0,0,.06)'); tone.addColorStop(.5, 'rgba(0,0,0,0)'); tone.addColorStop(1, 'rgba(0,0,0,.10)');
  x.fillStyle = tone; x.fillRect(0, 0, w, h);
  // 2) whole photo with feathered edges that melt into the background
  const s = Math.min(w / W, h / H), dw = Math.round(W * s), dh = Math.round(H * s);
  const ph = document.createElement('canvas'); ph.width = dw; ph.height = dh;
  const pg = ph.getContext('2d'); pg.imageSmoothingQuality = 'high'; pg.drawImage(img, 0, 0, dw, dh);
  pg.globalCompositeOperation = 'destination-in';
  const vert = dh < h - 2, f = (vert ? dh : dw) * .14;
  const m = vert ? pg.createLinearGradient(0, 0, 0, dh) : pg.createLinearGradient(0, 0, dw, 0), L = vert ? dh : dw;
  m.addColorStop(0, 'rgba(0,0,0,0)'); m.addColorStop(f / L, 'rgba(0,0,0,1)'); m.addColorStop(1 - f / L, 'rgba(0,0,0,1)'); m.addColorStop(1, 'rgba(0,0,0,0)');
  pg.fillStyle = m; pg.fillRect(0, 0, dw, dh);
  x.drawImage(ph, Math.round((w - dw) / 2), Math.round((h - dh) / 2));
}
const screenPx = () => { const d = Math.min(3, devicePixelRatio || 2); return [Math.round(innerWidth * d), Math.round(innerHeight * d)]; };
function setCropMode(m) {
  if (!CROP) return; CROP.mode = m;
  const b = CROP.box; b.classList.toggle('fit', m === 'fit');
  b.querySelectorAll('[data-crm]').forEach(x => x.setAttribute('aria-pressed', x.dataset.crm === m));
  b.querySelector('.cr-tip').textContent = m === 'fit' ? '整张照片完整显示，边缘自然融入柔和背景' : '单指拖动，双指或滑块缩放';
  if (m === 'fit') { const c = b.querySelector('.cr-fit'), d = devicePixelRatio || 2; fitCanvas(c, Math.round(CROP.fw * d), Math.round(CROP.fh * d)); }
}
function finishCrop(ok) {
  const box = $('#crop'); if (!box || !CROP) return;
  const C = CROP; let res = null;
  if (ok) {
    const { img, W, H, fw, fh, base, z, x, y } = C, c = document.createElement('canvas');
    const [ow] = screenPx(), oh = Math.round(ow * fh / fw);
    if (C.mode === 'fit') fitCanvas(c, ow, oh);
    else {
      const s = base * z, sw = fw / s, sh = fh / s, sx = W / 2 - (fw / 2 + x) / s, sy = H / 2 - (fh / 2 + y) / s;
      c.width = ow; c.height = oh;
      const g = c.getContext('2d'); g.imageSmoothingEnabled = true; g.imageSmoothingQuality = 'high';
      // downscale in halves for a crisp result when the source is much larger
      let src = img, rx = sx, ry = sy, rw = sw, rh = sh;
      while (rw / 2 > ow) { const t = document.createElement('canvas'); t.width = Math.round(rw / 2); t.height = Math.round(rh / 2); const tg = t.getContext('2d'); tg.imageSmoothingQuality = 'high'; tg.drawImage(src, rx, ry, rw, rh, 0, 0, t.width, t.height); src = t; rx = 0; ry = 0; rw = t.width; rh = t.height; }
      g.drawImage(src, rx, ry, rw, rh, 0, 0, ow, oh);
    }
    res = { mode: C.mode, z: C.z, x: C.x / fw, y: C.y / fh, out: c.toDataURL('image/jpeg', .93) };
  }
  box.classList.add('out'); setTimeout(() => box.remove(), 250); CROP = null; C.resolve(res);
}

/* ---------- paper ---------- */
async function openPaper(id) {
  app.innerHTML = `<div class="paperload view"><svg class="pencil" viewBox="0 0 64 64"><path d="M6 40c8-14 14-14 18 0s10 14 18 0 12-10 16-4"/></svg>正在铺开试卷…</div>`;
  const t1 = performance.now();
  const paper = await getPaper(id);
  await Promise.race([document.fonts?.ready, new Promise(r => setTimeout(r, 1500))]);
  await new Promise(r => setTimeout(r, Math.max(0, 450 - (performance.now() - t1))));
  if (!location.hash.startsWith('#paper/' + id)) return;
  P = paper; setLv(P.level); S.last = id;
  ({ K, KM } = index(P));
  R = S.rec[id] ??= { ans: {}, done: false, essay: '', time: 0, v: 2 };
  if (migRec(P, R)) save();
  if (R.done) { grade(); updateWrong(); save(); }
  uz = 1; ft = 0; fi = 0; xk = null; armed = false;
  app.innerHTML = `
  <header class="top"><div class="row">
    <button class="back" id="back" aria-label="返回">${ic('back')}</button><span class="chip">${P.level}</span>
    <h1>${pName(P)} · ${esc(P.title)}</h1><span class="timer" id="timer"></span><button class="kbtn" id="openkd">考点·词汇</button>
  </div></header>
  <main id="desk"><div id="book"></div></main>
  <div class="zm"><button id="zin" aria-label="放大">+</button><button class="z0" id="z0" aria-label="适应宽度">适应</button><button id="zout" aria-label="缩小">−</button></div>
  <nav class="dock"><div class="row"><div class="prog"><small id="progT"></small><i id="progB"></i></div>
    <button class="dk al" id="openfx">对照作答</button><button class="dk go" id="submit">${R.done ? '成绩' : '交卷'}</button></div></nav>
  <div id="fx" class="ov" role="dialog" aria-modal="true" aria-label="对照作答">
    <div class="xh"><b>对照作答</b><button class="x" id="fxx" aria-label="关闭">✕</button></div>
    <div class="tabs" id="tabs"></div><div class="fp" id="fp"></div><div class="dr" id="dr" aria-hidden="true"><i></i></div><div class="fc" id="fc"></div>
  </div>
  <div id="xp" class="ov" role="dialog" aria-modal="true" aria-label="逐题讲解">
    <div class="xh"><b>逐题讲解</b><div class="xf" role="group" aria-label="筛选"><button id="xf-bad">只看错题</button><button id="xf-all">全部</button></div><button class="x" id="xpx" aria-label="关闭">✕</button></div>
    <div class="xb" id="xb"></div>
  </div>
  <div id="kd" class="ov" role="dialog" aria-modal="true" aria-label="考点与词汇">
    <div class="xh"><b>本卷考点 · 重点词汇</b><button class="x" id="kdx" aria-label="关闭">✕</button></div><div class="xb" id="kb"></div>
  </div>
  <div class="res" id="res" role="dialog" aria-modal="true" aria-label="成绩"><div class="card">
    <h3>本卷得分</h3><div class="big"><b id="bigN">0</b><span id="bigM"></span></div><div class="bars" id="bars"></div><p class="mist" id="mist"></p>
    <div class="btns"><button id="redo">重做</button><button id="review">看卷面</button><button class="pri" id="toxp">逐题讲解</button></div>
  </div></div>`;
  paginate(); prog(); dragInit();
  if (R.done && S.set.key && K.some(o => o.s.type === 'qa' && !R.qa?.[o.k])) gradeQA();
  t0 = Date.now() - (R.time || 0) * 1000; showTime();
  tick = setInterval(showTime, 1000);
  document.fonts?.ready.then(() => { if (P) paginate(); });
}
function leavePaper() {
  if (!P) return;
  clearInterval(tick);
  if (!R.done) R.time = Math.floor((Date.now() - t0) / 1000);
  save(); P = null; document.body.style.overflow = '';
}
function showTime() { const s = R.done ? (R.time || 0) : Math.floor((Date.now() - t0) / 1000); const el = $('#timer'); if (el) el.textContent = String(s / 60 | 0).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0'); }
const maxSec = si => { const s = P.sections[si]; return s.type === 'essay' ? s.pts : K.filter(o => o.si === si).length * s.pts; };
const total = () => P.sections.reduce((a, _, si) => a + maxSec(si), 0);

/* render helpers */
const stem = s => (s || '').replace('___', '<span class="ul"></span>');
const cols = o => { const m = Math.max(...o.map(x => strip(x).length)); return m <= 11 ? 'c4' : m <= 26 ? 'c2' : 'c1'; };
const ocl = (k, i) => (R.ans[k] === i ? ' sel' : '') + (R.done && KM[k].q.a === i ? ' rt' : '');
const opts = (k, o) => `<div class="op ${cols(o)}">` + o.map((x, i) => `<button class="o${ocl(k, i)}" data-k="${k}" data-i="${i}">${L[i]}. ${x}</button>`).join('') + '</div>';
const letters = (k, n) => `<div class="op c7">` + Array.from({ length: n }, (_, i) => `<button class="o${ocl(k, i)}" data-k="${k}" data-i="${i}">${L[i]}</button>`).join('') + '</div>';
const ok = k => R.res?.[k] === 1;
const mk = k => R.done ? `<span class="mk">${ok(k) ? '✓' : R.res?.[k] === .5 ? '½' : '✗'}</span>` : '';
const ex = k => { const o = KM[k]; return R.done && !ok(k) && choice(o.s.type) ? `<div class="ex">${L[o.q.a]}　${o.q.e || ''}</div>` : ''; };
const qb = (k, pre = '') => { const o = KM[k]; return `${pre}<div class="q" data-q="${k}"><p><span class="n">${o.num}.</span><span class="qst" data-qst="${k}">${stem(o.q.s)}</span>${qsay(k)}${mk(k)}</p>${opts(k, o.q.o)}${ex(k)}</div>`; };
const bin = k => { const o = KM[k], i = R.ans[k]; return i == null ? o.num : `<small>${o.num}</small><span class="pen">${o.s.type === 'seven' ? L[i] : o.q.o[i]}</span>`; };
const blanks = (p, si, cur) => p.replace(/\{(\d+)\}/g, (_, d) => { const k = `${si}-${d}`; return `<span class="cb${cur === k ? ' cur' : ''}" data-bl="${k}">${bin(k)}</span>`; });
/* tap-to-hear for question stems & options (one voice) */
const qsay = k => `<button class="qsay" data-qsay="${k}" aria-label="朗读本题">${ic('vol')}</button>`;
function qStemText(o) {
  const t = o.s.type, s = o.q.s || '';
  const fill = t === 'wordbank' ? [].concat(o.q.a)[0] : choice(t) && o.q.o ? o.q.o[o.q.a] : '';
  return SAY.clean(R.done && fill ? s.replace(/_{3,}/g, fill) : s.replace(/_{3,}/g, '…'));
}
function qItems(k, withOpts) {
  const o = KM[k]; if (!o) return [];
  const ts = [...SAY.sentences(qStemText(o))];
  if (withOpts && o.q.o) o.q.o.forEach(x => ts.push(...SAY.sentences(SAY.clean(strip(String(x))))));
  return ts.map(t => ({ k: SAY.key(t), t }));
}
const inp = (k, cls = '') => `<input class="wi ${cls}" data-k="${k}" value="${esc(R.ans[k])}" ${R.done ? `readonly data-q="${k}"` : ''} autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" aria-label="第${KM[k].num}题">`;
const fixW = k => R.done ? mk(k) + (ok(k) ? '' : `<span class="fix">${esc(rightTxt(KM[k]))}</span>`) : '';
const vocabP = (p, si) => p.replace(/\{(\d+)\}/g, (_, d) => { const k = `${si}-${d}`; return `(${KM[k].num}) ${esc(KM[k].q.w[0])}${inp(k)}${fixW(k)}`; });
const fig = p => { const im = getImg(P.id, p.label); return `<label class="fig">${im ? `<img src="${im}" alt="配图">` : `点击添加配图<br>${esc(p.pic || '')}`}<input type="file" accept="image/*" data-p="${esc(p.label)}"></label>`; };
const hl = (t, items) => { if (!R.done) return t; items.forEach(q => { if (q.ev) t = t.replace(q.ev, '<mark>' + q.ev + '</mark>'); }); return t; };
const wordsBox = s => `<div class="box words">${s.bank.map(w => `<span>${esc(w)}</span>`).join('')}</div>`;

function head(s, si) {
  const c = K.filter(o => o.si === si).length;
  const sc = s.type === 'essay' ? `(共 1 小题;满分 ${s.pts} 分)` : `(${s.type === 'reading' && s.passages.length > 1 ? `共 ${s.passages.length} 篇,` : '共 '}${c} 小题;每小题 ${s.pts} 分,满分 ${c * s.pts} 分)`;
  return `<p class="sh"><b>${CN[si]}、${s.title}</b>${sc}</p>${s.instr ? `<p class="si">${s.instr}</p>` : ''}${R.done && ['cloze', 'seven', 'vocab'].includes(s.type) ? `<p class="ra sayr">${sayBtn(`data-sayfill="${si}"`, ' 听正确原文')}</p>` : ''}`;
}
function blocks() {
  const B = [];
  B.push(`<h1 class="ti">西班牙语试题</h1><p class="sub">(${P.level} 水平 · ${pName(P)} · ${esc(P.title)}　满分 ${total()} 分　考试时间 ${P.minutes || 60} 分钟)</p>`);
  P.sections.forEach((s, si) => {
    let H = head(s, si); const h = () => { const x = H; H = ''; return x; };
    const ks = K.filter(o => o.si === si).map(o => o.k);
    switch (s.type) {
      case 'mc': ks.forEach(k => B.push(qb(k, h()))); break;
      case 'cloze':
        s.text.forEach(p => B.push(h() + `<p class="pp">${blanks(p, si)}</p>`));
        ks.forEach(k => B.push(`<div class="crow" data-q="${k}"><span>${KM[k].num}.</span>${opts(k, KM[k].q.o)}${mk(k)}</div>${ex(k)}`)); break;
      case 'reading':
        s.passages.forEach((p, pi) => {
          p.body.forEach((t, i) => B.push((pi === 0 && i === 0 ? h() : '') + (i === 0 && p.label ? `<p class="ra">${esc(p.label)}${sayBtn(`data-sayall="r${si}-${pi}"`, ' 朗读')}</p>` : '') + `<p class="pp say" data-sg="r${si}-${pi}">${i === 0 ? fig(p) : ''}${t}</p>`));
          ks.filter(k => KM[k].pi === pi).forEach(k => B.push(qb(k)));
        }); break;
      case 'seven':
        s.text.forEach(p => B.push(h() + `<p class="pp">${blanks(p, si)}</p>`));
        B.push(`<div class="box">${s.options.map((x, i) => `<div class="say sevo"><b class="nosay">${L[i]}.</b> ${x}</div>`).join('')}</div>`);
        ks.forEach(k => B.push(`<div class="crow" data-q="${k}"><span>${KM[k].num}.</span>${letters(k, s.options.length)}${mk(k)}</div>${ex(k)}`)); break;
      case 'vocab': s.text.forEach(p => B.push(h() + `<p class="pp">${vocabP(p, si)}</p>`)); break;
      case 'wordbank':
        B.push(h() + wordsBox(s));
        ks.forEach(k => { const o = KM[k]; B.push(`<div class="q"><p><span class="n">${o.num}.</span>${esc(o.q.s).replace('___', inp(k))}${qsay(k)}${fixW(k)}</p></div>`); }); break;
      case 'qa':
        s.body.forEach((t, i) => B.push((i === 0 ? h() + `<p class="ra sayr">${sayBtn(`data-sayall="q${si}"`, ' 朗读短文')}</p>` : '') + `<p class="pp say" data-sg="q${si}">${t}</p>`));
        ks.forEach(k => { const o = KM[k], g = R.qa?.[k]; B.push(`<div class="q"><p><span class="n">${o.num}.</span><span class="qst" data-qst="${k}">${esc(o.q.s)}</span>${qsay(k)}${R.done && g ? mk(k) : ''}</p><div style="padding-left:1.7em">${inp(k, 'long')}${R.done ? `<div class="ex" style="padding-left:0">${g?.comment ? esc(g.comment) + '　' : ''}参考:${esc(o.q.a)}</div>` : ''}</div></div>`); }); break;
      case 'essay': essayBlocks(B, s, h()); break;
    }
  });
  return B;
}
function markEssay(t, errs) {
  const txt = t || '', low = txt.toLowerCase(), found = []; let pos = 0;
  (errs || []).forEach(e => { if (!e.orig) return; const o = e.orig.toLowerCase(); let i = low.indexOf(o, pos); if (i < 0) i = low.indexOf(o); if (i >= 0) { found.push([i, { ...e, orig: txt.slice(i, i + o.length) }]); pos = i; } });
  found.sort((a, b) => a[0] - b[0]);
  let out = '', n = 0; const list = []; pos = 0;
  for (const [i, e] of found) {
    if (i < pos) continue;
    out += esc(txt.slice(pos, i)).replace(/\n/g, '<br>'); n++; list.push(e);
    out += `<span class="err" style="--d:${n * .45}s"><s>${esc(e.orig)}</s><ins>${esc(e.fix)}</ins><sup>${n}</sup></span>`;
    pos = i + e.orig.length;
  }
  return { html: out + esc(txt.slice(pos)).replace(/\n/g, '<br>'), list };
}
function essayBlocks(B, s, H) {
  B.push(H + `<p class="pmt">${s.num}. ${s.prompt}</p>`);
  B.push(`${s.opening ? `<p style="margin:6px 0 0">${s.opening}</p>` : ''}<textarea class="lines" id="ess" aria-label="作文" spellcheck="false" autocapitalize="sentences" ${R.eg ? 'readonly' : ''}>${esc(R.essay)}</textarea>${s.closing ? `<p style="margin:0;text-align:right">${s.closing}</p>` : ''}`);
  if (!R.eg) { B.push(`<button class="aib" id="ai" ${aiBusy ? 'disabled' : ''}>${aiBusy ? '批改中…' : 'AI 批改'}</button><p class="note">${S.set.key ? '由 DeepSeek 批改，大约 10–30 秒' : '先到「设置」里填写 DeepSeek API key'}</p>`); return; }
  const g = R.eg, m = markEssay(R.essay, g.errors);
  B.push(`<div class="mkd">${m.html}</div>`);
  B.push(`<div class="tn">${Object.entries(g.scores || {}).map(([a, b]) => `${esc(a)} ${+b}/25`).join('　')}　→ 本题 ${Math.round(g.total / 100 * s.pts)}/${s.pts}<ol>${m.list.map(e => `<li>${esc(e.orig)} → ${esc(e.fix)}：${esc(e.why)}${e.minor ? '（建议）' : ''}</li>`).join('')}</ol>${esc(g.comment || '')}</div>`);
  if (g.model) B.push(`<p class="sh" style="margin-top:8px"><b>参考范文</b></p><p class="pp">${esc(g.model)}</p>`);
  if (g.cmp) B.push(`<div class="tn">对比上一版：改好了 ${g.cmp.fixed?.length || 0} 处${g.cmp.still?.length ? `，还有 ${g.cmp.still.length} 处没改好：${esc(g.cmp.still.join('；'))}` : '，全部改好了！'}</div>`);
  B.push(`<button class="aib" id="reessay" style="margin-top:6px">按批改重写</button> <button class="aib" data-ask="${esc(`我的作文（${P.level} ${pName(P)}）：\n${R.essay}\n\n批改出的错误：\n${(g.errors || []).map(e => `${e.orig} → ${e.fix}：${e.why}`).join('\n')}\n\n请帮我讲讲这些错误，还有怎么把作文写得更好。`)}" style="margin-top:6px">问老师</button>`);
}
function paginate() {
  const book = $('#book'); if (!book) return;
  const y = scrollY; book.innerHTML = ''; let pc, n = 0;
  const np = () => { n++; const pg = document.createElement('section'); pg.className = 'pg ' + (n % 2 ? 'odd' : 'even') + (R.done ? ' done' : ''); pg.innerHTML = `<div class="pc"></div><div class="pn">— ${n} —</div>`; book.appendChild(pg); pc = pg.firstChild; };
  np();
  for (const h of blocks()) {
    const d = document.createElement('div'); d.className = 'bk'; d.innerHTML = h; pc.appendChild(d);
    if (pc.scrollHeight > pc.clientHeight + 1 && pc.children.length > 1) { pc.removeChild(d); np(); pc.appendChild(d); }
  }
  if (R.done && R.sc) { const s = document.createElement('div'); s.className = 'stamp'; s.textContent = R.sc.tot; book.firstChild.appendChild(s); }
  fit(); scrollTo(0, y);
}
function fit() {
  const desk = $('#desk'), b = $('#book'); if (!desk || !b) return;
  const W = desk.clientWidth - 20, two = W >= 1150, bw = two ? 794 * 2 + 28 : 794;
  b.style.width = bw + 'px'; b.style.zoom = Math.min(1, W / bw) * uz;
}
new ResizeObserver(() => fit()).observe(document.body);
function prog() {
  const el = $('#progT'); if (!el) return;
  const c = K.filter(o => R.ans[o.k] != null && R.ans[o.k] !== '').length;
  el.textContent = `已答 ${c} / ${K.length}` + (R.eg ? ' · 作文已批改' : '');
  $('#progB').style.setProperty('--w', c / K.length * 100 + '%');
}
function pick(k, i) {
  if (R.done) return;
  R.ans[k] = i; hap(); markDay();
  document.querySelectorAll(`.o[data-k="${k}"]`).forEach(b => b.classList.toggle('sel', +b.dataset.i === i));
  document.querySelectorAll(`[data-bl="${k}"]`).forEach(e => e.innerHTML = bin(k));
  prog(); saveSoon();
}

/* grading */
function grade() {
  const res = {}, sec = {}; let tot = 0;
  for (const o of K) {
    const t = o.s.type, a = R.ans[o.k]; let p = 0;
    if (choice(t)) p = a === o.q.a ? o.s.pts : 0;
    else if (t === 'vocab') p = fcmp(a, o.q.w, true) * o.s.pts;
    else if (t === 'wordbank') p = Math.max(0, ...[].concat(o.q.a).map(w => fcmp(a, w))) * o.s.pts;
    else if (t === 'qa') { const g = R.qa?.[o.k]; p = !String(a || '').trim() ? 0 : g ? Math.max(0, Math.min(o.s.pts, parseFloat(g.score) || 0)) : 0; }
    res[o.k] = p >= o.s.pts ? 1 : p > 0 ? .5 : 0;
    sec[o.si] = (sec[o.si] || 0) + p; tot += p;
  }
  P.sections.forEach((s, si) => { if (s.type === 'essay') { const p = R.eg ? Math.round(R.eg.total / 100 * s.pts) : 0; sec[si] = p; tot += p; } });
  R.res = res; R.sc = { sec, tot };
}
function updateWrong() {
  for (const o of K) {
    const key = `${P.id}|${o.k}`, pend = o.s.type === 'qa' && !R.qa?.[o.k];
    if (R.res[o.k] < 1 && !pend) S.wrong[key] = S.wrong[key] || { pid: P.id, k: o.k, t: Date.now() };
    else if (!pend) delete S.wrong[key];
  }
}
async function submit() {
  if (R.done) return showRes();
  const left = K.filter(o => R.ans[o.k] == null || R.ans[o.k] === '').length;
  if (left && !armed) { armed = true; toast(`还有 ${left} 题没答，再点一次「交卷」确认`); setTimeout(() => armed = false, 4000); return; }
  document.querySelectorAll('.toast').forEach(x => x.remove());
  R.time = Math.floor((Date.now() - t0) / 1000); R.done = true; R.at = Date.now();
  grade(); updateWrong(); save(); paginate(); prog();
  $('#submit').textContent = '成绩'; showTime();
  markDay(); hapOk(); showRes();
  if (R.sc.tot / total() >= .85) setTimeout(confetti, 500);
  if (K.some(o => o.s.type === 'qa') && S.set.key) gradeQA();
}
function showRes() {
  const s = R.sc;
  $('#bigM').textContent = '/ ' + total();
  $('#bars').innerHTML = P.sections.map((x, si) => `<div><span>${esc(x.title)}</span><i style="--w:${(s.sec[si] || 0) / maxSec(si) * 100}%"></i><em>${s.sec[si] || 0} / ${maxSec(si)}</em></div>`).join('');
  const wrong = K.filter(o => R.res[o.k] < 1).length;
  const notes = [];
  if (P.sections.some(x => x.type === 'essay') && !R.eg) notes.push('作文还没批改，批改后计入总分。');
  if (K.some(o => o.s.type === 'qa') && K.some(o => o.s.type === 'qa' && !R.qa?.[o.k])) notes.push(S.set.key ? '阅读表达正在由 AI 批改…' : '阅读表达需要填写 API key 后由 AI 批改。');
  $('#mist').textContent = (wrong ? `${wrong} 道题没拿满分，已收进错题本。` : '全部正确！') + notes.join('');
  $('#res').classList.add('on');
  const N = $('#bigN'), st = performance.now();
  const step = t => { const p = Math.min(1, (t - st) / 900); N.textContent = Math.round(s.tot * (1 - (1 - p) ** 3)); if (p < 1) requestAnimationFrame(step); };
  requestAnimationFrame(step);
}
function redo() {
  R = S.rec[P.id] = { ans: {}, done: false, essay: '', time: 0 };
  t0 = Date.now(); $('#submit').textContent = '交卷'; $('#res').classList.remove('on');
  save(); paginate(); prog(); scrollTo(0, 0);
}

/* AI features */
async function runEssay() {
  if (aiBusy) return;
  const s = P.sections.find(x => x.type === 'essay'), txt = (R.essay || '').trim();
  if (!S.set.key) return toast('先到「设置」里填写 DeepSeek API key');
  if (txt.split(/\s+/).length < 15) return toast('作文太短了，写完再批改');
  aiBusy = true; paginate();
  try {
    const g = await ai([
      { role: 'system', content: `你是严格又友善的西班牙语老师，批改 CEFR ${P.level} 水平中国学生的作文。只输出 json。` },
      { role: 'user', content: `题目：${strip(s.prompt)}\n开头（已给出）：${strip(s.opening)}\n结尾（已给出）：${strip(s.closing)}\n学生作文：\n${txt}\n\n按四项打分，每项 0-25 分：内容、语法、词汇、连贯。\n找出所有错误：orig 必须是作文里逐字出现的片段（尽量短，2-5 个词），fix 是改正后的写法，why 用中文简短说明涉及的语法点；纯风格建议标 minor:true。${R.egPrev ? `\n这是学生按上一次批改重写的版本。上一次指出的错误：${JSON.stringify((R.egPrev.errors || []).filter(e => !e.minor).map(e => e.orig + ' → ' + e.fix))}。请逐条判断这次是否改好，写进 cmp。` : ''}\n输出：{"scores":{"内容":0,"语法":0,"词汇":0,"连贯":0},"errors":[{"orig":"","fix":"","why":"","minor":false}],"comment":"中文总评，2-3 句","model":"保留学生原意、改正后的范文"${R.egPrev ? ',"cmp":{"fixed":["已改好的错误"],"still":["仍没改好的错误"]}' : ''}}` }
    ]);
    g.total = Math.min(100, Object.values(g.scores || {}).reduce((a, b) => a + (+b || 0), 0));
    R.eg = g; if (R.done) { grade(); } save();
  } catch (e) { toast(e.message); }
  aiBusy = false; if (P) { paginate(); prog(); }
}
let qaBusy = false;
async function gradeQA() {
  const all = K.filter(o => o.s.type === 'qa'), ks = all.filter(o => String(R.ans[o.k] || '').trim());
  R.qa = R.qa || {}; all.forEach(o => { if (!ks.includes(o)) R.qa[o.k] = { score: 0, comment: '没有作答' }; });
  if (!ks.length) { grade(); updateWrong(); save(); paginate(); return; }
  if (qaBusy) return; qaBusy = true;
  try {
    const out = await ai([
      { role: 'system', content: '你是西班牙语老师，批改阅读表达题。只输出 json。' },
      { role: 'user', content: `每题满分 ${ks[0].s.pts} 分。对照参考答案判断：意思正确且语法基本正确给满分，部分正确给一半，错误或空白给 0。\n输出：{"results":{"题目id":{"score":0,"comment":"中文一句话点评"}}}\n${JSON.stringify(ks.map(o => ({ id: o.k, question: o.q.s, reference: o.q.a, student: R.ans[o.k] || '' })))}` }
    ]);
    if (!P) return;
    const got = out.results || {}; ks.forEach(o => { const g = got[o.k] || got[String(o.num)]; if (g) R.qa[o.k] = g; });
    grade(); updateWrong(); save(); paginate(); toast(ks.every(o => R.qa[o.k]) ? '阅读表达已批改' : '阅读表达部分没批到，重新打开试卷会再批');
  } catch (e) { toast('阅读表达批改失败：' + e.message + '（重新打开试卷会再试）'); }
  qaBusy = false;
}
const expOf = k => R.ex?.[k] || P.explain?.[k];
async function genExplain(ks) {
  aiBusy = true; rxp();
  try {
    for (let i = 0; i < ks.length; i += 8) {
      const part = ks.slice(i, i + 8).map(k => qText(P, KM, KM[k], R));
      const out = await ai([
        { role: 'system', content: `你是耐心的西班牙语老师，学生是中文母语者，水平 ${P.level}。为每道题写知识点讲解。只输出 json。` },
        { role: 'user', content: `试卷主题：${P.title}。为下面每道题写讲解；学生答错时，要具体说明他选的答案为什么不对。\n输出：{"items":{"题目id":{"kp":["知识点"],"t":"讲解，80-150 字","eg":["西语例句","中文翻译"],"tip":"易错提醒，一句话"}}}\n知识点用简短的中文名称，如“简单过去时”“ser vs estar”“细节理解”，同类题用同一个名称。\n题目：${JSON.stringify(part)}` }
      ]);
      if (!P) return;
      R.ex = Object.assign(R.ex || {}, out.items || {}); save(); rxp();
    }
  } catch (e) { toast(e.message); }
  aiBusy = false; if (P) rxp();
}

/* explanation panel */
function openOv(id) { $('#' + id).classList.add('on'); document.body.style.overflow = 'hidden'; }
function closeOv(id) { $('#' + id).classList.remove('on'); if (!document.querySelector('.ov.on')) document.body.style.overflow = ''; }
function openXp(k) { xk = k || null; if (k) xf = ok(k) ? 'all' : xf; openOv('xp'); $('#xb').scrollTop = 0; rxp(); }
function rxp() {
  if (!P || !R.done) return;
  const list = K.filter(o => xf === 'all' || !ok(o.k) || o.k === xk);
  const need = list.filter(o => !expOf(o.k)).map(o => o.k);
  const agg = {};
  K.forEach(o => { const x = expOf(o.k); if (!x) return; (x.kp || []).forEach(t => { agg[t] ??= [0, 0]; agg[t][1]++; if (ok(o.k)) agg[t][0]++; }); });
  const kps = Object.entries(agg).sort((a, b) => a[1][0] / a[1][1] - b[1][0] / b[1][1]);
  const kr = ([t, [a, n]]) => `<div class="kpr${a / n < .6 ? ' weak' : ''}"><span>${esc(t)}</span><i style="--w:${a / n * 100}%"></i><em>${a}/${n}</em></div>`;
  $('#xf-bad').setAttribute('aria-pressed', xf === 'bad'); $('#xf-all').setAttribute('aria-pressed', xf === 'all');
  $('#xb').innerHTML =
    (need.length ? `<div class="gen">${aiBusy ? '<span><span class="spin"></span>　DeepSeek 正在写讲解…</span>' : `还有 ${need.length} 题没有讲解<button class="sbtn pri" id="genx">用 AI 生成讲解</button>`}</div>` : '') +
    (kps.length ? `<div class="xs"><h4>本卷知识点掌握（最弱的在前）</h4>${kps.slice(0, 6).map(kr).join('')}${kps.length > 6 ? `<details><summary style="font-size:14px;color:var(--mute);min-height:36px;cursor:pointer">展开全部 ${kps.length} 个知识点</summary>${kps.slice(6).map(kr).join('')}</details>` : ''}</div>` : '') +
    (list.length ? list.map(o => {
      const x = expOf(o.k), good = ok(o.k);
      return `<article class="xc${good ? '' : ' bad'}" id="xp-${o.k}"><div class="xt"><b>第 ${o.num} 题　${good ? '✓ 正确' : R.res[o.k] === .5 ? '½ 部分正确' : '✗ 错误'}</b><span>你的答案 ${esc(yourTxt(o, R))} · 正确 ${esc(rightTxt(o))}</span></div>` +
        (x ? `<div class="tags">${(x.kp || []).map(t => `<span>${esc(t)}</span>`).join('')}</div><p>${esc(x.t)}</p>${x.eg ? `<div class="eg"><i>${esc(x.eg[0])}</i>${esc(x.eg[1] || '')}</div>` : ''}${x.tip ? `<p class="tip">易错：${esc(x.tip)}</p>` : ''}`
           : `<p>${esc(o.q.e || '还没有讲解，点上面的按钮让 AI 生成。')}</p>`) + (good ? '' : `<button class="sbtn xask" data-ask="${esc(`${P.level} ${pName(P)} 第 ${o.num} 题（${o.s.title}）\n${qPlain(o, P).slice(0, 300)}\n我的答案：${ansT(o, R.ans?.[o.k])}\n正确答案：${rightTxt(o)}\n我还是不太懂，能再讲讲吗？`)}">${ic('chat')}问老师</button>`) + `</article>`;
    }).join('') : '<div class="lock">没有错题，切到「全部」可以看每题的知识点。</div>');
  if (xk) { const el = document.getElementById('xp-' + xk); if (el) { el.classList.add('hit'); el.scrollIntoView({ block: 'start' }); } }
}
async function paperWordsHtml() {
  try {
    const D = await getDict(), li = LV.indexOf(P.level), ids = D.pw[P.id] || [];
    const es = ids.map(i => D.entries[i]).filter(e => vstate(e.k) < 3 && LV.indexOf(e.l) >= Math.max(0, li - 1) && e.w.length > 2).sort((a, b) => LV.indexOf(b.l) - LV.indexOf(a.l) || (a.t > b.t ? 1 : -1));
    if (!es.length) return '';
    return `<h4 class="kh">本卷生词 <small style="font-weight:400;color:var(--mute)">${es.length} 个没掌握 · 点词看释义</small></h4>
      <div class="glass vlist">${es.slice(0, 60).map(e => `<div class="vrow" data-dw="${esc(e.k)}"><span class="vd t${vstate(e.k)}"></span><b>${esc(e.w)}</b><span class="vz">${esc(e.z)}</span>${sayW(e.w)}</div>`).join('')}</div>
      <button class="sbtn pri" data-vaddall="${esc(es.map(e => e.k).join('\n'))}" style="margin:10px 0 6px">${ic('plus')}全部加入今天背诵</button>`;
  } catch { return ''; }
}
async function rkd() {
  const vs = P.vocab || [], us = [];
  for (const id of P.units || []) { try { const { u, d, i } = await unitById(id); us.push({ id, u, lv: d.level, i }); } catch {} }
  const need = us.filter(x => !learned(x.id)).length;
  $('#kb').innerHTML = (us.length ? `<h4 class="kh" style="margin-top:4px">考前知识点 <small style="font-weight:400;color:var(--mute)">${need ? `还有 ${need} 个没学` : '都学过了'}</small></h4><div class="glass list" style="margin-bottom:6px">${us.map(x => `<button class="row rowbtn" data-kunit="${x.id}"><span class="ic" style="background:${learned(x.id) ? 'var(--green)' : 'var(--' + x.lv + ')'}">${ic(learned(x.id) ? 'check' : 'book')}</span><span class="lb">${esc(x.u.title)}<small>${x.lv} 知识点 ${x.i + 1} · ${esc(x.u.es)}</small></span>${ic('chev')}</button>`).join('')}</div>` : '') +
    `<h4 class="kh">本卷考点</h4>` +
    ((P.points || []).map(k => `<div class="kp"><h5>${esc(k.t)}<span>第 ${esc(k.q)} 题</span></h5><p>${esc(k.r)}</p>${k.l?.length ? `<ul>${k.l.map(x => `<li>${esc(x)}</li>`).join('')}</ul>` : ''}</div>`).join('') || '<div class="lock">这张卷子没有整理考点</div>') +
    await paperWordsHtml() +
    `<h4 class="kh">重点词汇（${vs.length}）</h4>` +
    (R.done ? vs.map((w, i) => `<div class="vw"><b>${esc(w[0])}<small>${esc(w[1])}</small>${sayW(w[0])}</b><span class="zh">${esc(w[2])}</span><i>${esc(w[3])}</i><button data-star="${i}" aria-pressed="${!!S.words[P.id + '|' + i]}" aria-label="加入生词本">★</button></div>`).join('') + '<p class="xn" style="margin-top:12px">点 ★ 加入生词本</p>'
      : '<div class="lock">交卷后解锁，避免提前看到答案</div>');
}

/* focus mode */
function fxTabs() {
  const T = [];
  P.sections.forEach((s, si) => {
    const ks = K.filter(o => o.si === si).map(o => o.k);
    if (s.type === 'cloze') T.push({ n: '完形填空', mode: 'card', ks, pass: c => s.text.map(p => `<p class="pp">${blanks(p, si, c)}</p>`).join('') });
    if (s.type === 'reading') s.passages.forEach((p, pi) => T.push({ n: '阅读 ' + (p.label || pi + 1), mode: 'card', ks: ks.filter(k => KM[k].pi === pi), pass: () => p.body.map(t => `<p class="pp say">${hl(t, p.items)}</p>`).join('') }));
    if (s.type === 'seven') T.push({ n: '七选五', mode: 'card', ks, pass: c => s.text.map(p => `<p class="pp">${blanks(p, si, c)}</p>`).join('') });
    if (s.type === 'vocab') T.push({ n: '词汇运用', mode: 'only', pass: () => s.text.map(p => `<p class="pp">${vocabP(p, si)}</p>`).join('') });
    if (s.type === 'wordbank') T.push({ n: '选词填空', mode: 'list', ks, pass: () => wordsBox(s) });
    if (s.type === 'qa') T.push({ n: '阅读表达', mode: 'list', ks, pass: () => s.body.map(t => `<p class="pp say">${t}</p>`).join('') });
  });
  return T;
}
function rfx(keep) {
  const T = fxTabs(); if (!T.length) return;
  if (!T[ft]) ft = 0;
  const t = T[ft], fx = $('#fx'), fp = $('#fp');
  fx.classList.toggle('only', t.mode === 'only'); fx.classList.toggle('done', R.done);
  $('#tabs').innerHTML = T.map((x, i) => `<button data-tab="${i}" aria-pressed="${i === ft}">${x.n}</button>`).join('');
  const k = t.ks?.[fi], st = fp.scrollTop;
  fp.innerHTML = t.pass(k); fp.scrollTop = st;
  const el = fp.querySelector('.cur'); if (el) fp.scrollTo({ top: Math.max(0, el.offsetTop - fp.clientHeight / 3), behavior: keep ? 'auto' : 'smooth' });
  if (t.mode === 'only') { $('#fc').innerHTML = ''; return; }
  if (t.mode === 'list') {
    $('#fc').innerHTML = `<div class="fl">${t.ks.map(k => { const o = KM[k]; return `<label>${o.num}. ${stem(esc(o.q.s))}<input data-k="${k}" value="${esc(R.ans[k])}" ${R.done ? 'readonly' : ''} autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false">${R.done ? `<span class="fe${ok(k) ? ' ok' : ''}" style="display:block">${ok(k) ? '正确' : '参考：' + esc(rightTxt(o))}${R.qa?.[k]?.comment ? ' · ' + esc(R.qa[k].comment) : ''}</span>` : ''}</label>`; }).join('')}</div>`;
    return;
  }
  const o = KM[k], q = o.q;
  $('#fc').innerHTML = `<p class="fn"><span>第 ${o.num} 题</span><span>${fi + 1} / ${t.ks.length}</span></p>${q.s ? `<p class="fs">${stem(q.s)}</p>` : ''}
   <div class="fo">${q.o.map((x, i) => `<button class="o${ocl(k, i)}" data-k="${k}" data-i="${i}"><b>${L[i]}</b><span>${x}</span></button>`).join('')}</div>
   ${R.done ? `<p class="fe${ok(k) ? ' ok' : ''}">${ok(k) ? '正确' : '答案 ' + L[q.a]}。${q.e || ''}</p><button class="fx-x" data-x="${k}">看这题的知识点讲解</button>` : ''}
   <div class="fnav"><button data-nav="-1" ${fi ? '' : 'disabled'}>上一题</button><div class="dots">${t.ks.map((kk, j) => `<button class="dot${R.ans[kk] != null ? ' on' : ''}${j === fi ? ' cur' : ''}" data-dot="${j}" aria-label="第${KM[kk].num}题">${KM[kk].num}</button>`).join('')}</div><button data-nav="1" ${fi < t.ks.length - 1 ? '' : 'disabled'}>下一题</button></div>`;
}
function dragInit() {
  const dr = $('#dr'), fx = $('#fx'); let on = false;
  dr.addEventListener('pointerdown', e => { on = true; dr.setPointerCapture(e.pointerId); });
  dr.addEventListener('pointermove', e => { if (!on) return; const r = fx.getBoundingClientRect(), top = $('#fp').getBoundingClientRect().top; fx.style.setProperty('--h', Math.min(Math.max(e.clientY - top, 120), r.height - 260) + 'px'); });
  dr.addEventListener('pointerup', () => on = false);
}
async function saveImage(file, label) {
  try {
    const url = URL.createObjectURL(file), img = new Image();
    await new Promise((ok, no) => { img.onload = ok; img.onerror = no; img.src = url; });
    const sc = Math.min(1, 720 / Math.max(img.width, img.height)), c = document.createElement('canvas');
    c.width = Math.round(img.width * sc); c.height = Math.round(img.height * sc);
    c.getContext('2d').drawImage(img, 0, 0, c.width, c.height); URL.revokeObjectURL(url);
    localStorage.setItem(imgKey(P.id, label), c.toDataURL('image/jpeg', .75));
  } catch { toast('图片保存失败，可能是存储空间不足'); }
  paginate();
}

/* ---------- events ---------- */
document.addEventListener('click', async e => {
  const t = e.target;
  const c = s => t.closest(s);
  let el;
  if ((el = c('[data-cr]'))) return finishCrop(el.dataset.cr === 'ok');
  if ((el = c('[data-crm]'))) { hap(); return setCropMode(el.dataset.crm); }
  if ((el = c('[data-lv]'))) return switchHomeLv(el.dataset.lv);
  if ((el = c('[data-llv]'))) return switchLearnLv(el.dataset.llv);
  if ((el = c('[data-ltab]'))) return switchLTab(el.dataset.ltab);
  if ((el = c('[data-wu]'))) { hap(); location.hash = '#wu/' + el.dataset.wu; return; }
  if ((el = c('[data-les]'))) { hap(); location.hash = '#les/' + el.dataset.les; return; }
  if ((el = c('[data-ustar]'))) { hap(); await toggleUStar(el.dataset.ustar); el.setAttribute('aria-pressed', !!S.words[el.dataset.ustar]); return; }
  if ((el = c('[data-uall]'))) { hapOk(); const [lv, n] = el.dataset.uall.split('-'), u = (await getWords(lv)).units.find(x => x.n === +n); for (const x of unitWords(u)) await toggleUStar(uKey(lv, u.n, x.ti, x.j), true); document.querySelectorAll('[data-ustar]').forEach(b => b.setAttribute('aria-pressed', 'true')); el.classList.add('done'); el.innerHTML = ic('star') + ' 本单元单词已全部加入生词本'; return; }
  if ((el = c('[data-trz]'))) { hap(); S.trz = !S.trz; save(); $('#wuw')?.classList.toggle('trz', S.trz); el.setAttribute('aria-pressed', S.trz); el.textContent = S.trz ? '隐藏中文' : '显示中文'; return; }
  if ((el = c('[data-wqs]'))) { hap(); return startWQ(el.dataset.wqs); }
  if ((el = c('[data-wqa]'))) { if (!WQ) return; const k = +el.dataset.wqa, q = WQ.qs[WQ.i]; if (k === q.a) { WQ.ok++; hapOk(); } else hap('HEAVY'); return renderWQ(k); }
  if (c('[data-wqn]')) { if (!WQ) return; hap(); WQ.i++; return renderWQ(); }
  if ((el = c('[data-unit]'))) { hap(); location.hash = '#unit/' + el.dataset.unit; return; }
  if ((el = c('[data-vt]'))) { hap(); location.hash = '#vt/' + el.dataset.vt; return; }
  if ((el = c('[data-go]')) && !P) { hap(); location.hash = el.dataset.go; return; }
  if ((el = c('[data-uq]'))) { const [u, j, k] = el.dataset.uq.split('|'); return answerUq(u, +j, +k); }
  if ((el = c('[data-ldone]'))) { const id = el.dataset.ldone; S.learn[id] = { ...(S.learn[id] || {}), done: !learned(id) }; save(); if (learned(id)) { hapOk(); confetti(); markDay(); } else hap(); const y = scrollY; await vUnit(id); app.firstElementChild.classList.add('still'); scrollTo(0, y); return; }
  if ((el = c('[data-lstar]'))) { hap(); await toggleLStar(el.dataset.lstar); el.setAttribute('aria-pressed', !!S.words[el.dataset.lstar]); return; }
  if ((el = c('[data-vall]'))) { hapOk(); const [lv, i] = el.dataset.vall.split('-'), t = (await getLearn(lv)).vocab[+i]; for (let j = 0; j < t.w.length; j++) await toggleLStar(`L|${lv}|${i}|${j}`, true); document.querySelectorAll('[data-lstar]').forEach(b => b.setAttribute('aria-pressed', 'true')); el.classList.add('done'); el.innerHTML = ic('star') + ' 已全部加入生词本'; return; }
  if ((el = c('[data-uis]'))) { hap(); S.ap.ui = el.dataset.uis; save(); applyAp(); return vWall(true); }
  if ((el = c('[data-open]'))) { hap('MEDIUM'); const id = el.dataset.open; if (el.classList.contains('book') && !RM) { el.classList.add('opening'); setTimeout(() => location.hash = '#paper/' + id, 260); } else location.hash = '#paper/' + id; return; }
  if ((el = c('[data-wk]'))) { hap(); wk = el.dataset.wk; await vWrong(); app.firstElementChild.classList.add('still'); return; }
  if ((el = c('[data-unw]'))) { hap(); const row = el.closest('.item'); delete S.wrong[el.dataset.unw]; save(); if (row && !RM) { row.classList.add('gone'); setTimeout(vWrong, 380); } else vWrong(); return; }
  if ((el = c('[data-wm]'))) { hap(); wm = el.dataset.wm; fcI = 0; return vWords(); }
  if ((el = c('[data-unstar]'))) { hap(); delete S.words[el.dataset.unstar]; save(); return vWords(); }
  if (c('[data-flip]')) { hap(); $('#fcard').classList.toggle('flip'); return; }
  if ((el = c('[data-fc]'))) { hap(); if (el.dataset.fc === '1') { const w = S.words[el.dataset.k]; if (w) { w.k = 1; save(); } } else fcI++; vWords(); const f = $('#fcard'); if (f) f.classList.add('next'); return; }
  if ((el = c('[data-bg]'))) { hap(); S.ap.bg = el.dataset.bg; apLast = ''; save(); applyAp(); return vWall(true); }
  if ((el = c('[data-wtab]'))) { hap(); wtab = el.dataset.wtab; return vWall(true); }
  if ((el = c('[data-wsel]'))) { hap(); const w = (await walls()).find(x => x.id === el.dataset.wsel); if (w) { await useWall(w); vWall(true); } return; }
  if ((el = c('[data-wedit]'))) { hap(); return editWall(el.dataset.wedit); }
  if ((el = c('[data-wdel]'))) return delWall(el.dataset.wdel, el);
  if ((el = c('[data-th]'))) { hap(); S.ap.theme = el.dataset.th; save(); applyAp(); return vWall(true); }
  if (c('#testai')) {
    S.set.key = $('#k').value.trim(); S.set.model = $('#md').value.trim() || 'deepseek-flash'; save();
    const m = $('#msg'); m.className = 'msg'; m.innerHTML = '<span class="spin"></span>　连接中…';
    try { const r = await ai([{ role: 'user', content: '只输出 json：{"ok":true,"saludo":"一句西班牙语问候"}' }]); m.className = 'msg ok'; m.textContent = '连接成功：' + (r.saludo || 'OK'); hapOk(); }
    catch (er) { m.className = 'msg err'; m.textContent = er.message; }
    return;
  }
  if (c('#copyback')) { try { const b = S; await navigator.clipboard.writeText(JSON.stringify(b)); toast('备份已复制，可以粘贴到备忘录保存'); } catch { toast('复制失败'); } return; }
  if ((el = c('#clearrec'))) { if (el.dataset.arm) { S.rec = {}; S.wrong = {}; S.days = {}; save(); toast('已清空'); el.dataset.arm = ''; el.textContent = '清空'; } else { el.dataset.arm = 1; el.textContent = '再点一次确认'; } return; }

  if (!P) return;
  if (c('#back')) { location.hash = '#home'; return; }
  if ((el = c('.o'))) {
    if (R.done) { if (el.closest('.pg')) openXp(el.dataset.k); return; }
    pick(el.dataset.k, +el.dataset.i);
    if (el.closest('#fx')) { const ks = fxTabs()[ft].ks; if (fi < ks.length - 1) setTimeout(() => { fi++; rfx(); }, 260); else rfx(1); }
    return;
  }
  if (c('#ai')) return runEssay();
  if (c('#reessay')) { R.egPrev = R.eg ? { errors: R.eg.errors, essay: R.essay } : R.egPrev; R.eg = null; if (R.done) grade(); save(); paginate(); prog(); return; }
  if ((el = c('.pg.done [data-q]'))) return openXp(el.dataset.q);
  if ((el = c('.fx-x'))) return openXp(el.dataset.x);
  if (c('#genx')) return genExplain(K.filter(o => (xf === 'all' || !ok(o.k)) && !expOf(o.k)).map(o => o.k));
  if ((el = c('[data-tab]'))) { ft = +el.dataset.tab; fi = 0; $('#fp').scrollTop = 0; return rfx(); }
  if ((el = c('[data-nav]'))) { fi += +el.dataset.nav; return rfx(); }
  if ((el = c('[data-dot]'))) { fi = +el.dataset.dot; return rfx(); }
  if ((el = c('[data-star]'))) { const i = +el.dataset.star, key = P.id + '|' + i, w = P.vocab[i]; if (S.words[key]) delete S.words[key]; else S.words[key] = { w: w[0], pos: w[1], zh: w[2], eg: w[3], pid: P.id, t: Date.now() }; el.setAttribute('aria-pressed', !!S.words[key]); save(); return; }
  if (c('#zin')) { uz = Math.min(3, uz + .5); return fit(); }
  if (c('#zout')) { uz = Math.max(1, uz - .5); return fit(); }
  if (c('#z0')) { uz = 1; return fit(); }
  if (c('#openfx')) { openOv('fx'); return rfx(1); }
  if (c('#fxx')) return closeOv('fx');
  if (c('#openkd')) { openOv('kd'); return rkd(); }
  if ((el = c('[data-kunit]'))) { location.hash = '#unit/' + el.dataset.kunit; return; }
  if (c('#kdx')) return closeOv('kd');
  if (c('#xpx')) return closeOv('xp');
  if (c('#xf-bad')) { xf = 'bad'; xk = null; return rxp(); }
  if (c('#xf-all')) { xf = 'all'; xk = null; return rxp(); }
  if (c('#submit')) return submit();
  if (c('#review')) return $('#res').classList.remove('on');
  if (c('#toxp')) { $('#res').classList.remove('on'); return openXp(); }
  if (c('#redo')) return redo();
  if (t.id === 'res') return $('#res').classList.remove('on');
});
document.addEventListener('input', e => {
  const t = e.target;
  if (t.id === 'k' || t.id === 'md') { S.set.key = $('#k').value.trim(); S.set.model = $('#md').value.trim() || 'deepseek-flash'; saveSoon(); return; }
  if (t.dataset.ap) { S.ap[t.dataset.ap] = +t.value; t.nextElementSibling.textContent = t.value + (t.dataset.ap === 'dim' ? '%' : ''); const w = curWall(); if (w) { w[t.dataset.ap] = +t.value; wallSaveSoon(w); } applyAp(); prevPaint(); saveSoon(); return; }
  if (!P) return;
  markDay();
  if (t.matches('input[data-k]')) {
    R.ans[t.dataset.k] = t.value;
    document.querySelectorAll(`input[data-k="${t.dataset.k}"]`).forEach(x => { if (x !== t) x.value = t.value; });
    prog(); saveSoon();
  }
  if (t.id === 'ess') { R.essay = t.value; saveSoon(); }
});
document.addEventListener('change', e => { const f = e.target.files?.[0]; if (f && e.target.matches('[data-bgup]')) { e.target.value = ''; return addWall(f); } if (e.target.matches('[data-desk]')) { S.ap.desk = e.target.checked; hap(); applyAp(); save(); return; } const p = e.target.dataset?.p; if (f && p && P) saveImage(f, p); });
document.addEventListener('keydown', e => { if (e.key === 'Escape' && P) { ['fx', 'xp', 'kd'].forEach(id => $('#' + id)?.classList.remove('on')); $('#res')?.classList.remove('on'); document.body.style.overflow = ''; } });
document.addEventListener('visibilitychange', () => { if (document.hidden) { if (P && !R.done) R.time = Math.floor((Date.now() - t0) / 1000); save(); } });

/* ---------- speech: pre-recorded clips, system voice as fallback ---------- */
const REPO_RAW = 'https://raw.githubusercontent.com/kissgoodbyeeeu-code/xiyu-shijuan/';
const VOICES = [['sharvard', 'Sharvard'], ['davefx', 'Davefx'], ['carlfm', 'Carlfm']];
S.set.voice = 'sharvard'; S.set.spd ??= 1; S.set.tap ??= true;
const SAY = (() => {
  // must match tools/tts_texts.py exactly
  const CJK = /[　-鿿＀-￯]/, LET = /[A-Za-zÁÉÍÓÚÑáéíóúñü]/;
  const clean = t => t.replace(/\s+/g, ' ').trim();
  const isLower = c => c !== c.toUpperCase() && c === c.toLowerCase();
  function ranges(t) {
    const END = /[.!?…]+[»”"')]*\s+/g, out = []; let st = 0, m;
    while ((m = END.exec(t))) { const nx = t[END.lastIndex]; if (nx && !isLower(nx)) { out.push([st, END.lastIndex]); st = END.lastIndex; } }
    out.push([st, t.length]); return out;
  }
  const ok = x => x && LET.test(x) && !CJK.test(x);
  const sentences = t => ranges(t).map(([a, b]) => clean(t.slice(a, b))).filter(ok);
  const wordSay = w => clean(w.replace(/,\s*-\w+/g, '').replace(/\([^)]*\)/g, '').replace(/ \/ /g, ', ').replace(/\//g, ', '));
  const fnv = (b, h) => { for (const c of b) h = Math.imul(h ^ c, 16777619) >>> 0; return h; };
  const key = t => { const b = new TextEncoder().encode(t); return fnv(b, 2166136261).toString(16).padStart(8, '0') + fnv(b, 3735928559).toString(16).padStart(8, '0'); };
  return { clean, ranges, ok, sentences, wordSay, key };
})();

/* which clips exist: built into the app (BASE) or published later (REM) */
const AUD = { base: {}, idx: {}, rem: {}, url: new Map() };
async function loadManifests() {
  try { const vj = await (await fetch('version.json')).json(); BOOT.built = { v: Math.max(vj.v || 0, BOOT.built?.v || 0), files: vj.files || {} }; } catch {}
  for (const [v] of VOICES) {
    try { AUD.idx[v] = await (await fetch(`audio/${v}/index.json`)).json(); } catch { AUD.idx[v] = {}; }
    AUD.base[v] = new Set(Object.keys(AUD.idx[v]));
    try { AUD.rem[v] = new Set(JSON.parse(await getFile(`audio/${v}/manifest.json`)).keys); } catch { AUD.rem[v] = new Set(); }
  }
}
const clipPath = (v, k) => `audio/${v}/${k.slice(0, 2)}/${k}.m4a`;
/* built-in clips live in 256 pack files per voice; a clip is a byte range of its pack */
const SHARD = new Map();
function shard(v, sh) {
  const id = v + sh;
  if (!SHARD.has(id)) { SHARD.set(id, fetch(`audio/${v}/${sh}.bin`).then(r => r.ok ? r.arrayBuffer() : Promise.reject(new Error('no pack')))); if (SHARD.size > 80) SHARD.delete(SHARD.keys().next().value); }
  return SHARD.get(id);
}
async function baseUrl(v, k) {
  const e = AUD.idx[v]?.[k]; if (!e) return null;
  try { const buf = await shard(v, k.slice(0, 2)); const u = URL.createObjectURL(new Blob([buf.slice(e[0], e[0] + e[1])], { type: 'audio/mp4' })); AUD.url.set(v + k, u); return u; }
  catch { SHARD.delete(v + k.slice(0, 2)); return null; }
}
const FB = 'sharvard';
const clipUrlSync = k => AUD.url.get(S.set.voice + k) || AUD.url.get(FB + k) || null;
const warm = keys => { const v = S.set.voice; for (const k of keys) { if (AUD.url.has(v + k) || AUD.url.has(FB + k)) continue; if (AUD.base[v]?.has(k)) baseUrl(v, k); else if (AUD.base[FB]?.has(k)) baseUrl(FB, k); } };
async function clipUrl(k) {
  let v = S.set.voice; const u = clipUrlSync(k); if (u) return u;
  if (AUD.base[v]?.has(k)) return baseUrl(v, k);
  if (!AUD.rem[v]?.has(k) && v !== FB) { if (AUD.base[FB]?.has(k)) return baseUrl(FB, k); v = FB; }
  if (!AUD.rem[v]?.has(k)) return null;
  let b = null; try { b = await KV.get('aud', v + k); } catch {}
  if (!b) { try { const r = await fetch(REPO_RAW + clipPath(v, k)); if (r.ok) { b = await r.blob(); KV.put('aud', v + k, b).catch(() => {}); } } catch {} }
  if (!b) return null;
  const url = URL.createObjectURL(b); AUD.url.set(v + k, url); return url;
}
async function prefetchNew() {
  for (const v of new Set([S.set.voice, 'sharvard'])) await prefetchVoice(v);
}
async function prefetchVoice(v) {
  const need = [...(AUD.rem[v] || [])].filter(k => !AUD.base[v]?.has(k));
  if (!need.length) return;
  let have = new Set(); try { have = new Set(await KV.keys('aud')); } catch {}
  for (const k of need) { if (have.has(v + k)) continue; try { const r = await fetch(REPO_RAW + clipPath(v, k)); if (r.ok) await KV.put('aud', v + k, await r.blob()); } catch { break; } }
}

/* player */
const PL = { au: new Audio(), q: [], i: 0, on: false, gen: 0, all: false };
PL.au.preload = 'auto';
let esVoice = null;
const pickVoice = () => { try { const vs = speechSynthesis.getVoices(); esVoice = vs.find(v => v.lang === 'es-ES') || vs.find(v => /^es/.test(v.lang)) || null; } catch {} };
try { pickVoice(); speechSynthesis.onvoiceschanged = pickVoice; } catch {}
function sysSay(t, g) {
  return new Promise(ok => {
    try { const u = new SpeechSynthesisUtterance(t); u.lang = 'es-ES'; if (esVoice) u.voice = esVoice; u.rate = S.set.spd; u.onend = u.onerror = ok; speechSynthesis.cancel(); speechSynthesis.speak(u); } catch { ok(); }
  });
}
function playUrl(url) {
  return new Promise(ok => {
    const a = PL.au; a.onended = a.onerror = () => ok(); a.src = url; a.playbackRate = S.set.spd; a.preservesPitch = true; a.webkitPreservesPitch = true;
    const p = a.play(); if (p) p.catch(() => ok());
  });
}
function markSaying(item) {
  document.querySelectorAll('.sn.saying').forEach(e => e.classList.remove('saying'));
  if (item?.p) item.p.querySelectorAll(`.sn[data-sk="${item.k}"]`).forEach(e => e.classList.add('saying'));
  if (item?.btn) item.btn.classList.add('saying');
  if (PL.all && item?.p) { const e = item.p.querySelector(`.sn[data-sk="${item.k}"]`); if (e) { const r = e.getBoundingClientRect(); if (r.top < 70 || r.bottom > innerHeight - 140) e.scrollIntoView({ block: 'center', behavior: 'smooth' }); } }
}
function sayStop() {
  PL.gen++; PL.on = false; PL.all = false; try { PL.au.pause(); } catch {} try { speechSynthesis.cancel(); } catch {}
  document.querySelectorAll('.saying').forEach(e => e.classList.remove('saying')); paintBar();
}
async function sayQueue(items, all) {
  sayStop(); const g = ++PL.gen; PL.q = items; PL.i = 0; PL.on = true; PL.all = !!all; paintBar();
  const first = clipUrlSync(items[0]?.k); // start the first clip inside the tap so iOS allows playback
  for (; PL.i < items.length && g === PL.gen; PL.i++) {
    const it = items[PL.i]; markSaying(it); paintBar();
    const url = PL.i === 0 && first ? first : await clipUrl(it.k);
    if (g !== PL.gen) return;
    if (url) await playUrl(url); else await sysSay(it.t);
    if (g !== PL.gen) return;
    if (PL.all && PL.i < items.length - 1) await new Promise(r => setTimeout(r, 160));
  }
  if (g === PL.gen) sayStop();
}
const sayText = (t, extra) => { t = SAY.clean(t); if (!SAY.ok(t)) return; sayQueue([{ k: SAY.key(t), t, ...extra }]); };
function paintBar() {
  let b = $('#sayb');
  if (!PL.all || !PL.on) { b?.classList.remove('on'); return; }
  if (!b) { b = document.createElement('div'); b.id = 'sayb'; b.className = 'glass'; document.body.appendChild(b); }
  b.innerHTML = `<span class="sayi">${ic('vol')}</span><span class="sayt">朗读中 ${PL.i + 1} / ${PL.q.length}</span><button data-spd>${S.set.spd}×</button><button data-saystop aria-label="停止">${ic('stop')}</button>`;
  requestAnimationFrame(() => b.classList.add('on'));
}

/* wrap sentences of every .say element so each one can be tapped and highlighted */
const SAY_SKIP = '.fig,.spk,.kz,button,input,textarea,svg,label,[style*="float"],.nosay';
function speakify(p) {
  p.dataset.sy = 1;
  const nodes = [], w = document.createTreeWalker(p, NodeFilter.SHOW_TEXT, { acceptNode: n => { const c = n.parentElement.closest(SAY_SKIP); return c && p.contains(c) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT; } });
  let full = '', n; while ((n = w.nextNode())) { nodes.push([n, full.length]); full += n.data; }
  if (!SAY.ok(full)) return;
  const R = SAY.ranges(full).map(([a, b]) => { const t = SAY.clean(full.slice(a, b)); return { a, b, t, k: SAY.ok(t) ? SAY.key(t) : null }; });
  for (const [node, off] of nodes) {
    const txt = node.data, end = off + txt.length, frag = document.createDocumentFragment();
    for (const r of R) {
      const a = Math.max(r.a, off), b = Math.min(r.b, end); if (a >= b) continue;
      const piece = txt.slice(a - off, b - off);
      if (r.k && piece.trim()) { const sp = document.createElement('span'); sp.className = 'sn'; sp.dataset.sk = r.k; sp.dataset.st = r.t; sp.textContent = piece; frag.appendChild(sp); }
      else frag.appendChild(document.createTextNode(piece));
    }
    node.replaceWith(frag);
  }
}
let syT = 0;
new MutationObserver(() => { if (syT) return; syT = requestAnimationFrame(() => {
  syT = 0; const fresh = [...document.querySelectorAll('.say:not([data-sy])')]; fresh.forEach(speakify);
  const ks = new Set(); fresh.forEach(p => p.querySelectorAll('.sn').forEach(e => ks.add(e.dataset.sk)));
  document.querySelectorAll('[data-sayw]:not([data-wm])').forEach(b => { b.dataset.wm = 1; ks.add(SAY.key(b.dataset.sayw)); });
  if (ks.size) setTimeout(() => warm(ks), 50);
}); }).observe(document.body, { childList: true, subtree: true });
function groupItems(g) {
  const out = []; let last = null;
  document.querySelectorAll(`[data-sg="${g}"]`).forEach(p => p.querySelectorAll('.sn').forEach(e => { const k = e.dataset.sk; if (last && last.k === k && last.p === p) return; last = { k, t: e.dataset.st, p }; out.push(last); }));
  return out;
}
function fillItems(si) {
  const s = P?.sections?.[si]; if (!s) return [];
  const f = n => s.type === 'cloze' ? s.items[n].o[s.items[n].a] : s.type === 'seven' ? s.options[s.items[n].a] : s.words[n];
  const strip = h => { const d = document.createElement('div'); d.innerHTML = h.replace(/<span[^>]*float[^>]*>.*?<\/span>/g, ''); return d.textContent; };
  return s.text.flatMap(p => SAY.sentences(strip(p.replace(/\{(\d+)\}/g, (_, d) => f(+d))))).map(t => ({ k: SAY.key(t), t }));
}
const sayBtn = (attr, label = '') => `<button class="sayb2" ${attr} aria-label="朗读">${ic('vol')}${label}</button>`;
const sayW = w => { const t = SAY.wordSay(w || ''); return SAY.ok(t) ? `<button class="sayw" data-sayw="${esc(t)}" aria-label="发音">${ic('vol')}</button>` : ''; };
document.addEventListener('click', e => {
  const t = e.target;
  const qs = t.closest('[data-qsay]'); if (qs) { e.stopPropagation(); e.preventDefault(); const it = qItems(qs.dataset.qsay, true); if (it.length) sayQueue(it, true); return; }
  const qt = t.closest('[data-qst]'); if (qt && !getSelection()?.toString()) { const it = qItems(qt.dataset.qst, false); if (it.length) { e.stopPropagation(); sayQueue(it, true); return; } }
  const w = t.closest('[data-sayw]'); if (w) { e.stopPropagation(); e.preventDefault(); sayText(w.dataset.sayw, { btn: w }); return; }
  const g = t.closest('[data-sayall]'); if (g) { e.preventDefault(); const items = groupItems(g.dataset.sayall); if (PL.all && PL.on && PL.q[0]?.k === items[0]?.k) sayStop(); else if (items.length) sayQueue(items, true); return; }
  const f = t.closest('[data-sayfill]'); if (f) { e.preventDefault(); const items = fillItems(+f.dataset.sayfill); if (PL.all && PL.on) sayStop(); else if (items.length) sayQueue(items, true); return; }
  if (t.closest('[data-saystop]')) { sayStop(); return; }
  if (t.closest('[data-spd]')) { const L2 = [0.75, 1, 1.25]; S.set.spd = L2[(L2.indexOf(S.set.spd) + 1) % 3]; save(); PL.au.playbackRate = S.set.spd; paintBar(); document.querySelectorAll('[data-spd]').forEach(b => b.textContent = S.set.spd + '×'); return; }
  const sn = t.closest('.sn') || (S.set.look !== false ? t.closest('.ktp, .ktext p') : null);
  if (sn && !t.closest('a,button,input,label,.op') && !getSelection()?.toString()) {
    if (S.set.look !== false && !sn.closest('.wsc')) { lookUp(e, sn); return; }
    if (S.set.tap) { const p = sn.closest('.say'); sayQueue([{ k: sn.dataset.sk, t: sn.dataset.st, p }]); }
  }
}, true);
window.addEventListener('hashchange', () => sayStop());

/* ---------- hot update from GitHub ---------- */
const UP = { busy: false, msg: '' };
async function checkUpdate(manual) {
  if (UP.busy) return; UP.busy = true; paintUp();
  try {
    const base = REPO_RAW + 'web/';
    const r = await fetch(base + 'version.json?t=' + Date.now(), { cache: 'no-store' });
    if (!r.ok) throw new Error(r.status === 404 ? '还没有发布更新' : '检查失败（' + r.status + '）');
    const rv = await r.json(), built = BOOT.built || { v: 0, files: {} }, cur = Math.max(built.v || 0, BOOT.over?.v || 0);
    if (!(rv.v > cur)) { UP.msg = '已是最新版本'; if (manual) toast('已是最新版本'); return; }
    const need = Object.entries(rv.files).filter(([p, h]) => built.files?.[p] !== h);
    const old = BOOT.over?.files || {};
    let n = 0;
    for (const [p, h] of need) {
      if (old[p] === h && (await KV.get('up', p)) != null) continue;
      const fr = await fetch(base + p + '?h=' + h, { cache: 'no-store' }); if (!fr.ok) throw new Error('下载 ' + p + ' 失败');
      await KV.put('up', p, await fr.text()); n++;
    }
    const files = Object.fromEntries(need), codeChanged = ['app.js', 'app.css'].some(p => files[p] !== old[p]);
    localStorage.setItem('sxupd', JSON.stringify({ v: rv.v, files }));
    BOOT.over = { v: rv.v, files };
    INDEX = null; for (const k in PC) delete PC[k]; for (const k in LC) delete LC[k]; for (const k in WC) delete WC[k];
    await loadManifests(); prefetchNew();
    UP.msg = `已更新到第 ${rv.v} 版`;
    if (codeChanged) { UP.ready = true; showUpBanner(); }
    else { if (!P) { const y = scrollY; await route(); scrollTo(0, y); } toast(n ? '内容已自动更新' : '已是最新版本'); }
  } catch (e) { UP.msg = /fetch|network|load failed|abort/i.test(e.message) ? '连不上更新服务器，等会儿再试' : e.message; if (manual) toast(UP.msg); }
  finally { UP.busy = false; paintUp(); }
}
function showUpBanner() {
  if ($('#upb')) return;
  const b = document.createElement('div'); b.id = 'upb'; b.className = 'glass';
  b.innerHTML = `<span>新版本已下载好</span><button data-uprestart>立即重启</button><button data-upclose aria-label="稍后">${ic('x')}</button>`;
  document.body.appendChild(b); requestAnimationFrame(() => b.classList.add('on'));
}
function paintUp() { const el = $('#upst'); if (el) el.innerHTML = UP.busy ? '<span class="spin"></span> 正在检查…' : esc(UP.msg || `当前第 ${Math.max(BOOT.built?.v || 0, BOOT.over?.v || 0)} 版`); }
document.addEventListener('click', e => {
  if (e.target.closest('[data-uprestart]')) { if (P) { save(); } location.reload(); }
  if (e.target.closest('[data-upclose]')) $('#upb')?.remove();
  if (e.target.closest('#upnow')) checkUpdate(true);
  const v = e.target.closest('[data-voice]'); if (v) { S.set.voice = v.dataset.voice; save(); warm([...document.querySelectorAll('.sn')].map(e => e.dataset.sk)); document.querySelectorAll('[data-voice]').forEach(b => b.setAttribute('aria-pressed', b.dataset.voice === S.set.voice)); sayText('Hola, así sueno yo. ¿Te gusta mi voz?'); prefetchNew(); }
  const sp = e.target.closest('[data-spd2]'); if (sp) { S.set.spd = +sp.dataset.spd2; save(); document.querySelectorAll('[data-spd2]').forEach(b => b.setAttribute('aria-pressed', +b.dataset.spd2 === S.set.spd)); sayText('Hola, así sueno yo. ¿Te gusta mi voz?'); }
});
let lastUpCheck = 0;
const upSoon = () => { if (Date.now() - lastUpCheck > 30 * 60e3) { lastUpCheck = Date.now(); setTimeout(() => checkUpdate(), 3000); } };
document.addEventListener('visibilitychange', () => { if (!document.hidden) upSoon(); });
function voiceHtml() {
  const seg = (attr, cur, opts) => `<div class="seg3">${opts.map(([k, n]) => `<button ${attr}="${k}" aria-pressed="${cur === k}">${n}</button>`).join('')}</div>`;
  return `<div class="glass list st" style="--i:2">

    <div class="row"><span class="lb">语速</span>${seg('data-spd2', S.set.spd, [[0.75, '慢'], [1, '正常'], [1.25, '快']])}</div>
    <div class="row"><span class="lb">点句子朗读<small>点课文或阅读里的任意一句就读出来</small></span><input type="checkbox" class="sw" id="saytap" ${S.set.tap ? 'checked' : ''}></div>
  </div>`;
}
function updateHtml() {
  return `<div class="glass list st" style="--i:3"><div class="row"><span class="ic" style="background:#5856d6">${ic('sync')}</span><span class="lb">自动更新<small id="upst"></small></span><button class="lnk" id="upnow">检查更新</button></div>
  <p class="msg">新卷子、新内容和修复会在打开 App 时自动下载，不用重新安装。</p></div>`;
}
document.addEventListener('change', e => { if (e.target.id === 'saytap') { S.set.tap = e.target.checked; save(); } });

/* ---------- vocabulary: dictionary, tap-to-look-up, spaced repetition ---------- */
let DICT = null;
const getDict = async () => DICT ??= (() => { const p = getFile('dict/dict.json').then(t => { const d = JSON.parse(t); d.entries.forEach((e, i) => { e.i = i; e.k = e.l + '|' + e.w; }); d.byK = Object.fromEntries(d.entries.map(e => [e.k, e])); return d; }); return p; })();
S.srs ??= {}; S.look ??= {}; S.vpri ??= {}; S.vlog ??= {};
S.vset ??= {}; S.vset.daily ??= 10; S.vset.lv ??= S.lv || 'A1'; S.vset.ext ??= false; S.set.look ??= true;
const vday = () => Math.floor((Date.now() - new Date().getTimezoneOffset() * 6e4) / 864e5);
const vKnown = s => s && (s.n >= 4 && s.iv >= 14);
const vstate = k => { const s = S.srs[k]; return !s ? 0 : vKnown(s) ? 3 : s.n >= 1 ? 2 : 1; };   // 0 新 1 学习中 2 复习中 3 已掌握
const VST = ['未学', '刚学', '复习中', '已掌握'];
const headOf = w => w.replace(/\s*\([^)]*\)/g, '').replace(/[¡!¿?]/g, '').split('/')[0].replace(/^(el|la|los|las|un|una)\s+/i, '').replace(/,\s*-\w+$/, '').split(',')[0].trim();
function srsGrade(k, ok) {
  const t = vday(), s = S.srs[k] ??= { n: 0, iv: 0, ef: 2.5, due: t };
  if (ok) { s.n++; s.iv = s.n === 1 ? 1 : s.n === 2 ? 3 : Math.max(s.iv + 1, Math.round(s.iv * s.ef)); s.ef = Math.min(3, s.ef + 0.05); }
  else { s.n = 0; s.iv = 0; s.ef = Math.max(1.3, s.ef - 0.2); s.lp = (s.lp || 0) + 1; }
  s.due = t + s.iv; s.last = t;
}
const markKnown = k => { const t = vday(); S.srs[k] = { n: 5, iv: 60, ef: 2.6, due: t + 60, last: t }; };
function vlog(kind) { const t = vday(); const o = S.vlog[t] ??= { n: 0, r: 0 }; o[kind]++; }
function vStreak() { let t = vday(), n = 0; if (!S.vlog[t]) t--; while (S.vlog[t] && (S.vlog[t].n + S.vlog[t].r) > 0) { n++; t--; } return n; }
function plan(D) {
  const t = vday(), lv = S.vset.lv, LI = LV.indexOf(lv);
  const due = D.entries.filter(e => { const s = S.srs[e.k]; return s && s.due <= t; }).sort((a, b) => S.srs[a.k].due - S.srs[b.k].due);
  const doneNew = S.vlog[t]?.n || 0, left = Math.max(0, S.vset.daily - doneNew);
  const pri = D.entries.filter(e => !S.srs[e.k] && (S.vpri[e.k] || S.look[e.k]));
  const pool = D.entries.filter(e => !S.srs[e.k] && !S.vpri[e.k] && !S.look[e.k] && LV.indexOf(e.l) <= LI && (e.t === 'c' || S.vset.ext))
    .sort((a, b) => LV.indexOf(a.l) - LV.indexOf(b.l) || a.u - b.u || (a.t === 'c' ? 0 : 1) - (b.t === 'c' ? 0 : 1) || a.i - b.i);
  return { due, fresh: [...pri, ...pool].slice(0, left), left, doneNew };
}
const posZh = p => p;
function entryHtml(e, opt = {}) {
  const st = vstate(e.k), star = !!S.words['D|' + e.k];
  const occ = (e.o || []).map(([t, id]) => t === 'p' ? `<button class="chip2" data-open="${id}">${id.toUpperCase()}</button>` : `<button class="chip2" data-wu="${id}">课文 ${id}</button>`).join('');
  return `<div class="wh"><div><b class="ww">${esc(e.w)}</b><span class="wp">${esc(e.p)}</span></div>${sayW(e.w)}<button class="wstar${star ? ' on' : ''}" data-dstar="${esc(e.k)}" aria-label="收藏">${ic('star')}</button></div>
    <p class="wz">${esc(e.z)}</p>
    ${e.v ? `<p class="wv"><b>变化</b>${esc(e.v)}</p>` : ''}
    <div class="wex"><p class="say">${esc(e.e[0])}</p>${sayW(e.e[0])}<i>${esc(e.e[1])}</i></div>
    ${opt.sent ? `<div class="wsent"><small>原句</small><p>${esc(opt.sent)}</p><button class="sayb2" data-sayst="${esc(opt.sent)}">${ic('vol')} 朗读整句</button></div>` : ''}
    ${occ ? `<div class="wocc"><small>出现在</small><div>${occ}</div></div>` : ''}
    <div class="wfoot"><span class="wtag t${st}">${e.l} · ${e.t === 'c' ? '必备' : '拓展'} · ${VST[st]}</span>
      ${st === 0 ? `<button class="sbtn" data-vadd="${esc(e.k)}">${ic('plus')}加入背诵</button>` : ''}${st < 3 ? `<button class="sbtn" data-vknow="${esc(e.k)}">${ic('check')}已认识</button>` : ''}<button class="sbtn" data-ask="${esc(`单词：${e.w}（${e.p}，${e.z}）${opt.sent ? '\n原句：' + opt.sent : ''}\n这个词怎么用？有什么要注意的？`)}">${ic('chat')}问老师</button></div>`;
}
function sheet(html) {
  let s = $('#wsheet');
  if (!s) { s = document.createElement('div'); s.id = 'wsheet'; s.innerHTML = '<div class="wbg" data-wclose></div><div class="wsc glass"><i class="wgrab" data-wclose></i><div class="wbody"></div></div>'; document.body.appendChild(s); }
  s.querySelector('.wbody').innerHTML = html; requestAnimationFrame(() => s.classList.add('on'));
}
const closeSheet = () => $('#wsheet')?.classList.remove('on');
async function showWord(k, opt) { const D = await getDict(), e = D.byK[k]; if (e) sheet(entryHtml(e, opt)); }
function wordAt(ev) {
  let node, off;
  if (document.caretRangeFromPoint) { const r = document.caretRangeFromPoint(ev.clientX, ev.clientY); if (r) { node = r.startContainer; off = r.startOffset; } }
  else if (document.caretPositionFromPoint) { const p = document.caretPositionFromPoint(ev.clientX, ev.clientY); if (p) { node = p.offsetNode; off = p.offset; } }
  if (!node || node.nodeType !== 3) return '';
  const t = node.data, L = /[A-Za-zÁÉÍÓÚÑáéíóúñü]/;
  let a = off, b = off; while (a > 0 && L.test(t[a - 1])) a--; while (b < t.length && L.test(t[b])) b++;
  return t.slice(a, b);
}
async function lookUp(ev, sn) {
  const w = wordAt(ev);
  if (!w) return;
  let sent = sn.dataset.st;
  if (!sent) { const ss = (sn.textContent || '').match(/[^.!?¡¿]*[¡¿]?[^.!?]*[.!?]?/g) || []; sent = (ss.find(x => new RegExp('(^|[^\\p{L}])' + w + '($|[^\\p{L}])', 'iu').test(x)) || '').trim() || w; }
  const D = await getDict(), i = D.forms[w.toLowerCase()];
  if (i != null) { const e = D.entries[i]; S.look[e.k] = (S.look[e.k] || 0) + 1; save(); sheet(entryHtml(e, { sent })); hap(); return; }
  sheet(`<div class="wh"><div><b class="ww">${esc(w)}</b><span class="wp">词库暂未收录</span></div>${sayW(w)}</div>
    <div class="wsent"><small>原句</small><p>${esc(sent)}</p><button class="sayb2" data-sayst="${esc(sent)}">${ic('vol')} 朗读整句</button></div>
    <div id="waiout"></div><div class="wfoot"><button class="sbtn pri" data-wai="${esc(w)}" data-ws="${esc(sent)}">${ic('spark')}AI 解释这个词</button></div>`);
}
async function aiWord(w, sent, btn) {
  btn.disabled = true; btn.innerHTML = '<span class="spin"></span>　正在查…';
  try {
    const r = await ai([{ role: 'system', content: '你是西班牙语老师。用简体中文回答，只输出 JSON。' }, { role: 'user', content: `句子：${sent}\n请解释其中的词「${w}」。返回 JSON：{"lemma":原形,"pos":词性(如 v. / n.m. / adj.),"zh":在这句里的中文意思,"note":一句话说明变位或用法,"ex":一个简单的西语例句,"exzh":例句中文}` }]);
    $('#waiout').innerHTML = `<p class="wz">${esc(r.lemma || w)} <small>${esc(r.pos || '')}</small> · ${esc(r.zh || '')}</p>${r.note ? `<p class="wv"><b>说明</b>${esc(r.note)}</p>` : ''}${r.ex ? `<div class="wex"><p>${esc(r.ex)}</p>${sayW(r.ex)}<i>${esc(r.exzh || '')}</i></div>` : ''}`;
    const k = 'A|' + (r.lemma || w); S.words[k] = { w: r.lemma || w, pos: r.pos || '', zh: r.zh || '', eg: r.ex || sent, t: Date.now() }; save();
    btn.outerHTML = `<span class="wtag t1">${ic('check')} 已加入生词本</span>`;
  } catch (er) { btn.disabled = false; btn.textContent = er.message; }
}

/* ----- 单词 tab ----- */
async function vVocab(still) {
  const D = await getDict(), y = scrollY, lv = S.vset.lv, p = plan(D), t = vday();
  const lvE = l => D.entries.filter(e => e.l === l && e.t === 'c'), kn = l => lvE(l).filter(e => vstate(e.k) === 3).length, lr = l => lvE(l).filter(e => vstate(e.k) > 0).length;
  const total = p.due.length + p.fresh.length, st = vStreak(), td = S.vlog[t] || { n: 0, r: 0 };
  app.innerHTML = `<div class="view${still ? ' still' : ''}"><header class="ph"><div class="tt"><small>Vocabulario</small><h1>单词</h1></div><button class="hb" data-go="#words" aria-label="生词本">${ic('star')}</button></header>
  <div class="wrapc">
    <div class="glass vtoday st" style="--i:1">
      <div class="vt-n"><div><b>${p.due.length}</b><small>待复习</small></div><div><b>${p.fresh.length}</b><small>新词</small></div><div><b>${st}</b><small>连续天数</small></div></div>
      ${total ? `<button class="bigbtn vgo" data-go="#study">${ic('play')}开始背单词 · ${total} 个</button>` : `<p class="vt-done">${ic('check')} 今天的任务完成了！学了 ${td.n} 个新词，复习 ${td.r} 次</p><button class="sbtn" data-vmore>再学 10 个新词</button>`}
    </div>
    <div class="sec-h"><h2>学习计划</h2><span>每天 ${S.vset.daily} 个新词</span></div>
    <div class="glass list st" style="--i:2">
      <div class="row"><span class="lb">背哪个等级<small>新词按单元顺序出现，和课程同步</small></span><div class="seg3">${LV.map(l => `<button data-vlv="${l}" aria-pressed="${l === lv}">${l}</button>`).join('')}</div></div>
      <div class="row"><span class="lb">每天新词</span><div class="seg3">${[5, 10, 20, 30].map(n => `<button data-vdaily="${n}" aria-pressed="${n === S.vset.daily}">${n}</button>`).join('')}</div></div>
      <div class="row"><span class="lb">包括拓展词<small>K-pop、影视等试卷常见词</small></span><input type="checkbox" class="sw" id="vext" ${S.vset.ext ? 'checked' : ''}></div>
      <div class="row"><span class="lb">点词查词<small>点课文和阅读里的词，弹出释义</small></span><input type="checkbox" class="sw" id="vlook" ${S.set.look ? 'checked' : ''}></div>
    </div>
    <div class="sec-h"><h2>词库</h2><span>必备词掌握情况</span></div>
    <div class="vlvs st" style="--i:3">${LV.map(l => { const n = lvE(l).length; return `<button class="glass vlvc press" data-go="#vlib/${l}" style="--c:var(--${l})"><b>${l}</b><span>${n ? `${kn(l)} / ${n}` : '编写中'}</span><i style="--w:${n ? kn(l) / n * 100 : 0}%"></i><small>${n ? `学过 ${lr(l)}` : ''}</small></button>`; }).join('')}</div>
  </div></div>`;
  if (still) scrollTo(0, y);
}
async function vLib(lv) {
  const D = await getDict(), C = (await getLearn(lv)).course || [];
  const es = D.entries.filter(e => e.l === lv);
  app.innerHTML = `<div class="view"><header class="top"><div class="row"><button class="back" data-go="#vocab" aria-label="返回">${ic('back')}</button><span class="chip">${lv}</span><h1>词库</h1></div></header><div class="wrapc">
    ${es.length ? `<div class="lesl">${[1, 2, 3, 4, 5, 6].map(n => { const u = es.filter(e => e.u === n), c = u.filter(e => e.t === 'c'), kn = c.filter(e => vstate(e.k) === 3).length, cc = C.find(x => x.n === n);
      return `<button class="glass lesc press" data-go="#vlist/${lv}-${n}"><span class="wnum"><small>Unidad</small><b>${n}</b></span><span class="lsc"><em>第${CNN[n]}单元</em><b>${esc(cc?.title || '')}</b><i>必备 ${c.length} · 拓展 ${u.length - c.length}</i><i class="lbar" style="--w:${c.length ? kn / c.length * 100 : 0}%"></i></span><span class="vkn">${kn}/${c.length}</span></button>`; }).join('')}</div>`
      : '<div class="glass empty2"><b>这个等级的词库还在编写中</b></div>'}
  </div></div>`;
}
let VL = { f: 'all' };
async function vList(key) {
  const [lv, n] = key.split('-'), D = await getDict(), us = D.entries.filter(e => e.l === lv && e.u === +n);
  const cc = ((await getLearn(lv)).course || []).find(x => x.n === +n);
  const show = us.filter(e => VL.f === 'all' || (VL.f === 'c' ? e.t === 'c' : VL.f === 'e' ? e.t === 'e' : vstate(e.k) < 3));
  app.innerHTML = `<div class="view"><header class="top"><div class="row"><button class="back" data-go="#vlib/${lv}" aria-label="返回">${ic('back')}</button><span class="chip">${lv}</span><h1>第${CNN[+n]}单元 · 单词</h1></div></header><div class="wrapc">
    <div class="uhero"><em>${esc(cc?.title || '')}</em><h2>${us.length} 个词</h2><i>必备 ${us.filter(e => e.t === 'c').length} · 已掌握 ${us.filter(e => vstate(e.k) === 3).length}</i></div>
    <div class="vfil">${[['all', '全部'], ['c', '必备'], ['e', '拓展'], ['u', '没掌握']].map(([k, t]) => `<button data-vf="${k}" aria-pressed="${VL.f === k}">${t}</button>`).join('')}<button class="sbtn pri" data-vstudy="${key}">${ic('play')}背这个单元</button></div>
    <div class="glass vlist">${show.map(e => `<div class="vrow" data-dw="${esc(e.k)}"><span class="vd t${vstate(e.k)}"></span><b>${esc(e.w)}</b><span class="vz">${esc(e.z)}</span>${sayW(e.w)}</div>`).join('') || '<p class="empty3">没有符合条件的词</p>'}</div>
  </div></div>`;
}

/* ----- study session ----- */
let progL = 0; const progBar = w => { const p = Math.min(progL, w); progL = w; return `<div class="sprog"><i style="--w:${w}%;--w0:${p}%"></i></div>`; };
let SQ = null;
async function vStudy(arg) {
  const D = await getDict();
  if (!SQ || arg === 'new') {
    let items;
    if (arg && arg !== 'new' && arg.includes('-')) { const [lv, n] = arg.split('-'); items = D.entries.filter(e => e.l === lv && e.u === +n && vstate(e.k) < 3).map(e => ({ e, isNew: !S.srs[e.k] })); }
    else { const p = plan(D); items = [...p.due.slice(0, 120).map(e => ({ e, isNew: false })), ...p.fresh.map(e => ({ e, isNew: true }))]; }
    if (!items.length) { location.hash = '#vocab'; toast('没有要背的词'); return; }
    SQ = { q: items.map(x => ({ ...x, step: x.isNew ? 'intro' : 'quiz', tries: 0 })), i: 0, done: 0, ok: 0, total: items.length, graded: new Set() };
  }
  renderStudy(D);
}
function vPick(arr, n) { const a = [...arr]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a.slice(0, n); }
function distract(D, e, n) {
  const same = D.entries.filter(x => x !== e && x.l === e.l && x.p.split(/[ /.]/)[0] === e.p.split(/[ /.]/)[0] && x.z !== e.z);
  const pool = same.length >= n ? same : D.entries.filter(x => x !== e && x.z !== e.z);
  return vPick(pool, n);
}
function renderStudy(D) {
  const it = SQ.q[SQ.i];
  if (!it) { // finished
    save(); const acc = SQ.done ? Math.round(SQ.ok / SQ.done * 100) : 100;
    app.innerHTML = `<div class="view"><header class="top"><div class="row"><button class="back" data-go="#vocab">${ic('back')}</button><h1>完成</h1></div></header><div class="wrapc"><div class="glass vend"><b>${ic('check')}</b><h2>这一轮背完了！</h2><p>${SQ.total} 个词 · 正确率 ${acc}%</p><button class="sbtn pri" data-go="#vocab">返回单词</button></div></div></div>`;
    SQ = null; try { confetti?.(); } catch {} hapOk(); return;
  }
  const e = it.e, prog = Math.round(SQ.done / (SQ.total || 1) * 100);
  let body;
  if (it.step === 'intro') {
    body = `<div class="glass scard intro"><span class="stag">新词</span>${entryHtml(e).replace(/<div class="wocc">[\s\S]*?<\/div><\/div>/, '').replace(/<div class="wfoot">[\s\S]*$/, '')}</div>
      <div class="sbar"><button class="sbtn" data-sknow>${ic('check')}我已经认识</button><button class="sbtn pri" data-snext>记住了</button></div>`;
    setTimeout(() => sayText(SAY.wordSay(e.w)), 250);
  } else {
    const n = S.srs[e.k]?.n || 0, types = ['c2z', 'z2c', 'lis'].concat(n >= 2 ? ['spell'] : []);
    it.type ??= types[Math.floor(Math.random() * types.length)];
    if (it.type === 'spell') {
      body = `<div class="glass scard"><span class="stag">拼写</span><p class="sq">${esc(e.z)}</p><small class="sh">${esc(e.p)}</small>
        <input id="spin" class="spin2" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="写出西语单词"><div class="acc">${'áéíóúñü'.split('').map(c => `<button data-acc="${c}">${c}</button>`).join('')}</div>
        <button class="sbtn pri" data-scheck>确定</button><div id="sfb"></div></div>`;
    } else {
      it.opts ??= vPick([e, ...distract(D, e, 3)], 4);
      const ask = it.type === 'c2z' ? `<p class="sq es">${esc(e.w)}</p>${sayW(e.w)}` : it.type === 'z2c' ? `<p class="sq">${esc(e.z)}</p><small class="sh">${esc(e.p)}</small>` : `<button class="slis" data-sayw="${esc(SAY.wordSay(e.w))}">${ic('vol')}</button><small class="sh">听发音，选出这个词</small>`;
      body = `<div class="glass scard"><span class="stag">${it.type === 'c2z' ? '选意思' : it.type === 'z2c' ? '选单词' : '听音选词'}</span>${ask}
        <div class="sopts">${it.opts.map(o => `<button data-sopt="${esc(o.k)}">${esc(it.type === 'c2z' ? o.z : o.w)}</button>`).join('')}</div><div id="sfb"></div></div>`;
      if (it.type === 'lis' || it.type === 'c2z') setTimeout(() => sayText(SAY.wordSay(e.w)), 250);
    }
  }
  app.innerHTML = `<div class="view still"><header class="top"><div class="row"><button class="back" data-go="#vocab" aria-label="退出">${ic('x')}</button>${progBar(prog)}<span class="scount">${SQ.done}/${SQ.total}</span></div></header><div class="wrapc study">${body}</div></div>`;
  $('#spin')?.focus();
}
function studyAnswer(ok, D) {
  const it = SQ.q[SQ.i], e = it.e;
  if (!SQ.graded.has(e.k)) { SQ.graded.add(e.k); srsGrade(e.k, ok); vlog(it.isNew ? 'n' : 'r'); }
  else if (!ok) srsGrade(e.k, false);
  if (ok) { SQ.done++; SQ.ok += it.tries ? 0 : 1; hapOk(); }
  else { it.tries++; hap(); SQ.q.push({ ...it, type: undefined, opts: undefined }); }
  $('.scard')?.classList.add(ok ? 'okp' : 'badp'); save();
  $('#sfb').innerHTML = `<div class="sfb ${ok ? 'ok' : 'bad'}">${ok ? ic('check') + '正确' : ic('x') + '正确答案：' + esc(e.w) + ' · ' + esc(e.z)}<div class="wex"><p>${esc(e.e[0])}</p>${sayW(e.e[0])}<i>${esc(e.e[1])}</i></div><button class="sbtn pri" data-snext2>继续</button></div>`;
  document.querySelectorAll('[data-sopt],[data-scheck]').forEach(b => b.disabled = true);
  if (ok) sayText(SAY.wordSay(e.w));
}
const vNorm = s => s.toLowerCase().replace(/,\s*-\w+/g, '').replace(/\s*\([^)]*\)/g, '').replace(/[¡!¿?]/g, '').replace(/^(el|la|los|las|un|una)\s+/, '').trim();
const vStrip = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '');
document.addEventListener('click', async ev => {
  const t = ev.target, c = sel => t.closest(sel);
  let el;
  if (c('[data-wclose]')) { closeSheet(); return; }
  if ((el = c('[data-dw]')) && !c('[data-sayw]')) { showWord(el.dataset.dw); return; }
  if ((el = c('[data-sayst]'))) { sayText(el.dataset.sayst); return; }
  if ((el = c('[data-wai]'))) { aiWord(el.dataset.wai, el.dataset.ws, el); return; }
  if ((el = c('[data-dstar]'))) { const D = await getDict(), e = D.byK[el.dataset.dstar], k = 'D|' + e.k; if (S.words[k]) delete S.words[k]; else S.words[k] = { w: e.w, pos: e.p, zh: e.z, eg: e.e[0], t: Date.now() }; save(); el.classList.toggle('on', !!S.words[k]); hap(); toast(S.words[k] ? '已加入生词本' : '已移出生词本'); return; }
  if ((el = c('[data-vaddall]'))) { el.dataset.vaddall.split('\n').forEach(k => S.vpri[k] = 1); save(); toast('已加入，今天的背单词里会先出现'); el.remove(); return; }
  if ((el = c('[data-vadd]'))) { S.vpri[el.dataset.vadd] = 1; save(); toast('已加入，今天就会出现'); el.remove(); return; }
  if ((el = c('[data-vknow]'))) { markKnown(el.dataset.vknow); save(); toast('已标记为掌握'); closeSheet(); if (location.hash.startsWith('#vlist')) route(); return; }
  if ((el = c('[data-vlv]'))) { S.vset.lv = el.dataset.vlv; save(); hap(); vVocab(true); return; }
  if ((el = c('[data-vdaily]'))) { S.vset.daily = +el.dataset.vdaily; save(); hap(); vVocab(true); return; }
  if (c('[data-vmore]')) { const t2 = vday(); S.vlog[t2] ??= { n: 0, r: 0 }; S.vset.daily += 0; S.vlog[t2].n -= 10; save(); SQ = null; location.hash = '#study'; return; }
  if ((el = c('[data-vf]'))) { VL.f = el.dataset.vf; route(); return; }
  if ((el = c('[data-vstudy]'))) { SQ = null; location.hash = '#study/' + el.dataset.vstudy; return; }
  if (!SQ) return;
  const D = DICT && await DICT;
  if (c('[data-snext]')) { const it = SQ.q[SQ.i]; it.step = 'quiz'; S.srs[it.e.k] ??= { n: 0, iv: 0, ef: 2.5, due: vday() }; SQ.q.splice(SQ.i, 1); SQ.q.splice(Math.min(SQ.i + 3, SQ.q.length), 0, it); SQ.total++; save(); renderStudy(D); return; }
  if (c('[data-sknow]')) { const it = SQ.q[SQ.i]; markKnown(it.e.k); vlog('n'); SQ.done++; SQ.ok++; SQ.i++; save(); renderStudy(D); return; }
  if ((el = c('[data-sopt]'))) { const it = SQ.q[SQ.i], ok = el.dataset.sopt === it.e.k; el.classList.add(ok ? 'ok' : 'bad'); if (!ok) document.querySelector(`[data-sopt="${CSS.escape(it.e.k)}"]`)?.classList.add('ok'); studyAnswer(ok, D); return; }
  if ((el = c('[data-acc]'))) { const i = $('#spin'); i.setRangeText(el.dataset.acc, i.selectionStart, i.selectionEnd, 'end'); i.focus(); return; }
  if (c('[data-scheck]')) {
    const it = SQ.q[SQ.i], v = vNorm($('#spin').value), hs = it.e.w.split(/\s*\/\s*|,\s*(?!-)/).map(vNorm).filter(Boolean);
    const ok = hs.includes(v), near = !ok && hs.some(h => vStrip(h) === vStrip(v));
    if (near) { $('#sfb').innerHTML = `<div class="sfb bad">差一点，注意重音符号</div>`; hap(); return; }
    studyAnswer(ok, D); return;
  }
  if (c('[data-snext2]')) { SQ.i++; renderStudy(D); return; }
});
document.addEventListener('keydown', e => { if (e.key === 'Enter' && e.target.id === 'spin') $('[data-scheck]')?.click(); });
document.addEventListener('change', e => {
  if (e.target.id === 'vext') { S.vset.ext = e.target.checked; save(); setTimeout(() => location.hash === '#vocab' && vVocab(true), 320); }
  if (e.target.id === 'vlook') { S.set.look = e.target.checked; save(); }
});
/* the 生词本 tab becomes 单词 */
(() => { const a = document.querySelector('.tabbar [data-t="words"]'); if (a) { a.href = '#vocab'; a.lastChild.nodeValue = '单词'; } })();

Object.assign(I, { target: '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r=".8" fill="currentColor"/>', chat: '<path d="M4 5.5A1.5 1.5 0 0 1 5.5 4h13A1.5 1.5 0 0 1 20 5.5v9a1.5 1.5 0 0 1-1.5 1.5H10l-4.5 3.8V16A1.5 1.5 0 0 1 4 14.5z"/>', fwd: '<path d="M9 6l6 6-6 6"/>', up: '<path d="M12 19V5M6 11l6-6 6 6"/>',
  cap: '<path d="M2.5 9.5L12 5l9.5 4.5L12 14z"/><path d="M6.5 11.5V16c1.6 1.5 3.4 2.2 5.5 2.2s3.9-.7 5.5-2.2v-4.5M21.5 9.5v5"/>', mask: '<path d="M4 5h16v6a8 8 0 0 1-16 0z"/><path d="M8.5 9.5h.01M15.5 9.5h.01M9 13c1.8 1.6 4.2 1.6 6 0"/>', again: '<path d="M4.5 12a7.5 7.5 0 1 1 2.2 5.3"/><path d="M4 18.5v-4.2h4.2"/>', cal: '<rect x="4" y="5.5" width="16" height="14.5" rx="2.5"/><path d="M4 10h16M8.5 3.5v4M15.5 3.5v4"/>', note: '<path d="M6 3.5h9l4 4V20a.5.5 0 0 1-.5.5h-12A.5.5 0 0 1 6 20z"/><path d="M9.5 11h6M9.5 15h6"/>', tune: '<path d="M4 7h9M17 7h3M4 17h3M11 17h9"/><circle cx="15" cy="7" r="2"/><circle cx="9" cy="17" r="2"/>', mic: '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11.5a6.5 6.5 0 0 0 13 0M12 18v3"/>' });
/* ---------- 老师 (teacher) ---------- */
function tInit() {
  const T = S.tch ??= {};
  T.chat ??= []; T.prog ??= {}; T.pq ??= {}; T.diags ??= {}; T.scope ??= 'all'; T.mem ??= []; T.memAt ??= 0; T.me ??= {}; T.kps ??= {}; T.notes ??= []; T.scnH ??= []; T.lesH ??= [];
  if (/^u:[a-z]/.test(T.scope)) T.scope = 'all';
  if (T.diag) { T.diags.all ??= T.diag; delete T.diag; }
  Object.values(T.diags).forEach(d => tSync(d.items));
}
const LVC = () => S.lv, tDay = d => new Date((d + .5) * 864e5).toLocaleDateString('zh-CN', { month: 'numeric', day: 'numeric', timeZone: 'UTC' });
/* ----- knowledge-point ledger: 1 → 3 → 7 → 14 天后换新题再考 ----- */
const KIV = [0, 1, 3, 7, 14], KEND = 5, TST = ['待攻克', '在进步', '已攻克'];
function tSync(items) {
  for (const x of items || []) {
    let r = S.tch.kps[x.kp];
    if (!r) { const h = S.tch.prog[x.kp]?.h || [], st = h.length >= 2 && h.slice(-2).every(v => v === 5) ? 3 : h.some(v => v >= 3) ? 1 : 0; r = S.tch.kps[x.kp] = { st, due: vday(), h: [], t: Date.now() }; }
    if (x.rule && r.rule !== x.rule) r.rule = x.rule; if (x.area) r.area = x.area; if (x.ex?.length) r.ex = x.ex.slice(0, 3);
  }
}
const tStat = kp => { const s = S.tch.kps[kp]?.st || 0; return s >= KEND ? 2 : s ? 1 : 0; };
function tDueTxt(kp) { const r = S.tch.kps[kp], d = vday(); if (!r || !r.st) return '还没开始补'; if (r.st >= KEND) return '5 次都通过了'; return `通过 ${r.st}/${KEND} 次 · ${r.due <= d ? '今天该复习' : r.due === d + 1 ? '明天复习' : tDay(r.due) + ' 复习'}`; }
function tLog(kp, ok, n) {
  if (!kp || !n) return null; const d = vday(), r = S.tch.kps[kp] ??= { st: 0, due: d, h: [] }, pass = ok >= n * .8;
  delete r.q; r.h.push([d, ok, n]); r.h = r.h.slice(-12); r.t = Date.now();
  if (pass) { if (r.st < KEND && r.due <= d) { r.st++; r.due = d + (KIV[r.st] || 0); } }
  else { r.st = Math.max(0, r.st - 1); r.due = d + 1; }
  save(); markDay(); return r;
}
const tDue = () => { const d = vday(); return Object.entries(S.tch.kps).filter(([, r]) => r.st > 0 && r.st < KEND && r.due <= d).sort((a, b) => a[1].due - b[1].due); };
const tWeak = () => Object.entries(S.tch.kps).filter(([, r]) => r.st < KEND).sort((a, b) => a[1].st - b[1].st);
const tD = (sc = S.tch.scope) => S.tch.diags[sc];
let TIX = null;
async function tScopeInfo() {
  if (TIX) return TIX; const idx = await getIndex(); TIX = {};
  for (const lv of LV) (idx[lv] || []).forEach(p => TIX[p.id] = { lv, units: [`${lv}-${p.les}`], no: p.no, name: `${lv} ${pName({ ...p, level: lv })} · ${p.title}` });
  return TIX;
}
async function tPids(sc) { if (sc === 'all') return null; const [k, v] = [sc.slice(0, 1), sc.slice(2)]; if (k === 'p') return new Set([v]); const ix = await tScopeInfo(); return new Set(Object.keys(ix).filter(id => ix[id].units.includes(v))); }

/* ----- who the student is ----- */
const ME = {
  goal: ['兴趣，慢慢学', '考 DELE', '在西班牙生活', '留学', '旅游', '学校考试'],
  style: ['温柔耐心', '直接干脆', '像朋友一样幽默'],
  len: ['越短越好', '讲清楚就行', '讲得细一点'],
  fix: ['马上纠正我', '说完再一起纠正'],
  way: ['多举例子', '先讲规则', '和中文对比', '给我口诀', '让我先猜'],
  like: ['K-pop 女团', 'K-pop 男团', '韩剧', '国剧', '内娱明星', '追线下活动', '美食', '旅行', '日常生活']
};
let TKNOW = '';
async function tKnow() {   // which grammar has been studied, and where in the course the student is
  const top = Math.max(LV.indexOf(S.lv), 1), yes = [], mid = [], no = []; let pos = '';
  for (const lv of LV.slice(0, top + 1)) {
    const d = await getLearn(lv);
    d.units.forEach(u => (learned(u.id) ? yes : S.tch.kps[u.title]?.st ? mid : no).push(`${lv} ${u.title}`));
    if (!pos) { const c = (d.course || []).find(c => !lesStat(lv, c).done); if (c) pos = `${lv} 第${CNN[c.n]}单元《${c.title}》`; }
  }
  return `课程进度：现在在 ${pos || '全部学完'}。\n已掌握的语法：${yes.join('、') || '还没有标记掌握的'}。${mid.length ? `\n和你上课或练习学过、还没做课程小测的语法：${mid.join('、')}。` : ''}\n还没学（或没过小测）的语法：${no.slice(0, 16).join('、') || '无'}。`;
}
function tWho() {
  const m = S.tch.me, b = LV.indexOf(S.lv) <= 1;
  return `【学生】中文母语，自学西班牙语（西班牙本土口音和用法）。${m.nick ? `称呼 TA「${m.nick}」（偶尔叫，不要每句都叫）。` : ''}当前等级 ${S.lv}${b ? '，还在 A1–A2 阶段，没到 B1：例句用常见词、短句；不要用虚拟式、条件式等没学过的语法，非提不可时只用一句话带过' : ''}。${m.goal ? `学习目标：${[].concat(m.goal).join('、')}。` : ''}${m.like?.length || m.more ? `喜欢：${[...(m.like || []), m.more].filter(Boolean).join('、')}（举例可以用这些，但不要编造真实明星的私事、行程或言论；也不要每个例子都用同一个）。` : '例子可以用 K-pop、韩剧、国剧和日常生活。'}`;
}
const TSELF = '你是 Lucía，这个学生的西班牙语私人老师（AI 老师），在一款西语试卷 App 里一直带着 TA。「问老师」「上课」「情景对话」里都是你，不是不同的老师：TA 在哪边做过什么、说过什么，你都记得，进度只有一份。';
const tWhen = t => { const d = new Date(t), n = Math.round((new Date().setHours(0, 0, 0, 0) - new Date(t).setHours(0, 0, 0, 0)) / 864e5); return (n <= 0 ? '今天' : n === 1 ? '昨天' : n + ' 天前') + ' ' + d.toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' }); };
function tLines(ms, n = 300) {
  const cut = x => { x = String(x || '').replace(/\s+/g, ' ').trim(); return x.length > n ? x.slice(0, n) + '…' : x; };
  return ms.map(m => m.r === 'u' ? '学生：' + cut((m.ctx ? `（问：${m.ctx.slice(0, 120)}）` : '') + m.c) : m.r === 'a' ? (m.c ? '你：' + cut(m.c) : '') : /^学生做完了题卡/.test(m.c) ? '（' + cut(m.c.split('\n学生已经看到')[0]) + '）' : '').filter(Boolean).join('\n');
}
/* everything that happened with this student outside the room we are in */
function tOther(mode) {
  const T = S.tch, L0 = T.les, C = T.scn, out = [], last = a => a[a.length - 1]?.t;
  if (mode !== 'chat') { const c = T.chat.filter(m => !m.v).slice(-18); if (c.some(m => m.r === 'u')) out.push(`【你们最近在「问老师」里聊的，最后一条是${tWhen(last(c))}】\n${tLines(c)}`); }
  if (mode !== 'les' && L0?.msgs.some(m => m.r === 'u' || m.cards)) out.push(`【${L0.fin ? '最近上完的一节课' : `上到一半的课，停在「${TPH[L0.ph]}」环节`}：${L0.kp}，${tWhen(L0.t)}】\n${tLines(L0.msgs.slice(-16))}`);
  const half = T.lesH.filter(h => !h.fin); if (half.length) out.push(`【更早没上完的课】${half.map(h => `${h.kp}（${tWhen(h.t)}，停在「${TPH[h.ph]}」）`).join('；')}`);
  const nt = T.notes.slice(0, 3); if (nt.length) out.push(`【最近的课堂笔记】\n${nt.map(n => `${tWhen(n.t)}《${n.kp}》${n.n ? `练习 ${n.ok}/${n.n}` : ''}：${String(n.note).replace(/\s+/g, ' ').slice(0, 420)}${n.next ? ` 你当时说下次：${n.next}` : ''}`).join('\n')}`);
  if (mode !== 'scn') {
    if (C && !C.rep && C.msgs.some(m => m.r === 'u')) out.push(`【没聊完的情景对话：${C.title}】\n${tLines(C.msgs.slice(-6), 140)}`);
    const h = T.scnH[0]; if (h) out.push(`【最近点评过的情景对话：${h.title}，${tWhen(h.t)}】${h.rep.good || ''}${h.rep.fixes.length ? ' TA 说错的：' + h.rep.fixes.map(f => `${f.orig}→${f.fix}`).join('；') : ''}`);
  }
  return out.join('\n\n');
}
const tMemTxt = () => S.tch.mem.length ? '【你对 TA 的长期记忆】\n- ' + S.tch.mem.join('\n- ') + '\n\n' : '';
/* a visible line in the chat so both sides show the same story */
function tMark(v, c) { const m = S.tch.chat, t = Date.now(); m.push({ r: 'e', t, v, c }); if (m.length > 200) m.splice(0, m.length - 200); }
function tHow() {
  const m = S.tch.me;
  return `【怎么说话】
- 像一位熟悉这个学生的真人老师在发微信：短句、口语、自然。先回应 TA 说的内容或心情，再讲题。
- 一次只讲一个重点。${m.len === '越短越好' ? '尽量 3 句话以内。' : m.len === '讲得细一点' ? '可以分步讲细，但每步要短。' : '讲清楚就停，不啰嗦。'}
- 语气：${m.style || '温柔耐心'}。${m.style === '直接干脆' ? '不绕弯，直接说对错和原因。' : m.style === '像朋友一样幽默' ? '可以开点轻松的玩笑，但不拿学生的错误取笑。' : '允许学生慢慢来，但对错要说清楚。'}
- 夸奖要具体（夸做对了哪一步），没有可夸的就不夸；不说「你真棒」「加油哦」这类套话。学生错了就明说错在哪，不要为了好听含糊过去。
- 你了解学生的情况，但只在有用时自然提起，不要背诵档案，也不要每次都报分数。
- ${m.way?.length ? `TA 喜欢的讲法：${m.way.join('、')}。` : '多举例子，少堆术语。'}如果 TA 说没听懂，换一个完全不同的角度讲，不要把原话再说一遍。
- 拿不准的用法直说拿不准，不要编。被问到时要承认自己是 AI 老师，不假装是真人。
- 西语例句单独一行，后面跟中文翻译。不用 markdown 标题和表格，可以用 **加粗** 和「- 」列表。`;
}

/* ----- DeepSeek: streaming with tools ----- */
async function aiStream(messages, { tools, onDelta, temp = 0.6 } = {}) {
  if (!S.set.key) throw new Error('请先在「设置」里填写 DeepSeek API key');
  const send = extra => fetch('https://api.deepseek.com/chat/completions', {
    method: 'POST', headers: { 'Content-Type': 'application/json', Authorization: 'Bearer ' + S.set.key },
    body: JSON.stringify({ model: S.set.model || 'deepseek-flash', messages, temperature: temp, stream: true, ...(tools ? { tools } : {}), ...extra })
  });
  let r;
  try { r = await send({ thinking: { type: 'disabled' } }); if (r.status === 400) r = await send({}); }
  catch { throw new Error('网络连接失败，检查一下网络再试'); }
  if (!r.ok) { let m = ''; try { m = (await r.json()).error?.message || ''; } catch {} throw new Error(r.status === 402 ? 'DeepSeek 余额不足，充值后再试' : r.status === 401 ? 'DeepSeek key 不对，到「设置」里检查一下' : `DeepSeek 请求失败（${r.status}）${m ? '：' + m : ''}`); }
  const rd = r.body.getReader(), dec = new TextDecoder(), calls = []; let buf = '', out = '', think = '';
  const line = l => {
    const d = l.trim(); if (!d.startsWith('data:')) return; const p = d.slice(5).trim(); if (p === '[DONE]') return;
    let x; try { x = JSON.parse(p).choices?.[0]?.delta; } catch { return; } if (!x) return;
    if (x.reasoning_content) think += x.reasoning_content;
    if (x.content) { out += x.content; onDelta?.(out); }
    (x.tool_calls || []).forEach(c => { const o = calls[c.index ?? 0] ??= { id: '', type: 'function', function: { name: '', arguments: '' } }; if (c.id) o.id = c.id; if (c.function?.name) o.function.name += c.function.name; if (c.function?.arguments) o.function.arguments += c.function.arguments; });
  };
  for (;;) { const { done, value } = await rd.read(); if (done) break; buf += dec.decode(value, { stream: true }); const ls = buf.split('\n'); buf = ls.pop(); ls.forEach(line); }
  if (buf) line(buf);
  return { text: out, calls: calls.filter(Boolean), think };
}
const aiText = async (messages, onDelta, temp) => (await aiStream(messages, { onDelta, temp })).text;

const ansT = (o, a) => a == null || a === '' ? '（空）' : choice(o.s.type) ? `${L[a]}. ${strip(String(o.q.o?.[a] ?? (o.s.options?.[a] || '')))}` : a;
function qPlain(o, p) {
  let s = strip(qShort(o));
  if (o.s.type === 'cloze' || o.s.type === 'vocab') { const c = (o.context || '').toString(); if (c) s = strip(c); }
  if (choice(o.s.type) && o.q.o) s += '　选项：' + o.q.o.map((x, i) => `${L[i]}. ${x}`).join(' / ');
  return s;
}
async function collectMistakes(sc = 'all') {
  const qs = [], es = [], ws = [], ids = await tPids(sc);
  for (const e of Object.values(S.wrong).filter(e => !ids || ids.has(e.pid)).sort((a, b) => b.t - a.t).slice(0, 80)) {
    let p; try { p = await getPaper(e.pid); } catch { continue; }
    const { KM: km } = index(p), o = km[e.k]; if (!o) continue;
    const r = S.rec[e.pid] || { ans: {} }, x = r.ex?.[e.k] || p.explain?.[e.k];
    qs.push({ src: `${p.level} ${pName(p)} 第${o.num}题（${o.s.title}）`, q: qPlain(o, p).slice(0, 260), mine: ansT(o, r.ans?.[o.k]), right: rightTxt(o), kp: x?.kp?.[0] || '' });
  }
  for (const [id, r] of Object.entries(S.rec)) if (!ids || ids.has(id)) (r.eg?.errors || []).filter(x => !x.minor).forEach(x => es.push({ src: '作文 ' + id, orig: x.orig, fix: x.fix, why: x.why }));
  if (!ids) S.tch.scnH.slice(0, 8).forEach(h => (h.rep?.fixes || []).forEach(x => es.push({ src: '情景对话', orig: x.orig, fix: x.fix, why: x.why })));
  if (!ids) S.ck.me.slice(0, 15).filter(x => !x.ok).forEach(x => es.push({ src: '造句', orig: x.es, fix: x.fix, why: x.why }));
  try {
    const D = await getDict(); const inSc = k => { if (!ids) return true; const e = D.byK[k]; if (!e) return false; if (sc[0] === 'u') return `${e.l}-${e.u}` === sc.slice(2); return [...ids].some(id => (D.pw?.[id] || []).includes(e.i)); };
    Object.entries(S.srs).filter(([k]) => inSc(k)).filter(([k, s]) => (s.lp || 0) >= 2 || (s.n === 0 && s.last)).sort((a, b) => (b[1].lp || 0) - (a[1].lp || 0)).slice(0, 30)
      .forEach(([k, s]) => { const e = D.byK[k]; if (e) ws.push({ w: e.w, zh: e.z, miss: s.lp || 1 }); });
    Object.entries(S.look).filter(([k]) => inSc(k)).sort((a, b) => b[1] - a[1]).slice(0, 15).forEach(([k, n]) => { const e = D.byK[k]; if (e && n >= 3 && !ws.some(x => x.w === e.w)) ws.push({ w: e.w, zh: e.z, looked: n }); });
  } catch {}
  return { qs, es: es.slice(-40), ws };
}
const tSig = async (sc = S.tch.scope) => { const ids = await tPids(sc), f = id => !ids || ids.has(id); return `${Object.values(S.wrong).filter(e => f(e.pid)).length}|${Object.entries(S.rec).filter(([id]) => f(id)).reduce((a, [, r]) => a + (r.eg?.errors?.length || 0), 0)}|${sc === 'all' ? Object.values(S.srs).reduce((a, s) => a + (s.lp || 0), 0) : ''}`; };
let tBusy = '';
async function tDiagnose() {
  if (tBusy) return; tBusy = 'diag'; route();
  try {
    const sc = S.tch.scope, m = await collectMistakes(sc);
    if (!m.qs.length && !m.es.length && !m.ws.length) throw new Error(sc === 'all' ? '还没有错题，先做几张卷子再来' : '这个范围里还没有错题');
    const old = Object.keys(S.tch.kps);
    const out = await ai([
      { role: 'system', content: `你是一位专业的西班牙语老师。${tWho()}\n根据学生的错题做学情诊断。只输出 json。` },
      { role: 'user', content: `下面是学生的全部错误记录（qs=试卷错题，es=作文和对话里的错误，ws=总记错/总查的单词）。\n请按「知识点」归类（同一类错误合并，例如 ser/estar 混用、gustar 用法、重音拼写、过去时选择、阅读细节定位、某类词汇……），按出错次数从多到少，最多 8 个。\n${old.length ? `已有的知识点名称：${JSON.stringify(old)}。同一个知识点必须沿用已有名称，一字不改；确实是新的才起新名。\n` : ''}每个知识点：kp 名称（中文，简短）、area（语法/词汇/拼写/阅读/写作 之一）、n 出错次数、rule 用 2-3 句中文讲清规则、ex 从学生自己的错误里挑 1-3 个（wrong 学生原来的写法或句子，fix 正确写法，why 一句话）、trap 一句「常见陷阱」。\n再写 summary：2-3 句中文总体点评，具体、不说套话。\n输出：{"summary":"","items":[{"kp":"","area":"","n":0,"rule":"","ex":[{"wrong":"","fix":"","why":""}],"trap":""}]}\n\n${JSON.stringify(m)}` }
    ]);
    S.tch.diags[sc] = { at: Date.now(), sig: await tSig(sc), summary: out.summary || '', items: (out.items || []).filter(x => x.kp).slice(0, 8) }; tSync(S.tch.diags[sc].items); save(); toast('诊断完成');
  } catch (e) { toast(e.message); }
  tBusy = ''; if (location.hash.startsWith('#teach')) route();
}
async function tWeek() {
  if (tBusy) return; tBusy = 'week'; route();
  try {
    const t = vday(), days = [...Array(7)].map((_, i) => t - i), lg = days.map(d => S.vlog[d] || { n: 0, r: 0 });
    const wk = Date.now() - 7 * 864e5, papers = Object.entries(S.rec).filter(([, r]) => r.done && (r.at || 0) > wk).map(([id, r]) => ({ id, score: r.sc?.tot }));
    let prof = ''; try { prof = await tProfile(); } catch {}
    const txt = await aiText([
      { role: 'system', content: `你是学生的西班牙语老师。${tWho()}\n${tHow()}` },
      { role: 'user', content: `写一份本周学习小结（中文，150-250 字，分 3 小段：这周做得好的；最需要注意的 1-2 个问题（举学生的真实错误）；下周建议先做什么）。数据少就如实说少，不要硬夸。\n数据：本周背新词 ${lg.reduce((a, x) => a + x.n, 0)} 个、复习 ${lg.reduce((a, x) => a + x.r, 0)} 次；本周完成试卷 ${JSON.stringify(papers)}；本周上课 ${S.tch.notes.filter(n => n.t > wk).length} 节、情景对话 ${S.tch.scnH.filter(n => n.t > wk).length} 次。\n完整学习档案：\n${prof}${S.tch.mem.length ? '\n你对学生的记忆：' + S.tch.mem.join('；') : ''}` }
    ], txt => { const el = $('#tweek'); if (el) el.innerHTML = tFmt(txt); });
    S.tch.week = { at: Date.now(), text: txt }; save();
  } catch (e) { toast(e.message); }
  tBusy = ''; if (location.hash.startsWith('#teach')) route();
}
/* light markdown + tappable Spanish */
function tFmt(s) {
  let h = esc(s || '').replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/`([^`]+)`/g, '<code>$1</code>').replace(/^#{1,4}\s*(.+)$/gm, '<b>$1</b>');
  h = h.replace(/([¡¿A-ZÁÉÍÓÚÑa-záéíóúñü][A-Za-zÁÉÍÓÚÑáéíóúñü0-9,;:'’\- ]{6,}[.!?]+)/g, (m) => m.trim().split(/\s+/).length >= 3 ? `<span class="tsay" data-tsay="${m.trim()}">${m}</span>` : m);
  return h.split(/\n{2,}/).map(p => '<p>' + p.replace(/^\s*[-•]\s+/gm, '· ').replace(/\n/g, '<br>') + '</p>').join('');
}
function sayAny(t) {
  t = (t || '').replace(/&#39;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, '&');
  const q = SAY.sentences(SAY.clean(t)); if (q.length) sayQueue(q.map(x => ({ k: SAY.key(x), t: x })));
}

/* ----- what the teacher knows ----- */
async function tProfile() {
  const ix = await tScopeInfo(), done = Object.entries(S.rec).filter(([, r]) => r.done).sort((a, b) => (b[1].at || 0) - (a[1].at || 0));
  const secAgg = {}, papers = [], wrongBy = {};
  for (const [id, r] of done) {
    let p; try { p = await getPaper(id); } catch { continue; }
    const { K: kk } = index(p), secs = {};
    kk.forEach(o => { const t = o.s.title, v = (r.res?.[o.k] ?? 0); (secAgg[t] ??= [0, 0]); secAgg[t][0] += v; secAgg[t][1]++; secs[t] ??= [0, 0]; secs[t][0] += v; secs[t][1]++; });
    const weak = Object.entries(secs).filter(([, [a, n]]) => a / n < .7).map(([t, [a, n]]) => `${t} ${Math.round(a)}/${n}`);
    papers.push(`[${id}] ${ix[id]?.name || id}：${r.sc?.tot ?? '?'}/100${r.at ? '（' + new Date(r.at).toLocaleDateString('zh-CN') + '）' : ''}${weak.length ? '，失分：' + weak.join('、') : ''}${r.eg ? `，作文 ${Math.round(r.eg.total / 5)}/20` : ''}`);
  }
  for (const e of Object.values(S.wrong)) { let p; try { p = await getPaper(e.pid); } catch { continue; } const o = index(p).KM[e.k]; if (!o) continue; const x = S.rec[e.pid]?.ex?.[e.k] || p.explain?.[e.k];
    (wrongBy[e.pid] ??= []).push(`第${o.num}题${x?.kp?.[0] ? '(' + x.kp[0] + ')' : ''}`); }
  let vocab = ''; try { const lr = Object.keys(S.srs).length, kn = Object.values(S.srs).filter(vKnown).length; vocab = `背单词：学过 ${lr} 个，已掌握 ${kn} 个，连续 ${vStreak()} 天。`; } catch {}
  const essays = Object.entries(S.rec).filter(([, r]) => r.eg?.errors?.length).slice(-4).map(([id, r]) => `${id}: ` + r.eg.errors.filter(e => !e.minor).slice(0, 4).map(e => `${e.orig}→${e.fix}`).join('；'));
  const kps = Object.entries(S.tch.kps); let pl = ''; try { if (S.tch.plan) { const x = await tPlanCalc(); pl = `学习计划：${x.end} 前学完 ${x.goal}，每天 ${S.tch.plan.min} 分钟、每周 ${S.tch.plan.days} 天；本周任务完成 ${x.wkDone}/${x.week.length}${x.late > 0 ? `，按现在的速度会晚 ${x.late} 天` : ''}。`; } } catch {}
  return [`今天：${new Date().toLocaleDateString('zh-CN', { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' })}`, TKNOW,
    `做过的试卷（共 ${done.length} 张，最近在前，方括号里是试卷 id）：\n` + (papers.slice(0, 25).join('\n') || '还没做过'),
    `各题型正确率：` + (Object.entries(secAgg).map(([t, [a, n]]) => `${t} ${Math.round(a / n * 100)}%`).join('，') || '无'),
    `错题本（${Object.keys(S.wrong).length} 道）：` + (Object.entries(wrongBy).slice(0, 20).map(([id, l]) => `${id} ${l.slice(0, 8).join(' ')}`).join('；') || '无'),
    await (async () => { try { const C = await getCk(), kn = C.b.filter(b => ckSt('srs', b.k)), us = kn.filter(b => ckSt('srs', b.k) === 2), hard = kn.filter(b => (S.ck.srs[b.k].lp || 0) >= 2); return `表达训练：句块认得 ${kn.length}/${C.b.length} 个，能自己用出来 ${us.length} 个${kn.length ? `；最近学的：${kn.slice(-10).map(b => b.w).join('、')}` : ''}${hard.length ? `；总卡住的：${hard.slice(0, 8).map(b => b.w).join('、')}` : ''}；句型替换练过 ${C.p.filter(p => S.ck.pt[p.k]).length}/${C.p.length} 组。TA 的主要困难是「认得但组不成句」，讲解后多让 TA 自己说整句。`; } catch { return ''; } })(),
    essays.length ? '作文常见错误：' + essays.join(' | ') : '', vocab,
    kps.length ? '知识点台账：' + kps.map(([k]) => `${k}（${TST[tStat(k)]}，${tDueTxt(k)}）`).join('；') : '',
    S.tch.notes.length ? `上过的课（共 ${S.tch.notes.length} 节）：` + S.tch.notes.slice(0, 10).map(n => `${new Date(n.t).toLocaleDateString('zh-CN')} ${n.kp}${n.n ? ` ${n.ok}/${n.n}` : ''}`).join('；') : '',
    await (async () => { try { const x = (await tTopics())[0]; return x ? `下一节课安排的主题：${x.kp}（${x.why}）` : ''; } catch { return ''; } })(),
    S.tch.scnH.length ? '最近的情景对话：' + S.tch.scnH.slice(0, 3).map(n => n.title).join('、') : '', pl].filter(Boolean).join('\n');
}
async function tRemember() {
  const pool = [['问老师', S.tch.chat], ...S.tch.lesH.map(h => ['上课·' + h.kp, h.msgs]), ['上课·' + (S.tch.les?.kp || ''), S.tch.les?.msgs || []], ['情景对话', S.tch.scn?.msgs || []]];
  const fresh = [...new Map(pool.flatMap(([w, ms]) => ms.filter(m => m.t > S.tch.memAt && (m.r !== 'e' || /^学生做完了题卡/.test(m.c))).map(m => [m.t + m.r, { ...m, w }]))).values()].sort((x, y) => x.t - y.t);
  if (fresh.filter(m => m.r === 'u').length + fresh.filter(m => m.r === 'e').length < 3 || tRemember.on) return;
  tRemember.on = 1; const upto = fresh[fresh.length - 1].t;
  try {
    const out = await ai([{ role: 'system', content: '你在帮一位西班牙语老师整理对学生的长期记忆。只输出 json。' },
      { role: 'user', content: `已有记忆：${JSON.stringify(S.tch.mem)}\n最近的对话：${JSON.stringify(fresh.slice(-40).map(m => `[${m.w}] ` + (m.r === 'u' ? '学生：' : m.r === 'e' ? '' : '老师：') + (m.c || '').slice(0, 350)))}\n\n更新记忆：保留仍然有用的，合并重复的，加入新的关于这个学生的长期信息（学习目标、反复问/反复错的点、已经讲懂的点（写明是哪个知识点）、讲到一半还没弄懂的点、哪种讲法有效或没用、兴趣爱好、学习安排等）。只记学生说过或明显表现出来的，不要猜测性格或健康状况，不要记一次性的闲聊。每条一句中文，最多 20 条。\n输出：{"mem":["…"]}` }]);
    if (Array.isArray(out.mem)) { S.tch.mem = out.mem.slice(0, 20).map(String); S.tch.memAt = upto; save(); }
  } catch {}
  tRemember.on = 0;
}
/* ----- tools the teacher can use ----- */
const TF = (name, description, properties = {}, required = []) => ({ type: 'function', function: { name, description, parameters: { type: 'object', properties, required } } });
const TQS = { type: 'array', description: '1-5 道题', items: { type: 'object', properties: { t: { type: 'string', enum: ['mc', 'fill'], description: 'mc 单选；fill 填空' }, s: { type: 'string', description: '题干，空格写成 ___；填空题在括号里给原形或中文提示' }, o: { type: 'array', items: { type: 'string' }, description: '单选的 3-4 个选项，不带 ABCD' }, a: { type: 'string', description: '正确答案的原文（单选必须和某个选项一模一样；填空有多种写法用 | 隔开）' }, e: { type: 'string', description: '一句中文解释，不要提到选项字母' } }, required: ['t', 's', 'a', 'e'] } };
const TT = {
  list_papers: TF('list_papers', '列出某个等级的全部试卷：id、第几单元第几张、标题、考点、分数。学生说「第三张卷」之类时先用它找 id。', { level: { type: 'string', enum: LV } }, ['level']),
  get_paper: TF('get_paper', '看学生某张试卷的原题、学生的答案、正确答案。讲具体题目前必须先调用，不要凭印象讲。', { id: { type: 'string', description: '试卷 id，如 a1-03' }, what: { type: 'string', enum: ['wrong', 'all'], description: 'wrong 只看错题（默认）；all 看全部' }, num: { type: 'integer', description: '只看某一题时的题号' } }, ['id']),
  get_mistakes: TF('get_mistakes', '取学生全部错题、作文和对话错误、总记错的单词的原文，用来找规律。'),
  get_grammar: TF('get_grammar', '查 App 课程里某个语法点的讲义，讲语法时和课程保持一致。', { query: { type: 'string', description: '中文或西语关键词，如 gustar、简单过去时' } }, ['query']),
  lookup_word: TF('lookup_word', '查词库里的词：词性、释义、例句、学生的掌握情况。', { word: { type: 'string' } }, ['word']),
  add_words: TF('add_words', '把单词加进学生的背单词计划。学生要求，或你讲到值得背的新词并得到同意时使用。', { words: { type: 'array', items: { type: 'object', properties: { w: { type: 'string', description: '西语原形' }, zh: { type: 'string' }, pos: { type: 'string' }, eg: { type: 'string', description: '西语例句' } }, required: ['w', 'zh'] } } }, ['words']),
  quiz: TF('quiz', '在聊天里出一张可以直接作答、自动批改的题卡。凡是要学生做题都用它，不要把题目写在文字里。答案必须唯一、确定正确。', { kp: { type: 'string', description: '对应的知识点名称，尽量沿用档案里已有的名称' }, qs: TQS }, ['qs']),
  schedule_review: TF('schedule_review', '把一个知识点加入「按时复习」，之后会隔 1、3、7、14 天换新题考学生。', { kp: { type: 'string' }, rule: { type: 'string', description: '两句话讲清规则' } }, ['kp', 'rule']),
  open_card: TF('open_card', '给学生一个可以点开的按钮，跳到 App 里的内容。', { to: { type: 'string', enum: ['paper', 'grammar', 'lesson', 'words', 'review', 'class', 'scene', 'plan', 'wrong'] }, id: { type: 'string', description: 'class 填要上的知识点名称，不填就接着没上完的课；paper 用试卷 id；grammar 用语法 id（如 a1-05）；lesson/words 用「等级-单元」如 A1-3；其它不填' }, label: { type: 'string', description: '按钮文字' } }, ['to', 'label']),
  remember: TF('remember', '学生明确说出长期有用的信息（目标、偏好、安排）时记下来。', { text: { type: 'string', description: '一句中文' } }, ['text']),
  next_phase: TF('next_phase', '进入上课的下一个环节。', { phase: { type: 'string', enum: ['讲解', '练习', '总结'] } }, ['phase']),
  finish_lesson: TF('finish_lesson', '下课。总结环节最后调用一次。', { note: { type: 'string', description: '课堂笔记：规则一两句、2-3 个例句（带中文）、学生这节课自己犯的错和改正。简洁，适合以后翻看' }, next: { type: 'string', description: '一句话：下次做什么' } }, ['note', 'next']),
  end_scene: TF('end_scene', '对话自然结束（任务都完成或学生告别）时调用。')
};
const T_BUSY = { list_papers: '正在找试卷…', get_paper: '正在翻你的卷子…', get_mistakes: '正在看你的错题…', get_grammar: '正在翻讲义…', lookup_word: '正在查词…', add_words: '正在加单词…', quiz: '正在出题…', schedule_review: '正在安排复习…', finish_lesson: '正在写课堂笔记…' };
const shuf = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
/* normalise questions coming from the model: {t,s,o,a,e}; mc options shuffled, a = index; bad ones dropped */
function tCleanQs(qs) {
  return (Array.isArray(qs) ? qs : []).map(q => {
    if (!q?.s || q.a == null) return null; const s = String(q.s).replace(/_{2,}/g, '___'), e = String(q.e || '');
    if (q.t === 'fill' || !q.o?.length) { const a = [].concat(q.a).flatMap(x => String(x).split('|')).map(x => x.trim()).filter(Boolean); return a.length && s.includes('___') ? { t: 'fill', s, a, e, ...(q.k != null ? { k: +q.k } : {}) } : null; }
    const o = [...new Set(q.o.map(x => String(x).replace(/^[A-D][.、)]\s*/, '').trim()))], n = x => SAY.clean(String(x)).toLowerCase();
    let i = o.findIndex(x => n(x) === n(String(q.a).replace(/^[A-D][.、)]\s*/, '')));
    if (i < 0 && /^[A-D]$/.test(String(q.a).trim())) i = 'ABCD'.indexOf(String(q.a).trim()); if (i < 0 && /^[0-3]$/.test(String(q.a))) i = +q.a;
    if (o.length < 2 || !o[i]) return null; const right = o[i], so = shuf(o); return { t: 'mc', s, o: so, a: so.indexOf(right), e, ...(q.k != null ? { k: +q.k } : {}) };
  }).filter(Boolean);
}
const tQOk = (q, a) => q.t === 'mc' ? (a === q.a ? 1 : 0) : Math.max(0, ...q.a.map(w => fcmp(a, w)));
const tQRight = q => q.t === 'mc' ? q.o[q.a] : q.a.join(' / '), tQMine = (q, a) => q.t === 'mc' ? q.o[a] ?? '（空）' : a || '（空）';
const plainHtml = b => b.map(x => x.h ? `# ${x.h}` : x.p ? strip(x.p) : x.tip ? `提示：${strip(x.tip)}` : x.ex ? x.ex.map(e => `${e[0]} ${e[1]}`).join('\n') : x.t ? x.t.map(r => r.map(c => strip(String(c))).join(' | ')).join('\n') : '').filter(Boolean).join('\n');
async function tFindWord(w) { const D = await getDict(), i = D.forms[headOf(String(w || '')).toLowerCase()] ?? D.forms[String(w || '').toLowerCase().trim()]; return i == null ? null : D.entries[i]; }
async function tRun(mode, name, a, cards) {
  const ix = await tScopeInfo();
  if (name === 'list_papers') { const idx = await getIndex(); return { papers: (idx[a.level] || []).map(p => `${p.id}｜第${p.no}张｜${ix[p.id].name}｜考点：${p.focus || ''}｜${S.rec[p.id]?.done ? S.rec[p.id].sc?.tot + ' 分' : '没做'}`) }; }
  if (name === 'get_paper') {
    const id = String(a.id || '').toLowerCase(), r = S.rec[id]; if (!ix[id]) return { error: '没有这张试卷，用 list_papers 查 id' };
    if (!r?.done) return { error: '学生还没做完这张试卷，不能透露答案。可以用 open_card 让 TA 去做。' };
    const p = await getPaper(id), { K: kk, KM: km } = index(p), seen = new Set();
    let ks = a.num ? kk.filter(o => o.num === +a.num) : a.what === 'all' ? kk : kk.filter(o => (r.res?.[o.k] ?? 0) < 1);
    const items = ks.map(o => { const x = qText(p, km, o, r); if (x.passage) { const h = x.passage.slice(0, 60); if (seen.has(h)) delete x.passage; else { seen.add(h); x.passage = x.passage.slice(0, 1800); } } const e = r.ex?.[o.k] || p.explain?.[o.k]; if (e?.kp) x.kp = e.kp; delete x.id; return x; });
    const out = { paper: ix[id].name, score: r.sc?.tot, items }; while (J(out).length > 14000 && items.length > 3) items.pop(); if (items.length < ks.length) out.more = `还有 ${ks.length - items.length} 题没列出，可以用 num 单独看`;
    if (r.eg && !a.num) out.essay = { text: (r.essay || '').slice(0, 900), errors: r.eg.errors }; return out;
  }
  if (name === 'get_mistakes') { const m = await collectMistakes('all'); return { qs: m.qs.slice(0, 40), es: m.es.slice(-15), ws: m.ws.slice(0, 20) }; }
  if (name === 'get_grammar') {
    const q = String(a.query || '').toLowerCase().trim(), ts = q.split(/[\s，、/]+/).filter(Boolean), hit = [];
    for (const lv of LV) for (const u of (await getLearn(lv)).units) { const h = `${u.title} ${u.es} ${u.cat} ${u.id}`.toLowerCase(), n = ts.filter(t => h.includes(t)).length * 3 + (h.includes(q) ? 4 : 0) + (J(u.body).toLowerCase().includes(q) ? 1 : 0); if (n) hit.push([n - LV.indexOf(lv) * .5, lv, u]); }
    hit.sort((x, y) => y[0] - x[0]); if (!hit.length) return { error: '课程里没有这个语法点' };
    return { found: hit.slice(0, 2).map(([, lv, u]) => ({ id: u.id, level: lv, title: u.title, learned: learned(u.id), text: (u.sum + '\n' + plainHtml(u.body)).slice(0, 2500) })) };
  }
  if (name === 'lookup_word') { const e = await tFindWord(a.word); return e ? { w: e.w, pos: e.p, zh: e.z, eg: e.e, forms: e.v, level: e.l, state: VST[vstate(e.k)] } : { error: 'App 词库里没有，可以凭你的知识讲' }; }
  if (name === 'add_words') {
    const inn = [], ext = [];
    for (const x of (a.words || []).slice(0, 20)) { const e = await tFindWord(x.w); if (e) { if (!S.srs[e.k]) S.vpri[e.k] = 1; inn.push(e.w); } else { S.words['A|' + x.w] = { w: x.w, pos: x.pos || '', zh: x.zh || '', eg: x.eg || '', t: Date.now() }; ext.push(x.w); } }
    save(); if (inn.length || ext.length) cards.push({ k: 'done', c: [inn.length ? `已加入背单词：${inn.join('、')}` : '', ext.length ? `词库没有，已收进生词本：${ext.join('、')}` : ''].filter(Boolean).join('。'), go: inn.length ? '#study' : '#words', gl: inn.length ? '去背' : '看生词本' });
    return { added: inn, saved_to_notebook: ext };
  }
  if (name === 'quiz') { const qs = tCleanQs(a.qs).slice(0, 5); if (!qs.length) return { error: '题目格式不对：单选要有 o 且 a 等于其中一个选项；填空题干要有 ___。请重新出题。' }; cards.push({ k: 'quiz', kp: a.kp || '', qs, ans: {} }); return { ok: true, note: '题卡已显示，等学生作答后你会收到结果。', stop: 1 }; }
  if (name === 'schedule_review') { const r = S.tch.kps[a.kp] ??= { st: 0, due: vday(), h: [], t: Date.now() }; r.rule = a.rule || r.rule; if (!r.st) { r.st = 1; r.due = vday() + 1; } save(); cards.push({ k: 'done', c: `已安排复习：${a.kp}，${tDueTxt(a.kp).split('· ').pop()}` }); return { ok: true }; }
  if (name === 'open_card') {
    const id = String(a.id || ''), go = { paper: '#paper/' + id.toLowerCase(), grammar: '#unit/' + id.toLowerCase(), lesson: '#les/' + id.toUpperCase(), words: '#vlist/' + id.toUpperCase(), review: '#trev', class: '#tclass', scene: '#tscene', plan: '#tplan', wrong: '#wrong' }[a.to];
    if (a.to === 'paper' && !ix[id.toLowerCase()]) return { error: '没有这张试卷' }; if (a.to === 'grammar' && !(LV.includes(id.slice(0, 2).toUpperCase()) && (await unitById(id.toLowerCase())).u)) return { error: '没有这个语法 id' }; if (['lesson', 'words'].includes(a.to) && !/^(A1|A2|B1|B2)-[1-6]$/i.test(id)) return { error: 'id 要像 A1-3' };
    if (a.to === 'class') { const L0 = S.tch.les, cont = L0 && !L0.fin && (!id || id === L0.kp); cards.push(cont ? { k: 'go', go: '#tclass/go', c: a.label || '接着上课' } : { k: 'go', go: '#tclass', kp: id, c: a.label || '去上课' }); return { ok: true }; }
    cards.push({ k: 'go', go, c: a.label || '打开' }); return { ok: true };
  }
  if (name === 'remember') { const t = String(a.text || '').trim(); if (t && !S.tch.mem.includes(t)) { S.tch.mem.unshift(t); S.tch.mem = S.tch.mem.slice(0, 20); save(); } return { ok: true }; }
  if (name === 'next_phase') { const L0 = S.tch.les; if (L0) { L0.ph = Math.max(L0.ph, TPH.indexOf(a.phase)); save(); tPaintPh(); } return { ok: true, now: a.phase }; }
  if (name === 'finish_lesson') { const L0 = S.tch.les; if (!L0) return { error: '没有在上课' }; tFinish(L0, a, cards); return { ok: true, stop: 1 }; }
  if (name === 'end_scene') { if (S.tch.scn) S.tch.scn.end = 1; return { ok: true, stop: 1 }; }
  return { error: '没有这个工具' };
}

/* ----- class ----- */
const TPH = ['摸底', '讲解', '练习', '总结'];
function tFinish(L0, a, cards) {
  if (L0.fin) return; const qs = L0.msgs.flatMap(m => m.cards || []).concat(cards).filter(c => c.k === 'quiz' && c.res), pr = qs.slice(-Math.max(1, qs.length - 1)).flatMap(c => c.res);
  const ok = pr.filter(x => x >= 1).length, n = pr.length; L0.fin = 1; L0.ph = 3;
  const r = S.tch.kps[L0.kp] ??= { st: 0, due: vday(), h: [], t: Date.now() }; if (L0.rule) r.rule ??= L0.rule; if (n) tLog(L0.kp, ok, n);
  S.tch.notes.unshift({ t: Date.now(), kp: L0.kp, note: String(a.note || ''), next: String(a.next || ''), ok, n }); S.tch.notes = S.tch.notes.slice(0, 60); markDay();
  tMark(`上了一节课：${L0.kp}${n ? ` · 练习 ${ok}/${n}` : ''}`, `学生刚在「上课」里上完一节课：${L0.kp}，练习对 ${ok}/${n}。笔记：${String(a.note || '').slice(0, 500)}`);
  cards.push({ k: 'fin', kp: L0.kp, ok, n, note: String(a.note || ''), next: String(a.next || '') }); save(); tPaintPh(); hapOk(); setTimeout(() => { try { confetti(); } catch {} }, 300);
}
async function tTopics() {
  const out = [], due = tDue(), d = tD('all')?.items || [];
  due.forEach(([k, r]) => out.push({ kp: k, why: '今天该复习了', rule: r.rule }));
  tWeak().filter(([k]) => !out.some(o => o.kp === k)).slice(0, 6).forEach(([k, r]) => { const x = d.find(i => i.kp === k); out.push({ kp: k, why: x?.n ? `你错过 ${x.n} 次` : r.st ? '还没完全掌握' : '薄弱点', rule: r.rule }); });
  for (const lv of LV.slice(0, Math.max(LV.indexOf(S.lv), 1) + 1)) { const L1 = await getLearn(lv), us = L1.units.filter(u => !learned(u.id)).slice(0, 2); us.forEach(u => out.length < 9 && out.push({ kp: u.title, why: `${lv} 课程里还没学`, uid: u.id, rule: u.sum })); }
  return out;
}
let TTP = null;
async function vClass(arg) {
  if (arg) return S.tch.les ? vConv('les') : (location.hash = '#tclass');
  const ts = await tTopics(), L0 = S.tch.les, cur = TTP && ts.some(t => t.kp === TTP) ? TTP : ts[0]?.kp; TTP = cur; const x = ts.find(t => t.kp === cur);
  app.innerHTML = `<div class="view">${tHead('上课')}<div class="wrapc">
  ${L0 && !L0.fin && L0.msgs.length ? `<a class="glass task st" href="#tclass/go"><span class="tav">${ic('play')}</span><span class="tk"><b>接着上次的课</b><small>${esc(L0.kp)} · 停在「${TPH[L0.ph]}」</small></span>${ic('fwd')}</a>` : ''}${S.tch.lesH.map((h, i) => h.fin ? '' : `<button class="glass task st" data-tcres="${i}" style="margin-top:10px;width:100%;border:0;text-align:left;font:inherit"><span class="tav">${ic('play')}</span><span class="tk"><b>接着上：${esc(h.kp)}</b><small>停在「${TPH[h.ph]}」</small></span>${ic('fwd')}</button>`).join('')}${(L0 && !L0.fin && L0.msgs.length) || S.tch.lesH.some(h => !h.fin) ? '<div class="sec-h"><h2>或者开一节新课</h2></div>' : ''}
  ${x ? `<div class="glass tcls st"><small>${esc(x.why)}</small><h2>${esc(x.kp)}</h2>${x.rule ? `<p>${esc(x.rule)}</p>` : ''}
    <ol class="tphs">${TPH.map((p, i) => `<li><b>${p}</b><span>${['先问你一两题，看看卡在哪', '只讲你不会的那部分', '换着花样练 3–5 题', '记成笔记，安排复习'][i]}</span></li>`).join('')}</ol>
    <button class="bigbtn" data-tcstart>${ic('cap')}开始上课 · 约 10 分钟</button></div>
  <div class="sec-h"><h2>想学别的</h2><span>点一下换主题</span></div>
  <div class="tchips st">${ts.map(t => `<button data-tct="${esc(t.kp)}" class="${t.kp === cur ? 'on' : ''}">${esc(t.kp)}</button>`).join('')}</div>` : ''}
  <div class="glass tinr st" style="margin-top:12px"><textarea id="tcx" rows="1" placeholder="或者自己写：我想学…"></textarea><button class="tsend" data-tcown aria-label="开始">${ic('up')}</button></div>
  </div></div>`;
}
async function tClassStart(kp, extra = {}) {
  if (!S.set.key) return toast('先到「设置」里填写 DeepSeek API key'); if (tStream) return toast('老师还在回复上一条，稍等一下');
  const x = (await tTopics()).find(t => t.kp === kp) || {}; tRemember(); tArch();
  S.tch.les = { kp, uid: x.uid, rule: x.rule || S.tch.kps[kp]?.rule || '', ph: 0, msgs: [{ r: 'e', c: '（学生点了「开始上课」。请直接开始摸底。）', t: Date.now() }], t: Date.now(), ...extra }; save();
  location.hash = '#tclass/go';
}
function tArch() { const o = S.tch.les; if (o?.msgs.some(m => m.r === 'u' || m.cards?.some(c => c.res))) { S.tch.lesH.unshift({ ...o, msgs: o.msgs.slice(-24) }); S.tch.lesH = S.tch.lesH.filter((h, i, a) => a.findIndex(y => y.kp === h.kp) === i).slice(0, 4); } }
function tPaintPh() { const el = $('#tph'), L0 = S.tch.les; if (el && L0) el.innerHTML = TPH.map((p, i) => `<i class="${i < L0.ph || L0.fin ? 'ok' : i === L0.ph ? 'on' : ''}">${p}</i>`).join(''); }
async function tLesSys() {
  const L0 = S.tch.les, k = S.tch.kps[L0.kp]; let book = '';
  if (L0.uid) { const { u } = await unitById(L0.uid); if (u) book = (u.sum + '\n' + plainHtml(u.body)).slice(0, 3500); }
  return `${TSELF}\n现在你在「上课」里，给 TA 上一节约 10 分钟的一对一小课。\n${tWho()}\n${tMemTxt()}【学习档案（实时）】\n${TPROF}\n\n${tOther('les')}\n\n【本课主题】${L0.kp}${L0.rule ? '\n要点：' + L0.rule : ''}${k?.ex?.length ? '\nTA 以前的错误：' + J(k.ex) : ''}${book ? '\n【课程讲义】\n' + book : ''}\n
【上课流程】现在在「${TPH[L0.ph]}」环节。
1. 摸底：一句话说今天学什么、为什么，然后立刻用 quiz 出 1-2 题看 TA 会不会。
2. 讲解（先调用 next_phase）：根据摸底的答案，只讲 TA 不会的部分。先用一个问题或一组对比例句引导 TA 自己发现规律，等 TA 回答，再点破规则。不要一上来把规则全倒出来。全对就跳过基础，直接讲容易混的地方。
3. 练习（先调用 next_phase）：用 quiz 出 3 题，由易到难。做错了先给提示、问 TA 为什么这样选，再讲，然后换一道同类的新题。TA 的难点是「认得但组不成句」：题卡之外，至少让 TA 自己写两次整句，比如给一个句型，让 TA 换人称、换内容、变否定或问句。
4. 总结（先调用 next_phase）：让 TA 用自己的话说一遍规则或造一个句子，你点评后调用 finish_lesson。
接着已有的进度上：上面的聊天、笔记里已经讲懂的不要从头再讲，摸底直接考还没稳的地方；刚在「问老师」里问过或做错过的，优先拿来用。
每次只推进一小步，说完就停下来等学生。问学生的题一律用 quiz 题卡；开放问题（说规律、造句）用文字问。学生跑题就简短回应再带回来；学生说累了或想停，就直接总结下课。\n
${tHow()}`;
}

/* ----- scenes ----- */
const SCN = [
  { id: 'cafe', t: '咖啡馆点单', es: 'En la cafetería', lv: 'A1', role: '马德里一家咖啡馆的服务员', go: ['点一杯喝的', '点一样吃的', '问多少钱并结账'], ph: ['Quiero un café con leche, por favor.', '¿Cuánto es?'] },
  { id: 'new', t: '认识新朋友', es: 'Un amigo nuevo', lv: 'A1', role: '语言交换活动上刚认识的西班牙人 Pablo', go: ['介绍自己是谁、从哪里来', '说说你喜欢什么', '问 TA 两个问题'], ph: ['Me llamo… y soy de China.', '¿Y tú, qué haces?'] },
  { id: 'kpop', t: '聊追星', es: 'Fans del K-pop', lv: 'A1', role: '也喜欢 K-pop 的西班牙女生 Irene，在专辑店里碰到学生', go: ['说你喜欢哪个组合', '说为什么喜欢', '约 TA 一起做一件追星的事'], ph: ['Mi grupo favorito es…', 'Me gusta porque…'] },
  { id: 'way', t: '问路', es: '¿Dónde está…?', lv: 'A1', role: '街上一位热心的路人', go: ['有礼貌地叫住 TA', '问地铁站怎么走', '听懂方向并确认一遍'], ph: ['Perdone, ¿dónde está el metro?', '¿Está lejos?'] },
  { id: 'shop', t: '买衣服', es: 'De compras', lv: 'A2', role: '服装店店员', go: ['说想买什么、什么颜色', '问有没有别的尺码', '试穿后说合不合适'], ph: ['¿Puedo probármelo?', 'Me queda un poco grande.'] },
  { id: 'fan', t: '粉丝见面会', es: 'El fanmeeting', lv: 'A2', role: '虚构女团 LUMI 的成员 Hana，正在西班牙开见面会，会说西语', go: ['说你从什么时候开始喜欢她们', '说一首最喜欢的歌和原因', '问她一个问题'], ph: ['Os sigo desde…', '¿Puedo hacerte una pregunta?'] },
  { id: 'drama', t: '聊昨晚看的剧', es: '¿Viste el capítulo?', lv: 'A2', role: '一起追剧的朋友 Marcos', go: ['说昨晚看了什么', '讲讲发生了什么（用过去时）', '推荐 TA 看一部剧'], ph: ['Anoche vi…', 'Te la recomiendo porque…'] },
  { id: 'doc', t: '看医生', es: 'En el médico', lv: 'A2', role: '诊所里的家庭医生', go: ['说哪里不舒服', '说什么时候开始的', '问该怎么办'], ph: ['Me duele la cabeza.', 'Desde ayer.'] },
  { id: 'hotel', t: '酒店入住', es: 'En el hotel', lv: 'A2', role: '酒店前台', go: ['说你有预订', '问早餐和 wifi', '反映房间里的一个小问题'], ph: ['Tengo una reserva a nombre de…', 'No funciona el aire acondicionado.'] },
  { id: 'plan', t: '约朋友出去玩', es: 'Quedamos', lv: 'A2', role: '朋友 Clara，周末有空但很挑剔', go: ['提议做一件事', 'TA 不同意时换个提议', '定好时间和地点'], ph: ['¿Te apetece ir a…?', '¿Quedamos a las…?'] }
];
async function vScene(id) {
  if (id === 'go') return S.tch.scn ? vConv('scn') : (location.hash = '#tscene');
  const c = S.tch.scn, mic = tMicOk();
  app.innerHTML = `<div class="view">${tHead('情景对话')}<div class="wrapc">
  <p class="tlead st">老师扮演对方，你用西语完成 3 个小任务。中途不打断你，聊完一起看哪里可以说得更好。</p>
  ${c && !c.rep && c.msgs.some(m => m.r === 'u') ? `<a class="glass task st" href="#tscene/go"><span class="tav">${ic('play')}</span><span class="tk"><b>接着聊：${esc(c.title)}</b><small>还没点评</small></span>${ic('fwd')}</a>` : ''}
  <div class="tscg">${SCN.map((s, i) => { const n = S.tch.scnH.filter(h => h.id === s.id).length; return `<button class="glass tsc st" data-tsc="${s.id}" style="--i:${Math.min(i, 8)};--c:var(--${s.lv})"><em>${s.lv}</em><b>${s.t}</b><i>${s.es}</i>${n ? `<small>${ic('check')}聊过 ${n} 次</small>` : ''}</button>`; }).join('')}</div>
  <div class="glass tinr st" style="margin-top:12px"><textarea id="tsx" rows="1" placeholder="自己定一个场景，比如：在机场改签"></textarea><button class="tsend" data-tsown aria-label="开始">${ic('up')}</button></div>
  ${!mic && /iPhone|iPad/.test(navigator.userAgent) ? '<p class="tlead st" style="margin-top:12px">想开口说：把键盘切到西班牙语，点键盘上的麦克风，说的话会直接变成文字。</p>' : ''}
  ${S.tch.scnH.length ? `<div class="sec-h"><h2>以前的点评</h2></div>${S.tch.scnH.slice(0, 10).map((h, i) => `<details class="glass titem st"><summary><span class="tk"><b>${esc(h.title)}</b><small>${new Date(h.t).toLocaleDateString('zh-CN')} · 完成 ${h.rep.goals.filter(Boolean).length}/${h.go.length} 个任务</small></span>${ic('down')}</summary><div class="tbody">${tRepHtml(h)}</div></details>`).join('')}` : ''}
  </div></div>`;
}
function tSceneStart(s) {
  if (!S.set.key) return toast('先到「设置」里填写 DeepSeek API key'); if (tStream) return toast('老师还在回复上一条，稍等一下');
  S.tch.scn = { id: s.id, title: s.t, role: s.role, go: s.go, ph: s.ph || [], msgs: [{ r: 'e', c: '（对话开始，请你先用一句西语开口。）', t: Date.now() }], t: Date.now() }; save(); location.hash = '#tscene/go';
}
function tScnSys() {
  const c = S.tch.scn, m = S.tch.me;
  return `这是西语情景对话练习。你扮演：${c.role}。场景：${c.title}。\n${tWho()}\n学生要完成的任务：${c.go.map((g, i) => `${i + 1}. ${g}`).join('；')}\n${tWeak().length ? `TA 最近在补：${tWeak().slice(0, 4).map(x => x[0]).join('、')}。聊天中可以自然地制造机会让 TA 用到，不要点破。\n` : ''}
规则：
- 只说西班牙语，始终留在角色里，像真人那样自然反应，有自己的性格。每次 1-2 句，不超过 25 个词，用 ${LV.indexOf(S.lv) ? 'A2' : 'A1'} 水平的词和简单时态。
- 常常以一个问题结尾，给学生机会去完成任务，但不要替 TA 说。
- 学生的句子有错但能听懂，就照常往下聊${m.fix === '马上纠正我' ? '，并在回复最前面单独加一行「✏️ 错误 → 正确」（用中文注一两个字原因），然后空一行再说角色的话' : '，不要纠正（结束后会统一点评），可以在你的回答里自然地用一次正确说法'}。
- 学生说中文或说听不懂，就用更简单的西语再说一遍，换个说法。
- 任务都完成、或学生告别时，用一句话自然道别，并调用 end_scene。最多聊 10 个来回。
- 不加中文翻译，不用 markdown。`;
}
const tRepHtml = h => { const r = h.rep; return `<div class="trep">${h.go.map((g, i) => `<p class="tgo ${r.goals[i] ? 'ok' : ''}">${ic(r.goals[i] ? 'check' : 'x')}${esc(g)}</p>`).join('')}
  ${r.good ? `<p class="trule" style="margin-top:10px">${esc(r.good)}</p>` : ''}
  ${r.fixes.length ? `<h4>要改的</h4>${r.fixes.map(e => `<div class="tex"><div><s>${esc(e.orig)}</s><ins>${esc(e.fix)}</ins></div>${e.why ? `<small>${esc(e.why)}</small>` : ''}</div>`).join('')}` : '<p class="trule">没有明显的错误。</p>'}
  ${r.better.length ? `<h4>更地道的说法</h4>${r.better.map(e => `<div class="tex"><div>${esc(e.orig)} → <b class="tsay" data-tsay="${esc(e.better)}">${esc(e.better)}</b></div>${e.why ? `<small>${esc(e.why)}</small>` : ''}</div>`).join('')}` : ''}
  ${r.words.length ? `<h4>这次用得上的词</h4><p class="trule">${r.words.map(w => `<b>${esc(w.w)}</b> ${esc(w.zh)}`).join('　')}</p>${h.added ? '' : `<button class="sbtn" data-tsw="${h.t}">${ic('plus')}加入背单词</button>`}` : ''}</div>`; };
async function tReport(btn) {
  const c = S.tch.scn; if (!c || c.rep || tStream) return; if (c.msgs.filter(m => m.r === 'u').length < 2) return toast('先多聊几句再点评');
  tStream = true; if (btn) { btn.disabled = true; btn.innerHTML = '<span class="spin"></span> 正在看你说的话…'; }
  try {
    const o = await ai([{ role: 'system', content: `你是西班牙语老师，点评学生的情景对话。${tWho()} 只输出 json。` }, { role: 'user', content: `场景：${c.title}。任务：${J(c.go)}\n对话：\n${c.msgs.filter(m => m.r !== 'e').map(m => (m.r === 'u' ? '学生：' : '对方：') + m.c).join('\n')}\n\n点评学生说的话：\ngoals 每个任务是否完成（布尔数组，顺序对应）；good 一到两句中文，具体说做得好的地方（没有就说这次最该注意什么）；fixes 真正的语言错误，最多 6 个（orig 学生原句或片段，fix 改正，why 一句中文；漏写重音、大小写、标点这类打字问题最多合并成 1 条）；better 没错但可以更地道的，最多 3 个（orig、better、why）；words 这次用得上的 3-6 个词（w 西语原形，zh）。不确定是不是错误的不要写。\n输出：{"goals":[true],"good":"","fixes":[],"better":[],"words":[]}` }]);
    const A = x => Array.isArray(x) ? x : []; c.rep = { goals: c.go.map((_, i) => !!A(o.goals)[i]), good: o.good || '', fixes: A(o.fixes).filter(x => x.orig && x.fix), better: A(o.better).filter(x => x.better), words: A(o.words).filter(x => x.w) };
    S.tch.scnH.unshift({ id: c.id, t: Date.now(), title: c.title, go: c.go, rep: c.rep }); S.tch.scnH = S.tch.scnH.slice(0, 20); tMark(`情景对话：${c.title} · 完成 ${c.rep.goals.filter(Boolean).length}/${c.go.length} 个任务`, `学生刚做完情景对话「${c.title}」。说错的：${c.rep.fixes.map(f => `${f.orig}→${f.fix}`).join('；') || '没有明显错误'}`); markDay(); save(); hapOk();
  } catch (e) { toast(e.message); }
  tStream = false; if (location.hash === '#tscene/go') vConv('scn', 1);
}
/* ----- conversation view (chat / class / scene) ----- */
const tHead = (t, extra = '') => `<header class="top"><div class="row"><button class="back" data-go="#teach" aria-label="返回">${ic('back')}</button><h1>${esc(t)}</h1>${extra}</div></header>`;
let tCtx = null, tStream = false, TPROF = '', TMODE = '';
const tScroll = force => { const se = document.scrollingElement; if (force || se.scrollHeight - (se.scrollTop + innerHeight) < 220) se.scrollTo({ top: se.scrollHeight, behavior: force && !RM ? 'smooth' : 'auto' }); };
const tMsgs = m => m === 'les' ? S.tch.les?.msgs || [] : m === 'scn' ? S.tch.scn?.msgs || [] : S.tch.chat;
const tHash = { chat: '#tchat', les: '#tclass/go', scn: '#tscene/go' };
const tTools = m => m === 'les' ? [TT.quiz, TT.next_phase, TT.finish_lesson, TT.get_paper, TT.list_papers, TT.get_mistakes, TT.get_grammar, TT.lookup_word, TT.add_words, TT.remember] : m === 'scn' ? [TT.end_scene] : [TT.list_papers, TT.get_paper, TT.get_mistakes, TT.get_grammar, TT.lookup_word, TT.add_words, TT.quiz, TT.schedule_review, TT.open_card, TT.remember];
function tChatSys() {
  return `${TSELF}\n现在你在「问老师」里和 TA 聊天。\n${tWho()}\n${tHow()}\n
【能做的事】你有工具可以翻学生的试卷和错题、查讲义、查词、出题卡、加单词、安排复习、给出跳转按钮。需要具体内容时先用工具查，不要凭印象说；学生要做题时用 quiz 出题卡；不要说「我不能打开你的试卷」。不必告诉学生你用了什么工具。没有真的调用工具，就不要说已经加好了或安排好了。
${S.tch.es ? '\n【现在是西语聊天模式】只用符合 TA 水平的简单西班牙语回复，像聊天一样每次 2-3 句，最后问一个问题。学生句子里有错时，先用「✏️ 」开头的一行中文指出并给出正确写法，空一行再继续聊。\n' : ''}
TA 说「接着上课」「刚才课上」之类时，按下面的上课记录直接接上，可以就在这里讲完那一步，也可以用 open_card（to=class）让 TA 回到课上；这里讲过的，课上你同样记得。

${tMemTxt()}【学习档案（实时）】\n${TPROF}\n\n${tOther('chat')}`;
}
function tHist(msgs) {
  const out = [];
  for (const m of msgs.slice(-26)) {
    if (m.r === 'u') out.push({ role: 'user', content: m.ctx ? `【我想问的内容】\n${m.ctx}\n\n${m.c}` : m.c });
    else if (m.r === 'e') out.push({ role: 'user', content: '（系统消息）' + m.c });
    else { if (m.c) out.push({ role: 'assistant', content: m.c }); (m.cards || []).filter(c => c.k === 'quiz' && !c.res).forEach(c => out.push({ role: 'user', content: `（系统消息：你出的题卡学生还没做完：${c.qs.map(q => q.s).join('；')}）` })); }
  }
  return out;
}
function tCard(c, id) {
  if (c.k === 'done') return `<div class="tcd">${ic('check')}<span>${esc(c.c)}</span>${c.go ? `<a class="sbtn" href="${esc(c.go)}">${esc(c.gl)}</a>` : ''}</div>`;
  if (c.k === 'go') return `<a class="tcd tcgo" href="${esc(c.go)}" ${c.kp ? `data-tcgo="${esc(c.kp)}"` : ''}><span>${esc(c.c)}</span>${ic('fwd')}</a>`;
  if (c.k === 'fin') return `<div class="tcd tcfin"><b>下课啦</b>${c.n ? `<span class="tfs">练习 ${c.ok}/${c.n}</span>` : ''}<div class="tmd">${tFmt(c.note)}</div><small>${S.tch.kps[c.kp] ? tDueTxt(c.kp) : ''}</small>${c.next ? `<p>${esc(c.next)}</p>` : ''}<div class="acts"><a class="sbtn pri" href="#teach">回老师页</a><a class="sbtn" href="#tnotes">课堂笔记</a></div></div>`;
  if (c.k === 'quiz') return `<div class="tcq" data-cid="${id}">${c.qs.map((q, j) => {
    const a = c.ans[j], dn = a !== undefined, v = dn ? tQOk(q, a) : 0;
    return `<div class="tcqi${dn ? v === 1 ? ' ok' : ' bad' : ''}"><p class="tqs">${c.qs.length > 1 ? `<b>${j + 1}.</b> ` : ''}${esc(q.s).replace('___', '<span class="ul"></span>')}</p>
    ${q.t === 'mc' ? `<div class="sopts">${q.o.map((o, k) => `<button data-cqo="${j}-${k}" ${dn ? 'disabled' : ''} class="${dn && k === q.a ? 'right' : dn && k === a ? 'wrong' : ''}">${esc(o)}</button>`).join('')}</div>`
      : dn ? `<p class="tqa"><span class="${v === 1 ? 'g' : 'r'}">${esc(a || '（空）')}</span>${v < 1 ? `<ins>${esc(q.a.join(' / '))}</ins>${v ? '<small>只差重音</small>' : ''}` : ''}</p>` : `<div class="tcqf"><input data-cqf="${j}" autocapitalize="off" autocorrect="off" autocomplete="off" spellcheck="false" placeholder="填写答案" aria-label="第 ${j + 1} 题答案"><button class="sbtn pri" data-cqs="${j}">确定</button></div>`}
    ${dn ? `<p class="te">${esc(q.e)} <button class="tdoubt" data-cqd="${j}">觉得判错了？</button></p>` : ''}</div>`; }).join('')}</div>`;
  return '';
}
function tMsgHtml(m, i, mode) {
  if (m.r === 'e') return m.v ? `<div class="tmark">${esc(m.v)}</div>` : '';
  const scn = mode === 'scn' && m.r === 'a';
  return `<div class="tm ${m.r}">${m.ctx ? `<div class="tctxq">${esc(m.ctx)}</div>` : ''}${m.c ? `<div class="tb2 tmd">${m.r === 'u' ? esc(m.c).replace(/\n/g, '<br>') : tFmt(m.c)}${m.zh ? `<p class="tzh">${esc(m.zh)}</p>` : ''}</div>` : ''}${(m.cards || []).map((c, k) => tCard(c, `${i}-${k}`)).join('')}${scn ? `<div class="tmini"><button data-tsay="${esc(m.c.replace(/^✏️.*$/m, '').trim())}">${ic('vol')}听</button>${m.zh ? '' : `<button data-tzh="${i}">翻译</button>`}</div>` : ''}</div>`;
}
async function vConv(mode, keep) {
  TMODE = mode; const pend = sessionStorage.getItem('tctx'); if (pend != null && mode === 'chat') { tCtx = pend; sessionStorage.removeItem('tctx'); }
  const msgs = tMsgs(mode), base = Math.max(0, msgs.length - 60), scn = S.tch.scn, les = S.tch.les, es = mode === 'scn' || (mode === 'chat' && S.tch.es), draft = keep ? $('#tq')?.value || '' : '';
  const head = mode === 'chat' ? tHead('问老师', `<button class="kbtn${S.tch.es ? ' on' : ''}" data-tes>${S.tch.es ? '西语聊天中' : '西语聊天'}</button>${msgs.length ? `<button class="back" data-tclr aria-label="清空">${ic('trash')}</button>` : ''}`)
    : mode === 'les' ? tHead(les.kp, `<div class="tph" id="tph"></div>`).replace('#teach', '#tclass') : tHead(scn.title, scn.rep ? '' : `<button class="kbtn" data-trep>结束并点评</button>`).replace('#teach', '#tscene');
  const real = msgs.filter(m => !m.v), lastA = real[real.length - 1]?.r === 'a' ? real[real.length - 1] : null, openQ = lastA?.cards?.some(c => c.k === 'quiz' && !c.res);
  const hint = mode === 'scn' ? (scn.rep || !lastA ? '' : `<div class="tquick tq2"><button data-thelp>不知道怎么说？</button></div>`)
    : lastA && !openQ && !les?.fin | mode === 'chat' && lastA && !openQ ? `<div class="tquick tq2">${(mode === 'les' ? ['没听懂，换个讲法', '再举个例子', '这个我会了，继续'] : S.tch.es ? ['No entiendo, ¿puedes repetir?', '用中文解释一下刚才那句'] : ['没听懂，换个讲法', '再举个例子', '考我一下', '太难了，简单一点']).map(q => `<button data-tq="${esc(q)}">${esc(q)}</button>`).join('')}</div>` : '';
  const hello = mode === 'chat' && !real.length ? `<div class="tm a"><div class="tb2 tmd"><p>¡Hola${S.tch.me.nick ? ', ' + esc(S.tch.me.nick) : ''}! 我是 Lucía。${S.tch.es ? '现在用西语聊天，写错了我会顺手帮你改。' : '卷子上的题、语法、单词，直接问就行，我能翻到你做过的卷子。'}</p></div></div>
    <div class="tquick">${(S.tch.es ? ['Hola, ¿qué tal?', '¿Qué serie me recomiendas?', 'Hoy he estudiado mucho.'] : ['讲讲我最近一张卷的错题', '我最该先补什么？', '出 3 道题考考我', '帮我改一段西语']).map(q => `<button data-tq="${esc(q)}">${esc(q)}</button>`).join('')}</div>` : '';
  const ended = mode === 'les' && les.fin || mode === 'scn' && scn.rep;
  app.innerHTML = `<div class="view tchatv${keep ? ' still' : ''}">${head}<div class="wrapc tmsgs" id="tmsgs">
    ${mode === 'scn' ? `<div class="glass tgoal"><small>你的任务</small>${scn.go.map((g, i) => `<span class="${scn.rep?.goals[i] ? 'ok' : ''}">${scn.rep?.goals[i] ? ic('check') : i + 1 + '.'} ${esc(g)}</span>`).join('')}${scn.ph.length ? `<p>可以用：${scn.ph.map(p => `<b class="tsay" data-tsay="${esc(p)}">${esc(p)}</b>`).join('　')}</p>` : ''}</div>` : ''}
    ${hello}${msgs.slice(base).map((m, i) => tMsgHtml(m, base + i, mode)).join('')}
    ${tStream ? '' : hint}${mode === 'scn' && scn.end && !scn.rep ? `<button class="bigbtn" data-trep>${ic('spark')}看看老师的点评</button>` : ''}${mode === 'scn' && scn.rep ? `<div class="glass tbody trepc"><b>老师的点评</b>${tRepHtml(S.tch.scnH.find(h => h.rep === scn.rep) || { ...scn, t: 0, added: 1 })}</div>` : ''}</div>
  ${ended ? '' : `<div class="tin"><div class="row">${tCtx && mode === 'chat' ? `<div class="tctxc"><span>${esc(tCtx.slice(0, 80))}</span><button data-tctxx aria-label="移除">×</button></div>` : ''}
    <div class="tinr"><textarea id="tq" rows="1" placeholder="${es ? 'Escribe en español…' : mode === 'les' ? '回答老师…' : '问老师…'}">${esc(draft)}</textarea>${tMicOk() ? `<button class="tmic" id="tmic" aria-label="说话">${ic('mic')}</button>` : ''}<button class="tsend" id="tsend" aria-label="发送">${ic('up')}</button></div></div></div>`}</div>`;
  if (mode === 'les') tPaintPh();
  const ta = $('#tq'); if (ta) { ta.addEventListener('input', () => { ta.style.height = 'auto'; ta.style.height = Math.min(140, ta.scrollHeight) + 'px'; });
    ta.addEventListener('keydown', e => { if (e.key === 'Enter' && !e.shiftKey && !e.isComposing && matchMedia('(pointer:fine)').matches) { e.preventDefault(); tSend(); } }); }
  if (!keep) scrollTo(0, document.body.scrollHeight);
  const lm = msgs[msgs.length - 1]; if (!keep && !tStream && lm?.r === 'e' && !lm.v && !ended) tTurn(mode);
}
const vChat = () => vConv('chat');
function tWriter(el) {   // smooth typing
  const body = el.querySelector('.tb2'); let full = '', shown = 0, fin = false, raf = 0, last = 0;
  const pump = now => {
    const dt = Math.min(64, now - (last || now)); last = now; const back = full.length - shown;
    if (back > 0) { shown = RM ? full.length : Math.min(full.length, shown + Math.max(1, Math.ceil(back * dt / 260))); body.innerHTML = tFmt(full.slice(0, shown)); if (!fin || shown < full.length) body.lastElementChild?.insertAdjacentHTML('beforeend', '<span class="tcur"></span>'); tScroll(); }
    if (fin && shown >= full.length) return; raf = requestAnimationFrame(pump);
  };
  return {
    feed(t) { full = t; if (!raf) raf = requestAnimationFrame(pump); },
    status(t) { if (!shown && !full) body.innerHTML = `<div class="tbusy"><div class="tdots"><i></i><i></i><i></i></div>${esc(t)}</div>`; else if (!body.querySelector('.tbusy')) setTimeout(() => { if (!fin && !body.querySelector('.tbusy')) body.insertAdjacentHTML('beforeend', `<div class="tbusy"><div class="tdots"><i></i><i></i><i></i></div>${esc(t)}</div>`); }, 300); },
    end(t) { full = t; fin = true; if (!raf || document.hidden || !el.isConnected) shown = full.length; return new Promise(r => { const w = () => shown >= full.length || document.hidden || !el.isConnected ? (cancelAnimationFrame(raf), r()) : setTimeout(w, 40); w(); }); },
    stop() { fin = true; shown = full.length; cancelAnimationFrame(raf); }
  };
}
async function tTurn(mode) {
  if (tStream) return; tStream = true;
  const msgs = tMsgs(mode), owner = mode === 'les' ? S.tch.les : mode === 'scn' ? S.tch.scn : null;
  document.querySelectorAll('.tq2,.terr').forEach(e => e.remove());
  const el = document.createElement('div'); el.className = 'tm a'; el.innerHTML = '<div class="tb2 tmd"><div class="tdots"><i></i><i></i><i></i></div></div>'; $('#tmsgs')?.appendChild(el); tScroll(true);
  const W = tWriter(el), cards = []; let ok = false;
  try {
    try { TKNOW = await tKnow(); } catch {}
    if (mode !== 'scn') { try { TPROF = await tProfile(); } catch { TPROF = TKNOW; } }
    const api = [{ role: 'system', content: mode === 'les' ? await tLesSys() : mode === 'scn' ? tScnSys() : tChatSys() }, ...tHist(msgs)];
    let acc = '';
    for (let n = 0; n < 7; n++) {
      const pre = acc, r = await aiStream(api, { tools: n < 6 ? tTools(mode) : null, temp: mode === 'scn' ? .8 : .6, onDelta: t => W.feed(pre + t) });
      acc += r.text; if (!r.calls.length) break;
      acc = acc.trim() ? acc.trim() + '\n\n' : '';
      api.push({ role: 'assistant', content: r.text || '', ...(r.think ? { reasoning_content: r.think } : {}), tool_calls: r.calls }); let stop = false;
      for (const c of r.calls) {
        const nm = c.function.name; if (T_BUSY[nm]) W.status(T_BUSY[nm]); let a = {}, res;
        try { a = JSON.parse(c.function.arguments || '{}'); res = await tRun(mode, nm, a, cards); } catch (er) { res = { error: '参数或执行出错：' + er.message }; }
        if (res.stop) { stop = true; delete res.stop; } api.push({ role: 'tool', tool_call_id: c.id, content: J(res) });
      }
      if (stop) break;
    }
    acc = acc.trim(); if (!acc && cards.some(c => c.k === 'quiz')) acc = '来，试试这个：'; if (!acc && !cards.length) { if (mode === 'scn' && S.tch.scn?.end) acc = '¡Hasta luego!'; else throw new Error('老师这次没说话，再试一次'); }
    await W.end(acc);
    msgs.push({ r: 'a', c: acc, t: Date.now(), ...(cards.length ? { cards } : {}) }); if (msgs.length > 200) msgs.splice(0, msgs.length - 200);
    if (owner) owner.t = Date.now(); save(); ok = true;
  } catch (e) { W.stop(); el.querySelector('.tb2').innerHTML = `<p style="color:var(--red)">${esc(e.message)}</p><button class="sbtn" data-tretry>${ic('again')}再试一次</button>`; el.classList.add('terr'); }
  tStream = false;
  if (ok && location.hash === tHash[mode]) { const near = document.scrollingElement.scrollHeight - scrollY - innerHeight < 260; await vConv(mode, 1); if (near) tScroll(true); if (tVoice || (mode === 'scn' && S.tch.auto)) { const x = msgs[msgs.length - 1]; if (mode === 'scn' || S.tch.es) sayAny(x.c.replace(/^✏️.*$/m, '')); } }
  if (ok && tMsgs(mode).filter(m => m.t > S.tch.memAt && m.r === 'u').length >= 4) tRemember();
}
async function tSend(q) {
  if (tStream) return toast('老师还在回复，稍等一下');
  const ta = $('#tq'), typed = q == null; q = (q ?? ta?.value ?? '').trim(); if (!q && !tCtx) return;
  if (!S.set.key) return toast('先到「设置」里填写 DeepSeek API key');
  tMicStop(); const m = { r: 'u', c: q || '请讲解这个。', t: Date.now() }; if (tCtx && TMODE === 'chat') { m.ctx = tCtx; tCtx = null; }
  tMsgs(TMODE).push(m); save(); if (ta && typed) ta.value = ''; markDay(); await vConv(TMODE, 1); tScroll(true); tTurn(TMODE);
}
function tAnswer(box, j, val) {
  const [i, k] = box.dataset.cid.split('-').map(Number), c = tMsgs(TMODE)[i]?.cards?.[k]; if (!c || c.ans[j] !== undefined) return;
  c.ans[j] = val; const v = tQOk(c.qs[j], val); v === 1 ? hapOk() : hap();
  const all = c.qs.every((_, x) => c.ans[x] !== undefined), drafts = [...box.querySelectorAll('[data-cqf]')].map(e => [e.dataset.cqf, e.value]);
  if (all) {
    c.res = c.qs.map((q, x) => tQOk(q, c.ans[x])); const ok = c.res.filter(x => x >= 1).length;
    if (c.kp && TMODE === 'chat') { const r = S.tch.kps[c.kp] ??= { st: 0, due: vday(), h: [], t: Date.now() }, q = r.q?.[0] === vday() ? r.q : [vday(), 0, 0]; q[1] += ok; q[2] += c.qs.length; if (q[2] >= 3) { tLog(c.kp, q[1], q[2]); delete r.q; } else r.q = q; }
    tMsgs(TMODE).push({ r: 'e', t: Date.now(), c: `学生做完了题卡，对 ${ok}/${c.qs.length}：\n${c.qs.map((q, x) => `${x + 1}. ${q.s}｜学生答：${tQMine(q, c.ans[x])}｜正确：${tQRight(q)}｜${c.res[x] === 1 ? '对' : c.res[x] ? '只错重音' : '错'}`).join('\n')}\n学生已经看到对错和解释。请针对结果接着说：全对就简短肯定并往下走，有错就只讲错的那一点。` });
  }
  save(); box.outerHTML = tCard(c, box.dataset.cid); const nb = document.querySelector(`[data-cid="${i}-${k}"]`); drafts.forEach(([x, t]) => { const e = nb?.querySelector(`[data-cqf="${x}"]`); if (e) e.value = t; });
  if (all) tTurn(TMODE);
}

/* ----- speaking (needs the build with the speech plugin) ----- */
const tSR = () => { const C = window.Capacitor; return C?.isNativePlatform?.() && C.isPluginAvailable?.('SpeechRecognition') ? C.Plugins.SpeechRecognition : null; };
const tMicOk = () => !!tSR();
let tVoice = false, tRec = null;
function tMicPaint() { $('#tmic')?.classList.toggle('on', !!tRec); }
async function tMicStop() { if (!tRec) return; const h = tRec; tRec = null; tMicPaint(); try { await tSR().stop(); } catch {} setTimeout(() => { h.forEach(x => { try { x.remove(); } catch {} }); }, 600); }
async function tMicTap() {
  if (tRec) return tMicStop(); const R0 = tSR(); if (!R0) return; sayStop(); tVoice = true;
  try {
    const p = await R0.requestPermissions(); if (p.speechRecognition !== 'granted') return toast('先在 iPhone 设置里允许「西语试卷」使用麦克风和语音识别');
    const ta = $('#tq'), pre = ta.value ? ta.value + ' ' : ''; const hs = [];
    hs.push(await R0.addListener('partialResults', d => { const t = d.matches?.[0]; if (t && ta.isConnected) { ta.value = pre + t; ta.dispatchEvent(new Event('input')); } }));
    hs.push(await R0.addListener('listeningState', d => { if (d.status === 'stopped' && tRec === hs) { tRec = null; tMicPaint(); setTimeout(() => hs.forEach(x => { try { x.remove(); } catch {} }), 600); } }));
    tRec = hs; tMicPaint(); hap(); await R0.start({ language: TMODE === 'scn' || S.tch.es ? 'es-ES' : 'zh-CN', maxResults: 1, partialResults: true, popup: false });
  } catch (e) { tRec = null; tMicPaint(); toast('没听到，再试一次'); }
}

/* ----- plan ----- */
const tIso = d => new Date((d + .5) * 864e5).toISOString().slice(0, 10), tFromIso = s => Math.floor(Date.parse(s + 'T12:00:00Z') / 864e5), tWk = d => Math.floor((d + 3) / 7), TMIN = { t: 25, g: 15, x: 20, p: 45 };
async function tSteps(goal) {
  let CK0 = null; try { CK0 = await getCk(); } catch {}
  const out = []; for (const lv of LV.slice(0, LV.indexOf(goal) + 1)) {
    const d = await getLearn(lv), ix = await tScopeInfo();
    for (const c of d.course || []) {
      const u = `${lv} 第${CNN[c.n]}单元`; out.push({ key: `t:${lv}-${c.n}`, k: 't', u, name: `课文《${c.title}》和单词自测`, go: `#wu/${lv}-${c.n}`, done: wuOk(lv, c.n) });
      c.g.forEach(g => out.push({ key: 'g:' + g, k: 'g', u, name: `语法：${d.units.find(x => x.id === g)?.title || g}`, go: '#unit/' + g, done: learned(g) }));
      if (CK0?.us.includes(`${lv}-${c.n}`)) out.push({ key: `x:${lv}-${c.n}`, k: 'x', u, name: '表达：句块和句型替换', go: `#cku/${lv}-${c.n}`, done: ckUnit(CK0, `${lv}-${c.n}`).done });
      c.p.forEach(p => out.push({ key: 'p:' + p, k: 'p', u, name: `试卷：${ix[p]?.name.split(' · ').pop() || p}`, go: '#paper/' + p, done: !!S.rec[p]?.done }));
    }
  }
  return out;
}
async function tPlanCalc() {
  const p = S.tch.plan, all = await tSteps(p.goal), rest = all.filter(x => !x.done), d = vday(), w = tWk(d), endD = tFromIso(p.end), weeks = Math.max(1, tWk(endD) - w + 1), sum = a => a.reduce((n, x) => n + TMIN[x.k], 0);
  if (!p.wk || p.wk.w !== w) { const need = sum(rest) / weeks, keys = []; let m = 0; for (const x of rest) { if (keys.length && m + TMIN[x.k] / 2 > need) break; keys.push(x.key); m += TMIN[x.k]; } const left = p.wk ? p.wk.keys.filter(k => rest.some(x => x.key === k)).length : 0; p.wk = { w, keys, left }; save(); }
  const by = Object.fromEntries(all.map(x => [x.key, x])), week = p.wk.keys.map(k => by[k]).filter(Boolean), cap = p.min * p.days * .7, wks = sum(rest) / cap, fin = d + Math.ceil(wks * 7), late = Math.max(0, fin - endD), want = Math.ceil(sum(rest) / weeks / .7 / p.days / 5) * 5;
  const next = []; { const need = sum(rest) / weeks; let i = rest.findIndex(x => !p.wk.keys.includes(x.key)); for (let k = 1; k < Math.min(weeks, 5) && i >= 0 && i < rest.length; k++) { const a = []; let m = 0; while (i < rest.length && (!a.length || m + TMIN[rest[i].k] / 2 <= need)) { a.push(rest[i]); m += TMIN[rest[i].k]; i++; } next.push({ from: (w + k) * 7 - 3, a }); } }
  return { goal: p.goal, end: p.end, all, rest, week, wkDone: week.filter(x => x.done).length, fin, late, want, next, left: p.wk.left || 0 };
}
async function vPlan(edit) {
  const p = S.tch.plan;
  if (!p || edit === 'edit') {
    const goal = p?.goal || (LV.indexOf(S.lv) <= 1 ? 'A2' : S.lv), rest = (await tSteps(goal)).filter(x => !x.done).reduce((n, x) => n + TMIN[x.k], 0), dflt = p?.end || tIso(vday() + Math.max(14, Math.ceil(rest / (30 * 5 * .7)) * 7));
    app.innerHTML = `<div class="view">${tHead('学习计划')}<div class="wrapc"><p class="tlead st">告诉老师目标和时间，每周要做什么会自动排好；落下了会重新分配，不用自己改。</p>
    <div class="glass tform st"><label>学完哪一级</label><div class="tchips" data-one="goal">${LV.map(l => `<button data-pv="${l}" class="${l === goal ? 'on' : ''}">${l}</button>`).join('')}</div>
    <label>每天多少分钟</label><div class="tchips" data-one="min">${[15, 20, 30, 45, 60, 90].map(l => `<button data-pv="${l}" class="${l === (p?.min || 30) ? 'on' : ''}">${l}</button>`).join('')}</div>
    <label>每周学几天</label><div class="tchips" data-one="days">${[3, 4, 5, 6, 7].map(l => `<button data-pv="${l}" class="${l === (p?.days || 5) ? 'on' : ''}">${l} 天</button>`).join('')}</div>
    <label for="pend">希望什么时候学完</label><input type="date" id="pend" class="tfill" value="${dflt}" min="${tIso(vday() + 7)}">
    <button class="bigbtn" data-tpsave>${ic('cal')}排计划</button></div></div></div>`; return;
  }
  const x = await tPlanCalc(), row = s => `<a class="trow${s.done ? ' done' : ''}" href="${s.go}">${ic(s.done ? 'check' : s.k === 'p' ? 'edit' : s.k === 'g' ? 'layers' : s.k === 'x' ? 'swap' : 'book')}<span class="tk"><b>${esc(s.name)}</b><small>${esc(s.u)} · 约 ${TMIN[s.k]} 分钟</small></span>${ic('fwd')}</a>`;
  app.innerHTML = `<div class="view">${tHead('学习计划', `<button class="kbtn" data-tpedit>修改</button>`)}<div class="wrapc">
  <div class="glass tcls st"><small>目标</small><h2>${tDay(tFromIso(x.end))} 前学完 ${x.goal}</h2><div class="tbar"><i style="width:${Math.round((x.all.length - x.rest.length) / x.all.length * 100)}%"></i></div><p>${x.rest.length ? `已完成 ${x.all.length - x.rest.length} 项，还有 ${x.rest.length} 项。每天 ${p.min} 分钟，每周 ${p.days} 天，预计 ${tDay(x.fin)} 学完。` : '全部学完了！可以把目标改成下一级。'}</p>
    ${x.late > 3 ? `<div class="tlate"><p>按这个时间会晚大约 ${x.late} 天。每天 ${x.want} 分钟能赶上，或者把日期往后放。</p><div class="acts"><button class="sbtn pri" data-tpfix="min-${x.want}">每天 ${x.want} 分钟</button><button class="sbtn" data-tpfix="end-${tIso(x.fin + 3)}">改到 ${tDay(x.fin + 3)}</button></div></div>` : ''}</div>
  <div class="sec-h"><h2>这周</h2><span>${x.wkDone}/${x.week.length}</span></div>${x.left ? `<p class="tlead">上周剩下的 ${x.left} 项已经重新排进来了。</p>` : ''}
  <div class="glass tlist st">${x.week.map(row).join('') || '<p class="mute" style="padding:14px 16px;margin:0">这周没有任务。</p>'}</div>
  ${x.week.length && x.wkDone === x.week.length && x.rest.length ? `<button class="sbtn" style="margin-top:10px" data-tpmore>${ic('plus')}这周做完了，再加几项</button>` : ''}
  ${x.next.length ? `<div class="sec-h"><h2>接下来</h2></div><div class="glass tlist st">${x.next.map(n => `<div class="trow"><span class="twk">${tDay(n.from)}</span><span class="tk"><b>${esc([...new Set(n.a.map(s => s.u))].join('、'))}</b><small>${n.a.filter(s => s.k === 't').length ? '课文、' : ''}${n.a.filter(s => s.k === 'g').length ? n.a.filter(s => s.k === 'g').length + ' 个语法、' : ''}${n.a.filter(s => s.k === 'p').length} 张卷</small></span></div>`).join('')}</div>` : ''}
  </div></div>`;
}

/* ----- practice & spaced review ----- */
let TP = null;
async function tGenQs(items, per) {
  const kps = items.map((x, i) => ({ k: i, kp: x.kp, rule: x.rule || '', 学生的典型错误: x.ex || [], 出过的题不要重复: (S.tch.kps[x.kp]?.seen || []).slice(-10) }));
  const out = await ai([{ role: 'system', content: `你是严谨的西班牙语老师，给学生出针对性练习。${tWho()} 只输出 json。` },
    { role: 'user', content: `知识点：${J(kps)}\n每个知识点出 ${per + 1} 道题，单选和填空都要有。\n单选 t:"mc"：s 句子用 ___ 表示空，o 4 个选项（不带字母，干扰项要针对学生的典型错误），a 正确选项的原文。\n填空 t:"fill"：s 句子含 ___，并在句末括号里给动词原形或中文提示和人称，a 是所有可接受答案的数组。\n要求：句子要给足线索，让答案唯一且确定正确；换新情境，不要都用同一个主题；k 是知识点编号；e 用一句中文解释，不要提选项字母。\n输出：{"qs":[{"k":0,"t":"mc","s":"","o":["","","",""],"a":"","e":""}]}` }]);
  let qs = tCleanQs(out.qs); if (!qs.length) throw new Error('出题失败，再试一次');
  try {   // second pass: solve blind, drop questions whose key is doubtful
    const chk = await ai([{ role: 'system', content: '你是西班牙语母语考官，核对题目。只输出 json。' }, { role: 'user', content: `逐题独立作答。单选写出正确选项原文；如果有两个以上选项都说得通或都不对，写 "BAD"。填空写出所有正确答案，用 | 隔开；如果线索不足，写 "BAD"。\n${J(qs.map((q, i) => ({ i, s: q.s, ...(q.o ? { o: q.o } : {}) })))}\n输出：{"r":[{"i":0,"a":""}]}` }]);
    const by = Object.fromEntries((chk.r || []).map(x => [x.i, String(x.a || '')])), good = qs.filter((q, i) => { const a = by[i]; if (a == null) return true; if (/^BAD$/i.test(a.trim())) return false; if (q.t === 'mc') return SAY.clean(a).toLowerCase() === SAY.clean(q.o[q.a]).toLowerCase(); const alt = a.split('|').map(x => x.trim()).filter(Boolean); if (!alt.some(x => q.a.some(w => fcmp(x, w) === 1))) return false; alt.forEach(x => { if (!q.a.some(w => fcmp(x, w) === 1)) q.a.push(x); }); return true; });
    if (good.length >= items.length) qs = good;
  } catch {}
  const pick = items.flatMap((_, i) => qs.filter(q => (q.k || 0) === i).slice(0, per)); return pick.length ? pick : qs.slice(0, per * items.length);
}
async function vPrac(arg, mode = 'prac') {
  let items, key;
  if (mode === 'rev') { items = TP?.mode === 'rev' && (TP.done || TP.qs) ? TP.items : tDue().slice(0, 3).map(([kp, r]) => ({ kp, rule: r.rule, ex: r.ex })); key = 'rev:' + items.map(x => x.kp).join('|'); if (!items.length) { app.innerHTML = `<div class="view">${tHead('按时复习')}<div class="wrapc"><div class="glass tdiag0 st"><b>今天没有要复习的</b><p>上完课或练过的知识点，会隔 1、3、7、14 天换新题再考你。都答对，才算真的攻克。</p><a class="sbtn pri" href="#tclass">去上一节课</a></div></div></div>`; return; } }
  else { const [psc, pi] = decodeURIComponent(arg || '').includes('~') ? decodeURIComponent(arg).split('~') : ['all', arg], x = psc === 'k' ? { kp: pi, ...S.tch.kps[pi] } : tD(psc)?.items?.[+pi]; if (!x?.kp) { location.hash = '#teach'; return; } items = [x]; key = 'p:' + arg; }
  if (!TP || TP.key !== key) TP = { mode, arg, key, items, qs: null, ans: {}, done: false };
  const T = TP, hd = tHead(mode === 'rev' ? '按时复习' : '练一练 · ' + items[0].kp), rules = `<div class="glass trulec st">${items.length > 1 ? items.map(x => `<small>${esc(x.kp)}</small>`).join('　') : `<small>规则</small><p>${esc(items[0].rule || items[0].kp)}</p>`}</div>`;
  if (!T.qs) {
    app.innerHTML = `<div class="view">${hd}<div class="wrapc"><div class="glass tnote st"><span class="spin"></span><span>老师正在出题，并核对一遍答案…</span></div></div></div>`;
    try { T.qs = await tGenQs(items, mode === 'rev' ? 3 : 5); items.forEach((x, i) => { const r = S.tch.kps[x.kp] ??= { st: 0, due: vday(), h: [], t: Date.now() }; r.rule ??= x.rule; r.seen = [...(r.seen || []), ...T.qs.filter(q => (q.k || 0) === i).map(q => q.s.slice(0, 70))].slice(-12); }); save(); }
    catch (e) { if (TP === T) app.innerHTML = `<div class="view">${hd}<div class="wrapc"><div class="glass tnote">${esc(e.message)}<button class="sbtn" data-tnewq>重试</button></div></div></div>`; return; }
    if (TP !== T || !/^#(tprac|trev)/.test(location.hash)) return;
  }
  const res = T.done ? T.qs.map((q, j) => tQOk(q, T.ans[j])) : [], sc = res.filter(x => x === 1).length;
  app.innerHTML = `<div class="view">${hd}<div class="wrapc">${mode === 'rev' && !T.done ? '' : rules}
  ${T.qs.map((q, j) => `<div class="glass tq st${T.done ? (res[j] === 1 ? ' ok' : ' bad') : ''}" style="--i:${Math.min(j, 8)}"><p class="tqs"><b>${j + 1}.</b> ${esc(q.s).replace('___', '<span class="ul"></span>')}</p>
    ${q.t === 'mc' ? `<div class="sopts">${q.o.map((o, k) => `<button data-tpo="${j}-${k}" class="${T.ans[j] === k ? 'sel' : ''}${T.done && k === q.a ? ' right' : ''}${T.done && T.ans[j] === k && k !== q.a ? ' wrong' : ''}" ${T.done ? 'disabled' : ''}>${esc(o)}</button>`).join('')}</div>`
      : `<input class="tfill" data-tpf="${j}" value="${esc(T.ans[j] || '')}" autocapitalize="off" autocorrect="off" autocomplete="off" spellcheck="false" ${T.done ? 'readonly' : ''} placeholder="填写答案">${T.done && res[j] < 1 ? `<p class="tright">正确：${esc(q.a.join(' / '))}${res[j] === .5 ? '（注意重音）' : ''}</p>` : ''}`}
    ${T.done ? `<p class="te">${esc(q.e || '')} <button class="tdoubt" data-ask="${esc(`我觉得这题判错了，请帮我核对：\n${q.s}${q.o ? '\n选项：' + q.o.join(' / ') : ''}\n我答：${tQMine(q, T.ans[j])}\n给的答案：${tQRight(q)}`)}">觉得判错了？</button></p>` : ''}</div>`).join('')}
  ${T.done ? `<div class="glass tres st"><b>${sc} / ${T.qs.length}</b>${items.map((x, i) => { const r = T.qs.map((q, j) => [q, res[j]]).filter(([q]) => (q.k || 0) === i || items.length === 1); return `<span>${esc(x.kp)}：${r.filter(y => y[1] === 1).length}/${r.length} · ${tDueTxt(x.kp)}</span>`; }).join('')}
    <div class="acts">${mode === 'rev' ? (tDue().length ? `<button class="sbtn pri" data-tnewq>继续复习下一组</button>` : `<a class="sbtn pri" href="#teach">完成</a>`) : `<button class="sbtn pri" data-tnewq>${ic('spark')}再练一组</button>`}${sc < T.qs.length ? `<button class="sbtn" data-ask="${esc('我刚才的练习错了这些，请帮我讲讲：\n' + T.qs.map((q, j) => res[j] < 1 ? `${q.s}　我答：${tQMine(q, T.ans[j])}　正确：${tQRight(q)}` : '').filter(Boolean).join('\n'))}">${ic('chat')}问老师</button>` : ''}</div></div>`
    : `<button class="bigbtn" data-tpcheck style="margin-top:12px">检查答案</button>`}
  </div></div>`;
}

/* ----- teacher page ----- */
function tHello() {
  const h = new Date().getHours(), n = S.tch.me.nick, hi = h < 5 ? '这么晚还在学' : h < 12 ? '早上好' : h < 14 ? '中午好' : h < 19 ? '下午好' : '晚上好', due = tDue(), last = Object.entries(S.rec).filter(([, r]) => r.done && r.at).sort((a, b) => b[1].at - a[1].at)[0], L0 = S.tch.les, st = vStreak();
  let m = '今天想从哪里开始？';
  if (L0 && !L0.fin && L0.msgs.length > 2) m = `上次的课停在「${TPH[L0.ph]}」，要接着上吗？`;
  else if (due.length) m = `「${due[0][0]}」${due.length > 1 ? `等 ${due.length} 个知识点` : ''}今天该复习了，几分钟就好。`;
  else if (last && Date.now() - last[1].at < 2 * 864e5 && Object.values(S.wrong).some(w => w.pid === last[0])) m = `你${new Date(last[1].at).toDateString() === new Date().toDateString() ? '今天' : '前面'}做的那张卷 ${last[1].sc?.tot ?? ''} 分，错的几道要不要一起看看？`;
  else if (st >= 3) m = `已经连着背了 ${st} 天单词，今天接着来。`;
  return { hi: hi + (n ? '，' + n : ''), m };
}
async function tToday(D) {
  const out = [], p = plan(D), n = p.due.length + p.fresh.length, due = tDue();
  if (due.length) out.push({ ic: 'again', t: `复习 ${due.length} 个知识点`, s: due.slice(0, 2).map(x => x[0]).join('、'), go: '#trev' });
  if (n) out.push({ ic: 'star', t: `背单词 ${n} 个`, s: `复习 ${p.due.length} · 新词 ${p.fresh.length}`, go: '#study' });
  try { const C = await getCk(), k = ckPlan(C), m = k.b.due.length + k.b.fresh.length; if (m) out.push({ ic: 'layers', t: `固定搭配 ${m} 个`, s: `复习 ${k.b.due.length} · 新的 ${k.b.fresh.length}`, go: '#ckb' }); if (k.p.length) out.push({ ic: 'swap', t: '句型替换', s: `${k.p[0].n} · 约 3 分钟`, go: '#ckp' }); } catch {}
  let nx = null; if (S.tch.plan) nx = (await tPlanCalc()).week.find(x => !x.done); else nx = (await tSteps(LV[Math.max(1, LV.indexOf(S.lv))])).find(x => !x.done);
  if (nx) out.push({ ic: 'book', t: nx.name, s: `${nx.u} · 约 ${TMIN[nx.k]} 分钟`, go: nx.go });
  const wn = Object.keys(S.wrong).length; if (wn && out.length < 4) out.push({ ic: 'bookmark', t: `回看错题`, s: `错题本里有 ${wn} 道`, go: '#wrong' });
  return out;
}
const tScName = (sc, ix) => sc === 'all' ? '整体' : sc[0] === 'p' ? (ix[sc.slice(2)]?.name || sc.slice(2)) : `${sc.slice(2, 4)} 第${CNN[+sc.slice(5)]}单元`;
function tScopeBar(ix) {
  const sc = S.tch.scope, mode = sc[0] === 'p' ? 'p' : sc[0] === 'u' ? 'u' : 'all';
  const cnt = {}; Object.values(S.wrong).forEach(e => { cnt['p:' + e.pid] = (cnt['p:' + e.pid] || 0) + 1; (ix[e.pid]?.units || []).forEach(u => cnt['u:' + u] = (cnt['u:' + u] || 0) + 1); });
  const opts = Object.keys(cnt).filter(k => k[0] === mode).sort((a, b) => a.localeCompare(b, 'en', { numeric: true }));
  if (mode !== 'all' && !opts.includes(sc)) opts.unshift(sc);
  return `<div class="tscope st"><div class="tseg glass">${[['all', '整体'], ['u', '按单元'], ['p', '按试卷']].map(([k, n]) => `<button data-tmode="${k}" class="${mode === k ? 'on' : ''}">${n}</button>`).join('')}</div>
  ${mode !== 'all' ? `<select class="tsel" data-tscope aria-label="选择范围">${opts.map(k => `<option value="${esc(k)}" ${k === sc ? 'selected' : ''}>${esc(tScName(k, ix))}${cnt[k] ? `（${cnt[k]} 道错题）` : '（暂无错题）'}</option>`).join('')}</select>` : ''}</div>`;
}
async function vTeach() {
  setLv(S.lv);
  let D = null; try { D = await getDict(); } catch {}
  const sc = S.tch.scope, d = tD(), stale = d && d.sig !== await tSig(), ix = await tScopeInfo(), wn = Object.keys(S.wrong).length, H = tHello(), due = tDue(), me = S.tch.me, td = D ? await tToday(D) : [], pl = S.tch.plan ? await tPlanCalc() : null;
  const it = (x, i) => { const st = tStat(x.kp); return `<details class="glass titem st" style="--i:${Math.min(i, 8)}"><summary><span class="tn2">${x.n || ''}</span><span class="tk"><b>${esc(x.kp)}</b><small>${tDueTxt(x.kp)}</small></span><span class="tst s${st}">${TST[st]}</span>${ic('down')}</summary>
    <div class="tbody"><p class="trule">${esc(x.rule || '')}</p>
    ${(x.ex || []).map(e => `<div class="tex"><div><s>${esc(e.wrong)}</s><ins>${esc(e.fix)}</ins></div>${e.why ? `<small>${esc(e.why)}</small>` : ''}</div>`).join('')}
    ${x.trap ? `<p class="ttrap"><b>陷阱</b>${esc(x.trap)}</p>` : ''}
    <div class="acts"><button class="sbtn pri" data-tcgo="${esc(x.kp)}">${ic('cap')}上课</button><a class="sbtn" href="#tprac/${encodeURIComponent(sc + '~' + i)}">${ic('target')}练 5 题</a><button class="sbtn" data-ask="${esc(`我的薄弱点：${x.kp}\n${x.rule || ''}\n请再给我讲讲，并举几个例子。`)}">${ic('chat')}问老师</button></div></div></details>`; };
  app.innerHTML = `<div class="view"><header class="ph"><div class="tt"><small>Mi profesora</small><h1>老师</h1></div><a class="streak" href="#tme" aria-label="老师设置" style="color:var(--ink)">${ic('tune')}</a></header><div class="wrapc">
  ${S.set.key ? '' : `<div class="glass tnote st">${ic('key')}<span>老师用的是 DeepSeek。先到「设置」里填写 API key。</span><a class="sbtn" href="#settings">去设置</a></div>`}
  <div class="glass thero st"><p class="thi">${esc(H.hi)}</p><p class="thm">${esc(H.m)}</p><a class="bigbtn" href="#tclass">${ic('cap')}上课</a>
    <div class="tthree"><a href="#tchat">${ic('chat')}<b>问老师</b></a><a href="#tscene">${ic('mask')}<b>情景对话</b></a><a href="#trev">${ic('again')}<b>按时复习</b>${due.length ? `<em>${due.length}</em>` : ''}</a></div></div>
  ${me.set ? '' : `<a class="glass task st" href="#tme" style="margin-top:10px"><span class="tav">${ic('tune')}</span><span class="tk"><b>让老师更适合你</b><small>选一下目标、语气和喜欢的讲法，1 分钟</small></span>${ic('fwd')}</a>`}
  <div class="sec-h"><h2>今天</h2></div>
  <div class="glass tlist st">${td.map(x => `<a href="${x.go}" class="trow">${ic(x.ic)}<span class="tk"><b>${esc(x.t)}</b><small>${esc(x.s)}</small></span>${ic('fwd')}</a>`).join('')}
    <a href="#tplan" class="trow">${ic('cal')}<span class="tk"><b>${pl ? `这周 ${pl.wkDone}/${pl.week.length} 项` : '排一个学习计划'}</b><small>${pl ? `${tDay(tFromIso(pl.end))} 前学完 ${pl.goal}${pl.late > 3 ? ` · 会晚约 ${pl.late} 天` : ''}` : '说个目标，每周自动安排'}</small></span>${ic('fwd')}</a></div>
  <div class="sec-h"><h2>我的薄弱点</h2><span>${d ? new Date(d.at).toLocaleDateString('zh-CN') + ' 诊断' : ''}</span></div>
  ${tScopeBar(ix)}
  ${tBusy === 'diag' ? `<div class="glass tnote st"><span class="spin"></span><span>老师正在看你的错题，整理薄弱点…（约 20 秒）</span></div>` : ''}
  ${!d && tBusy !== 'diag' ? `<div class="glass tdiag0 st"><b>${sc === 'all' ? '让老师看看你的错题' : '只分析这个范围的错题'}</b><p>${sc === 'all' ? '汇总错题本、作文和对话里的错误、总记错的单词，按知识点归类，告诉你最该先补哪里。' : '只看这个范围里的错题和作文错误，归纳这里没掌握的知识点。'}</p><button class="sbtn pri" data-tdiag>${ic('spark')}开始诊断</button></div>` : ''}
  ${d && stale && tBusy !== 'diag' ? `<button class="glass tnote tnew st" data-tdiag>${ic('spark')}<span>有新的错题，点这里重新分析</span></button>` : ''}
  ${d ? `${d.summary ? `<p class="tsum st">${esc(d.summary)}</p>` : ''}${d.items.map(it).join('')}` : ''}
  <div class="sec-h"><h2>本周小结</h2>${S.tch.week ? `<span>${new Date(S.tch.week.at).toLocaleDateString('zh-CN')}</span>` : ''}</div>
  <div class="glass tweekc st"><div id="tweek" class="tmd">${S.tch.week ? tFmt(S.tch.week.text) : '<p class="mute">每周让老师帮你回顾一次：做得好的、要注意的、下周先学什么。</p>'}</div>
  <button class="sbtn" data-tweek ${tBusy ? 'disabled' : ''}>${tBusy === 'week' ? '<span class="spin"></span> 正在写…' : ic('spark') + (S.tch.week ? '重新生成' : '生成本周小结')}</button></div>
  <div class="glass tlist st" style="margin-top:14px"><a class="trow" href="#tnotes">${ic('note')}<span class="tk"><b>课堂笔记</b><small>${S.tch.notes.length ? S.tch.notes.length + ' 节课' : '上完课自动整理'}</small></span>${ic('fwd')}</a><a class="trow" href="#wrong">${ic('bookmark')}<span class="tk"><b>错题本</b><small>${wn} 道</small></span>${ic('fwd')}</a><a class="trow" href="#tme">${ic('tune')}<span class="tk"><b>老师设置和记忆</b><small>语气、讲法，还有老师记得的 ${S.tch.mem.length} 件事</small></span>${ic('fwd')}</a></div>
  </div></div>`;
}
function vMe() {
  const m = S.tch.me, ch = (k, multi) => `<div class="tchips" data-me="${k}" ${multi ? 'data-multi' : ''}>${ME[k].map(x => `<button data-mv="${esc(x)}" class="${(multi ? (m[k] || []).includes(x) : m[k] === x) ? 'on' : ''}">${esc(x)}</button>`).join('')}</div>`;
  app.innerHTML = `<div class="view">${tHead('老师设置')}<div class="wrapc"><p class="tlead st">选好马上生效，之后随时可以改。不确定的可以不选。</p>
  <div class="glass tform st"><label for="menick">怎么称呼你</label><input class="tfill" id="menick" maxlength="20" value="${esc(m.nick || '')}" placeholder="可以不填">
  <label>学西语是为了（可多选）</label>${ch('goal', 1)}<label>老师的语气</label>${ch('style')}<label>讲多细</label>${ch('len')}<label>我写错的时候</label>${ch('fix')}<label>我喜欢的讲法（可多选）</label>${ch('way', 1)}<label>例子多用（可多选）</label>${ch('like', 1)}
  <label for="memore">具体喜欢的组合、明星、剧，或者别的想告诉老师的</label><textarea class="tfill" id="memore" rows="3" maxlength="300" placeholder="写在这里，老师举例子会用到">${esc(m.more || '')}</textarea></div>
  <div class="sec-h"><h2>老师记得的</h2><span>${S.tch.mem.length} 条</span></div>
  <div class="glass tmem st">${S.tch.mem.length ? S.tch.mem.map((x, i) => `<div class="tmr"><span>${esc(x)}</span><button data-tmdel="${i}" aria-label="删除">×</button></div>`).join('') : '<p class="mute">多聊几次，老师会记住你的目标、常错的地方和有用的讲法。不对的可以在这里删掉。</p>'}</div></div></div>`;
}
function vNotes() {
  app.innerHTML = `<div class="view">${tHead('课堂笔记')}<div class="wrapc">${S.tch.notes.length ? S.tch.notes.map((n, i) => `<details class="glass titem st" ${i ? '' : 'open'}><summary><span class="tk"><b>${esc(n.kp)}</b><small>${new Date(n.t).toLocaleDateString('zh-CN')}${n.n ? ` · 练习 ${n.ok}/${n.n}` : ''} · ${tDueTxt(n.kp)}</small></span>${ic('down')}</summary><div class="tbody"><div class="tmd">${tFmt(n.note)}</div><div class="acts" style="margin-top:12px"><a class="sbtn" href="#tprac/${encodeURIComponent('k~' + n.kp)}">${ic('target')}再练 5 题</a></div></div></details>`).join('') : '<div class="glass tdiag0 st"><b>还没有笔记</b><p>每上完一节课，老师会把规则、例句和你犯过的错整理在这里。</p><a class="sbtn pri" href="#tclass">去上课</a></div>'}</div></div>`;
}

/* ----- events ----- */
document.addEventListener('click', async e => {
  const t = e.target, c = s => t.closest(s); let el;
  if ((el = c('[data-ask]'))) { e.preventDefault(); e.stopPropagation(); hap(); sessionStorage.setItem('tctx', el.dataset.ask); try { closeSheet(); } catch {} document.querySelectorAll('.ov.on').forEach(o => o.classList.remove('on')); document.body.style.overflow = ''; location.hash = '#tchat'; return; }
  if (c('[data-tdiag]')) { hap(); tDiagnose(); return; }
  if ((el = c('[data-tmdel]'))) { S.tch.mem.splice(+el.dataset.tmdel, 1); save(); const y = scrollY; vMe(); app.firstElementChild.classList.add('still'); scrollTo(0, y); return; }
  if ((el = c('[data-tmode]'))) { hap(); const m = el.dataset.tmode; if (m === 'all') S.tch.scope = 'all'; else { const ix = await tScopeInfo(), ks = Object.values(S.wrong).flatMap(e => m === 'p' ? ['p:' + e.pid] : (ix[e.pid]?.units || []).map(u => 'u:' + u)).sort((a, b) => a.localeCompare(b, 'en', { numeric: true })); S.tch.scope = ks[ks.length - 1] || (m === 'p' ? 'p:a1-01' : 'u:A1-1'); } save(); const y = scrollY; await vTeach(); app.firstElementChild.classList.add('still'); scrollTo(0, y); return; }
  if (c('[data-tweek]')) { hap(); tWeek(); return; }
  if ((el = c('[data-tsay]'))) { sayAny(el.dataset.tsay); return; }
  if ((el = c('[data-tq]'))) { tSend(el.dataset.tq); return; }
  if (c('#tsend')) { tSend(); return; }
  if (c('#tmic')) { tMicTap(); return; }
  if (c('[data-tretry]')) { c('.tm')?.remove(); tTurn(TMODE); return; }
  if (c('[data-tctxx]')) { tCtx = null; vConv('chat', 1); return; }
  if (c('[data-tes]')) { S.tch.es = !S.tch.es; save(); vConv('chat', 1); return; }
  if (c('[data-tclr]')) { if (tStream) return toast('老师还在回复，稍等一下'); if (confirm('清空和老师的聊天记录？')) { S.tch.chat.length = 0; save(); vConv('chat'); } return; }
  /* quiz cards */
  if ((el = c('[data-cqo]'))) { const [j, k] = el.dataset.cqo.split('-').map(Number); if (tStream) return toast('老师还在说话，稍等一下'); tAnswer(c('.tcq'), j, k); return; }
  if ((el = c('[data-cqs]'))) { const b = c('.tcq'), i = b.querySelector(`[data-cqf="${el.dataset.cqs}"]`); if (!i.value.trim()) return i.focus(); if (tStream) return toast('老师还在说话，稍等一下'); tAnswer(b, +el.dataset.cqs, i.value.trim()); return; }
  if ((el = c('[data-cqd]'))) { const [i, k] = c('.tcq').dataset.cid.split('-').map(Number), cd = tMsgs(TMODE)[i].cards[k], j = +el.dataset.cqd, q = cd.qs[j]; tSend(`我觉得这题判错了，帮我核对一下：${q.s} 我答的是「${tQMine(q, cd.ans[j])}」，给的答案是「${tQRight(q)}」。`); return; }
  /* class */
  if ((el = c('[data-tct]'))) { TTP = el.dataset.tct; hap(); await vClass(); app.firstElementChild.classList.add('still'); return; }
  if ((el = c('[data-tcres]'))) { const h = S.tch.lesH.splice(+el.dataset.tcres, 1)[0]; if (h) { tArch(); S.tch.les = { ...h, t: Date.now() }; save(); location.hash = '#tclass/go'; } return; }
  if (c('[data-tcstart]')) { hap(); tClassStart(TTP); return; }
  if ((el = c('[data-tcgo]'))) { e.preventDefault(); hap(); tClassStart(el.dataset.tcgo); return; }
  if (c('[data-tcown]')) { const v = $('#tcx').value.trim(); if (v) tClassStart(v.slice(0, 60)); return; }
  /* scene */
  if ((el = c('[data-tsc]'))) { hap(); tSceneStart(SCN.find(s => s.id === el.dataset.tsc)); return; }
  if (c('[data-tsown]')) { const v = $('#tsx').value.trim(); if (v) tSceneStart({ id: 'own', t: v.slice(0, 40), role: `「${v.slice(0, 80)}」这个场景里最合适的对方（虚构人物）`, go: ['说清楚你想要什么', '回答对方的问题', '把事情办成并道别'] }); return; }
  if ((el = c('[data-trep]'))) { tReport(el); return; }
  if ((el = c('[data-tzh]'))) { const m = S.tch.scn.msgs[+el.dataset.tzh]; el.disabled = true; el.innerHTML = '<span class="spin"></span>'; try { m.zh = (await ai([{ role: 'user', content: `把这句西班牙语翻译成自然的中文，只输出 json {"zh":""}：\n${m.c}` }])).zh || ''; save(); if (location.hash === '#tscene/go' && !tStream) { const y = scrollY; await vConv('scn', 1); scrollTo(0, y); } } catch (er) { toast(er.message); el.disabled = false; el.textContent = '翻译'; } return; }
  if ((el = c('[data-thelp]'))) { const s = S.tch.scn; el.disabled = true; el.innerHTML = '<span class="spin"></span> 想一想…'; try { const o = await ai([{ role: 'system', content: `${tWho()} 只输出 json。` }, { role: 'user', content: `情景对话「${s.title}」，学生的任务：${J(s.go)}。对话：\n${s.msgs.filter(m => m.r !== 'e').slice(-6).map(m => (m.r === 'u' ? '学生：' : '对方：') + m.c).join('\n')}\n给学生 3 个现在可以说的句子，由简单到稍难，符合 TA 水平，内容不同。输出 {"s":[{"es":"","zh":""}]}` }]); const w = el.closest('.tq2'); if (w) { w.innerHTML = (o.s || []).slice(0, 3).map(x => `<button data-tfill="${esc(x.es)}"><b>${esc(x.es)}</b><small>${esc(x.zh)}</small></button>`).join(''); w.classList.add('col'); tScroll(true); } } catch (er) { toast(er.message); el.disabled = false; el.textContent = '不知道怎么说？'; } return; }
  if ((el = c('[data-tfill]'))) { const ta = $('#tq'); if (ta) { ta.value = el.dataset.tfill; ta.dispatchEvent(new Event('input')); ta.focus(); } return; }
  if ((el = c('[data-tsw]'))) { const h = S.tch.scnH.find(x => x.t === +el.dataset.tsw); if (h) { const cs = []; await tRun('scn', 'add_words', { words: h.rep.words }, cs); h.added = 1; save(); toast('已加入'); el.remove(); } return; }
  /* plan */
  if ((el = c('[data-pv]'))) { hap(); el.parentElement.querySelectorAll('button').forEach(b => b.classList.toggle('on', b === el)); return; }
  if (c('[data-tpsave]')) { const g = k => document.querySelector(`[data-one="${k}"] .on`)?.dataset.pv, end = $('#pend').value; if (!end || tFromIso(end) <= vday()) return toast('选一个今天以后的日期'); S.tch.plan = { goal: g('goal'), min: +g('min'), days: +g('days'), end, wk: null, t: Date.now() }; save(); hapOk(); await vPlan(); scrollTo(0, 0); return; }
  if (c('[data-tpedit]')) { vPlan('edit'); return; }
  if ((el = c('[data-tpfix]'))) { const k = el.dataset.tpfix.slice(0, 3), v = el.dataset.tpfix.slice(4); S.tch.plan[k] = k === 'min' ? +v : v; S.tch.plan.wk = null; S.tch.plan.t = Date.now(); save(); vPlan(); return; }
  if (c('[data-tpmore]')) { S.tch.plan.wk = null; S.tch.plan.t = Date.now(); save(); vPlan(); return; }
  /* me */
  if ((el = c('[data-mv]'))) { const w = c('[data-me]'), k = w.dataset.me, v = el.dataset.mv, m = S.tch.me; hap(); if (w.hasAttribute('data-multi')) { const a = m[k] ??= []; a.includes(v) ? a.splice(a.indexOf(v), 1) : a.push(v); } else m[k] = m[k] === v ? '' : v; m.set = 1; m.t = Date.now(); save(); w.querySelectorAll('button').forEach(b => b.classList.toggle('on', w.hasAttribute('data-multi') ? m[k].includes(b.dataset.mv) : m[k] === b.dataset.mv)); return; }
  /* practice */
  if ((el = c('[data-tpo]'))) { const [j, k] = el.dataset.tpo.split('-').map(Number); TP.ans[j] = k; hap(); el.parentElement.querySelectorAll('button').forEach(b => b.classList.toggle('sel', b === el)); return; }
  if (c('[data-tpcheck]')) {
    document.querySelectorAll('[data-tpf]').forEach(i => TP.ans[+i.dataset.tpf] = i.value);
    const blank = TP.qs.filter((_, j) => TP.ans[j] == null || TP.ans[j] === '').length; if (blank && !TP.warn) { TP.warn = 1; toast(`还有 ${blank} 题没答，再点一次就交卷`); return; }
    TP.done = true; const res = TP.qs.map((q, j) => tQOk(q, TP.ans[j]));
    TP.items.forEach((x, i) => { const r = res.filter((_, j) => (TP.qs[j].k || 0) === i || TP.items.length === 1); tLog(x.kp, r.filter(v => v === 1).length, r.length); });
    res.every(v => v === 1) ? (hapOk(), setTimeout(() => { try { confetti(); } catch {} }, 200)) : hap();
    await vPrac(TP.arg, TP.mode); scrollTo(0, 0); return;
  }
  if (c('[data-tnewq]')) { const { arg, mode } = TP; TP = null; vPrac(arg, mode); scrollTo(0, 0); return; }
});
document.addEventListener('change', e => { if (e.target.matches?.('[data-tscope]')) { S.tch.scope = e.target.value; save(); const y = scrollY; vTeach().then(() => { app.firstElementChild.classList.add('still'); scrollTo(0, y); }); } });
document.addEventListener('input', e => { const t = e.target; if (t.matches?.('[data-tpf]') && TP) TP.ans[+t.dataset.tpf] = t.value; if (t.id === 'menick' || t.id === 'memore') { S.tch.me[t.id === 'menick' ? 'nick' : 'more'] = t.value.trim(); S.tch.me.set = 1; S.tch.me.t = Date.now(); saveSoon(); } });
document.addEventListener('keydown', e => { if (e.key === 'Enter' && !e.isComposing && e.target.matches?.('[data-cqf]')) { e.preventDefault(); e.target.parentElement.querySelector('[data-cqs]').click(); } });
/* tab: 错题本 → 老师 */
(() => { const a = document.querySelector('.tabbar [data-t="wrong"]'); if (a) { a.href = '#teach'; a.querySelector('svg').innerHTML = '<path d="M4 5.5A1.5 1.5 0 0 1 5.5 4h13A1.5 1.5 0 0 1 20 5.5v9a1.5 1.5 0 0 1-1.5 1.5H10l-4.5 3.8V16h0A1.5 1.5 0 0 1 4 14.5z"/><path d="M8.5 9h7M8.5 12h4.5"/>'; a.lastChild.nodeValue = '老师'; } })();
tInit();

/* ---------- 表达：固定搭配 / 句型替换 / 组合成句 ---------- */
let CKD = null;
const getCk = async () => CKD ??= (() => { const p = getFile('chunk/chunk.json').then(t => { const d = JSON.parse(t); d.nm = new Set(d.nm); d.bk = Object.fromEntries([...d.b, ...d.p, ...d.c].map(x => [x.k, x])); d.us = [...new Set(d.b.map(b => `${b.l}-${b.u}`))]; return d; }); p.catch(() => { CKD = null; }); return p; })();
function ckInit() { const C = S.ck ??= {}; C.srs ??= {}; C.pt ??= {}; C.cb ??= {}; C.me ??= []; C.log ??= {}; C.alt ??= {}; C.daily ??= 5; C.mode ??= 'auto'; }
const CKT = { f: '固定搭配', p: '万能句型', c: '连接用语', s: '救场句' }, CKM = { auto: '自动', tile: '拼', type: '打', say: '说' };
const ckPlain = x => x.replace(/[\[\]]/g, '');
/* spaced repetition shared by the three trainings: only producing Spanish counts */
function ckGrade(box, k, ok) {
  const t = vday(), s = S.ck[box][k] ??= { n: 0, iv: 0, ef: 2.4, due: t };
  if (ok) { if (s.last !== t || !s.n) { s.n++; s.iv = s.n === 1 ? 1 : s.n === 2 ? 3 : Math.max(s.iv + 1, Math.round(s.iv * s.ef)); } }
  else { s.n = Math.max(0, Math.min(s.n, 2) - 1); s.iv = 1; s.ef = Math.max(1.4, s.ef - .15); s.lp = (s.lp || 0) + 1; }
  s.due = t + s.iv; s.last = t; return s;
}
const ckSt = (box, k) => { const s = S.ck[box][k]; return !s ? 0 : s.n >= 3 ? 2 : 1; };   // 0 没学 1 认得 2 会用
const ckLog = f => { const o = S.ck.log[vday()] ??= { b: 0, p: 0, c: 0 }; o[f]++; };
const ckDay = () => S.ck.log[vday()] || { b: 0, p: 0, c: 0 };
const ckDue = (D, box, list) => list.filter(x => S.ck[box][x.k] && S.ck[box][x.k].due <= vday()).sort((a, b) => S.ck[box][a.k].due - S.ck[box][b.k].due);
function ckFrom(D) { const i = D.us.indexOf(S.ck.from); return i < 0 ? 0 : i; }
const ckOrd = (D, list) => { const f = ckFrom(D), ix = x => D.us.indexOf(`${x.l}-${x.u}`); return list.filter(x => ix(x) >= f); };
function ckPlan(D) {
  const L0 = ckDay(), fr = (box, list) => ckOrd(D, list).filter(x => !S.ck[box][x.k]);
  const b = { due: ckDue(D, 'srs', D.b).slice(0, 40), fresh: fr('srs', D.b).slice(0, Math.max(0, S.ck.daily - L0.b)) };
  const pq = [...ckDue(D, 'pt', D.p), ...fr('pt', D.p)], cq = [...ckDue(D, 'cb', D.c), ...fr('cb', D.c)];
  return { b, p: pq.slice(0, Math.max(0, 2 - L0.p)), c: cq.slice(0, Math.max(0, 3 - L0.c)), pn: pq[0], cn: cq.slice(0, 3), log: L0 };
}
const ckUnit = (D, u) => { const f = x => `${x.l}-${x.u}` === u, b = D.b.filter(f), p = D.p.filter(f), c = D.c.filter(f), n = b.filter(x => ckSt('srs', x.k)).length, q = p.filter(x => S.ck.pt[x.k]?.n).length; return { b, p, c, n, q, use: b.filter(x => ckSt('srs', x.k) === 2).length, done: n >= b.length * .8 && q === p.length }; };

/* ----- comparing answers ----- */
const ckN = s => fnorm(String(s || '').replace(/[—–…·]/g, ' ').replace(/(^|[.,;:!¡?¿]\s*|\s(?:porque|pero|cuando|que|mientras)\s+)(yo|tú|él|ella|nosotros|nosotras|vosotros|vosotras|ellos|ellas|usted|ustedes)\s+(?=\p{L})(?!tambi[eé]n|tampoco)/giu, '$1 '));
const ckBare = s => ckN(s).normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/^(el|tu) (?=\w)/, '').replace(/\s+/g, ' ');
function ckCmp(val, answers, key) {   // 1 right, .5 only accents, 0 wrong
  const v = ckN(val); if (!v) return 0; const as = [...answers, ...(S.ck.alt[key] || [])];
  if (as.some(a => ckN(a) === v)) return 1; const b = ckBare(val); return as.some(a => ckBare(a) === b) ? .5 : 0;
}
const ckWords = (D, s) => s.replace(/[«»"“”]/g, '').split(/(?<=[.!?])\s+/).flatMap(x => { const w = x.split(/\s+/).map(y => y.replace(/^[¡¿(]+|[.,;:!?)]+$/g, '')).filter(y => /\p{L}|\d/u.test(y)); if (w[0] && !D.nm.has(w[0])) w[0] = w[0][0].toLowerCase() + w[0].slice(1); return w; });
/* mark what changed against another sentence */
function ckDiff(D, s, ref, cls) { const R = ckWords(D, ref).map(ckN), left = [...R]; return s.split(/(\s+)/).map(w => { const n = ckN(w); if (!n) return esc(w); const i = left.indexOf(n); if (i >= 0) { left.splice(i, 1); return esc(w); } return `<b class="${cls}">${esc(w)}</b>`; }).join(''); }

/* ----- home ----- */
async function vCk(still) {
  setLv(S.lv);
  const D = await getCk(), y = scrollY, p = ckPlan(D), n = D.b.length, kn = D.b.filter(b => ckSt('srs', b.k)).length, use = D.b.filter(b => ckSt('srs', b.k) === 2).length, bn = p.b.due.length + p.b.fresh.length;
  const from = D.us[ckFrom(D)];
  const card = (go, icn, t, s, num) => `<a class="glass ckc press" href="${go}"><span class="tav">${ic(icn)}</span><span class="tk"><b>${t}</b><small>${s}</small></span>${num ? `<em>${num}</em>` : ic('fwd')}</a>`;
  app.innerHTML = `<div class="view${still ? ' still' : ''}"><header class="ph"><div class="tt"><small>Exprésate</small><h1>表达</h1></div><button class="hb" data-go="#ckme" aria-label="我的句子">${ic('note')}</button></header><div class="wrapc">
  <div class="glass ckbars st"><div><span>认得</span><i style="--w:${kn / n * 100}%"></i><b>${kn}</b></div><div class="u"><span>会用</span><i style="--w:${use / n * 100}%"></i><b>${use}</b></div><p>共 ${n} 个句块。隔几天还能自己说出来，才算「会用」。</p></div>
  <div class="sec-h"><h2>今天练什么</h2><span>约 10 分钟</span></div>
  <div class="ckcs st">
    ${card('#ckb', 'layers', '固定搭配', bn ? `复习 ${p.b.due.length} · 新的 ${p.b.fresh.length}` : `今天的练完了 · 点开可以多练 5 个`, bn)}
    ${card('#ckp', 'swap', '句型替换', p.pn ? `一个句型换着说：${esc(p.pn.n)}` : '全部练过一遍了', p.p.length)}
    ${card('#ckc', 'join', '组合成句', p.cn.length ? '把学过的句块拼成长句' : '全部练过一遍了', p.c.length)}
  </div>
  ${S.vset.daily > 5 ? `<div class="glass tnote st" style="margin-top:12px"><span>你现在每天背 ${S.vset.daily} 个新单词。想把时间留给「说出来」，可以减到 5 个。</span><button class="sbtn" data-ckless>减到 5 个</button></div>` : ''}
  <div class="sec-h"><h2>怎么练</h2></div>
  <div class="glass list st"><div class="row"><span class="lb">练习方式<small>${{ auto: '第一次拼，熟了打字，再熟就开口说', tile: '点词块拼成句子', type: '自己打字', say: '先大声说，再对答案' }[S.ck.mode]}</small></span><div class="seg3">${Object.entries(CKM).map(([k, t]) => `<button data-ckmode="${k}" aria-pressed="${S.ck.mode === k}">${t}</button>`).join('')}</div></div>
    <div class="row"><span class="lb">每天新搭配</span><div class="seg3">${[3, 5, 10].map(k => `<button data-ckday="${k}" aria-pressed="${S.ck.daily === k}">${k}</button>`).join('')}</div></div></div>
  <div class="sec-h"><h2>全部单元</h2><span>从 ${from.slice(0, 2)} 第${CNN[+from.slice(3)]}单元开始</span></div>
  <div class="lesl st">${await (async () => { const out = []; for (const u of D.us) { const x = ckUnit(D, u), c = ((await getLearn(u.slice(0, 2))).course || []).find(c => c.n === +u.slice(3)); out.push(`<button class="glass lesc press" data-go="#cku/${u}" style="--lv:var(--${u.slice(0, 2)})"><span class="wnum"><small>${u.slice(0, 2)}</small><b>${u.slice(3)}</b></span><span class="lsc"><em>第${CNN[+u.slice(3)]}单元</em><b>${esc(c?.title || '')}</b><i>${x.b.length} 个句块 · ${x.p.length} 组替换</i><i class="lbar" style="--w:${x.n / x.b.length * 100}%"></i></span><span class="vkn">${x.done ? ic('check') : `${x.n}/${x.b.length}`}</span></button>`); } return out.join(''); })()}</div>
  </div></div>`;
  if (still) scrollTo(0, y);
}
async function vCkUnit(u) {
  const D = await getCk(), [lv, n] = u.split('-'), x = ckUnit(D, u), c = ((await getLearn(lv)).course || []).find(c => c.n === +n); if (!x.b.length) { location.hash = '#ck'; return; } setLv(lv);
  const cur = D.us[ckFrom(D)] === u, dot = (box, k) => `<span class="vd t${[0, 2, 3][ckSt(box, k)]}"></span>`;
  app.innerHTML = `<div class="view"><header class="top"><div class="row"><button class="back" data-go="#ck" aria-label="返回">${ic('back')}</button><span class="chip" style="background:var(--${lv})">${lv}</span><h1>第${CNN[+n]}单元 · 表达</h1></div></header><div class="wrapc">
  <div class="uhero"><em>${esc(c?.title || '')}</em><h2>${x.b.length} 个句块</h2><i>认得 ${x.n} · 会用 ${x.use} · 替换练过 ${x.q}/${x.p.length}</i></div>
  <div class="acts"><button class="sbtn pri" data-ckgo="b|${u}">${ic('play')}练固定搭配</button><button class="sbtn" data-ckgo="c|${u}">${ic('join')}组合成句</button>${cur ? '' : `<button class="sbtn" data-ckfrom="${u}">从这个单元开始学</button>`}</div>
  <div class="sec-h"><h2>句型替换</h2><span>一个句型，换着说</span></div>
  <div class="glass tlist">${x.p.map(p => `<button class="trow ckr" data-ckgo="p|${esc(p.k)}">${dot('pt', p.k)}<span class="tk"><b>${esc(p.n)}</b><small>${esc(p.z)} · ${p.s.length} 次替换</small></span>${ic('fwd')}</button>`).join('')}</div>
  ${['p', 'f', 'c', 's'].map(t => { const l = x.b.filter(b => b.t === t); return l.length ? `<div class="sec-h"><h2>${CKT[t]}</h2><span>${l.length}</span></div><div class="glass vlist">${l.map(b => `<div class="vrow" data-ckb="${esc(b.k)}">${dot('srs', b.k)}<b>${esc(b.w)}</b><span class="vz">${esc(b.z)}</span>${sayW(b.s)}</div>`).join('')}</div>` : ''; }).join('')}
  </div></div>`;
}
const ckHl = x => esc(x).replace(/\[/g, '<mark class="ckm">').replace(/\]/g, '</mark>');
const ckCard = b => `<div class="wh"><div><b class="ww">${esc(b.w)}</b><span class="wp">${CKT[b.t]}</span></div>${sayW(b.s)}</div><p class="wz">${esc(b.z)}</p>${b.tip ? `<p class="wv"><b>注意</b>${esc(b.tip)}</p>` : ''}${b.x.map(([e, z]) => `<div class="wex"><p>${ckHl(e)}</p><button class="sayw" data-tsay="${esc(ckPlain(e))}" aria-label="朗读">${ic('vol')}</button><i>${esc(z)}</i></div>`).join('')}`;

/* ----- the exercise engine ----- */
let CQ = null;
const ckMode = n => S.ck.mode !== 'auto' ? S.ck.mode : n <= 0 ? 'tile' : n === 1 ? 'type' : 'say';
async function vCkRun(kind, arg) {
  const D = await getCk(), want = kind + '|' + (arg || '');
  if (!CQ || CQ.want !== want) {
    const pl = ckPlan(D); let q;
    if (kind === 'b') {
      let l; if (arg) { const ub = ckUnit(D, arg).b; l = ub.filter(b => !S.ck.srs[b.k] || S.ck.srs[b.k].due <= vday()); if (!l.length) l = ub.filter(b => ckSt('srs', b.k) < 2); l = l.slice(0, 8); } else { l = [...pl.b.due, ...pl.b.fresh]; if (!l.length) l = ckOrd(D, D.b).filter(b => !S.ck.srs[b.k]).slice(0, 5); if (!l.length) l = vPick(D.b, 10); }
      if (arg && !l.length) l = vPick(ckUnit(D, arg).b, 8); q = l.slice(0, 40).map(b => ({ b, step: S.ck.srs[b.k] ? 'quiz' : 'intro', tries: 0 }));
    } else if (kind === 'c') { const l = arg ? ckUnit(D, arg).c : pl.cn.length ? pl.cn : vPick(D.c, 3); q = l.map(c => ({ c, tries: 0 })); }
    else { const p = D.bk[arg] || pl.p[0] || pl.pn || vPick(D.p, 1)[0]; q = [...p.s.map((s, i) => ({ p, i, tries: 0 })), { p, own: 1 }]; }
    CQ = { want, kind, q, i: 0, total: q.length, done: 0, ok: 0, first: 0, graded: new Set(), chain: [] };
  }
  ckRender(D);
}
function ckTask(D, it) {   // -> what to show and what counts as right
  if (CQ.kind === 'b') {
    const s = S.ck.srs[it.b.k], n = s?.n || 0; it.x ??= it.b.x[(n + it.tries) % 2]; it.m ??= it.tries ? (it.pm === 'say' ? 'type' : it.pm) : ckMode(n);
    const full = ckPlain(it.x[0]), gaps = [...it.x[0].matchAll(/\[([^\]]+)\]/g)].map(m => m[1]);
    if (it.m === 'type') return { m: 'type', zh: it.x[1], gap: it.x[0], ans: [gaps.join(' ')], full, tag: CKT[it.b.t] + ' · 填完整', hint: it.b.z, key: it.b.k + '#' + it.x[0] };
    return { m: it.m, zh: it.x[1], ans: [full], full, tag: CKT[it.b.t] + (it.m === 'tile' ? ' · 拼句子' : ' · 说出来'), hint: `用上：${it.b.z}`, key: it.b.k + '#' + it.x[0], extra: 2, pool: full };
  }
  if (CQ.kind === 'c') { it.m ??= it.tries ? 'tile' : ckMode(S.ck.cb[it.c.k]?.n || 0); return { m: it.m, zh: it.c.z, ans: it.c.a, full: it.c.a[0], tag: '组合成句', key: it.c.k, pieces: it.m === 'tile' ? it.c.p : null }; }
  const s = it.p.s[it.i], prev = it.i ? it.p.s[it.i - 1][1][0] : it.p.b[0]; it.m ??= it.tries ? 'tile' : ckMode(S.ck.pt[it.p.k]?.n || 0);
  return { m: it.m, zh: s[2], cue: s[0], prev, ans: s[1], full: s[1][0], tag: `替换 ${it.i + 1} / ${it.p.s.length}`, key: it.p.k + '#' + it.i, extra: 0, pool: prev };
}
function ckTiles(D, T) {
  if (T.pieces) return vPick(T.pieces.map(x => { const y = x.replace(/^[¡¿—\s]+|[.,;:!?\s]+$/g, ''), w = y.split(' ')[0]; return D.nm.has(w) || /^[«A-ZÁÉÍÓÚ]{2}/.test(y) ? y : y[0].toLowerCase() + y.slice(1); }), 99);
  const w = ckWords(D, T.full), have = new Set(w.map(ckN)); let ex = [];
  if (T.prev) ex = [...new Set(ckWords(D, T.prev))].filter(x => !have.has(ckN(x))).slice(0, 3);
  else if (T.extra) ex = vPick([...new Set(vPick(D.b, 6).flatMap(b => ckWords(D, ckPlain(b.x[0][0]))))].filter(x => !have.has(ckN(x)) && !D.nm.has(x)), T.extra);
  return vPick([...w, ...ex], 99);
}
function ckRender(D) {
  const it = CQ.q[CQ.i], back = CQ.want.split('|')[1] ? `#cku/${CQ.kind === 'p' ? `${CQ.q[0].p.l}-${CQ.q[0].p.u}` : CQ.want.split('|')[1]}` : '#ck', ttl = { b: '固定搭配', p: '句型替换', c: '组合成句' }[CQ.kind];
  if (!it) return ckEnd(D, back);
  const hd = `<header class="top"><div class="row"><button class="back" data-ckx="${back}" aria-label="退出">${ic('x')}</button>${progBar(CQ.done / CQ.total * 100)}<span class="scount">${CQ.done}/${CQ.total}</span></div></header>`;
  let body;
  if (it.step === 'intro') {
    body = `<div class="glass scard intro"><span class="stag">新的${CKT[it.b.t]}</span>${ckCard(it.b)}</div><div class="sbar"><button class="sbtn" data-ckknow>${ic('check')}已经会用</button><button class="sbtn pri" data-cknext>跟读一遍，下一个</button></div>`;
    setTimeout(() => sayText(it.b.s), 250);
  } else if (it.own) {
    body = `${ckChain(D)}<div class="glass scard ckq"><span class="stag">说你自己的</span><p class="ckz">${esc(it.p.q)}</p><textarea id="ckin" class="ckta" rows="3" placeholder="${esc(it.p.h)}" autocapitalize="sentences" spellcheck="false">${esc(it.val || '')}</textarea>${ckKeys()}
      <div id="ckfb">${it.fb || ''}</div><div class="sbar">${it.fb ? '<button class="sbtn pri" data-ckn2>完成</button>' : `<button class="sbtn" data-ckn2>跳过</button><button class="sbtn pri" data-ckown>让老师看看</button>`}</div></div>`;
  } else {
    const T = it.T = ckTask(D, it);
    const ask = CQ.kind === 'p' ? `<p class="ckprev">${esc(T.prev)}<button class="sayw" data-tsay="${esc(T.prev)}" aria-label="朗读">${ic('vol')}</button></p><p class="ckcue">换成：<b>${esc(T.cue)}</b></p><p class="ckzs">${esc(T.zh)}</p>` : `<p class="ckz">${esc(T.zh)}</p>${T.hint ? `<small class="sh">${esc(T.hint)}</small>` : ''}`;
    let inp;
    if (T.m === 'tile') { it.tl ??= ckTiles(D, T); it.pk ??= []; inp = `<div class="ckline" id="ckline"></div><div class="cktl" id="cktl"></div><button class="sbtn pri ckok" data-ckcheck>检查</button>`; }
    else if (T.m === 'type') inp = `${T.gap ? `<p class="ckgap">${esc(T.gap).replace(/\[[^\]]+\]/g, '<span class="ul"></span>')}</p>${(T.gap.match(/\[/g) || []).length > 1 ? '<small class="sh">有两个空，按顺序写，用空格隔开</small>' : ''}` : ''}<textarea id="ckin" class="ckta" rows="${T.gap ? 1 : 2}" placeholder="${T.gap ? '填空' : '写出整句西语'}" autocapitalize="off" autocorrect="off" autocomplete="off" spellcheck="false"></textarea>${ckKeys()}<button class="sbtn pri ckok" data-ckcheck>检查</button>`;
    else inp = `<p class="cksay">先大声说出来，再看答案</p>${tMicOk() ? `<button class="slis ckmic" id="tmic" data-ckmic aria-label="说话">${ic('mic')}</button><p class="ckheard" id="ckheard"></p>` : ''}<button class="sbtn pri ckok" data-ckshow>说完了，看答案</button>`;
    body = `${CQ.kind === 'p' ? `<div class="ckpt"><b>${esc(it.p.n)}</b><span>${esc(it.p.tip)}</span></div>${ckChain(D)}` : ''}<div class="glass scard ckq"><span class="stag">${esc(T.tag)}</span>${ask}${inp}<div id="ckfb"></div><div class="ckalt">${['tile', 'type', 'say'].filter(m => m !== T.m).map(m => `<button data-cksw="${m}">改成${CKM[m]}</button>`).join('')}</div></div>`;
  }
  app.innerHTML = `<div class="view still">${hd}<div class="wrapc study">${body}</div></div>`;
  if (it.T?.m === 'tile' && !it.own && it.step !== 'intro') ckPaint(it);
  if (matchMedia('(pointer:fine)').matches) $('#ckin')?.focus();
}
const ckKeys = () => `<div class="acc">${'áéíóúñ¿¡'.split('').map(c => `<button data-ckkey="${c}">${c}</button>`).join('')}</div>`;
const ckChain = D => CQ.chain.length ? `<div class="ckch">${CQ.chain.slice(-3).map((c, i, a) => `<p>${ckDiff(D, c[0], c[1], 'n')}</p>`).join('')}</div>` : '';
function flipFrom(el, r0) { if (!el || RM) return; const r = el.getBoundingClientRect(); el.animate([{ transform: `translate(${r0.left - r.left}px,${r0.top - r.top}px)` }, { transform: 'none' }], { duration: 260, easing: 'cubic-bezier(.2,.9,.3,1.1)' }); }
function ckPaint(it) {
  $('#ckline').innerHTML = it.pk.map((i, j) => `<button data-ckun="${j}">${esc(it.tl[i])}</button>`).join('') || '<span>点下面的词块，拼成句子</span>';
  $('#cktl').innerHTML = it.tl.map((w, i) => `<button data-ckpk="${i}" ${it.pk.includes(i) ? 'disabled' : ''}>${esc(w)}</button>`).join('');
}
function ckAnswer(D, sc, mine) {
  const it = CQ.q[CQ.i], T = it.T, ok = sc > 0, box = { b: 'srs', p: 'pt', c: 'cb' }[CQ.kind], id = (it.b || it.c || it.p).k; it.lock = 1; it.mine = mine;
  if (CQ.kind !== 'p') { if (!CQ.graded.has(id)) { CQ.graded.add(id); const nw = !S.ck[box][id]?.n && !S.ck[box][id]?.last; ckGrade(box, id, ok); if (nw || CQ.kind === 'c') ckLog(CQ.kind); } else if (!ok) ckGrade(box, id, false); }
  if (ok) { CQ.done++; if (!it.tries) CQ.first++; hapOk(); if (CQ.kind === 'p') CQ.chain.push([T.full, T.prev]); }
  else { hap(); const nx = { ...it, tries: it.tries + 1, pm: T.m, m: undefined, x: undefined, tl: undefined, pk: undefined, lock: 0, T: undefined }; if (CQ.kind === 'p') CQ.q.splice(CQ.i + 1, 0, nx); else CQ.q.splice(Math.min(CQ.i + 3, CQ.q.length), 0, nx); it.nx = nx; }
  $('.ckq')?.classList.add(ok ? 'okp' : 'badp');
  markDay(); save();
  const others = T.ans.slice(1, 3).filter(a => ckBare(a) !== ckBare(T.full));
  $('#ckfb').innerHTML = `<div class="sfb ${ok ? 'ok' : 'bad'}">${ok ? ic('check') + (sc === 1 ? '对了' : '对了，注意重音') : ic('x') + '再看一眼'}
    ${!ok && mine && T.m !== 'say' ? `<p class="ckmine">${ckDiff(D, mine, T.gap ? T.ans[0] : T.full, 'w')}</p>` : ''}<p class="ckans"><span>${T.gap ? ckHl(T.gap) : CQ.kind === 'p' ? ckDiff(D, T.full, T.prev, 'n') : esc(T.full)}</span><button class="sayw" data-tsay="${esc(T.full)}" aria-label="朗读">${ic('vol')}</button></p>${others.length ? `<small>也可以说：${others.map(esc).join('　')}</small>` : ''}${!ok && it.b?.tip ? `<small>${esc(it.b.tip)}</small>` : ''}
    <div class="sbar">${!ok && mine && T.m !== 'tile' && T.m !== 'say' ? `<button class="sbtn" data-ckjudge>我的也对？</button>` : ''}<button class="sbtn pri" data-ckn2>${ok ? '继续' : '记住了，再来'}</button></div></div>`;
  document.querySelectorAll('[data-ckcheck],[data-ckshow],[data-ckpk],[data-ckun],.ckalt,.ckmic,.cksay').forEach(b => b.classList.contains('ckalt') || b.matches('.ckok,.ckmic,.cksay') ? b.remove() : b.disabled = true); $('#ckin')?.setAttribute('readonly', '');
  sayAny(T.full); requestAnimationFrame(() => $('#ckfb')?.scrollIntoView({ block: 'nearest', behavior: RM ? 'auto' : 'smooth' }));
}
function ckEnd(D, back) {
  const K0 = CQ.kind; let more = '', msg = '';
  if (K0 === 'p') { const p = CQ.q[0].p, n = p.s.length, pass = CQ.first >= Math.ceil(n * .6); const s = ckGrade('pt', p.k, pass); ckLog('p'); save(); msg = `${CQ.first}/${n} 次一遍就对${pass ? `，${s.iv <= 1 ? '明天' : s.iv + ' 天后'}再练一次` : '。明天再来一遍会顺很多'}`; const nx = ckPlan(D).p[0]; more = nx && nx.k !== p.k ? `<button class="sbtn pri" data-ckgo="p|">下一组：${esc(nx.n)}</button>` : ''; }
  else msg = K0 === 'b' ? `练了 ${CQ.graded.size} 个，${CQ.first} 个一遍就对` : `${CQ.total} 句，${CQ.first} 句一遍就对`;
  const pl = ckPlan(D), nxt = K0 === 'b' && pl.p.length ? ['p|', '接着练句型替换'] : K0 === 'p' && !more && pl.c.length ? ['c|', '接着练组合成句'] : null; if (nxt) more = `<button class="sbtn pri" data-ckgo="${nxt[0]}">${nxt[1]}</button>`;
  const ch = K0 === 'p' ? `<div class="glass ckall">${[[CQ.q[0].p.b[0], CQ.q[0].p.b[0]], ...CQ.chain].map(([a, b]) => `<p><span>${ckDiff(D, a, b, 'n')}</span><button class="sayw" data-tsay="${esc(a)}" aria-label="朗读">${ic('vol')}</button></p>`).join('')}</div>` : '';
  CQ = null; app.innerHTML = `<div class="view"><header class="top"><div class="row"><button class="back" data-go="${back}">${ic('back')}</button><h1>完成</h1></div></header><div class="wrapc"><div class="glass vend"><b>${ic('check')}</b><h2>练完了</h2><p>${esc(msg)}</p><div class="acts" style="justify-content:center">${more}<button class="sbtn" data-go="${back}">返回</button></div></div>${ch}</div></div>`;
  hapOk(); try { confetti(); } catch {}
}
async function ckOwn(D, btn) {
  const it = CQ.q[CQ.i], v = $('#ckin').value.trim(); if (!v) return $('#ckin').focus(); if (!S.set.key) return toast('这一步要用 DeepSeek，先到「设置」里填 key，或者点跳过');
  it.val = v; btn.disabled = true; btn.innerHTML = '<span class="spin"></span> 老师在看…';
  try {
    const r = await ai([{ role: 'system', content: `你是西班牙语老师，批改学生自己造的句子。${tWho()} 只输出 json。` }, { role: 'user', content: `练的句型：${it.p.n}（${it.p.z}）。题目：${it.p.q}\n学生写：${v}\n输出 {"ok":true,"fix":"改正后的整句（没错就原样）","why":"一两句中文：错在哪、为什么；没错就说哪里用得好","better":"更地道的说法，没有就空字符串"}\n只漏重音或标点算 ok:true，但在 why 里提醒。不要改掉学生的意思。` }]);
    S.ck.me.unshift({ t: Date.now(), p: it.p.n, es: v, ok: !!r.ok, fix: r.fix || v, why: r.why || '', better: r.better || '' }); S.ck.me = S.ck.me.slice(0, 200); save(); r.ok ? hapOk() : hap();
    it.fb = ckMine(S.ck.me[0]); if (location.hash.startsWith('#ckp') && CQ?.q[CQ.i] === it) ckRender(D);
  } catch (e) { toast(e.message); btn.disabled = false; btn.textContent = '让老师看看'; }
}
const ckMine = m => `<div class="tex"><div>${m.ok ? `<b>${esc(m.fix)}</b>` : `<s>${esc(m.es)}</s><ins>${esc(m.fix)}</ins>`} <button class="sayw" data-tsay="${esc(m.fix)}" aria-label="朗读">${ic('vol')}</button></div><small>${esc(m.why)}</small>${m.better ? `<small>更地道：<span class="tsay" data-tsay="${esc(m.better)}">${esc(m.better)}</span></small>` : ''}</div>`;
async function ckJudge(D, btn) {
  const it = CQ.q[CQ.i], T = it.T; if (!S.set.key) return toast('要用 DeepSeek，先到「设置」里填 key'); btn.disabled = true; btn.innerHTML = '<span class="spin"></span>';
  try {
    const r = await ai([{ role: 'system', content: '你是严谨的西班牙语（西班牙）母语老师。只输出 json。' }, { role: 'user', content: `中文意思：${T.zh}\n${T.gap ? `句子：${T.gap.replace(/\[[^\]]+\]/g, '___')}（空格按顺序）\n` : ''}参考答案：${J(T.ans)}\n学生写：${it.mine}\n学生的写法语法正确、意思也符合吗？有任何语法错误就是 false。输出 {"ok":true,"why":"一句中文"}` }]);
    if (r.ok) { (S.ck.alt[T.key] ??= []).push(it.mine); const i = CQ.q.indexOf(it.nx); if (i > 0) CQ.q.splice(i, 1); if (CQ.kind !== 'p') { const s = S.ck[CQ.kind === 'b' ? 'srs' : 'cb'][(it.b || it.c).k]; if (s) { s.n = Math.max(1, s.n + 1); s.lp = Math.max(0, (s.lp || 1) - 1); } } else CQ.chain.push([T.full, T.prev]); CQ.done++; if (!it.tries) CQ.first++; save(); hapOk(); $('#ckfb').innerHTML = `<div class="sfb ok">${ic('check')}你的也对<p class="ckans">${esc(it.mine)}</p><small>${esc(r.why || '')}</small><div class="sbar"><button class="sbtn pri" data-ckn2>继续</button></div></div>`; }
    else { btn.remove(); $('#ckfb .sfb').insertAdjacentHTML('beforeend', `<small class="ckwhy">${esc(r.why || '还是参考答案更对')}</small>`); }
  } catch (e) { toast(e.message); btn.disabled = false; btn.textContent = '我的也对？'; }
}
function vCkMe() {
  app.innerHTML = `<div class="view"><header class="top"><div class="row"><button class="back" data-go="#ck" aria-label="返回">${ic('back')}</button><h1>我的句子</h1></div></header><div class="wrapc">${S.ck.me.length ? `<p class="tlead">都是你自己造的句子，改好以后可以点着听、跟着读。</p>${S.ck.me.map(m => `<div class="ckme"><small>${new Date(m.t).toLocaleDateString('zh-CN')} · ${esc(m.p)}</small>${ckMine(m)}</div>`).join('')}` : `<div class="glass tdiag0 st"><b>还没有句子</b><p>每组句型替换的最后一步，是说一句你自己的真实情况。老师改完会收在这里。</p><a class="sbtn pri" href="#ckp">去练一组</a></div>`}</div></div>`;
}
document.addEventListener('click', async e => {
  const t = e.target, c = s => t.closest(s); let el;
  if ((el = c('[data-ckb]')) && !c('[data-sayw]')) { const D = await getCk(); sheet(ckCard(D.bk[el.dataset.ckb]) + `<div class="wfoot"><button class="sbtn" data-ask="${esc(`固定搭配：${D.bk[el.dataset.ckb].w}（${D.bk[el.dataset.ckb].z}）\n怎么用？再给我两个例子。`)}">${ic('chat')}问老师</button></div>`); return; }
  if ((el = c('[data-ckgo]'))) { hap(); const [k, ...a] = el.dataset.ckgo.split('|'); CQ = null; const h = `#ck${k}${a.join('|') ? '/' + encodeURIComponent(a.join('|')) : ''}`; if (location.hash === h) route(); else location.hash = h; return; }
  if ((el = c('[data-ckfrom]'))) { S.ck.from = el.dataset.ckfrom; save(); hap(); toast('好，新的句块从这个单元开始'); route(); return; }
  if ((el = c('[data-ckmode]'))) { S.ck.mode = el.dataset.ckmode; save(); hap(); vCk(true); return; }
  if ((el = c('[data-ckday]'))) { S.ck.daily = +el.dataset.ckday; save(); hap(); vCk(true); return; }
  if (c('[data-ckless]')) { S.vset.daily = 5; save(); hap(); toast('每天新单词改成 5 个了'); vCk(true); return; }
  if ((el = c('[data-ckkey]'))) { const i = $('#ckin'); i.setRangeText(el.dataset.ckkey, i.selectionStart, i.selectionEnd, 'end'); i.focus(); return; }
  if (!CQ) return; const D = await getCk(), it = CQ.q[CQ.i];
  if ((el = c('[data-ckx]'))) { const g = el.dataset.ckx; CQ = null; save(); location.hash = g; return; }
  if (c('[data-ckknow]')) { const d = vday(); S.ck.srs[it.b.k] = { n: 3, iv: 10, ef: 2.4, due: d + 10, last: d }; ckLog('b'); CQ.done++; CQ.i++; save(); ckRender(D); return; }
  if (c('[data-cknext]')) { S.ck.srs[it.b.k] ??= { n: 0, iv: 0, ef: 2.4, due: vday() }; CQ.q.splice(CQ.i, 1); CQ.q.splice(Math.min(CQ.i + 2, CQ.q.length), 0, { ...it, step: 'quiz' }); save(); ckRender(D); return; }
  if ((el = c('[data-cksw]'))) { it.m = el.dataset.cksw; it.tl = it.pk = undefined; ckRender(D); return; }
  if ((el = c('[data-ckpk]'))) { const r = el.getBoundingClientRect(); it.pk.push(+el.dataset.ckpk); hap(); ckPaint(it); flipFrom($('#ckline').lastElementChild, r); return; }
  if ((el = c('[data-ckun]'))) { const r = el.getBoundingClientRect(), k = it.pk[+el.dataset.ckun]; it.pk.splice(+el.dataset.ckun, 1); hap(); ckPaint(it); flipFrom(document.querySelector(`[data-ckpk="${k}"]`), r); return; }
  if (c('[data-ckcheck]')) { if (it.lock) return; const v = it.T.m === 'tile' ? it.pk.map(i => it.tl[i]).join(' ') : $('#ckin').value.trim(); if (!v) return it.T.m === 'tile' ? toast('先点词块拼句子') : $('#ckin').focus(); ckAnswer(D, ckCmp(v, it.T.gap ? [...it.T.ans, it.T.full] : it.T.ans, it.T.key), v); return; }
  if (c('[data-ckshow]')) { tMicStop(); const T = it.T; $('#ckfb').innerHTML = `<div class="sfb"><p class="ckans"><span>${CQ.kind === 'p' ? ckDiff(D, T.full, T.prev, 'n') : esc(T.full)}</span><button class="sayw" data-tsay="${esc(T.full)}" aria-label="朗读">${ic('vol')}</button></p>${T.ans.length > 1 ? `<small>也可以说：${T.ans.slice(1, 3).map(esc).join('　')}</small>` : ''}<div class="sbar"><button class="sbtn" data-ckself="0">没说对</button><button class="sbtn pri" data-ckself="1">说对了</button></div></div>`; document.querySelectorAll('[data-ckshow],.ckalt').forEach(b => b.remove()); sayAny(T.full); return; }
  if ((el = c('[data-ckself]'))) { if (it.lock) return; ckAnswer(D, +el.dataset.ckself, ''); if (+el.dataset.ckself) { sayStop(); CQ.i++; ckRender(D); } return; }
  if (c('[data-ckmic]')) { ckMic(D); return; }
  if (c('[data-ckjudge]')) { ckJudge(D, c('[data-ckjudge]')); return; }
  if ((el = c('[data-ckown]'))) { ckOwn(D, el); return; }
  if (c('[data-ckn2]')) { if (it.own) CQ.done++; sayStop(); CQ.i++; ckRender(D); scrollTo(0, 0); return; }
});
document.addEventListener('keydown', e => { if (e.key === 'Enter' && !e.shiftKey && !e.isComposing && e.target.id === 'ckin' && CQ) { const b = $('[data-ckn2].pri') || $('[data-ckcheck]'); if (b) { e.preventDefault(); b.click(); } } });
async function ckMic(D) {
  if (tRec) return tMicStop(); const R0 = tSR(), it = CQ?.q[CQ.i]; if (!R0 || !it) return; sayStop();
  try {
    const p = await R0.requestPermissions(); if (p.speechRecognition !== 'granted') return toast('先在 iPhone 设置里允许「西语试卷」使用麦克风和语音识别');
    const hs = [], end = () => { tRec = null; tMicPaint(); setTimeout(() => hs.forEach(x => { try { x.remove(); } catch {} }), 600); };
    hs.push(await R0.addListener('partialResults', d => { const v = d.matches?.[0]; if (!v || it.lock || CQ?.q[CQ.i] !== it) return; const h = $('#ckheard'); if (h) h.textContent = v; if (it.T.ans.some(a => ckBare(a) === ckBare(v))) { tMicStop(); ckAnswer(D, 1, v); } }));
    hs.push(await R0.addListener('listeningState', d => { if (d.status === 'stopped' && tRec === hs) end(); }));
    tRec = hs; tMicPaint(); hap(); await R0.start({ language: 'es-ES', maxResults: 1, partialResults: true, popup: false });
  } catch { tRec = null; tMicPaint(); toast('没听到，再试一次'); }
}
Object.assign(I, { swap: '<path d="M4 8.5h13M13.5 5l3.5 3.5L13.5 12M20 15.5H7M10.5 12L7 15.5l3.5 3.5"/>', join: '<rect x="3" y="8.5" width="7" height="7" rx="1.8"/><rect x="14" y="8.5" width="7" height="7" rx="1.8"/><path d="M10 12h4"/>' });
(() => { const b = document.querySelector('.tabbar [data-t="words"]'); if (!b || document.querySelector('.tabbar [data-t="ck"]')) return; const a = b.cloneNode(true); a.dataset.t = 'ck'; a.href = '#ck'; a.classList.remove('on'); a.querySelector('svg').innerHTML = I.swap; a.lastChild.nodeValue = '表达'; b.after(a); document.getElementById('tabbar').classList.add('six'); })();
ckInit();

/* ---------- sync (GitHub Gist) ---------- */
const SYNC_FILE = 'xiyu-sync.json', SYNC_DESC = '西语试卷 · 同步数据（请勿删除）', NOSYNC = ['ap', 'set', 'sync'];
const DEVICE = /Electron/.test(navigator.userAgent) ? 'Windows 电脑' : /iPad/.test(navigator.userAgent) ? 'iPad' : 'iPhone';
const TOKEN_URL = 'https://github.com/settings/tokens/new?scopes=gist&description=XiyuShijuan-sync';
let SY; try { SY = JSON.parse(localStorage.getItem('sxsync')) || {}; } catch { SY = {}; }
const saveSY = () => { try { localStorage.setItem('sxsync', JSON.stringify(SY)); } catch {} };
const J = v => JSON.stringify(v);
const pickSync = o => { const r = {}; for (const k in o) if (!NOSYNC.includes(k)) r[k] = o[k]; return r; };
const isMap = v => !!v && typeof v === 'object' && !Array.isArray(v);
function winOf(l, r) {
  if (Array.isArray(l) && Array.isArray(r)) { const a = [...l, ...r]; if (a.length && a.every(x => isMap(x) && 't' in x)) { const m = new Map(a.map(x => [x.t + '|' + (x.r || ''), x])), up = a.some(x => 'r' in x); return [...m.values()].sort((x, y) => up ? x.t - y.t : y.t - x.t).slice(0, 220); } }
  if (isMap(l) && isMap(r) && 'ans' in l && 'ans' in r) { const sc = x => (x.done ? 1e6 : 0) + Object.keys(x.ans || {}).length * 10 + (x.essay ? 1 : 0) + (x.eg ? 2 : 0); return sc(r) > sc(l) ? r : l; }
  if (isMap(l) && isMap(r) && 't' in l && 't' in r) return r.t > l.t ? r : l;
  if (typeof l === 'number' && typeof r === 'number') return Math.max(l, r);
  return l ?? r;
}
function merge3(b, l, r, deep) {
  const out = {};
  for (const k of new Set([...Object.keys(b || {}), ...Object.keys(l || {}), ...Object.keys(r || {})])) {
    const bv = b?.[k], lv = l?.[k], rv = r?.[k]; let v;
    if (J(lv) === J(rv)) v = lv;
    else if (J(lv) === J(bv)) v = rv;
    else if (J(rv) === J(bv)) v = lv;
    else if (deep && isMap(lv) && isMap(rv) && !('t' in lv && 't' in rv)) v = merge3(isMap(bv) ? bv : {}, lv, rv, k === 'tch' || k === 'kps' || k === 'ck');
    else v = winOf(lv, rv);
    if (v !== undefined) out[k] = v;
  }
  return out;
}
async function gh(path, opt = {}) {
  let r;
  try { r = await fetch('https://api.github.com' + path, { ...opt, cache: 'no-store', headers: { Accept: 'application/vnd.github+json', Authorization: 'Bearer ' + SY.token, ...(opt.body ? { 'Content-Type': 'application/json' } : {}) } }); }
  catch { throw new Error('网络连接失败'); }
  if (r.status === 401) throw new Error('令牌无效或已过期，请重新填写');
  if (r.status === 403) throw new Error('令牌没有 gist 权限，或请求过于频繁');
  if (r.status === 404) { const e = new Error('找不到同步数据'); e.nf = 1; throw e; }
  if (!r.ok) throw new Error('GitHub 请求失败（' + r.status + '）');
  return r.status === 204 ? null : r.json();
}
let syncing = null, syncAgain = false, syncT = null;
const syncSoon = (ms = 6000) => { if (!SY.token) return; clearTimeout(syncT); syncT = setTimeout(() => syncNow(), ms); };
function syncNow(manual) {
  if (!SY.token) return Promise.resolve();
  if ((P || tStream || /^#(ck[bpc]|study)/.test(location.hash)) && !manual) { syncSoon(); return Promise.resolve(); }
  if (syncing) { syncAgain = true; return syncing; }
  clearTimeout(syncT);
  syncing = (async () => {
    SY.busy = true; paintSync();
    try {
      if (!SY.gist) { const list = await gh('/gists?per_page=100'); const g = list.find(x => x.description === SYNC_DESC || x.files?.[SYNC_FILE]); if (g) SY.gist = g.id; }
      let remote = null;
      if (SY.gist) {
        try {
          const g = await gh('/gists/' + SY.gist + '?t=' + Date.now()), f = g.files?.[SYNC_FILE];
          if (f) { const txt = f.truncated ? await (await fetch(f.raw_url, { cache: 'no-store' })).text() : f.content; remote = JSON.parse(txt).data || null; }
        } catch (e) { if (e.nf) SY.gist = null; else throw e; }
      }
      const local = pickSync(S); let base = null; try { base = JSON.parse(localStorage.getItem('sxbase')); } catch {}
      const merged = remote ? merge3(base || {}, local, remote, true) : local;
      if (J(pickSync(S)) !== J(local)) { syncAgain = true; return; }
      const changed = J(merged) !== J(local);
      if (changed) { for (const k of Object.keys(S)) if (!NOSYNC.includes(k)) delete S[k]; Object.assign(S, merged); fillDefaults(); try { localStorage.setItem(DB, JSON.stringify(S)); } catch {} }
      if (!remote || J(merged) !== J(remote)) {
        const content = J({ v: 1, at: Date.now(), dev: DEVICE, data: merged });
        if (SY.gist) await gh('/gists/' + SY.gist, { method: 'PATCH', body: J({ files: { [SYNC_FILE]: { content } } }) });
        else SY.gist = (await gh('/gists', { method: 'POST', body: J({ description: SYNC_DESC, public: false, files: { [SYNC_FILE]: { content } } }) })).id;
      }
      try { localStorage.setItem('sxbase', J(merged)); } catch {}
      SY.at = Date.now(); SY.err = '';
      if (manual) { toast(changed ? '已同步，并合并了另一台设备的数据' : '已同步'); hapOk(); }
      if (changed) await migrateAll();
      if (changed && !P) { const y = scrollY, h = location.hash; await route(); if (location.hash === h) { app.firstElementChild?.classList.add('still'); scrollTo(0, y); } }
    } catch (e) { SY.err = e.message; if (manual) toast('同步失败：' + e.message); }
    finally { SY.busy = false; saveSY(); syncing = null; paintSync(); if (syncAgain) { syncAgain = false; syncSoon(800); } }
  })();
  return syncing;
}
function fillDefaults() { S.rec ??= {}; S.wrong ??= {}; S.words ??= {}; S.days ??= {}; S.learn ??= {}; S.wu ??= {}; S.lv ??= 'A2'; S.srs ??= {}; S.look ??= {}; S.vpri ??= {}; S.vlog ??= {}; tInit(); ckInit(); }
const ago = t => { const s = (Date.now() - t) / 1000; return s < 60 ? '刚刚' : s < 3600 ? Math.floor(s / 60) + ' 分钟前' : s < 86400 ? Math.floor(s / 3600) + ' 小时前' : new Date(t).toLocaleDateString(); };
function syncState() { return SY.busy ? '<span class="spin"></span> 同步中…' : SY.err ? '⚠️ ' + esc(SY.err) : SY.at ? '上次同步：' + ago(SY.at) : '尚未同步'; }
function syncHtml() {
  if (!SY.token) return `<div class="glass list st" style="--i:3" id="syncbox">
    <div class="row"><span class="ic" style="background:#24292f">${ic('sync')}</span><span class="lb">GitHub 令牌<small>手机和电脑填同一个令牌，数据自动同步</small></span></div>
    <div class="row"><input id="ghtok" class="tokin" type="password" placeholder="ghp_… 或 github_pat_…" autocomplete="off" autocapitalize="off" spellcheck="false"><button class="lnk" id="ghgo">连接</button></div>
    <div class="row sync-help"><span class="lb"><small>如何获取：在浏览器登录 GitHub，打开下面的链接，拉到底点 Generate token，复制生成的令牌粘贴到上面。只需要勾选 <b>gist</b> 一项权限。</small></span><button class="lnk" id="ghurl">复制链接</button></div>
    <p class="msg" id="smsg"></p></div>`;
  return `<div class="glass list st" style="--i:3" id="syncbox">
    <div class="row"><span class="ic" style="background:#34c759">${ic('sync')}</span><span class="lb">已开启同步<small id="sstate">${syncState()}</small></span><button class="lnk" id="ghnow">立即同步</button></div>
    <div class="row"><span class="ic" style="background:#8e8e93">${ic('x')}</span><span class="lb">关闭同步<small>本机数据保留，不再自动上传</small></span><button class="lnk danger" id="ghoff">关闭</button></div>
    <p class="msg">同步内容：做题记录、错题本、生词本、学习进度、单元自测、打卡。壁纸、外观和 API key 每台设备单独设置。</p></div>`;
}
function paintSync() { const el = $('#sstate'); if (el) el.innerHTML = syncState(); }
onSaved = () => syncSoon();
document.addEventListener('click', async e => {
  const t = e.target;
  if (t.closest('#ghurl')) { try { await navigator.clipboard.writeText(TOKEN_URL); toast('链接已复制，到浏览器打开'); } catch { toast(TOKEN_URL); } return; }
  if (t.closest('#ghgo')) {
    const v = $('#ghtok').value.trim(), m = $('#smsg'); if (!v) { m.className = 'msg err'; m.textContent = '请先粘贴令牌'; return; }
    m.className = 'msg'; m.innerHTML = '<span class="spin"></span>　正在连接 GitHub…';
    SY = { token: v };
    try { const u = await gh('/user'); SY.user = u.login; saveSY(); await syncNow(true); if (SY.err) throw new Error(SY.err); vSettings(true); }
    catch (er) { SY = {}; saveSY(); m.className = 'msg err'; m.textContent = er.message; }
    return;
  }
  if (t.closest('#ghnow')) { hap(); return syncNow(true); }
  if (t.closest('#ghoff')) { const b = t.closest('#ghoff'); if (b.dataset.arm) { SY = {}; saveSY(); try { localStorage.removeItem('sxbase'); } catch {} toast('已关闭同步'); vSettings(true); } else { b.dataset.arm = 1; b.textContent = '再点一次确认'; } }
});
let lastFocusSync = 0;
const focusSync = () => { if (Date.now() - lastFocusSync > 15000) { lastFocusSync = Date.now(); syncNow(); } };
document.addEventListener('visibilitychange', () => { if (document.hidden) { if (!P) syncNow(); } else focusSync(); });
window.addEventListener('focus', focusSync);
window.addEventListener('hashchange', () => { if (!location.hash.startsWith('#paper')) syncSoon(1500); });
if (/Electron/.test(navigator.userAgent)) document.documentElement.classList.add('electron');

applyAp();
loadManifests().then(() => migrateAll()).finally(() => route().then(() => {
  try { localStorage.removeItem('sxbooting'); } catch {}
  setTimeout(() => syncNow(), 800); upSoon(); setTimeout(prefetchNew, 8000);
}));
walls();
})();
