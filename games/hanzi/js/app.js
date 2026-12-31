/* =====================================================================
   汉字小乐园 · 主流程与四种游戏场景
   不考试、不扣分、不倒计时、不强制解锁；每次点击都有动画 + 普通话发音。
   ===================================================================== */
(function () {
  const DATA = window.HANZI_DATA;
  const AUDIO = window.HanziAudio;
  const PROG = window.HanziProgress;
  const $ = id => document.getElementById(id);

  const PAGE_SIZE = 6;
  const BUNNY_SRC = 'assets/images/animals/bunny.svg';
  const SCENE_ICON = { discovery: '👀', find: '🔍', magic: '✨', play: '🌈' };
  const SCENE_UI = { discovery: 'scene_discovery', find: 'scene_find', magic: 'scene_magic', play: 'scene_play' };

  let view = 'home';
  let prevView = 'home';
  let homePage = 0;
  let stageId = 1;
  let sceneKey = 'discovery';
  let charIndex = 0;
  let findRound = 0;
  let advanceTimer = null;
  let magicTimer = null;

  /* ---------------- 通用工具 ---------------- */
  function clearTimers() {
    clearTimeout(advanceTimer);
    clearTimeout(magicTimer);
    advanceTimer = null;
    magicTimer = null;
  }

  function currentStage() { return DATA.getStage(stageId); }
  function currentChar(stage = currentStage()) { return stage.chars[charIndex] || stage.chars[0]; }

  function switchView(name) {
    ['homeView', 'stageView', 'gardenView'].forEach(id => {
      $(id).classList.toggle('active', id === name + 'View');
    });
    $('brandChip').innerHTML = name === 'stage'
      ? `<span class="chip-emoji">☀️</span><span>第${stageId}阶段 · ${currentStage().title}</span>`
      : `<span class="chip-emoji">☀️</span><span>汉字小乐园</span>`;
    $('backText').textContent = name === 'home' ? '返回乐园' : name === 'garden' ? '返回' : '主题列表';
    /* 首页已有左上角共用「首页」按钮，避免重复入口 */
    const backBtn = $('backBtn');
    backBtn.style.display = name === 'home' ? 'none' : '';
    backBtn.setAttribute('aria-label', name === 'home' ? '返回首页' : name === 'garden' ? '返回' : '返回主题列表');
    $('gardenBtn').style.display = name === 'garden' ? 'none' : '';
  }

  function applyTheme(stage) {
    const r = document.documentElement.style;
    r.setProperty('--accent', stage.accent);
    r.setProperty('--bg1', stage.bg[0]);
    r.setProperty('--bg2', stage.bg[1]);
    r.setProperty('--ground', stage.ground);
  }

  /** 重播式动画：先摘除旧类，强制回流，再加新类 */
  function runAnim(node, cls) {
    if (!node || !cls) return;
    node.classList.remove(cls, 'tap-pop', 'char-bump', 'bunny-clap', 'target-celebrate', 'magic-char-wobble',
      'anim-shine', 'anim-glow', 'anim-drift', 'anim-fall', 'anim-wave', 'anim-hop', 'anim-wink',
      'anim-sway', 'anim-bloom', 'anim-flutter', 'anim-pop', 'anim-wag', 'anim-swim', 'anim-wiggle',
      'anim-nod', 'anim-rise');
    void node.offsetWidth;
    node.classList.add(cls);
    const done = () => { node.classList.remove(cls); node.removeEventListener('animationend', done); };
    node.addEventListener('animationend', done);
  }

  function centerOf(node) {
    const r = node.getBoundingClientRect();
    return { x: r.left + r.width / 2, y: r.top + r.height / 2 };
  }

  function fxBurst(x, y, color = '#FFD35C', count = 9) {
    const layer = $('fxLayer');
    for (let i = 0; i < count; i++) {
      const s = document.createElement('span');
      s.className = 'fx-star';
      const a = (Math.PI * 2 * i) / count + (Math.random() - .5) * .5;
      const dist = 55 + Math.random() * 65;
      s.style.left = (x - 12) + 'px';
      s.style.top = (y - 12) + 'px';
      s.style.setProperty('--dx', Math.cos(a) * dist + 'px');
      s.style.setProperty('--dy', Math.sin(a) * dist + 'px');
      s.style.animationDelay = (i * 0.025) + 's';
      s.innerHTML = `<svg viewBox="0 0 32 32" width="100%" height="100%"><path d="M16 2l3.5 10.5L30 16l-10.5 3.5L16 30l-3.5-10.5L2 16l10.5-3.5Z" fill="${color}"/></svg>`;
      layer.appendChild(s);
      setTimeout(() => s.remove(), 950);
    }
  }

  function fxWord(x, y, word, color = '#FF8A6B') {
    const el = document.createElement('span');
    el.className = 'fx-word';
    el.style.left = x + 'px';
    el.style.top = (y - 24) + 'px';
    el.style.color = color;
    el.textContent = word;
    $('fxLayer').appendChild(el);
    setTimeout(() => el.remove(), 1000);
  }

  /* ---------------- 首页：20 个主题分页 ---------------- */
  function renderHome() {
    const stages = DATA.stages;
    const pages = Math.ceil(stages.length / PAGE_SIZE);
    homePage = Math.max(0, Math.min(homePage, pages - 1));
    const list = stages.slice(homePage * PAGE_SIZE, homePage * PAGE_SIZE + PAGE_SIZE);
    const grid = $('stageGrid');
    grid.innerHTML = '';

    list.forEach(stage => {
      const card = document.createElement('button');
      card.type = 'button';
      card.className = 'stage-card';
      card.style.setProperty('--c1', stage.bg[0]);
      card.style.setProperty('--c2', stage.bg[1]);
      card.style.setProperty('--c-accent', stage.accent);
      const done = PROG.hasStage(stage.id);
      const dots = stage.chars.map(ch => `<i class="${PROG.hasChar(ch.id) ? 'on' : ''}"></i>`).join('');
      card.innerHTML = `
        <span class="stage-num">${String(stage.id).padStart(2, '0')}</span>
        <span class="${done ? 'stage-done' : 'stage-dot'}" aria-hidden="true">${done ? '★' : '●'}</span>
        <div class="stage-art" aria-hidden="true">
          <img class="a0" src="assets/images/objects/${stage.decor[0]}.svg" alt="">
          <img class="a1" src="assets/images/objects/${stage.decor[1]}.svg" alt="">
        </div>
        <div class="stage-info">
          <div class="stage-title">${stage.title}</div>
          <div class="stage-chars">${stage.chars.map(c => c.w).join(' ')}</div>
          <div class="stage-progress">${dots}</div>
        </div>`;
      card.addEventListener('click', () => {
        AUDIO.unlock();
        AUDIO.playEffect('pop');
        openStage(stage.id, 'discovery', 0);
      });
      grid.appendChild(card);
    });

    $('prevPage').classList.toggle('dim', homePage === 0);
    $('nextPage').classList.toggle('dim', homePage >= pages - 1);
    const dots = $('pageDots');
    dots.innerHTML = '';
    for (let p = 0; p < pages; p++) {
      const b = document.createElement('button');
      b.type = 'button';
      b.className = 'page-dot' + (p === homePage ? ' active' : '');
      b.textContent = String(p + 1);
      b.setAttribute('aria-label', '第' + (p + 1) + '页主题');
      b.addEventListener('click', () => {
        homePage = p;
        AUDIO.playEffectAlone('slide');
        renderHome();
      });
      dots.appendChild(b);
    }
  }

  /* ---------------- 阶段页入口 ---------------- */
  function openStage(id, scene, idx) {
    clearTimers();
    stageId = Number(id) || 1;
    const stage = currentStage();
    PROG.touchStage(stageId);
    applyTheme(stage);
    view = 'stage';
    switchView('stage');
    renderSceneTabs();
    const saved = PROG.get();
    const startScene = scene || (saved.lastStage === stageId ? saved.lastScene : 'discovery');
    const startIdx = idx != null
      ? idx
      : (saved.lastStage === stageId ? Math.max(0, saved.lastChar - 1) : 0);
    setScene(startScene, startIdx);
  }

  function renderSceneTabs() {
    const box = $('sceneTabs');
    box.innerHTML = '';
    DATA.scenes.forEach(sc => {
      const b = document.createElement('button');
      b.type = 'button';
      b.className = 'scene-tab' + (sc.key === sceneKey ? ' active' : '');
      b.setAttribute('role', 'tab');
      b.setAttribute('aria-selected', String(sc.key === sceneKey));
      b.innerHTML = `<span class="t-icon">${SCENE_ICON[sc.key]}</span><span>${sc.title}</span>`;
      b.addEventListener('click', () => {
        AUDIO.playEffectAlone('slide');
        setScene(sc.key, charIndex);
      });
      box.appendChild(b);
    });
  }

  function renderFoot(mode) {
    const foot = $('sceneFoot');
    foot.innerHTML = '';
    if (mode === 'play') return;
    const prev = document.createElement('button');
    prev.type = 'button'; prev.className = 'step-btn'; prev.setAttribute('aria-label', '上一个字');
    prev.innerHTML = '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6L10 16l10 10"/></svg>';
    prev.addEventListener('click', () => {
      AUDIO.playEffectAlone('slide');
      setScene(sceneKey, (charIndex + 4) % 5);
    });

    const dots = document.createElement('div');
    dots.className = 'char-dots';
    currentStage().chars.forEach((ch, i) => {
      const d = document.createElement('button');
      d.type = 'button';
      d.className = 'char-dot' + (i === charIndex ? ' active' : '') + (PROG.hasChar(ch.id) ? ' seen' : '');
      d.textContent = ch.w;
      d.setAttribute('aria-label', '看「' + ch.w + '」');
      d.addEventListener('click', () => {
        AUDIO.playEffectAlone('pop');
        setScene(sceneKey, i);
      });
      dots.appendChild(d);
    });

    const next = document.createElement('button');
    next.type = 'button'; next.className = 'step-btn'; next.setAttribute('aria-label', '下一个字');
    next.innerHTML = '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 6l10 10-10 10"/></svg>';
    next.addEventListener('click', () => {
      AUDIO.playEffectAlone('slide');
      setScene(sceneKey, (charIndex + 1) % 5);
    });

    foot.append(prev, dots, next);
  }

  function setScene(key, idx) {
    clearTimers();
    sceneKey = key;
    charIndex = Math.max(0, Math.min(4, Number(idx) || 0));
    PROG.setPosition(stageId, sceneKey, currentChar().id);
    renderSceneTabs();
    renderFoot(key);
    if (key === 'discovery') renderDiscovery(true);
    else if (key === 'find') renderFind();
    else if (key === 'magic') renderMagic();
    else renderPlayground();
  }

  /* ---------------- 场景 1：认识新朋友 ---------------- */
  function renderDiscovery(autoSpeak) {
    const stage = currentStage();
    const ch = currentChar(stage);
    const box = $('sceneStage');
    box.innerHTML = `
      <div class="discovery" style="--char-color:${ch.color}">
        <button class="discovery-char" id="dChar" type="button" aria-label="听「${ch.w}」的发音">${ch.w}</button>
        <button class="discovery-object" id="dObj" type="button" aria-label="点一点${ch.sentence}">
          <img src="${ch.image}" alt="${ch.sentence}">
        </button>
        <div class="discovery-caption">${ch.sentence}！</div>
        <img class="scene-bunny" id="dBunny" src="${BUNNY_SRC}" alt="">
      </div>`;

    const charEl = $('dChar');
    const objBtn = $('dObj');
    const img = objBtn.querySelector('img');

    function tap(e) {
      PROG.touchChar(ch.id);
      const target = e.currentTarget === charEl ? charEl : img;
      const c = centerOf(target);
      runAnim(img, 'anim-' + ch.anim);
      runAnim(charEl, 'char-bump');
      runAnim($('dBunny'), 'bunny-clap');
      fxBurst(c.x, c.y, ch.color, 9);
      fxWord(c.x, c.y, ch.w, ch.color);
      AUDIO.sayChar(ch, 'pop', 80);
    }
    charEl.addEventListener('click', tap);
    objBtn.addEventListener('click', tap);

    if (autoSpeak) {
      setTimeout(() => { if (view === 'stage' && sceneKey === 'discovery') AUDIO.sayChar(ch, null); }, 160);
    }
  }

  /* ---------------- 场景 2：找找小伙伴 ---------------- */
  function renderFind() {
    const stage = currentStage();
    const targetIdx = charIndex;
    const target = stage.chars[targetIdx];
    const others = stage.chars.filter((_, i) => i !== targetIdx);
    const offset = (findRound * 2) % 4;
    const picks = [others[offset], others[(offset + 1) % 4]];
    if (findRound % 2 === 1) picks.reverse();
    const options = [target, ...picks].sort(() => Math.random() - .5);

    const box = $('sceneStage');
    box.innerHTML = `
      <div class="find-scene" style="--char-color:${target.color}">
        <div class="find-head">
          <button class="find-target" id="fTarget" type="button" aria-label="再听一次「${target.w}」">${target.w}</button>
          <span class="find-hint">点一点，找找它</span>
        </div>
        <div class="find-options" id="fOptions"></div>
        <img class="scene-bunny" id="fBunny" src="${BUNNY_SRC}" alt="">
      </div>`;

    const optBox = $('fOptions');
    options.forEach(ch => {
      const idx = stage.chars.indexOf(ch);
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'find-option';
      btn.setAttribute('aria-label', ch.sentence);
      btn.innerHTML = `<img src="${ch.image}" alt="${ch.sentence}">`;
      btn.addEventListener('click', () => {
        clearTimeout(advanceTimer);
        PROG.touchChar(ch.id);
        const img = btn.querySelector('img');
        const c = centerOf(img);
        runAnim(img, 'anim-' + ch.anim);
        fxWord(c.x, c.y, ch.w, ch.color);
        if (idx === targetIdx) {
          runAnim(btn, 'target-celebrate');
          runAnim($('fTarget'), 'char-bump');
          runAnim($('fBunny'), 'bunny-clap');
          fxBurst(c.x, c.y, ch.color, 12);
          AUDIO.sayChar(ch, 'cheer', 60);
          advanceTimer = setTimeout(() => {
            if (view === 'stage' && sceneKey === 'find') {
              findRound++;
              setScene('find', (targetIdx + 1) % 5);
            }
          }, 2300);
        } else {
          fxBurst(c.x, c.y, ch.color, 5);
          AUDIO.sayChar(ch, 'soft', 70);
        }
      });
      optBox.appendChild(btn);
    });

    $('fTarget').addEventListener('click', () => AUDIO.sayChar(target, null));
    setTimeout(() => { if (view === 'stage' && sceneKey === 'find') AUDIO.sayChar(target, null); }, 160);
  }

  /* ---------------- 场景 3：汉字变魔法 ---------------- */
  function renderMagic() {
    const stage = currentStage();
    const ch = currentChar(stage);
    const box = $('sceneStage');
    box.innerHTML = `
      <div class="magic-scene" style="--char-color:${ch.color}">
        <div class="magic-circle" id="mCircle">
          <div class="magic-ring" aria-hidden="true"></div>
          <div class="magic-object" id="mObj"><img src="${ch.image}" alt="${ch.sentence}"></div>
          <button class="magic-char" id="mChar" type="button" aria-label="点一点「${ch.w}」，变出小伙伴">${ch.w}</button>
        </div>
        <div class="magic-caption">点一点「${ch.w}」，看看谁藏在里面</div>
        <img class="scene-bunny" id="mBunny" src="${BUNNY_SRC}" alt="">
      </div>`;

    const charEl = $('mChar');
    const objWrap = $('mObj');
    const objImg = objWrap.querySelector('img');

    function doMagic() {
      PROG.touchChar(ch.id);
      const c = centerOf($('mCircle'));
      runAnim(charEl, 'magic-char-wobble');
      objWrap.classList.remove('show');
      void objWrap.offsetWidth;
      magicTimer = setTimeout(() => {
        if (view !== 'stage' || sceneKey !== 'magic') return;
        objWrap.classList.add('show');
        runAnim(objImg, 'anim-' + ch.anim);
        fxBurst(c.x, c.y, ch.color, 13);
        fxWord(c.x, c.y - 60, ch.w, ch.color);
        runAnim($('mBunny'), 'bunny-clap');
      }, 240);
      AUDIO.sayChar(ch, 'magic', 240);
    }
    charEl.addEventListener('click', doMagic);
    $('mCircle').addEventListener('click', e => { if (e.target !== charEl) doMagic(); });
  }

  /* ---------------- 场景 4：快乐大乐园 ---------------- */
  function renderPlayground() {
    const stage = currentStage();
    const box = $('sceneStage');
    box.innerHTML = '<div class="playground" id="pgRoot"></div>';
    const root = $('pgRoot');
    stage.chars.forEach((ch, i) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'pg-item pos-' + i;
      btn.setAttribute('aria-label', ch.w + '，' + ch.sentence);
      btn.innerHTML = `<img src="${ch.image}" alt="${ch.sentence}"><span class="pg-chip" style="--chip-color:${ch.color}">${ch.w}</span>`;
      btn.addEventListener('click', () => {
        PROG.touchChar(ch.id);
        const img = btn.querySelector('img');
        const c = centerOf(img);
        runAnim(img, 'anim-' + ch.anim);
        runAnim(btn.querySelector('.pg-chip'), 'tap-pop');
        fxBurst(c.x, c.y, ch.color, 8);
        fxWord(c.x, c.y, ch.w, ch.color);
        AUDIO.sayChar(ch, 'jump', 40);
      });
      root.appendChild(btn);
    });
    const bunny = document.createElement('img');
    bunny.className = 'scene-bunny';
    bunny.id = 'pgBunny';
    bunny.src = BUNNY_SRC;
    bunny.alt = '';
    root.appendChild(bunny);
  }

  /* ---------------- 我的乐园：装饰收集 ---------------- */
  function renderGarden() {
    const visited = DATA.stages.filter(s => PROG.hasStage(s.id));
    $('gardenNote').textContent = `已点亮 ${visited.length} / 20 个主题`;
    const box = $('gardenScene');
    const items = visited.map((s, idx) => {
      const cols = window.innerWidth >= window.innerHeight ? 5 : 4;
      const col = idx % cols;
      const row = Math.floor(idx / cols);
      const x = 3 + col * (94 / cols);
      const y = 6 + row * (visited.length > 8 ? 22 : 28);
      return `<button class="garden-item" type="button" data-stage="${s.id}"
        style="left:${x}%;top:${y}%">
        <img src="assets/images/objects/${s.decor[0]}.svg" alt="${s.title}">
        <span>${s.title}</span>
      </button>`;
    }).join('');

    box.innerHTML = `
      <img class="garden-sun" src="assets/images/objects/sun.svg" alt="">
      ${visited.length ? items : '<div class="garden-empty">去主题里玩一玩<br>小乐园就会慢慢热闹起来哦</div>'}
      <img class="garden-bunny" src="${BUNNY_SRC}" alt="">`;

    box.querySelectorAll('.garden-item').forEach(btn => {
      btn.addEventListener('click', () => {
        const s = DATA.getStage(btn.dataset.stage);
        const ch = s.chars[0];
        const c = centerOf(btn);
        runAnim(btn.querySelector('img'), 'anim-' + ch.anim);
        fxBurst(c.x, c.y, ch.color, 7);
        fxWord(c.x, c.y, ch.w, ch.color);
        AUDIO.sayChar(ch, 'pop', 60);
      });
    });
  }

  /* ---------------- 全局控件 ---------------- */
  function openGarden() {
    clearTimers();
    AUDIO.cancel();
    prevView = view;
    view = 'garden';
    switchView('garden');
    renderGarden();
    AUDIO.ui('garden', '我的小乐园');
  }

  function goBack() {
    AUDIO.playEffectAlone('slide');
    if (view === 'garden') {
      clearTimers();
      view = prevView;
      switchView(view);
      if (view === 'home') renderHome();
    } else if (view === 'stage') {
      clearTimers();
      AUDIO.cancel();
      view = 'home';
      switchView('home');
      renderHome();
    } else {
      window.location.href = '../../index.html';
    }
  }

  function toggleSound() {
    const muted = !AUDIO.isMuted();
    AUDIO.setMuted(muted);
    PROG.setMuted(muted);
    const btn = $('soundBtn');
    btn.classList.toggle('off', muted);
    btn.setAttribute('aria-pressed', String(!muted));
    btn.setAttribute('aria-label', muted ? '打开声音' : '关闭声音');
    btn.querySelector('.sound-wave').style.display = muted ? 'none' : '';
    btn.querySelector('.sound-off').style.display = muted ? '' : 'none';
    if (!muted) { AUDIO.unlock(); AUDIO.ui('welcome', '声音打开啦'); }
  }

  function isFullscreen() {
    return !!(document.fullscreenElement || document.webkitFullscreenElement);
  }
  function toggleFullscreen() {
    AUDIO.playEffectAlone('pop');
    if (!isFullscreen()) {
      const el = document.documentElement;
      const req = el.requestFullscreen || el.webkitRequestFullscreen;
      if (req) req.call(el).catch(() => {});
    } else {
      const exit = document.exitFullscreen || document.webkitExitFullscreen;
      if (exit) exit.call(document).catch(() => {});
    }
  }
  function syncFullscreenIcon() {
    const on = isFullscreen();
    $('fullBtn').querySelector('.fs-enter').style.display = on ? 'none' : '';
    $('fullBtn').querySelector('.fs-exit').style.display = on ? '' : 'none';
    $('fullBtn').setAttribute('aria-label', on ? '退出全屏' : '进入全屏');
  }

  function init() {
    // 恢复静音设置
    if (PROG.get().muted) {
      AUDIO.setMuted(true);
      $('soundBtn').classList.add('off');
      $('soundBtn').setAttribute('aria-pressed', 'false');
      $('soundBtn').setAttribute('aria-label', '打开声音');
      $('soundBtn').querySelector('.sound-wave').style.display = 'none';
      $('soundBtn').querySelector('.sound-off').style.display = '';
    }

    document.addEventListener('pointerdown', () => AUDIO.unlock(), { passive: true });
    document.addEventListener('touchstart', () => AUDIO.unlock(), { passive: true });

    $('backBtn').addEventListener('click', goBack);
    $('gardenBtn').addEventListener('click', openGarden);
    $('gardenBackBtn').addEventListener('click', goBack);
    $('soundBtn').addEventListener('click', toggleSound);
    $('fullBtn').addEventListener('click', toggleFullscreen);
    document.addEventListener('fullscreenchange', syncFullscreenIcon);
    document.addEventListener('webkitfullscreenchange', syncFullscreenIcon);

    $('prevPage').addEventListener('click', () => {
      if (homePage > 0) { homePage--; AUDIO.playEffectAlone('slide'); renderHome(); }
    });
    $('nextPage').addEventListener('click', () => {
      const pages = Math.ceil(DATA.stages.length / PAGE_SIZE);
      if (homePage < pages - 1) { homePage++; AUDIO.playEffectAlone('slide'); renderHome(); }
    });
    $('continueBtn').addEventListener('click', () => {
      AUDIO.unlock();
      AUDIO.playEffect('pop');
      const saved = PROG.get();
      openStage(saved.lastStage, saved.lastScene, saved.lastChar - 1);
    });

    let lastOrient = window.innerWidth >= window.innerHeight;
    window.addEventListener('resize', () => {
      const now = window.innerWidth >= window.innerHeight;
      if (now !== lastOrient) {
        lastOrient = now;
        if (view === 'garden') renderGarden();
      }
    });

    applyTheme(DATA.getStage(PROG.get().lastStage));
    switchView('home');
    renderHome();

    // 可选深链：#stage=1&scene=magic&char=2，方便家长直达或快速检查场景
    const params = new URLSearchParams(location.hash.replace(/^#/, ''));
    if (params.has('stage')) {
      openStage(
        Number(params.get('stage')) || 1,
        params.get('scene') || 'discovery',
        (Number(params.get('char')) || 1) - 1
      );
    }
  }

  init();
})();
