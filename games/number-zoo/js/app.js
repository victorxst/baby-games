/* =====================================================================
   数字动物乐园 · 主逻辑
   - 只有两个玩法：数字乐园 / 数字泡泡
   - 没有答题、计分、倒计时、失败惩罚、登录
   - 中英文语音全局切换，声音开关，localStorage 保存偏好
   ===================================================================== */
(function () {
  const DATA = window.NUMBER_DATA;
  const I18N = window.NUMBER_I18N;
  const Audio = window.ZooAudio;
  const Anim = window.ZooAnim;
  const $ = id => document.getElementById(id);

  const KEY_LANG = 'number_zoo_lang';
  const KEY_MUTE = 'number_zoo_muted';
  const KEY_FAV = 'number_zoo_fav';

  const homeView = $('homeView');
  const playView = $('playView');
  const homeAnimals = $('homeAnimals');
  const playBtn = $('playBtn');
  const leftBtn = $('leftBtn');
  const langBtn = $('langBtn');
  const soundBtn = $('soundBtn');
  const modeSwitch = $('modeSwitch');
  const modeZooBtn = $('modeZooBtn');
  const modeBubbleBtn = $('modeBubbleBtn');
  const showStage = $('showStage');
  const showIdle = $('showIdle');
  const showNumber = $('showNumber');
  const showItems = $('showItems');
  const numberGrid = $('numberGrid');
  const bubbleField = $('bubbleField');
  const zooArea = $('zooArea');
  const bubbleArea = $('bubbleArea');
  const fxLayer = $('fxLayer');

  let lang = loadLang();
  let muted = loadMute();
  let favorites = loadFav();
  let view = 'home';
  let mode = 'zoo';
  let praiseIdx = 0;
  let showTimer = null;
  let bubbles = [];

  /* ---------------- 本地设置 ---------------- */
  function loadLang() {
    try { return localStorage.getItem(KEY_LANG) === 'en' ? 'en' : 'zh'; } catch (e) { return 'zh'; }
  }
  function saveLang(v) { try { localStorage.setItem(KEY_LANG, v); } catch (e) {} }
  function loadMute() {
    try { return localStorage.getItem(KEY_MUTE) === '1'; } catch (e) { return false; }
  }
  function saveMute(v) { try { localStorage.setItem(KEY_MUTE, v ? '1' : '0'); } catch (e) {} }
  function loadFav() {
    try {
      const arr = JSON.parse(localStorage.getItem(KEY_FAV) || '[]');
      return Array.isArray(arr) ? arr.filter(n => Number.isInteger(n) && n >= 0 && n <= 9).slice(0, 6) : [];
    } catch (e) { return []; }
  }
  function saveFav() { try { localStorage.setItem(KEY_FAV, JSON.stringify(favorites)); } catch (e) {} }
  function rememberFav(n) {
    favorites = [n].concat(favorites.filter(x => x !== n)).slice(0, 4);
    saveFav();
  }

  /* ---------------- 文案与语音片段 ---------------- */
  function voice(langCode, file, text = '', silent = false) {
    return { kind: 'voice', lang: langCode, file, text, silent };
  }
  function fx(name, volume = 0.65) {
    return { kind: 'effect', name, volume };
  }
  function speakHello() {
    const t = I18N[lang];
    Audio.playSequence([voice(lang, 'hello', t.hello, true)]);
  }
  function speakHint() {
    const t = I18N[lang];
    const file = mode === 'zoo' ? t.tapNumber : t.tapBubble;
    Audio.playSequence([fx('pop', 0.5), voice(lang, file, file, true)]);
  }
  function praiseFile() {
    const list = I18N[lang].praise;
    const f = list[praiseIdx % list.length];
    praiseIdx++;
    return f;
  }

  /* ---------------- UI 文案同步 ---------------- */
  function applyLangUI() {
    document.body.classList.toggle('lang-en', lang === 'en');
    document.documentElement.lang = lang === 'en' ? 'en' : 'zh-CN';
    document.querySelectorAll('[data-i18n]').forEach(el => {
      el.textContent = I18N[lang][el.dataset.i18n] || el.textContent;
    });
    leftBtn.setAttribute('aria-label', view === 'home' ? I18N[lang].leftHub : I18N[lang].backHome);
    soundBtn.setAttribute('aria-label', muted ? I18N[lang].soundOn : I18N[lang].soundOff);
    syncNumberAria();
  }
  function syncSoundUI() {
    const off = muted;
    soundBtn.classList.toggle('off', off);
    soundBtn.setAttribute('aria-pressed', String(!off));
    soundBtn.setAttribute('aria-label', off ? I18N[lang].soundOn : I18N[lang].soundOff);
    soundBtn.querySelector('.sound-wave').style.display = off ? 'none' : '';
    soundBtn.querySelector('.sound-off').style.display = off ? '' : 'none';
  }
  function syncNumberAria() {
    const t = I18N[lang];
    numberGrid.querySelectorAll('.num-tile').forEach(el => {
      el.setAttribute('aria-label', t.tapNumAria(Number(el.dataset.n)));
    });
    bubbleField.querySelectorAll('.bubble').forEach(el => {
      el.setAttribute('aria-label', t.tapBubbleAria(Number(el.dataset.n)));
    });
  }

  /* ---------------- 首页小动物 ---------------- */
  function buildHomeAnimals() {
    const names = ['cat', 'bear', 'bunny', 'panda'];
    homeAnimals.innerHTML = '';
    names.forEach(name => {
      const el = document.createElement('div');
      el.className = 'home-animal';
      el.innerHTML = `<img src="assets/images/animals/${name}.svg" alt="" draggable="false">`;
      el.addEventListener('click', e => {
        Audio.unlock();
        Anim.restart(el, 'tap', 660);
        Anim.burst(fxLayer, e.clientX, e.clientY, 7, 'star');
        speakHello();
      });
      homeAnimals.appendChild(el);
    });
  }

  /* ---------------- 数字乐园：10 个大数字按钮 ---------------- */
  function buildGrid() {
    numberGrid.innerHTML = '';
    DATA.forEach(item => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'num-tile';
      btn.dataset.n = String(item.n);
      btn.style.setProperty('--tile-soft', item.soft);
      btn.style.setProperty('--tile-accent', item.c2);
      btn.innerHTML = `
        <span class="tile-num">${Anim.buildNumberCharacter(item, 'tile')}</span>
        <img class="tile-icon" src="assets/images/objects/${item.object}.svg" alt="" draggable="false">
      `;
      btn.addEventListener('click', e => {
        Audio.unlock();
        const rect = btn.getBoundingClientRect();
        Anim.restart(btn, 'tap', 660);
        Anim.burst(fxLayer, e.clientX || rect.left + rect.width / 2, e.clientY || rect.top + rect.height / 2, 8, 'star');
        onNumberTap(item.n, 'zoo');
      });
      numberGrid.appendChild(btn);
    });
    showIdle.innerHTML = [1, 2, 3].map(n =>
      `<div class="idle-num">${Anim.buildNumberCharacter(DATA[n], 'idle')}</div>`
    ).join('');
  }

  /* ---------------- 中央惊喜展示区 ---------------- */
  function hideShow() {
    if (showTimer) { clearTimeout(showTimer); showTimer = null; }
    showStage.classList.remove('active');
  }
  function renderShow(n) {
    const item = DATA[n];
    showNumber.innerHTML = Anim.buildNumberCharacter(item, 'show');
    Anim.restart(showNumber, 'pop', 720);

    showItems.className = 'show-items' + (n === 0 ? ' single' : n >= 7 ? ' many' : '');
    showItems.innerHTML = '';
    // 0 也要有明确的视觉表达：一只空空的盘子
    const count = Math.max(1, n);
    for (let i = 0; i < count; i++) {
      const wrap = document.createElement('div');
      wrap.className = 'show-item';
      wrap.style.setProperty('--delay', (0.05 + Math.min(i, 9) * 0.055) + 's');
      const img = document.createElement('img');
      img.src = 'assets/images/objects/' + item.object + '.svg';
      img.alt = '';
      img.draggable = false;
      wrap.appendChild(img);
      showItems.appendChild(wrap);
    }
    // 动画落定后轻轻摇摆，0 的空盘子也轻轻晃动
    setTimeout(() => {
      if (showNumber.querySelector('.num-svg') && showNumber.dataset.n === String(n)) {
        showItems.querySelectorAll('.show-item').forEach((el, i) => {
          el.classList.add('wiggle');
          el.style.setProperty('--delay', (0.7 + i * 0.07) + 's');
        });
      }
    }, 760);
    showNumber.dataset.n = String(n);
    showStage.classList.add('active');
    if (showTimer) clearTimeout(showTimer);
    showTimer = setTimeout(() => showStage.classList.remove('active'), 5200);
  }

  /** 核心反馈：点击数字 -> 立即动画 -> 顺序播报（音效与语音不重叠） */
  function onNumberTap(n, source) {
    const item = DATA[n];
    const t = I18N[lang];
    rememberFav(n);
    renderShow(n);

    const praise = praiseFile();
    const seq = [
      fx(source === 'bubble' ? 'pop' : 'jump', 0.58),
      voice(lang, 'd' + n, String(n)),
      { kind: 'gap', ms: 110 },
      fx(item.fx, 0.52),
      voice(lang, 'p' + n, 'p' + n),
      { kind: 'gap', ms: 100 },
      voice(lang, praise, praise, true)
    ];
    Audio.playSequence(seq);
  }

  /* ---------------- 数字泡泡 ---------------- */
  const SLOTS_LANDSCAPE = [
    [14, 26], [38, 20], [62, 22], [86, 26],
    [16, 74], [40, 78], [64, 74], [86, 72]
  ];
  const SLOTS_PORTRAIT = [
    [28, 14], [72, 18], [28, 37], [72, 41],
    [28, 60], [72, 64], [28, 83], [70, 83]
  ];
  function slots() {
    return window.innerWidth >= window.innerHeight ? SLOTS_LANDSCAPE : SLOTS_PORTRAIT;
  }
  function pickBubbleNumber(exclude) {
    let n;
    for (let i = 0; i < 12; i++) {
      if (favorites.length && Math.random() < 0.42) {
        n = favorites[Math.floor(Math.random() * favorites.length)];
      } else {
        n = Math.floor(Math.random() * 10);
      }
      if (n !== exclude) break;
    }
    return n === exclude ? (n + 1 + Math.floor(Math.random() * 9)) % 10 : n;
  }
  function createBubble(slotIndex, num, appear) {
    const item = DATA[num];
    const s = slots()[slotIndex];
    const el = document.createElement('button');
    el.type = 'button';
    el.className = 'bubble' + (appear ? ' appear' : '');
    el.style.left = (s[0] + (Math.random() - 0.5) * 4) + '%';
    el.style.top = (s[1] + (Math.random() - 0.5) * 4) + '%';
    el.style.setProperty('--b1', item.bubble[0]);
    el.style.setProperty('--b2', item.bubble[1]);
    el.style.setProperty('--b3', item.bubble[2]);
    el.style.setProperty('--dur', (2.6 + Math.random() * 1.4).toFixed(2) + 's');
    el.style.setProperty('--delay', (-Math.random() * 2).toFixed(2) + 's');
    el.dataset.n = String(num);
    el.dataset.slot = String(slotIndex);
    el.textContent = String(num);
    el.setAttribute('aria-label', I18N[lang].tapBubbleAria(num));
    el.addEventListener('click', e => {
      if (el.classList.contains('pop')) return;
      Audio.unlock();
      const rect = el.getBoundingClientRect();
      const cx = e.clientX || rect.left + rect.width / 2;
      const cy = e.clientY || rect.top + rect.height / 2;
      el.classList.remove('appear');
      el.classList.add('pop');
      Anim.burst(fxLayer, cx, cy, 10, 'bubble');
      onNumberTap(num, 'bubble');
      setTimeout(() => {
        el.remove();
        if (mode === 'bubbles') {
          createBubble(slotIndex, pickBubbleNumber(num), true);
        }
      }, 1050);
    });
    bubbleField.appendChild(el);
    return el;
  }
  function buildBubbles() {
    bubbleField.innerHTML = '';
    bubbles = [];
    const initNums = [0, 1, 2, 3, 4, 5, 6, 7];
    for (let i = 0; i < 8; i++) {
      bubbles.push(createBubble(i, initNums[i], false));
    }
  }
  function relayoutBubbles() {
    const s = slots();
    bubbleField.querySelectorAll('.bubble').forEach(el => {
      const p = s[Number(el.dataset.slot)];
      if (!p) return;
      el.style.left = p[0] + '%';
      el.style.top = p[1] + '%';
    });
  }

  /* ---------------- 页面与玩法切换 ---------------- */
  function showView(v) {
    view = v;
    homeView.classList.toggle('active', v === 'home');
    playView.classList.toggle('active', v === 'play');
    document.body.classList.toggle('on-home', v === 'home');
    leftBtn.setAttribute('aria-label', v === 'home' ? I18N[lang].leftHub : I18N[lang].backHome);
    Audio.cancel();
    hideShow();
  }
  function setMode(m, silent) {
    mode = m;
    modeZooBtn.classList.toggle('active', m === 'zoo');
    modeBubbleBtn.classList.toggle('active', m === 'bubbles');
    modeZooBtn.setAttribute('aria-pressed', String(m === 'zoo'));
    modeBubbleBtn.setAttribute('aria-pressed', String(m === 'bubbles'));
    zooArea.classList.toggle('active', m === 'zoo');
    bubbleArea.classList.toggle('active', m === 'bubbles');
    hideShow();
    if (!silent) {
      Audio.playSequence([fx('slide', 0.55), voice(lang, m === 'zoo' ? I18N[lang].tapNumber : I18N[lang].tapBubble, '', true)]);
    }
  }
  function enterPlay() {
    Audio.unlock();
    showView('play');
    setMode('zoo', true);
    Audio.playSequence([fx('cheer', 0.5), voice(lang, I18N[lang].tapNumber, '', true)]);
  }

  /* ---------------- 事件绑定 ---------------- */
  playBtn.addEventListener('click', enterPlay);

  leftBtn.addEventListener('click', () => {
    Audio.unlock();
    if (view === 'home') {
      Audio.playEffectAlone('pop', 0.5);
      location.href = '../../index.html';
    } else {
      Audio.playEffectAlone('pop', 0.55);
      showView('home');
      speakHello();
    }
  });

  langBtn.addEventListener('click', () => {
    Audio.unlock();
    lang = lang === 'zh' ? 'en' : 'zh';
    saveLang(lang);
    applyLangUI();
    if (view === 'home') speakHello();
    else speakHint();
  });

  soundBtn.addEventListener('click', () => {
    Audio.unlock();
    muted = !muted;
    Audio.setMuted(muted);
    saveMute(muted);
    syncSoundUI();
    if (!muted) Audio.playEffect('pop', 0.6);
  });

  modeZooBtn.addEventListener('click', () => { Audio.unlock(); setMode('zoo'); });
  modeBubbleBtn.addEventListener('click', () => { Audio.unlock(); setMode('bubbles'); });

  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && view === 'play') {
      Audio.playEffectAlone('pop', 0.5);
      showView('home');
    }
  });

  let resizeTimer = null;
  window.addEventListener('resize', () => {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(relayoutBubbles, 120);
  });

  /* 首次用户手势时尝试主动打招呼（若浏览器此前已允许自动播放则不重复） */
  let greeted = false;
  document.addEventListener('pointerdown', () => {
    Audio.unlock();
    if (greeted) return;
    greeted = true;
    if (view === 'home') setTimeout(() => { if (view === 'home') speakHello(); }, 220);
  }, { once: true });

  /* ---------------- 初始化 ---------------- */
  document.body.classList.add('on-home');
  Audio.setMuted(muted);
  syncSoundUI();
  applyLangUI();
  buildHomeAnimals();
  buildGrid();
  buildBubbles();
  // 预加载当前语言的 0~9 发音，减少首次点击延迟
  for (let i = 0; i < 10; i++) Audio.preload(lang, 'd' + i);
  // 若平板允许自动播放，动物会主动打招呼；被浏览器拦截则静默等待首次点击
  Audio.playSequence([voice(lang, 'hello', I18N[lang].hello, true)]);
})();
