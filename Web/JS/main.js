// ============================================================
//  Sumedh's Personal Cybersecurity Project — Dashboard Logic
//  v2.0 — Added Password Generator, Encoder/Decoder, Diff Tool
// ============================================================

'use strict';

// ─── Tab Navigation ──────────────────────────────────────────
function initTabs() {
  const tabBtns = document.querySelectorAll('.tab-btn');
  const panels  = document.querySelectorAll('.tool-panel');

  tabBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      const target = btn.dataset.tab;

      tabBtns.forEach(b => b.classList.remove('active'));
      panels.forEach(p => p.classList.remove('active'));

      btn.classList.add('active');
      document.getElementById(target).classList.add('active');
    });
  });
}

// ─── Utility: Copy to clipboard ──────────────────────────────
function copyToClipboard(text, btnEl) {
  const success = () => {
    const orig = btnEl.textContent;
    btnEl.textContent = '✅ Copied!';
    setTimeout(() => (btnEl.textContent = orig), 1800);
  };
  const fail = () => {
    btnEl.textContent = '❌ Failed';
    setTimeout(() => (btnEl.textContent = '📋 Copy'), 1800);
  };

  if (navigator.clipboard && window.isSecureContext) {
    navigator.clipboard.writeText(text).then(success).catch(fail);
  } else {
    // Fallback for older browsers or non-secure contexts (like local network HTTP)
    let textArea = document.createElement("textarea");
    textArea.value = text;
    textArea.style.position = "fixed"; // Avoid scrolling to bottom
    document.body.appendChild(textArea);
    textArea.focus();
    textArea.select();
    try {
      let successful = document.execCommand('copy');
      if (successful) success();
      else fail();
    } catch (err) {
      fail();
    }
    document.body.removeChild(textArea);
  }
}

function escapeHTML(str) {
  const div = document.createElement('div');
  div.textContent = str;
  return div.innerHTML;
}

// ═══════════════════════════════════════════════════════════════
//  1. PASSWORD STRENGTH CHECKER
// ═══════════════════════════════════════════════════════════════
const COMMON_PASSWORDS = new Set([
  'password','123456','password123','admin','letmein','qwerty',
  'iloveyou','monkey','dragon','master','sunshine','princess',
  '1234567890','welcome','shadow','superman','michael','football',
  'abc123','111111','000000','pass','test','user','login',
  'sumedh','sumedh123','india','indian','2024','2025',
]);

function calcEntropy(pwd) {
  let pool = 0;
  if (/[a-z]/.test(pwd)) pool += 26;
  if (/[A-Z]/.test(pwd)) pool += 26;
  if (/\d/.test(pwd))    pool += 10;
  if (/[^a-zA-Z0-9]/.test(pwd)) pool += 32;
  if (pool === 0 || pwd.length === 0) return 0;
  return Math.round(pwd.length * Math.log2(pool) * 10) / 10;
}

function analyzePassword(pwd) {
  let score = 0;
  const suggestions = [];
  const len = pwd.length;

  // Length
  if (len < 6)       { suggestions.push({ t:'bad',  m:'❌ Too short — use at least 8 chars.' }); }
  else if (len < 8)  { score += 1; suggestions.push({ t:'warn', m:'⚠️ Short — aim for 12+ chars.' }); }
  else if (len < 12) { score += 2; suggestions.push({ t:'warn', m:'💡 Good, but 12+ chars is better.' }); }
  else if (len < 16) { score += 3; }
  else               { score += 4; }

  const hasLower  = /[a-z]/.test(pwd);
  const hasUpper  = /[A-Z]/.test(pwd);
  const hasDigit  = /\d/.test(pwd);
  const hasSymbol = /[^a-zA-Z0-9]/.test(pwd);

  if (!hasLower)  suggestions.push({ t:'bad',  m:'❌ Add lowercase letters (a-z).' });
  else score += 1;
  if (!hasUpper)  suggestions.push({ t:'bad',  m:'❌ Add uppercase letters (A-Z).' });
  else score += 1;
  if (!hasDigit)  suggestions.push({ t:'bad',  m:'❌ Add numbers (0-9).' });
  else score += 1;
  if (!hasSymbol) suggestions.push({ t:'bad',  m:'❌ Add symbols (!@#$%^&*).' });
  else score += 2;

  // Short password cap
  if (len < 6) {
    score = Math.min(score, 2);
  }

  // Common password
  if (COMMON_PASSWORDS.has(pwd.toLowerCase())) {
    score = 0;
    suggestions.unshift({ t:'bad', m:'🚫 Common password! Change immediately.' });
  }

  // Repeated chars
  if (/(.)\1{2,}/.test(pwd)) {
    score = Math.max(0, score - 1);
    suggestions.push({ t:'warn', m:'⚠️ Avoid repeating the same character 3+ times.' });
  }

  // Sequential
  ['abcdefghijklmnopqrstuvwxyz','0123456789','qwertyuiop','asdfghjkl'].forEach(seq => {
    for (let i = 0; i < seq.length - 2; i++) {
      if (pwd.toLowerCase().includes(seq.slice(i, i+3))) {
        score = Math.max(0, score - 1);
        suggestions.push({ t:'warn', m:'⚠️ Avoid sequential patterns (abc, 123).' });
        return;
      }
    }
  });

  if (suggestions.length === 0)
    suggestions.push({ t:'good', m:'✅ Excellent! Very strong password.' });

  const entropy = calcEntropy(pwd);

  let label, color, barPct;
  if      (score <= 2)  { label = '🔴 Very Weak';   color = '#ff4757'; barPct = 15; }
  else if (score <= 4)  { label = '🟠 Weak';         color = '#ff9f43'; barPct = 35; }
  else if (score <= 6)  { label = '🟡 Moderate';     color = '#ffd700'; barPct = 58; }
  else if (score <= 8)  { label = '🟢 Strong';       color = '#00d4ff'; barPct = 80; }
  else                  { label = '💚 Very Strong';  color = '#00ff88'; barPct = 100; }

  return { score, maxScore:10, label, color, barPct, entropy, len,
           hasLower, hasUpper, hasDigit, hasSymbol, suggestions };
}

function initPasswordChecker() {
  const input   = document.getElementById('pwd-input');
  const toggle  = document.getElementById('pwd-toggle');
  const bar     = document.getElementById('strength-bar');
  const labelEl = document.getElementById('strength-label');
  const entropyEl = document.getElementById('entropy-val');
  const checksEl  = document.getElementById('checks-grid');
  const suggEl    = document.getElementById('suggestions-list');

  if (!input) return;

  toggle.addEventListener('click', () => {
    input.type = input.type === 'password' ? 'text' : 'password';
    toggle.textContent = input.type === 'password' ? '👁️' : '🙈';
  });

  input.addEventListener('input', () => {
    const pwd = input.value;
    if (!pwd) {
      bar.style.width = '0%';
      labelEl.textContent = '—';
      entropyEl.textContent = '—';
      checksEl.innerHTML = '';
      suggEl.innerHTML = '';
      return;
    }
    const r = analyzePassword(pwd);

    // Bar
    bar.style.width = r.barPct + '%';
    bar.style.background = `linear-gradient(90deg, ${r.color}88, ${r.color})`;

    // Label
    labelEl.textContent = r.label;
    labelEl.style.color = r.color;

    // Entropy
    entropyEl.textContent = `Entropy: ${r.entropy} bits  |  Length: ${r.len} chars  |  Score: ${r.score}/10`;

    // Checks
    const checks = [
      { label:'Lowercase',  pass: r.hasLower  },
      { label:'Uppercase',  pass: r.hasUpper  },
      { label:'Numbers',    pass: r.hasDigit  },
      { label:'Symbols',    pass: r.hasSymbol },
      { label:'8+ chars',   pass: r.len >= 8  },
      { label:'12+ chars',  pass: r.len >= 12 },
    ];
    checksEl.innerHTML = checks.map(c =>
      `<div class="check-item ${c.pass ? 'pass':'fail'}">
        <span class="check-icon">${c.pass ? '✅':'❌'}</span>${c.label}
       </div>`
    ).join('');

    // UI State for presentation
    const container = document.getElementById('password-grader-container');
    if (container) {
      container.className = 'form-group password-grader-container'; // reset
      if (pwd.length > 0) {
        if (r.score <= 4) container.classList.add('state-red');
        else if (r.score <= 7) container.classList.add('state-yellow');
        else container.classList.add('state-green');
      }
    }

    // Suggestions
    suggEl.innerHTML = r.suggestions.map(s =>
      `<li class="${s.t}">${escapeHTML(s.m)}</li>`
    ).join('');
  });
}

// ═══════════════════════════════════════════════════════════════
//  1b. PASSWORD GENERATOR
// ═══════════════════════════════════════════════════════════════
function initPasswordGenerator() {
  const slider   = document.getElementById('gen-length');
  const valDisplay = document.getElementById('gen-length-val');
  const genBtn   = document.getElementById('gen-btn');
  const output   = document.getElementById('gen-output');
  const copyBtn  = document.getElementById('gen-copy');
  const refreshBtn = document.getElementById('gen-refresh');

  if (!slider) return;

  slider.addEventListener('input', () => {
    valDisplay.textContent = slider.value;
  });

  function generate() {
    const length    = parseInt(slider.value, 10);
    const useUpper  = document.getElementById('gen-upper').checked;
    const useLower  = document.getElementById('gen-lower').checked;
    const useDigits = document.getElementById('gen-digits').checked;
    const useSymbols = document.getElementById('gen-symbols').checked;

    let charset = '';
    const required = [];

    if (useUpper)  { charset += 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'; required.push('ABCDEFGHIJKLMNOPQRSTUVWXYZ'); }
    if (useLower)  { charset += 'abcdefghijklmnopqrstuvwxyz'; required.push('abcdefghijklmnopqrstuvwxyz'); }
    if (useDigits) { charset += '0123456789'; required.push('0123456789'); }
    if (useSymbols){ charset += '!@#$%^&*()_+-=[]{}|;:,.<>?'; required.push('!@#$%^&*()_+-=[]{}|;:,.<>?'); }

    if (!charset) {
      output.textContent = '⚠️ Select at least one character type.';
      output.classList.remove('has-value');
      return;
    }

    // Generate password using crypto.getRandomValues
    const arr = new Uint32Array(length);
    crypto.getRandomValues(arr);

    let password = [];
    // Ensure at least one from each required set
    required.forEach(set => {
      const rnd = new Uint32Array(1);
      crypto.getRandomValues(rnd);
      password.push(set[rnd[0] % set.length]);
    });

    if (length < password.length) {
      // If requested length is shorter than required sets, sample exactly `length`
      for (let i = password.length - 1; i > 0; i--) {
        const rnd = new Uint32Array(1);
        crypto.getRandomValues(rnd);
        const j = rnd[0] % (i + 1);
        [password[i], password[j]] = [password[j], password[i]];
      }
      password = password.slice(0, length);
    } else {
      // Fill remaining
      for (let i = password.length; i < length; i++) {
        password.push(charset[arr[i] % charset.length]);
      }
      // Shuffle using Fisher-Yates with crypto random
      for (let i = password.length - 1; i > 0; i--) {
        const rnd = new Uint32Array(1);
        crypto.getRandomValues(rnd);
        const j = rnd[0] % (i + 1);
        [password[i], password[j]] = [password[j], password[i]];
      }
    }

    output.textContent = password.join('');
    output.classList.add('has-value');
  }

  genBtn.addEventListener('click', generate);
  refreshBtn.addEventListener('click', generate);

  copyBtn.addEventListener('click', function() {
    const text = output.textContent;
    if (text && text !== 'Click Generate to create a password…') {
      copyToClipboard(text, this);
    }
  });
}

// ═══════════════════════════════════════════════════════════════
//  2. CIPHER TOOL
// ═══════════════════════════════════════════════════════════════
function caesarEncrypt(text, shift) {
  shift = ((shift % 26) + 26) % 26;
  return text.replace(/[a-zA-Z]/g, ch => {
    const base = ch >= 'a' ? 97 : 65;
    return String.fromCharCode((ch.charCodeAt(0) - base + shift) % 26 + base);
  });
}

function caesarDecrypt(text, shift) {
  return caesarEncrypt(text, -shift);
}

function vigenereOp(text, key, encrypt) {
  key = key.toLowerCase().replace(/[^a-z]/g, '');
  if (!key.length) return '❌ Key must contain letters.';
  let ki = 0;
  return text.replace(/[a-zA-Z]/g, ch => {
    const base  = ch >= 'a' ? 97 : 65;
    const shift = key.charCodeAt(ki++ % key.length) - 97;
    const s     = encrypt ? shift : (26 - shift);
    return String.fromCharCode((ch.charCodeAt(0) - base + s) % 26 + base);
  });
}

const AES_GCM_ITERATIONS = 600000;
const AES_GCM_VERSION = 'v2';
const AES_GCM_TAG_LENGTH = 16;
const aesGcmEncoder = new TextEncoder();

function bytesToBase64(bytes) {
  let binary = '';
  for (let offset = 0; offset < bytes.length; offset += 0x8000) {
    binary += String.fromCharCode(...bytes.subarray(offset, offset + 0x8000));
  }
  return btoa(binary);
}

function base64ToBytes(value) {
  if (!/^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$/.test(value)) {
    throw new Error('Invalid base64 data');
  }
  const binary = atob(value);
  return Uint8Array.from(binary, character => character.charCodeAt(0));
}

async function deriveAesGcmKey(passphrase, salt, usage) {
  const material = await crypto.subtle.importKey(
    'raw',
    aesGcmEncoder.encode(passphrase),
    'PBKDF2',
    false,
    ['deriveKey']
  );
  return crypto.subtle.deriveKey(
    { name: 'PBKDF2', salt, iterations: AES_GCM_ITERATIONS, hash: 'SHA-256' },
    material,
    { name: 'AES-GCM', length: 256 },
    false,
    [usage]
  );
}

async function aesGcmEncrypt(plaintext, passphrase) {
  const salt = crypto.getRandomValues(new Uint8Array(16));
  const nonce = crypto.getRandomValues(new Uint8Array(12));
  const key = await deriveAesGcmKey(passphrase, salt, 'encrypt');
  const encryptedAndTag = new Uint8Array(await crypto.subtle.encrypt(
    { name: 'AES-GCM', iv: nonce, additionalData: aesGcmEncoder.encode(AES_GCM_VERSION), tagLength: 128 },
    key,
    aesGcmEncoder.encode(plaintext)
  ));
  const ciphertext = encryptedAndTag.subarray(0, encryptedAndTag.length - AES_GCM_TAG_LENGTH);
  const tag = encryptedAndTag.subarray(encryptedAndTag.length - AES_GCM_TAG_LENGTH);
  return [
    AES_GCM_VERSION,
    bytesToBase64(salt),
    bytesToBase64(nonce),
    bytesToBase64(tag),
    bytesToBase64(ciphertext)
  ].join(':');
}

async function aesGcmDecrypt(payload, passphrase) {
  const fields = payload.split(':');
  if (fields.length !== 5 || fields[0] !== AES_GCM_VERSION) {
    throw new Error('Unsupported AES-GCM ciphertext format');
  }
  const salt = base64ToBytes(fields[1]);
  const nonce = base64ToBytes(fields[2]);
  const tag = base64ToBytes(fields[3]);
  const ciphertext = base64ToBytes(fields[4]);
  if (salt.length !== 16 || nonce.length !== 12 || tag.length !== AES_GCM_TAG_LENGTH) {
    throw new Error('Invalid AES-GCM parameters');
  }

  const key = await deriveAesGcmKey(passphrase, salt, 'decrypt');
  const encryptedAndTag = new Uint8Array(ciphertext.length + tag.length);
  encryptedAndTag.set(ciphertext);
  encryptedAndTag.set(tag, ciphertext.length);
  const plaintext = await crypto.subtle.decrypt(
    { name: 'AES-GCM', iv: nonce, additionalData: aesGcmEncoder.encode(AES_GCM_VERSION), tagLength: 128 },
    key,
    encryptedAndTag
  );
  return new TextDecoder('utf-8', { fatal: true }).decode(plaintext);
}

function initCipherTool() {
  const runBtn  = document.getElementById('cipher-run-btn');
  const output  = document.getElementById('cipher-output');
  const copyBtn = document.getElementById('cipher-copy');
  const bfBtn   = document.getElementById('cipher-brute-btn');
  const cipherText = document.getElementById('cipher-text');
  const aesKeyInput = document.getElementById('cipher-aes-key');
  if (!runBtn) return;

  async function run() {
    const mode    = document.querySelector('input[name="cipher-mode"]:checked').value;
    const ctype   = document.querySelector('input[name="cipher-type"]:checked').value;
    const rawText = cipherText.value;
    const text    = ctype === 'aes-gcm' ? rawText : rawText.trim();
    const shiftV  = parseInt(document.getElementById('cipher-shift').value, 10) || 3;
    const keyV    = document.getElementById('cipher-key').value.trim();

    if (ctype === 'aes-gcm') {
      if (!text.length) { setOutput(output, '⚠️ Please enter text or an AES-GCM payload.', 'error'); return; }
      if (!aesKeyInput.value) { setOutput(output, '⚠️ Please enter an AES-GCM passphrase.', 'error'); return; }
      if (!window.crypto?.subtle) {
        setOutput(output, '❌ AES-GCM requires a browser with Web Crypto in a secure context (HTTPS or localhost).', 'error');
        return;
      }

      runBtn.disabled = true;
      runBtn.textContent = mode === 'encrypt' ? '⏳ Encrypting…' : '⏳ Decrypting…';
      try {
        const result = mode === 'encrypt'
          ? await aesGcmEncrypt(text, aesKeyInput.value)
          : await aesGcmDecrypt(text, aesKeyInput.value);
        setOutput(output, (mode === 'encrypt' ? '🔐 AES-GCM encrypted payload' : '🔓 AES-GCM decrypted text') + ':\n\n' + result);
      } catch {
        setOutput(output, mode === 'decrypt'
          ? '❌ Decryption failed. Check the passphrase and authenticated v2 payload.'
          : '❌ AES-GCM encryption failed in this browser.', 'error');
      } finally {
        runBtn.disabled = false;
        runBtn.textContent = '⚡ Run';
      }
      return;
    }

    if (!text) { setOutput(output, '⚠️ Please enter some text.', 'error'); return; }

    let result = '';
    if (ctype === 'caesar') {
      result = mode === 'encrypt' ? caesarEncrypt(text, shiftV) : caesarDecrypt(text, shiftV);
    } else {
      if (!keyV) { setOutput(output, '⚠️ Please enter a keyword for Vigenère.', 'error'); return; }
      result = vigenereOp(text, keyV, mode === 'encrypt');
    }
    setOutput(output, (mode==='encrypt'?'🔐 Encrypted':'🔓 Decrypted') + ' result:\n\n' + result);
  }

  // Real-time updates instead of just run button
  const inputs = [
    cipherText,
    document.getElementById('cipher-shift'),
    document.getElementById('cipher-key')
  ];
  inputs.forEach(el => el.addEventListener('input', () => {
    if (document.querySelector('input[name="cipher-type"]:checked').value !== 'aes-gcm') run();
  }));
  runBtn.addEventListener('click', run);

  document.querySelectorAll('input[name="cipher-mode"]').forEach(r => r.addEventListener('change', () => {
    if (document.querySelector('input[name="cipher-type"]:checked').value === 'aes-gcm') {
      setOutput(output, 'AES-GCM uses a versioned authenticated payload. Click Run to continue.');
    } else {
      run();
    }
  }));

  copyBtn.addEventListener('click', () => {
    const txt = output.textContent.split('\n\n')[1] || '';
    copyToClipboard(txt, copyBtn);
  });

  bfBtn.addEventListener('click', () => {
    const text = document.getElementById('cipher-text').value.trim();
    if (!text) { setOutput(output, '⚠️ Enter ciphertext first.', 'error'); return; }
    let out = '🔍 Brute-Force Caesar (all 25 shifts):\n' + '─'.repeat(40) + '\n';
    for (let s = 1; s <= 25; s++) {
      out += `Shift ${String(s).padStart(2,' ')}: ${caesarDecrypt(text, s)}\n`;
    }
    setOutput(output, out, 'info');
  });

  // Toggle fields based on cipher type
  document.querySelectorAll('input[name="cipher-type"]').forEach(r => {
    r.addEventListener('change', () => {
      const selectedType = document.querySelector('input[name="cipher-type"]:checked').value;
      const isCaesar = selectedType === 'caesar';
      const isVigenere = selectedType === 'vigenere';
      const isAesGcm = selectedType === 'aes-gcm';
      document.getElementById('shift-group').style.display = isCaesar ? 'block' : 'none';
      document.getElementById('key-group').style.display   = isVigenere ? 'block' : 'none';
      document.getElementById('aes-key-group').style.display = isAesGcm ? 'block' : 'none';
      bfBtn.style.display = isCaesar ? 'inline-flex' : 'none';
      runBtn.style.display = isAesGcm ? 'inline-flex' : 'none';
      cipherText.placeholder = isAesGcm
        ? 'Enter plaintext to encrypt or a v2 payload to decrypt…'
        : 'Type here... (classical cipher results update in real-time)';
      if (isAesGcm) {
        setOutput(output, 'AES-GCM protects confidentiality and detects tampering. Click Run to encrypt or decrypt.');
      } else {
        run();
      }
    });
  });
}

// ═══════════════════════════════════════════════════════════════
//  3. HASH GENERATOR
// ═══════════════════════════════════════════════════════════════
async function hashText(text, algo) {
  const enc  = new TextEncoder();
  const data = enc.encode(text);
  const hashBuf = await crypto.subtle.digest(algo, data);
  return Array.from(new Uint8Array(hashBuf)).map(b => b.toString(16).padStart(2,'0')).join('');
}

async function initHashGenerator() {
  const table = document.getElementById('hash-table-body');
  const textInput = document.getElementById('hash-input');
  if (!table || !textInput) return;

  textInput.addEventListener('input', async () => {
    const text = textInput.value;
    if (!text) { 
      table.innerHTML = '<tr><td colspan="3" style="padding:16px 14px; color:var(--text-secondary);">Start typing to compute.</td></tr>';
      return; 
    }

    const algorithms = [
      { label:'SHA-256', algo:'SHA-256' },
      { label:'SHA-512', algo:'SHA-512' },
      { label:'SHA-1',   algo:'SHA-1'   },
    ];

    const rows = await Promise.all(algorithms.map(async ({ label, algo }) => {
      const hash = await hashText(text, algo);
      return { label, hash };
    }));

    // MD5 (not in SubtleCrypto, use a simple JS implementation)
    const md5Hash = md5(text);
    rows.push({ label:'MD5', hash: md5Hash });

    table.innerHTML = rows.map(({ label, hash }) =>
      `<tr>
        <td><span class="algo-badge">${escapeHTML(label)}</span></td>
        <td style="font-size:0.78rem;">${escapeHTML(hash)}</td>
        <td><button class="copy-btn" data-hash="${escapeHTML(hash)}">📋 Copy</button></td>
       </tr>`
    ).join('');
  });

  table.addEventListener('click', (e) => {
    const btn = e.target.closest('.copy-btn');
    if (btn && btn.dataset.hash) {
      copyToClipboard(btn.dataset.hash, btn);
    }
  });
}

function initHashComparator() {
  const compareBtn = document.getElementById('hash-compare-btn');
  if (!compareBtn) return;

  compareBtn.addEventListener('click', () => {
    const a = (document.getElementById('hash-compare-a')?.value || '').trim().toLowerCase();
    const b = (document.getElementById('hash-compare-b')?.value || '').trim().toLowerCase();
    const out = document.getElementById('hash-compare-output');
    if (!out) return;

    if (!a || !b) {
      out.textContent = '⚠️ Enter both hashes.';
      out.className = 'output-box error';
      return;
    }
    const match = a === b;
    out.textContent = match
      ? '✅ MATCH — Hashes are identical. Data is the same.'
      : '❌ NO MATCH — Hashes differ. Data has changed.';
    out.className = 'output-box ' + (match ? 'info' : 'error');
  });
}

// ─── Minimal MD5 implementation ──────────────────────────────
function md5(string) {
  function safeAdd(x, y) { const lsw=(x&0xffff)+(y&0xffff); return (((x>>16)+(y>>16)+(lsw>>16))<<16)|(lsw&0xffff); }
  function bitRotate(num, cnt) { return (num<<cnt)|(num>>>(32-cnt)); }
  function md5cmn(q, a, b, x, s, t) { return safeAdd(bitRotate(safeAdd(safeAdd(a,q),safeAdd(x,t)),s),b); }
  function md5ff(a, b, c, d, x, s, t) { return md5cmn((b&c)|((~b)&d),a,b,x,s,t); }
  function md5gg(a, b, c, d, x, s, t) { return md5cmn((b&d)|(c&(~d)),a,b,x,s,t); }
  function md5hh(a, b, c, d, x, s, t) { return md5cmn(b^c^d,a,b,x,s,t); }
  function md5ii(a, b, c, d, x, s, t) { return md5cmn(c^(b|(~d)),a,b,x,s,t); }

  const utf8 = unescape(encodeURIComponent(string));
  const msg  = [];
  for (let i=0; i < utf8.length; i++) msg.push(utf8.charCodeAt(i));

  msg.push(0x80);
  while (msg.length % 64 !== 56) msg.push(0);

  const bitLen = utf8.length * 8;
  msg.push(bitLen & 0xff, (bitLen>>8)&0xff, (bitLen>>16)&0xff, (bitLen>>24)&0xff, 0,0,0,0);

  let a=1732584193, b=-271733879, c=-1732584194, d=271733878;

  for (let i=0; i < msg.length; i+=64) {
    const [oa,ob,oc,od] = [a,b,c,d];
    const x = [];
    for (let j=0; j<16; j++) {
      x[j] = msg[i+j*4] | (msg[i+j*4+1]<<8) | (msg[i+j*4+2]<<16) | (msg[i+j*4+3]<<24);
    }
    a=md5ff(a,b,c,d,x[0],7,-680876936);   d=md5ff(d,a,b,c,x[1],12,-389564586);
    c=md5ff(c,d,a,b,x[2],17,606105819);   b=md5ff(b,c,d,a,x[3],22,-1044525330);
    a=md5ff(a,b,c,d,x[4],7,-176418897);   d=md5ff(d,a,b,c,x[5],12,1200080426);
    c=md5ff(c,d,a,b,x[6],17,-1473231341); b=md5ff(b,c,d,a,x[7],22,-45705983);
    a=md5ff(a,b,c,d,x[8],7,1770035416);   d=md5ff(d,a,b,c,x[9],12,-1958414417);
    c=md5ff(c,d,a,b,x[10],17,-42063);     b=md5ff(b,c,d,a,x[11],22,-1990404162);
    a=md5ff(a,b,c,d,x[12],7,1804603682);  d=md5ff(d,a,b,c,x[13],12,-40341101);
    c=md5ff(c,d,a,b,x[14],17,-1502002290);b=md5ff(b,c,d,a,x[15],22,1236535329);
    a=md5gg(a,b,c,d,x[1],5,-165796510);   d=md5gg(d,a,b,c,x[6],9,-1069501632);
    c=md5gg(c,d,a,b,x[11],14,643717713);  b=md5gg(b,c,d,a,x[0],20,-373897302);
    a=md5gg(a,b,c,d,x[5],5,-701558691);   d=md5gg(d,a,b,c,x[10],9,38016083);
    c=md5gg(c,d,a,b,x[15],14,-660478335); b=md5gg(b,c,d,a,x[4],20,-405537848);
    a=md5gg(a,b,c,d,x[9],5,568446438);    d=md5gg(d,a,b,c,x[14],9,-1019803690);
    c=md5gg(c,d,a,b,x[3],14,-187363961);  b=md5gg(b,c,d,a,x[8],20,1163531501);
    a=md5gg(a,b,c,d,x[13],5,-1444681467); d=md5gg(d,a,b,c,x[2],9,-51403784);
    c=md5gg(c,d,a,b,x[7],14,1735328473);  b=md5gg(b,c,d,a,x[12],20,-1926607734);
    a=md5hh(a,b,c,d,x[5],4,-378558);      d=md5hh(d,a,b,c,x[8],11,-2022574463);
    c=md5hh(c,d,a,b,x[11],16,1839030562); b=md5hh(b,c,d,a,x[14],23,-35309556);
    a=md5hh(a,b,c,d,x[1],4,-1530992060);  d=md5hh(d,a,b,c,x[4],11,1272893353);
    c=md5hh(c,d,a,b,x[7],16,-155497632);  b=md5hh(b,c,d,a,x[10],23,-1094730640);
    a=md5hh(a,b,c,d,x[13],4,681279174);   d=md5hh(d,a,b,c,x[0],11,-358537222);
    c=md5hh(c,d,a,b,x[3],16,-722521979);  b=md5hh(b,c,d,a,x[6],23,76029189);
    a=md5hh(a,b,c,d,x[9],4,-640364487);   d=md5hh(d,a,b,c,x[12],11,-421815835);
    c=md5hh(c,d,a,b,x[15],16,530742520);  b=md5hh(b,c,d,a,x[2],23,-995338651);
    a=md5ii(a,b,c,d,x[0],6,-198630844);   d=md5ii(d,a,b,c,x[7],10,1126891415);
    c=md5ii(c,d,a,b,x[14],15,-1416354905);b=md5ii(b,c,d,a,x[5],21,-57434055);
    a=md5ii(a,b,c,d,x[12],6,1700485571);  d=md5ii(d,a,b,c,x[3],10,-1894986606);
    c=md5ii(c,d,a,b,x[10],15,-1051523);   b=md5ii(b,c,d,a,x[1],21,-2054922799);
    a=md5ii(a,b,c,d,x[8],6,1873313359);   d=md5ii(d,a,b,c,x[15],10,-30611744);
    c=md5ii(c,d,a,b,x[6],15,-1560198380); b=md5ii(b,c,d,a,x[13],21,1309151649);
    a=md5ii(a,b,c,d,x[4],6,-145523070);   d=md5ii(d,a,b,c,x[11],10,-1120210379);
    c=md5ii(c,d,a,b,x[2],15,718787259);   b=md5ii(b,c,d,a,x[9],21,-343485551);
    a=safeAdd(a,oa); b=safeAdd(b,ob); c=safeAdd(c,oc); d=safeAdd(d,od);
  }

  return [a,b,c,d].map(n => {
    let s='';
    for(let j=0;j<4;j++) s+=('0'+((n>>>(j*8))&0xff).toString(16)).slice(-2);
    return s;
  }).join('');
}

// ═══════════════════════════════════════════════════════════════
//  3b. HASH CRACKER
// ═══════════════════════════════════════════════════════════════
const CRACK_WORDLIST = [
  'password','123456','12345678','qwerty','abc123','monkey',
  '1234567','letmein','trustno1','dragon','baseball','iloveyou',
  'master','sunshine','ashley','michael','shadow','123123',
  '654321','superman','qazwsx','football','password1','password123',
  'batman','login','admin','princess','welcome','solo',
  '1q2w3e4r','passw0rd','starwars','1234','12345','123456789',
  '1234567890','000000','111111','121212','666666','696969',
  'hello','charlie','donald','loveme','test','root',
  'toor','pass','guest','access','secret','god',
  'qwerty123','aa123456','abcd1234','p@ssw0rd','P@ssw0rd',
  'summer','winter','spring','autumn','january','february',
  'computer','internet','hacker','cyber','security',
];

function detectHashType(hash) {
  const len = hash.length;
  if (len === 32)  return { algo: 'MD5',    subtle: null };
  if (len === 40)  return { algo: 'SHA-1',  subtle: 'SHA-1' };
  if (len === 64)  return { algo: 'SHA-256',subtle: 'SHA-256' };
  if (len === 128) return { algo: 'SHA-512',subtle: 'SHA-512' };
  return null;
}

function buildCrackCandidates() {
  const candidates = [];
  const years = ['2020','2021','2022','2023','2024','2025'];
  for (const w of CRACK_WORDLIST) {
    candidates.push(w);
    candidates.push(w.toUpperCase());
    candidates.push(w.charAt(0).toUpperCase() + w.slice(1));
    candidates.push(w + '123');
    candidates.push(w + '!');
    candidates.push(w + '1');
    for (const y of years) candidates.push(w + y);
  }
  return candidates;
}

async function hashCandidate(word, algo) {
  if (algo === 'MD5') {
    return md5(word);
  }
  const enc = new TextEncoder();
  const buf = await crypto.subtle.digest(algo, enc.encode(word));
  return Array.from(new Uint8Array(buf)).map(b => b.toString(16).padStart(2,'0')).join('');
}

function initHashCracker() {
  const crackInput = document.getElementById('hash-crack-input');
  const crackBtn   = document.getElementById('hash-crack-btn');
  const crackOutput= document.getElementById('hash-crack-output');
  const typeDisplay= document.getElementById('hash-crack-type-display');
  const detectedEl = document.getElementById('hash-crack-detected');
  const progressEl = document.getElementById('hash-crack-progress');
  const barEl      = document.getElementById('hash-crack-bar');
  const statusEl   = document.getElementById('hash-crack-status');

  if (!crackBtn) return;

  // Auto-detect on input
  crackInput.addEventListener('input', () => {
    const val = crackInput.value.trim();
    if (!val) { typeDisplay.style.display = 'none'; return; }
    const info = detectHashType(val);
    if (info) {
      detectedEl.textContent = `Detected: ${info.algo} (${val.length} chars)`;
      typeDisplay.style.display = 'block';
    } else {
      detectedEl.textContent = `Unknown hash type (${val.length} chars)`;
      typeDisplay.style.display = 'block';
    }
  });

  crackBtn.addEventListener('click', async () => {
    const target = crackInput.value.trim().toLowerCase();
    if (!target) { setOutput(crackOutput, '⚠️ Please paste a hash first.', 'error'); return; }

    const info = detectHashType(target);
    if (!info) {
      setOutput(crackOutput, '❌ Unsupported hash length. Supported: MD5 (32), SHA-1 (40), SHA-256 (64), SHA-512 (128).', 'error');
      return;
    }

    const subtleAlgo = info.subtle || 'MD5';
    const candidates = buildCrackCandidates();
    const total = candidates.length;

    crackBtn.disabled = true;
    crackBtn.textContent = '⏳ Cracking...';
    progressEl.style.display = 'block';
    barEl.style.width = '0%';
    barEl.style.background = 'linear-gradient(90deg, #ff9f4388, #ff9f43)';
    setOutput(crackOutput, `⏳ Attempting dictionary attack on ${info.algo} hash...\nTrying ${total} candidates...`, 'info');

    let found = null;
    const BATCH = 50;

    for (let i = 0; i < total; i += BATCH) {
      const batch = candidates.slice(i, i + BATCH);
      const results = await Promise.all(batch.map(w => hashCandidate(w, subtleAlgo)));

      for (let j = 0; j < results.length; j++) {
        if (results[j] === target) {
          found = batch[j];
          break;
        }
      }
      if (found) break;

      const progress = Math.min(100, Math.round(((i + BATCH) / total) * 100));
      barEl.style.width = progress + '%';
      statusEl.textContent = `Checked ${Math.min(i + BATCH, total)} / ${total} candidates...`;

      // Yield to UI
      if (i % (BATCH * 4) === 0) await new Promise(r => setTimeout(r, 0));
    }

    crackBtn.disabled = false;
    crackBtn.textContent = '🔓 Crack Hash';

    if (found) {
      barEl.style.width = '100%';
      barEl.style.background = 'linear-gradient(90deg, #00ff8888, #00ff88)';
      statusEl.textContent = 'Cracked!';
      setOutput(crackOutput,
        `✅ CRACKED!\n\n` +
        `Algorithm : ${info.algo}\n` +
        `Hash      : ${target}\n` +
        `Plaintext : ${found}`, 'info'
      );
    } else {
      barEl.style.width = '100%';
      barEl.style.background = 'linear-gradient(90deg, #ff475788, #ff4757)';
      statusEl.textContent = 'Not found.';
      setOutput(crackOutput,
        `❌ Hash not cracked.\n\n` +
        `Algorithm : ${info.algo}\n` +
        `Tried     : ${total} candidates\n` +
        `The plaintext was not in the built-in dictionary.`, 'error'
      );
    }
  });
}

// ═══════════════════════════════════════════════════════════════
//  4. NETWORK INFO
// ═══════════════════════════════════════════════════════════════
function initNetworkTool() {
  const resolveBtn = document.getElementById('net-resolve-btn');
  const cidrBtn    = document.getElementById('net-cidr-btn');
  if (!resolveBtn) return;

  resolveBtn.addEventListener('click', async () => {
    const domain  = document.getElementById('net-domain').value.trim();
    const output  = document.getElementById('net-output');
    if (!domain) { setOutput(output, '⚠️ Enter a domain or IP.', 'error'); return; }

    setOutput(output, `⏳ Looking up: ${domain}...`, 'info');

    try {
      // Use public DNS-over-HTTPS (Google)
      const resp = await fetch(`https://dns.google/resolve?name=${encodeURIComponent(domain)}&type=A`);
      const data = await resp.json();
      if (data.Answer && data.Answer.length > 0) {
        const ips  = [...new Set(data.Answer.filter(a=>a.type===1).map(a=>a.data))];
        const ttl  = data.Answer[0].TTL;
        const grid = document.getElementById('net-result-grid');
        grid.innerHTML = [
          netItem('Domain', domain),
          netItem('IP Address(es)', ips.join(', ')),
          netItem('TTL', ttl + ' seconds'),
          netItem('Records Found', data.Answer.length),
          netItem('Status', data.Status === 0 ? '✅ OK' : '⚠️ ' + data.Status),
        ].join('');
        setOutput(output, `✅ Resolved ${domain} → ${ips.join(', ')}`, 'info');
      } else {
        setOutput(output, `❌ No A records found for "${domain}"`, 'error');
        document.getElementById('net-result-grid').innerHTML = '';
      }
    } catch (e) {
      setOutput(output, `❌ Error: ${e.message}`, 'error');
    }
  });

  cidrBtn.addEventListener('click', () => {
    const cidr    = document.getElementById('net-cidr').value.trim();
    const output  = document.getElementById('net-cidr-output');
    if (!cidr) { setOutput(output, '⚠️ Enter a CIDR (e.g. 192.168.1.0/24)', 'error'); return; }

    try {
      const info = calcCIDR(cidr);
      const grid = document.getElementById('net-cidr-grid');
      grid.innerHTML = [
        netItem('Network',     info.network),
        netItem('Broadcast',   info.broadcast),
        netItem('Subnet Mask', info.mask),
        netItem('First Host',  info.firstHost),
        netItem('Last Host',   info.lastHost),
        netItem('Total Hosts', info.hosts.toLocaleString()),
        netItem('Prefix',      '/' + info.prefix),
      ].join('');
      setOutput(output, `✅ CIDR ${cidr} analyzed successfully.`, 'info');
    } catch (e) {
      setOutput(output, `❌ ${e.message}`, 'error');
    }
  });
}

function netItem(label, value) {
  return `<div class="net-result-item">
    <div class="net-result-label">${label}</div>
    <div class="net-result-value">${escapeHTML(String(value))}</div>
  </div>`;
}

function calcCIDR(cidr) {
  const [ip, prefStr] = cidr.split('/');
  const prefix = parseInt(prefStr, 10);
  if (isNaN(prefix) || prefix < 0 || prefix > 32) throw new Error('Prefix must be 0-32');

  const parts = ip.split('.');
  if (parts.length !== 4 || parts.some(p => {
    const num = Number(p.trim());
    return isNaN(num) || num < 0 || num > 255 || !Number.isInteger(num);
  })) throw new Error('Invalid IP address (each octet must be 0–255)');

  const ipInt   = parts.reduce((acc,p) => (acc<<8)|parseInt(p,10), 0) >>> 0;
  const maskInt = prefix === 0 ? 0 : (0xffffffff << (32-prefix)) >>> 0;
  const netInt  = (ipInt & maskInt) >>> 0;
  const bcastInt= (netInt | (~maskInt >>> 0)) >>> 0;

  const toIP = n => [24,16,8,0].map(s=>(n>>>s)&0xff).join('.');
  return {
    network:   toIP(netInt),
    broadcast: toIP(bcastInt),
    mask:      toIP(maskInt),
    firstHost: prefix < 31 ? toIP(netInt+1) : toIP(netInt),
    lastHost:  prefix < 31 ? toIP(bcastInt-1) : toIP(bcastInt),
    hosts:     prefix >= 31 ? 0 : Math.pow(2, 32-prefix)-2,
    prefix,
  };
}

// ═══════════════════════════════════════════════════════════════
//  5. STEGANOGRAPHY
// ═══════════════════════════════════════════════════════════════
const ZERO_BIT   = '\u200B';
const ONE_BIT    = '\u200C';
const SEPARATOR  = '\u200D';

function stegEncode(cover, secret) {
  const bytes = new TextEncoder().encode(secret);
  let binary = '';
  for (let i = 0; i < bytes.length; i++) {
    binary += bytes[i].toString(2).padStart(8, '0');
  }
  let payload  = SEPARATOR;
  for (const bit of binary) payload += bit === '1' ? ONE_BIT : ZERO_BIT;
  payload += SEPARATOR;

  const words = cover.split(' ');
  return words[0] + payload + (words.length > 1 ? ' ' + words.slice(1).join(' ') : '');
}

function stegDecode(stego) {
  const start = stego.indexOf(SEPARATOR);
  const end   = stego.indexOf(SEPARATOR, start + 1);
  if (start === -1 || end === -1 || start === end) return null;
  let binary = '';
  for (const ch of stego.slice(start+1, end)) {
    if (ch === ONE_BIT)  binary += '1';
    else if (ch === ZERO_BIT) binary += '0';
  }
  if (!binary || binary.length % 8 !== 0) return null;
  const bytes = new Uint8Array(binary.length / 8);
  for (let i = 0; i < binary.length; i += 8) {
    bytes[i / 8] = parseInt(binary.slice(i, i + 8), 2);
  }
  try {
    return new TextDecoder().decode(bytes) || null;
  } catch (e) {
    return null;
  }
}

function initStegoTool() {
  const encBtn = document.getElementById('stego-encode-btn');
  const decBtn = document.getElementById('stego-decode-btn');
  if (!encBtn) return;

  encBtn.addEventListener('click', () => {
    const cover  = document.getElementById('stego-cover').value.trim();
    const secret = document.getElementById('stego-secret').value.trim();
    const output = document.getElementById('stego-output');

    if (!cover || !secret) { setOutput(output, '⚠️ Fill in both cover text and secret message.', 'error'); return; }

    // Theatrical Magic Animation
    encBtn.disabled = true;
    encBtn.textContent = '✨ Performing Magic...';
    document.querySelector('.stego-magic-box').classList.add('processing');
    setOutput(output, '⏳ Weaving secret into cover text invisibly...', 'info');

    setTimeout(() => {
      try {
        const stego = stegEncode(cover, secret);
        document.getElementById('stego-result').value = stego;
        setOutput(output,
          `✅ Hidden successfully!\n` +
          `Visible length  : ${cover.length} chars\n` +
          `Actual length   : ${stego.length} chars\n` +
          `Hidden payload  : ${stego.length - cover.length} zero-width chars\n` +
          `Secret chars    : ${secret.length}`, 'info'
        );
      } catch(e) {
        setOutput(output, '❌ Encoding failed: ' + e.message, 'error');
      } finally {
        encBtn.disabled = false;
        encBtn.textContent = '✨ Perform Magic (Hide Message)';
        document.querySelector('.stego-magic-box').classList.remove('processing');
      }
    }, 1500); // 1.5s theatrical delay
  });

  decBtn.addEventListener('click', () => {
    const stego  = document.getElementById('stego-decode-input').value;
    const output = document.getElementById('stego-decode-output');
    if (!stego) { setOutput(output, '⚠️ Paste steganographic text first.', 'error'); return; }

    const secret = stegDecode(stego);
    if (secret) {
      setOutput(output, `🔓 Hidden message found:\n\n"${secret}"`, 'info');
    } else {
      setOutput(output, 'ℹ️ No hidden message detected.', '');
    }
  });

  document.getElementById('stego-copy')?.addEventListener('click', function() {
    const val = document.getElementById('stego-result').value;
    copyToClipboard(val, this);
  });
}

// ═══════════════════════════════════════════════════════════════
//  6. ENCODER / DECODER
// ═══════════════════════════════════════════════════════════════
function initEncoderDecoder() {
  const encodeBtn = document.getElementById('enc-encode-btn');
  const decodeBtn = document.getElementById('enc-decode-btn');
  const output    = document.getElementById('enc-output');
  const copyBtn   = document.getElementById('enc-copy');
  if (!encodeBtn) return;

  function getType() {
    return document.querySelector('input[name="enc-type"]:checked').value;
  }

  encodeBtn.addEventListener('click', () => {
    const input = document.getElementById('enc-input').value;
    if (!input) { setOutput(output, '⚠️ Enter text to encode.', 'error'); return; }

    const type = getType();
    try {
      let result;
      if (type === 'base64') {
        result = btoa(unescape(encodeURIComponent(input)));
      } else {
        result = encodeURIComponent(input);
      }
      setOutput(output, `🔒 ${type === 'base64' ? 'Base64' : 'URL'} Encoded:\n\n${result}`, 'info');
    } catch (e) {
      setOutput(output, `❌ Encoding error: ${e.message}`, 'error');
    }
  });

  decodeBtn.addEventListener('click', () => {
    const input = document.getElementById('enc-input').value;
    if (!input) { setOutput(output, '⚠️ Enter text to decode.', 'error'); return; }

    const type = getType();
    try {
      let result;
      if (type === 'base64') {
        result = decodeURIComponent(escape(atob(input)));
      } else {
        result = decodeURIComponent(input);
      }
      setOutput(output, `🔓 ${type === 'base64' ? 'Base64' : 'URL'} Decoded:\n\n${result}`, 'info');
    } catch (e) {
      setOutput(output, `❌ Decoding error: ${e.message}\n\nMake sure the input is valid ${type === 'base64' ? 'Base64' : 'URL-encoded'} text.`, 'error');
    }
  });

  copyBtn.addEventListener('click', function() {
    const text = output.textContent;
    const lines = text.split('\n');
    // Copy just the result (skip the first two label lines)
    const result = lines.slice(2).join('\n');
    copyToClipboard(result || text, this);
  });
}

// ═══════════════════════════════════════════════════════════════
//  7. DIFF TOOL
// ═══════════════════════════════════════════════════════════════
function initDiffTool() {
  const runBtn = document.getElementById('diff-run-btn');
  const output = document.getElementById('diff-output');
  const stats  = document.getElementById('diff-stats');
  if (!runBtn) return;

  runBtn.addEventListener('click', () => {
    const textA = document.getElementById('diff-input-a').value;
    const textB = document.getElementById('diff-input-b').value;

    if (!textA && !textB) {
      output.style.display = 'none';
      stats.style.display = 'none';
      return;
    }

    const linesA = textA.split('\n');
    const linesB = textB.split('\n');

    // Simple line-by-line diff using LCS
    const diff = computeDiff(linesA, linesB);

    let addCount = 0, removeCount = 0, sameCount = 0;

    output.innerHTML = diff.map(d => {
      let cls, prefix;
      if (d.type === 'add')    { cls = 'add';     prefix = '+ '; addCount++; }
      else if (d.type === 'remove') { cls = 'remove'; prefix = '- '; removeCount++; }
      else                     { cls = 'context'; prefix = '  '; sameCount++; }
      return `<div class="diff-line ${cls}">${escapeHTML(prefix + d.line)}</div>`;
    }).join('');

    output.style.display = 'block';
    stats.style.display = 'flex';

    document.getElementById('diff-add-count').textContent = `+ ${addCount} additions`;
    document.getElementById('diff-remove-count').textContent = `- ${removeCount} deletions`;
    document.getElementById('diff-same-count').textContent = `${sameCount} unchanged`;
  });
}

// ─── LCS-based diff ─────────────────────────────────────────
function computeDiff(linesA, linesB) {
  const m = linesA.length;
  const n = linesB.length;

  // Build LCS table
  const dp = Array.from({length: m + 1}, () => Array(n + 1).fill(0));
  for (let i = 1; i <= m; i++) {
    for (let j = 1; j <= n; j++) {
      if (linesA[i-1] === linesB[j-1]) {
        dp[i][j] = dp[i-1][j-1] + 1;
      } else {
        dp[i][j] = Math.max(dp[i-1][j], dp[i][j-1]);
      }
    }
  }

  // Backtrack to build diff
  const result = [];
  let i = m, j = n;
  while (i > 0 || j > 0) {
    if (i > 0 && j > 0 && linesA[i-1] === linesB[j-1]) {
      result.unshift({ type: 'same', line: linesA[i-1] });
      i--; j--;
    } else if (j > 0 && (i === 0 || dp[i][j-1] >= dp[i-1][j])) {
      result.unshift({ type: 'add', line: linesB[j-1] });
      j--;
    } else {
      result.unshift({ type: 'remove', line: linesA[i-1] });
      i--;
    }
  }

  return result;
}

// ═══════════════════════════════════════════════════════════════
//  1c. PASSWORD BREACH CHECKER (HIBP API via k-Anonymity)
// ═══════════════════════════════════════════════════════════════
function initBreachChecker() {
  const pwdInput = document.getElementById('breach-pwd-input');
  const toggleBtn = document.getElementById('breach-pwd-toggle');
  const checkBtn = document.getElementById('breach-check-btn');
  const outputEl = document.getElementById('breach-output');

  if (!checkBtn || !pwdInput) return;

  toggleBtn.addEventListener('click', () => {
    pwdInput.type = pwdInput.type === 'password' ? 'text' : 'password';
    toggleBtn.textContent = pwdInput.type === 'password' ? '👁️' : '🙈';
  });

  checkBtn.addEventListener('click', async () => {
    const pwd = pwdInput.value;
    if (!pwd) {
      setOutput(outputEl, '⚠️ Enter a password to check.', 'error');
      return;
    }

    checkBtn.disabled = true;
    checkBtn.textContent = '⏳ Checking HIBP Database...';
    setOutput(outputEl, '⏳ Hashing password and querying Have I Been Pwned via k-anonymity (prefix only)...', 'info');

    try {
      // 1. Calculate SHA-1 hash of password
      const msgBuf = new TextEncoder().encode(pwd);
      const hashBuf = await crypto.subtle.digest('SHA-1', msgBuf);
      const fullHash = Array.from(new Uint8Array(hashBuf))
        .map(b => b.toString(16).padStart(2, '0'))
        .join('')
        .toUpperCase();

      const prefix = fullHash.substring(0, 5);
      const suffix = fullHash.substring(5);

      // 2. Fetch k-anonymity range from HIBP
      const resp = await fetch(`https://api.pwnedpasswords.com/range/${prefix}`, {
        headers: { 'Add-Padding': 'true' }
      });

      if (!resp.ok) {
        throw new Error(`HIBP API returned HTTP ${resp.status}`);
      }

      const bodyText = await resp.text();
      let matchCount = 0;

      for (const line of bodyText.split('\n')) {
        const trimmed = line.trim();
        if (!trimmed || !trimmed.includes(':')) continue;
        const [lineSuffix, countStr] = trimmed.split(':');
        if (lineSuffix.trim().toUpperCase() === suffix) {
          matchCount = parseInt(countStr.trim(), 10) || 0;
          break;
        }
      }

      if (matchCount > 0) {
        setOutput(
          outputEl,
          `🚨 ALERT: COMPROMISED PASSWORD!\n\n` +
          `This password has appeared in ${matchCount.toLocaleString()} known data breaches.\n` +
          `SHA-1: ${fullHash}\n` +
          `Prefix Sent: ${prefix}***** (remaining 35 chars matched locally in browser)\n` +
          `Recommendation: Avoid using this password anywhere.`,
          'error'
        );
      } else {
        setOutput(
          outputEl,
          `✅ GOOD NEWS: NOT FOUND IN BREACHES!\n\n` +
          `This password does not appear in known HIBP breach records.\n` +
          `SHA-1: ${fullHash}\n` +
          `Prefix Searched: ${prefix}***** (100% privacy preserved via k-anonymity)`,
          'info'
        );
      }
    } catch (err) {
      setOutput(outputEl, `❌ Error checking breach status: ${err.message}`, 'error');
    } finally {
      checkBtn.disabled = false;
      checkBtn.textContent = '🔍 Check Data Breaches';
    }
  });
}

// ═══════════════════════════════════════════════════════════════
//  4b. TCP PORT SCANNER SIMULATOR
// ═══════════════════════════════════════════════════════════════
const COMMON_PORT_MAP = {
  21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP", 53: "DNS",
  80: "HTTP", 110: "POP3", 135: "MS-RPC", 139: "NetBIOS", 143: "IMAP",
  443: "HTTPS", 445: "SMB", 993: "IMAPS", 995: "POP3S", 1433: "MSSQL",
  1521: "Oracle", 3306: "MySQL", 3389: "RDP", 5432: "PostgreSQL",
  5900: "VNC", 6379: "Redis", 8080: "HTTP-Proxy", 8443: "HTTPS-Alt", 27017: "MongoDB"
};

function initPortScanner() {
  const hostInput = document.getElementById('scanner-host');
  const portsInput = document.getElementById('scanner-ports');
  const scanBtn = document.getElementById('scanner-scan-btn');
  const presetBtn = document.getElementById('scanner-preset-btn');
  const statusEl = document.getElementById('scanner-status');
  const tableEl = document.getElementById('scanner-table');
  const tbodyEl = document.getElementById('scanner-table-body');

  if (!scanBtn) return;

  presetBtn.addEventListener('click', () => {
    portsInput.value = Object.keys(COMMON_PORT_MAP).join(', ');
  });

  scanBtn.addEventListener('click', async () => {
    const host = (hostInput.value || '').trim();
    const portsRaw = (portsInput.value || '').trim();

    if (!host || !portsRaw) {
      setOutput(statusEl, '⚠️ Enter target host and ports to probe.', 'error');
      return;
    }

    const portList = [];
    for (const chunk of portsRaw.split(',')) {
      const part = chunk.trim();
      if (!part) continue;
      if (part.includes('-')) {
        const [startStr, endStr] = part.split('-');
        const start = parseInt(startStr, 10);
        const end = parseInt(endStr, 10);
        if (!isNaN(start) && !isNaN(end)) {
          for (let p = Math.min(start, end); p <= Math.max(start, end) && portList.length < 50; p++) {
            if (p >= 1 && p <= 65535) portList.push(p);
          }
        }
      } else {
        const p = parseInt(part, 10);
        if (!isNaN(p) && p >= 1 && p <= 65535 && portList.length < 50) {
          portList.push(p);
        }
      }
    }

    if (portList.length === 0) {
      setOutput(statusEl, '⚠️ No valid port numbers specified (1–65535).', 'error');
      return;
    }

    scanBtn.disabled = true;
    scanBtn.textContent = '⏳ Probing Ports...';
    tableEl.style.display = 'table';
    tbodyEl.innerHTML = '';
    setOutput(statusEl, `Probing ${portList.length} port(s) on ${host}... (Browser security sandbox limits raw TCP; common web ports tested via HTTP/Fetch)`, 'info');

    let openCount = 0;

    for (const port of portList) {
      const service = COMMON_PORT_MAP[port] || 'Custom / Unassigned';
      let isOpen = false;

      // In browser sandbox, we probe web ports via HTTP timing or image ping
      if ([80, 443, 8080, 8443, 3000, 5000].includes(port) && (host === 'localhost' || host === '127.0.0.1')) {
        try {
          const ctrl = new AbortController();
          const tid = setTimeout(() => ctrl.abort(), 600);
          await fetch(`http://${host}:${port}/`, { mode: 'no-cors', signal: ctrl.signal });
          clearTimeout(tid);
          isOpen = true;
        } catch (e) {
          isOpen = false;
        }
      }

      if (isOpen) openCount++;

      const tr = document.createElement('tr');
      tr.innerHTML = `
        <td style="font-family:var(--font-mono); font-weight:600;">${port}</td>
        <td><span class="${isOpen ? 'port-badge-open' : 'port-badge-closed'}">${isOpen ? 'OPEN' : 'CLOSED / FILTERED'}</span></td>
        <td style="color:var(--text-secondary); font-size:0.85rem;">${escapeHTML(service)}</td>
      `;
      tbodyEl.appendChild(tr);
    }

    scanBtn.disabled = false;
    scanBtn.textContent = '⚡ Probe Ports';
    setOutput(statusEl, `Scan complete: Probed ${portList.length} port(s) on ${host}. (${openCount} open)`, 'info');
  });
}

// ═══════════════════════════════════════════════════════════════
//  5b. IMAGE STEGANOGRAPHY (LSB)
// ═══════════════════════════════════════════════════════════════
function initImageStego() {
  const dropzone = document.getElementById('img-stego-dropzone');
  const fileInput = document.getElementById('img-stego-file');
  const canvas = document.getElementById('img-stego-canvas');
  const previewImg = document.getElementById('img-stego-preview');
  const capacityEl = document.getElementById('img-stego-capacity');
  const secretInput = document.getElementById('img-stego-secret');
  const encodeBtn = document.getElementById('img-stego-encode-btn');
  const outputEl = document.getElementById('img-stego-output');
  const downloadArea = document.getElementById('img-stego-download-area');
  const downloadBtn = document.getElementById('img-stego-download-btn');

  const decodeDropzone = document.getElementById('img-stego-decode-dropzone');
  const decodeFileInput = document.getElementById('img-stego-decode-file');
  const decodeBtn = document.getElementById('img-stego-decode-btn');
  const decodeOutput = document.getElementById('img-stego-decode-output');

  if (!dropzone || !canvas) return;

  let loadedImg = null;
  let decodeImg = null;

  // File picker trigger
  dropzone.addEventListener('click', () => fileInput.click());
  decodeDropzone.addEventListener('click', () => decodeFileInput.click());

  // Drag & drop support
  ['dragenter', 'dragover'].forEach(evt => {
    dropzone.addEventListener(evt, e => { e.preventDefault(); dropzone.style.borderColor = 'var(--accent-cyan)'; });
    decodeDropzone.addEventListener(evt, e => { e.preventDefault(); decodeDropzone.style.borderColor = 'var(--accent-cyan)'; });
  });
  ['dragleave', 'drop'].forEach(evt => {
    dropzone.addEventListener(evt, e => { e.preventDefault(); dropzone.style.borderColor = ''; });
    decodeDropzone.addEventListener(evt, e => { e.preventDefault(); decodeDropzone.style.borderColor = ''; });
  });

  dropzone.addEventListener('drop', e => {
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      handleCoverFile(e.dataTransfer.files[0]);
    }
  });

  fileInput.addEventListener('change', () => {
    if (fileInput.files && fileInput.files[0]) {
      handleCoverFile(fileInput.files[0]);
    }
  });

  function handleCoverFile(file) {
    const reader = new FileReader();
    reader.onload = e => {
      const img = new Image();
      img.onload = () => {
        loadedImg = img;
        canvas.width = img.width;
        canvas.height = img.height;
        const ctx = canvas.getContext('2d');
        ctx.drawImage(img, 0, 0);

        previewImg.src = canvas.toDataURL();
        previewImg.style.display = 'block';

        const totalPixels = img.width * img.height;
        const usableBytes = Math.max(0, Math.floor((totalPixels * 3 - 32) / 8));
        capacityEl.textContent = `Dimensions: ${img.width}x${img.height} px | Max Secret Capacity: ${usableBytes.toLocaleString()} bytes`;
        setOutput(outputEl, `✅ Image loaded. Ready to embed secret message.`, 'info');
      };
      img.src = e.target.result;
    };
    reader.readAsDataURL(file);
  }

  // Encode Image
  encodeBtn.addEventListener('click', () => {
    if (!loadedImg) {
      setOutput(outputEl, '⚠️ Please load an image first.', 'error');
      return;
    }
    const secret = secretInput.value;
    if (!secret) {
      setOutput(outputEl, '⚠️ Enter a secret message to embed.', 'error');
      return;
    }

    const secretBytes = new TextEncoder().encode(secret);
    const ctx = canvas.getContext('2d');
    const imgData = ctx.getImageData(0, 0, canvas.width, canvas.height);
    const pixels = imgData.data;

    const totalBitsAvail = canvas.width * canvas.height * 3;
    const neededBits = 32 + (secretBytes.length * 8);

    if (neededBits > totalBitsAvail) {
      setOutput(outputEl, `❌ Message too large for image (${secretBytes.length} bytes vs ${Math.floor((totalBitsAvail - 32) / 8)} max).`, 'error');
      return;
    }

    // Build bits array: 32-bit big-endian length + payload bits
    const len = secretBytes.length;
    const bits = [];
    for (let i = 31; i >= 0; i--) {
      bits.push((len >>> i) & 1);
    }
    for (let b = 0; b < secretBytes.length; b++) {
      for (let i = 7; i >= 0; i--) {
        bits.push((secretBytes[b] >>> i) & 1);
      }
    }

    let bitIdx = 0;
    for (let i = 0; i < pixels.length && bitIdx < bits.length; i += 4) {
      for (let c = 0; c < 3 && bitIdx < bits.length; c++) {
        pixels[i + c] = (pixels[i + c] & ~1) | bits[bitIdx++];
      }
    }

    ctx.putImageData(imgData, 0, 0);
    const pngUrl = canvas.toDataURL('image/png');
    previewImg.src = pngUrl;
    downloadBtn.href = pngUrl;
    downloadArea.style.display = 'block';

    setOutput(
      outputEl,
      `🎉 Secret embedded successfully!\n` +
      `Payload: ${secretBytes.length} bytes hidden in LSB channels.\n` +
      `Click the Download button below to save your stego PNG.`,
      'info'
    );
  });

  // Decode Image
  decodeFileInput.addEventListener('change', () => {
    if (decodeFileInput.files && decodeFileInput.files[0]) {
      const reader = new FileReader();
      reader.onload = e => {
        const img = new Image();
        img.onload = () => {
          decodeImg = img;
          setOutput(decodeOutput, `✅ Stego image loaded (${img.width}x${img.height} px). Click "Extract Hidden Message" to reveal payload.`, 'info');
        };
        img.src = e.target.result;
      };
      reader.readAsDataURL(decodeFileInput.files[0]);
    }
  });

  decodeBtn.addEventListener('click', () => {
    if (!decodeImg) {
      setOutput(decodeOutput, '⚠️ Please select a stego image first.', 'error');
      return;
    }

    const testCanvas = document.createElement('canvas');
    testCanvas.width = decodeImg.width;
    testCanvas.height = decodeImg.height;
    const ctx = testCanvas.getContext('2d');
    ctx.drawImage(decodeImg, 0, 0);
    const pixels = ctx.getImageData(0, 0, testCanvas.width, testCanvas.height).data;

    const bits = [];
    for (let i = 0; i < pixels.length && bits.length < 32; i += 4) {
      for (let c = 0; c < 3 && bits.length < 32; c++) {
        bits.push(pixels[i + c] & 1);
      }
    }

    let msgLen = 0;
    for (let i = 0; i < 32; i++) {
      msgLen = (msgLen << 1) | bits[i];
    }

    const maxBytes = Math.floor((decodeImg.width * decodeImg.height * 3 - 32) / 8);
    if (msgLen <= 0 || msgLen > maxBytes) {
      setOutput(decodeOutput, 'ℹ️ No hidden message detected or invalid stego header.', 'error');
      return;
    }

    const totalBitsNeeded = 32 + (msgLen * 8);
    const allBits = [];
    for (let i = 0; i < pixels.length && allBits.length < totalBitsNeeded; i += 4) {
      for (let c = 0; c < 3 && allBits.length < totalBitsNeeded; c++) {
        allBits.push(pixels[i + c] & 1);
      }
    }

    if (allBits.length < totalBitsNeeded) {
      setOutput(decodeOutput, '❌ Image truncated; cannot extract full payload.', 'error');
      return;
    }

    const payloadBytes = new Uint8Array(msgLen);
    for (let b = 0; b < msgLen; b++) {
      let val = 0;
      const offset = 32 + b * 8;
      for (let i = 0; i < 8; i++) {
        val = (val << 1) | allBits[offset + i];
      }
      payloadBytes[b] = val;
    }

    try {
      const decodedText = new TextDecoder().decode(payloadBytes);
      setOutput(decodeOutput, `🔓 Hidden Message Discovered:\n\n"${decodedText}"`, 'info');
    } catch (e) {
      setOutput(decodeOutput, '❌ Could not decode payload as valid UTF-8.', 'error');
    }
  });
}

// ═══════════════════════════════════════════════════════════════
//  5c. 2FA / OTP AUTHENTICATOR (RFC 6238 TOTP)
// ═══════════════════════════════════════════════════════════════
const BASE32_ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567";

function generateBase32Secret(len = 32) {
  const arr = new Uint8Array(len);
  crypto.getRandomValues(arr);
  let res = '';
  for (let i = 0; i < len; i++) {
    res += BASE32_ALPHABET[arr[i] % BASE32_ALPHABET.length];
  }
  return res;
}

function base32ToBytes(base32Str) {
  const clean = base32Str.replace(/[^A-Z2-7]/gi, '').toUpperCase();
  let bits = '';
  for (let i = 0; i < clean.length; i++) {
    const val = BASE32_ALPHABET.indexOf(clean[i]);
    if (val === -1) continue;
    bits += val.toString(2).padStart(5, '0');
  }
  const bytes = [];
  for (let i = 0; i + 8 <= bits.length; i += 8) {
    bytes.push(parseInt(bits.substring(i, i + 8), 2));
  }
  return new Uint8Array(bytes);
}

async function computeTOTP(base32Secret, timeSec = Math.floor(Date.now() / 1000), timeStep = 30) {
  const counter = Math.floor(timeSec / timeStep);
  const keyBytes = base32ToBytes(base32Secret);
  if (keyBytes.length === 0) return '000000';

  const cryptoKey = await crypto.subtle.importKey(
    'raw',
    keyBytes,
    { name: 'HMAC', hash: { name: 'SHA-1' } },
    false,
    ['sign']
  );

  const counterBuf = new ArrayBuffer(8);
  const view = new DataView(counterBuf);
  view.setUint32(0, Math.floor(counter / 0x100000000), false);
  view.setUint32(4, counter >>> 0, false);

  const signature = await crypto.subtle.sign('HMAC', cryptoKey, counterBuf);
  const hmacBytes = new Uint8Array(signature);

  const offset = hmacBytes[hmacBytes.length - 1] & 0x0f;
  const codeInt =
    ((hmacBytes[offset] & 0x7f) << 24) |
    ((hmacBytes[offset + 1] & 0xff) << 16) |
    ((hmacBytes[offset + 2] & 0xff) << 8) |
    (hmacBytes[offset + 3] & 0xff);

  return (codeInt % 1000000).toString().padStart(6, '0');
}

function initOTP() {
  const codeEl = document.getElementById('otp-code-val');
  const timerBar = document.getElementById('otp-timer-bar');
  const secondsEl = document.getElementById('otp-seconds-val');
  const secretInput = document.getElementById('otp-secret-input');
  const uriInput = document.getElementById('otp-uri-input');
  const copyBtn = document.getElementById('otp-copy-btn');
  const newSecretBtn = document.getElementById('otp-new-secret-btn');
  const verifyTokenInput = document.getElementById('otp-verify-token');
  const verifyBtn = document.getElementById('otp-verify-btn');
  const verifyOutput = document.getElementById('otp-verify-output');

  if (!codeEl || !secretInput) return;

  let currentSecret = generateBase32Secret(32);
  secretInput.value = currentSecret;

  function updateURI() {
    const s = secretInput.value.trim().toUpperCase();
    const uri = `otpauth://totp/CipherShield:user@ciphershield?secret=${s}&issuer=CipherShield&algorithm=SHA1&digits=6&period=30`;
    uriInput.value = uri;
  }
  updateURI();

  async function tick() {
    const now = Math.floor(Date.now() / 1000);
    const rem = 30 - (now % 30);
    secondsEl.textContent = `${rem}s`;
    timerBar.style.width = `${(rem / 30) * 100}%`;
    timerBar.style.background = rem <= 5 ? 'var(--accent-red)' : 'var(--accent-cyan)';

    const secret = secretInput.value.trim();
    if (secret) {
      const code = await computeTOTP(secret, now);
      codeEl.textContent = code;
    }
  }

  tick();
  setInterval(tick, 1000);

  secretInput.addEventListener('input', () => {
    updateURI();
    tick();
  });

  newSecretBtn.addEventListener('click', () => {
    currentSecret = generateBase32Secret(32);
    secretInput.value = currentSecret;
    updateURI();
    tick();
  });

  copyBtn.addEventListener('click', function () {
    copyToClipboard(codeEl.textContent, this);
  });

  verifyBtn.addEventListener('click', async () => {
    const token = (verifyTokenInput.value || '').trim();
    const secret = secretInput.value.trim();
    if (!token || token.length !== 6) {
      setOutput(verifyOutput, '⚠️ Enter a 6-digit verification code.', 'error');
      return;
    }

    const now = Math.floor(Date.now() / 1000);
    let isValid = false;
    // Check window: -1, 0, +1
    for (const drift of [-30, 0, 30]) {
      const expected = await computeTOTP(secret, now + drift);
      if (expected === token) {
        isValid = true;
        break;
      }
    }

    if (isValid) {
      setOutput(verifyOutput, `✅ VALID TOKEN! Authentication successful for code ${token}.`, 'info');
    } else {
      setOutput(verifyOutput, `❌ INVALID TOKEN: Code ${token} does not match current window for this secret.`, 'error');
    }
  });
}

// ═══════════════════════════════════════════════════════════════
//  5d. BLOCKCHAIN & PROOF-OF-WORK DEMO
// ═══════════════════════════════════════════════════════════════
async function sha256Text(str) {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(str));
  return Array.from(new Uint8Array(buf)).map(b => b.toString(16).padStart(2, '0')).join('');
}

function initBlockchain() {
  const gridEl = document.getElementById('blockchain-grid');
  const mineBtn = document.getElementById('bc-mine-btn');
  const validateBtn = document.getElementById('bc-validate-btn');
  const tamperBtn = document.getElementById('bc-tamper-btn');
  const resetBtn = document.getElementById('bc-reset-btn');
  const statusOutput = document.getElementById('bc-status-output');
  const dataInput = document.getElementById('bc-data-input');
  const diffSelect = document.getElementById('bc-difficulty');

  if (!gridEl) return;

  let chain = [];

  async function calcBlockHash(block) {
    const payload = JSON.stringify({
      index: block.index,
      timestamp: block.timestamp,
      data: block.data,
      previous_hash: block.previous_hash,
      nonce: block.nonce,
    });
    return await sha256Text(payload);
  }

  async function initChain() {
    const diff = parseInt(diffSelect.value, 10) || 2;
    const genesis = {
      index: 0,
      timestamp: 1700000000,
      data: "Genesis Block — CipherShield Secure Ledger",
      previous_hash: "0".repeat(64),
      nonce: 0,
      hash: ""
    };
    // Mine genesis
    const target = "0".repeat(diff);
    while (true) {
      const h = await calcBlockHash(genesis);
      if (h.startsWith(target)) {
        genesis.hash = h;
        break;
      }
      genesis.nonce++;
    }

    chain = [genesis];

    // Add 2 initial audit blocks
    await addBlockToChain("Audit: Firewall port 443 rule active");
    await addBlockToChain("Auth: Admin access approved via 2FA token");
    render();
  }

  async function addBlockToChain(data) {
    const diff = parseInt(diffSelect.value, 10) || 2;
    const prev = chain[chain.length - 1];
    const newBlock = {
      index: chain.length,
      timestamp: Math.floor(Date.now() / 1000),
      data: data,
      previous_hash: prev.hash,
      nonce: 0,
      hash: ""
    };

    const target = "0".repeat(diff);
    while (true) {
      const h = await calcBlockHash(newBlock);
      if (h.startsWith(target)) {
        newBlock.hash = h;
        break;
      }
      newBlock.nonce++;
    }
    chain.push(newBlock);
  }

  async function validateChain() {
    const diff = parseInt(diffSelect.value, 10) || 2;
    const target = "0".repeat(diff);

    for (let i = 0; i < chain.length; i++) {
      const b = chain[i];
      const recalculated = await calcBlockHash(b);
      if (recalculated !== b.hash) {
        return { valid: false, message: `Block #${b.index} data has been corrupted/tampered with!`, badIdx: i };
      }
      if (!b.hash.startsWith(target)) {
        return { valid: false, message: `Block #${b.index} does not satisfy Proof-of-Work difficulty!`, badIdx: i };
      }
      if (i > 0 && b.previous_hash !== chain[i - 1].hash) {
        return { valid: false, message: `Block #${b.index} previous_hash link broken!`, badIdx: i };
      }
    }
    return { valid: true, message: `Blockchain verified! All ${chain.length} blocks are cryptographically intact.` };
  }

  async function render(badIndex = null) {
    gridEl.innerHTML = '';
    // Display in normal order
    for (let i = 0; i < chain.length; i++) {
      const b = chain[i];
      const isBad = (badIndex !== null && i >= badIndex);

      const card = document.createElement('div');
      card.className = `block-card ${isBad ? 'invalid' : 'valid'}`;
      card.innerHTML = `
        <div class="block-header">
          <span class="block-badge">Block #${b.index}</span>
          <span style="font-size:0.75rem; color:var(--text-secondary);">Nonce: <b>${b.nonce.toLocaleString()}</b></span>
        </div>
        <div class="block-fields">
          <div class="block-field">
            <span class="block-field-label">Data / Payload</span>
            <span style="color:var(--text-primary); font-weight:500;">${escapeHTML(b.data)}</span>
          </div>
          <div class="block-field">
            <span class="block-field-label">Previous Hash</span>
            <span style="color:var(--text-secondary); font-size:0.75rem;">${escapeHTML(b.previous_hash)}</span>
          </div>
          <div class="block-field">
            <span class="block-field-label">Current Block Hash</span>
            <span style="color:${isBad ? 'var(--accent-red)' : 'var(--accent-green)'}; font-size:0.75rem; font-weight:700;">${escapeHTML(b.hash)}</span>
          </div>
        </div>
      `;
      gridEl.appendChild(card);

      if (i < chain.length - 1) {
        const conn = document.createElement('div');
        conn.className = 'chain-connector';
        conn.textContent = '⛓️ ⬇️';
        gridEl.appendChild(conn);
      }
    }
  }

  mineBtn.addEventListener('click', async () => {
    const text = (dataInput.value || '').trim();
    if (!text) {
      setOutput(statusOutput, '⚠️ Enter block data to mine.', 'error');
      return;
    }
    mineBtn.disabled = true;
    mineBtn.textContent = '⛏️ Mining Nonce...';
    setOutput(statusOutput, '⛏️ Mining block: searching for SHA-256 hash matching target difficulty...', 'info');

    setTimeout(async () => {
      await addBlockToChain(text);
      dataInput.value = '';
      mineBtn.disabled = false;
      mineBtn.textContent = '⛏️ Mine Block';
      setOutput(statusOutput, `🎉 Block #${chain.length - 1} mined successfully! Added to cryptographic ledger.`, 'info');
      render();
    }, 100);
  });

  validateBtn.addEventListener('click', async () => {
    const res = await validateChain();
    if (res.valid) {
      setOutput(statusOutput, `✅ ${res.message}`, 'info');
      render(null);
    } else {
      setOutput(statusOutput, `🚨 TAMPER DETECTED: ${res.message}`, 'error');
      render(res.badIdx);
    }
  });

  tamperBtn.addEventListener('click', async () => {
    if (chain.length < 2) return;
    chain[1].data = "FRAUDULENT TRANSACTION: Transfer $1,000,000 to Attacker";
    setOutput(statusOutput, `⚠️ Block #1 payload secretly modified to fraudulent data! Click "Validate Blockchain" to see cryptographic detection in action.`, 'error');
    render(1);
  });

  resetBtn.addEventListener('click', async () => {
    await initChain();
    setOutput(statusOutput, '🔄 Blockchain reset to clean genesis state.', 'info');
  });

  diffSelect.addEventListener('change', async () => {
    await initChain();
    setOutput(statusOutput, `Mining difficulty updated to ${diffSelect.value} leading zeros.`, 'info');
  });

  initChain();
}

// ─── Shared helper ───────────────────────────────────────────
function setOutput(el, text, type='') {
  el.textContent = text;
  el.className   = 'output-box' + (type ? ' ' + type : '');
}

// ─── Boot ────────────────────────────────────────────────────
document.addEventListener('DOMContentLoaded', () => {
  initTabs();
  initPasswordChecker();
  initPasswordGenerator();
  initBreachChecker();
  initCipherTool();
  initHashGenerator();
  initHashComparator();
  initHashCracker();
  initNetworkTool();
  initPortScanner();
  initStegoTool();
  initImageStego();
  initOTP();
  initBlockchain();
  initEncoderDecoder();
  initDiffTool();
});
