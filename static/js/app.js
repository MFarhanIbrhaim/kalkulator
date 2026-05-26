/* ─── STATE ──────────────────────────────────────────────── */
let selectedOp = 'tambah';
let selectedLogicOp = 'and';
let history = JSON.parse(localStorage.getItem('kp_history') || '[]');

/* ─── THEME TOGGLE ───────────────────────────────────────── */
const themeToggle = document.getElementById('themeToggle');
const htmlEl = document.documentElement;

function applyTheme(theme) {
  htmlEl.setAttribute('data-bs-theme', theme);
  themeToggle.innerHTML = theme === 'dark'
    ? '<i class="bi bi-moon-stars-fill"></i>'
    : '<i class="bi bi-sun-fill"></i>';
  localStorage.setItem('kp_theme', theme);
}

themeToggle.addEventListener('click', () => {
  const current = htmlEl.getAttribute('data-bs-theme');
  applyTheme(current === 'dark' ? 'light' : 'dark');
});

// Load saved theme
applyTheme(localStorage.getItem('kp_theme') || 'dark');

/* ─── OP GRID (ARITMATIKA) ───────────────────────────────── */
document.getElementById('opGrid').addEventListener('click', e => {
  const btn = e.target.closest('.op-btn');
  if (!btn) return;
  document.querySelectorAll('#opGrid .op-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  selectedOp = btn.dataset.op;
  const isUnary = btn.dataset.unary === 'true';
  document.getElementById('arBWrap').style.display = isUnary ? 'none' : '';
});

/* ─── LOGIC OP GRID ──────────────────────────────────────── */
document.getElementById('logicGrid').addEventListener('click', e => {
  const btn = e.target.closest('.op-btn');
  if (!btn) return;
  document.querySelectorAll('#logicGrid .op-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  selectedLogicOp = btn.dataset.op;
  const isUnary = btn.dataset.unary === 'true';
  document.getElementById('boolBWrap').style.display = isUnary ? 'none' : '';
});

/* ─── BOOL TOGGLES ───────────────────────────────────────── */
function setupBoolToggle(id) {
  const el = document.getElementById(id);
  el.addEventListener('click', e => {
    const btn = e.target.closest('.bool-btn');
    if (!btn) return;
    el.querySelectorAll('.bool-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
  });
}
setupBoolToggle('boolA');
setupBoolToggle('boolB');

function getBoolVal(id) {
  const active = document.querySelector(`#${id} .bool-btn.active`);
  return active ? active.dataset.val : '1';
}

/* ─── API HELPER ─────────────────────────────────────────── */
async function apiCall(endpoint, body) {
  const res = await fetch(endpoint, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body)
  });
  return res.json();
}

/* ─── RESULT RENDERER ────────────────────────────────────── */
function renderResult(containerId, data, category) {
  const el = document.getElementById(containerId);
  if (!data.success) {
    el.innerHTML = `<div class="alert" style="background:rgba(255,107,107,0.1);border:1px solid rgba(255,107,107,0.3);border-radius:10px;color:#ff6b6b;padding:14px">
      <i class="bi bi-exclamation-triangle me-2"></i>${data.error}
    </div>`;
    return;
  }

  const isLogic = category === 'logika';
  const valClass = isLogic
    ? (data.result === 'TRUE' ? 'result-true' : 'result-false')
    : '';

  const stepsHtml = data.steps
    ? `<ul class="result-steps mt-3">${data.steps.map(s => `<li>${s}</li>`).join('')}</ul>`
    : '';

  const fibDeret = data.deret
    ? `<div class="fib-deret mt-3">${data.deret.map((n, i) =>
        `<span class="fib-chip${i === data.deret.length - 1 ? ' highlight' : ''}">${n}</span>`
      ).join('')}</div>`
    : '';

  el.innerHTML = `<div class="animate-in">
    <p class="kp-label mb-1">Hasil</p>
    <div class="result-value ${valClass}">${data.result}</div>
    <p class="kp-label mb-1">Rumus</p>
    <div class="result-formula">${data.formula}</div>
    <p class="kp-label mb-1">Langkah-Langkah</p>
    ${stepsHtml}
    ${fibDeret}
  </div>`;

  addHistory(category, data.formula);
}

/* ─── HISTORY ────────────────────────────────────────────── */
function addHistory(category, formula) {
  const now = new Date();
  const timeStr = now.toLocaleTimeString('id-ID', { hour: '2-digit', minute: '2-digit' });
  history.unshift({ category, formula, time: timeStr });
  if (history.length > 50) history.pop();
  localStorage.setItem('kp_history', JSON.stringify(history));
  renderHistory();
}

function renderHistory() {
  const el = document.getElementById('historyList');
  if (history.length === 0) {
    el.innerHTML = `<div class="empty-state py-5"><div class="empty-icon">📋</div><p>Belum ada riwayat perhitungan</p></div>`;
    return;
  }
  el.innerHTML = history.map(h => `
    <div class="history-item">
      <span class="history-cat ${h.category}">${h.category}</span>
      <span class="history-formula">${h.formula}</span>
      <span class="history-time">${h.time}</span>
    </div>
  `).join('');
}

function clearHistory() {
  history = [];
  localStorage.removeItem('kp_history');
  renderHistory();
}

/* ─── ARITMATIKA ─────────────────────────────────────────── */
async function hitungAritmatika() {
  const a = document.getElementById('arA').value;
  const b = document.getElementById('arB').value;
  if (!a) return showError('arResult', 'Masukkan nilai Bilangan A');

  const data = await apiCall('/api/aritmatika', { op: selectedOp, a, b });
  renderResult('arResult', data, 'aritmatika');
}

/* ─── LOGIKA ─────────────────────────────────────────────── */
async function hitungLogika() {
  const a = getBoolVal('boolA');
  const b = getBoolVal('boolB');
  const data = await apiCall('/api/logika', { op: selectedLogicOp, a, b });
  renderResult('lgResult', data, 'logika');
}

/* ─── KONVERSI BASIS ─────────────────────────────────────── */
async function konversiBasis() {
  const nilai = document.getElementById('basisVal').value;
  const dari = document.getElementById('basisDari').value;
  const ke = document.getElementById('basisKe').value;
  if (!nilai) return showError('basisResult', 'Masukkan nilai yang ingin dikonversi');
  const data = await apiCall('/api/basis', { nilai, dari, ke });
  renderResult('basisResult', data, 'transformasi');
}

/* ─── KONVERSI SUHU ──────────────────────────────────────── */
async function konversiSuhu() {
  const nilai = document.getElementById('suhuVal').value;
  const dari = document.getElementById('suhuDari').value;
  const ke = document.getElementById('suhuKe').value;
  if (!nilai) return showError('suhuResult', 'Masukkan nilai suhu');
  const data = await apiCall('/api/suhu', { nilai, dari, ke });
  renderResult('suhuResult', data, 'transformasi');
}

/* ─── KONVERSI MATA UANG ─────────────────────────────────── */
async function konversiMataUang() {
  const nilai = document.getElementById('currVal').value;
  const dari = document.getElementById('currDari').value;
  const ke = document.getElementById('currKe').value;
  if (!nilai) return showError('currResult', 'Masukkan jumlah yang ingin dikonversi');
  const data = await apiCall('/api/matauang', { nilai, dari, ke });
  renderResult('currResult', data, 'transformasi');
}

/* ─── FAKTORIAL ──────────────────────────────────────────── */
async function hitungFaktorial() {
  const n = document.getElementById('faktN').value;
  if (n === '') return showError('faktResult', 'Masukkan nilai n');
  const data = await apiCall('/api/faktorial', { n });
  renderResult('faktResult', data, 'transformasi');
}

/* ─── FIBONACCI ──────────────────────────────────────────── */
async function hitungFibonacci() {
  const n = document.getElementById('fibN').value;
  if (!n) return showError('fibResult', 'Masukkan nilai n');
  const data = await apiCall('/api/fibonacci', { n });
  renderResult('fibResult', data, 'transformasi');
}

/* ─── ERROR HELPER ───────────────────────────────────────── */
function showError(containerId, msg) {
  document.getElementById(containerId).innerHTML = `
    <div class="alert" style="background:rgba(255,107,107,0.1);border:1px solid rgba(255,107,107,0.3);border-radius:10px;color:#ff6b6b;padding:14px">
      <i class="bi bi-exclamation-triangle me-2"></i>${msg}
    </div>`;
}

/* ─── ENTER KEY ──────────────────────────────────────────── */
document.addEventListener('keydown', e => {
  if (e.key === 'Enter') {
    const activeTab = document.querySelector('#mainTabs .nav-link.active');
    if (!activeTab) return;
    const target = activeTab.dataset.bsTarget;
    if (target === '#tab-aritmatika') hitungAritmatika();
    else if (target === '#tab-logika') hitungLogika();
  }
});

/* ─── INIT ───────────────────────────────────────────────── */
renderHistory();
