/* =====================================================================
   字母消消乐 · 主逻辑
   - 每局随机 5 个不重复字母，每个 2 次，共 10 张卡片
   - 点击即播英式字母名；相同配对触发专属动画；不同温柔弹动
   - 无倒计时、无失败、无扣分、无积分排行榜；动画结束不弹窗，继续当前局
   ===================================================================== */
(function () {
  const DATA = window.POP_DATA;
  const Audio = window.POPAudio;
  const Anim = window.POPAnim;
  const KEY_MUTE = 'alphabet_pop_muted';
  const ALPHABET = DATA.LETTERS.map(x => x.upper);
  const MISMATCH_MS = 720;

  const $ = id => document.getElementById(id);
  const board = $('board');
  const fxLayer = $('fxLayer');
  const startOverlay = $('startOverlay');
  const startBtn = $('startBtn');
  const restartBtn = $('restartBtn');
  const againBtn = $('againBtn');
  const celebrateOverlay = $('celebrateOverlay');
  const celebratePieces = $('celebratePieces');
  const soundBtn = $('soundBtn');
  const fullBtn = $('fullBtn');

  let cards = [];
  let firstCard = null;
  let isLocked = false;
  let gameCompleted = false;
  let soundEnabled = loadMute() !== '1';
  let roundToken = 0;
  let timers = [];
  let lastLettersKey = '';

  function loadMute() {
    try { return localStorage.getItem(KEY_MUTE); } catch (e) { return null; }
  }
  function saveMute() {
    try { localStorage.setItem(KEY_MUTE, soundEnabled ? '0' : '1'); } catch (e) {}
  }
  function schedule(fn, ms) {
    const myToken = roundToken;
    const id = setTimeout(() => {
      timers = timers.filter(t => t !== id);
      if (myToken === roundToken) fn();
    }, ms);
    timers.push(id);
    return id;
  }
  function clearTimers() {
    timers.forEach(clearTimeout);
    timers = [];
  }

  function shuffle(arr) {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      const t = a[i]; a[i] = a[j]; a[j] = t;
    }
    return a;
  }

  /** 随机选 5 个不重复字母，每个复制一份，再打乱成 10 张 */
  function pickFiveLetters() {
    let picked = null;
    let key = '';
    for (let attempt = 0; attempt < 8; attempt++) {
      picked = shuffle(ALPHABET).slice(0, 5);
      key = picked.slice().sort().join('');
      if (key !== lastLettersKey) break;
    }
    lastLettersKey = key;
    return picked;
  }

  function buildDeck() {
    const letters = pickFiveLetters();
    const deck = [];
    letters.forEach(letter => {
      deck.push({ letter });
      deck.push({ letter });
    });
    return shuffle(deck).map((item, i) => Object.assign({
      id: i,
      el: null,
      state: 'idle',
      lastTap: 0
    }, item));
  }

  function renderBoard() {
    board.innerHTML = '';
    cards.forEach((card, i) => {
      const info = DATA.BY_LETTER[card.letter];
      const el = document.createElement('button');
      el.type = 'button';
      el.className = 'card';
      el.dataset.letter = card.letter;
      el.style.setProperty('--card-bg', info.bg);
      el.style.setProperty('--card-accent', info.accent);
      el.style.setProperty('--card-ink', info.ink);
      el.style.animationDelay = Math.min(i * 0.03, 0.27) + 's';
      el.setAttribute('aria-label', '字母 ' + card.letter);
      el.innerHTML = '<span class="card-letter">' + card.letter + '</span>';
      el.addEventListener('click', () => onCardClick(card));
      el.addEventListener('dblclick', e => e.preventDefault());
      card.el = el;
      board.appendChild(el);
    });
  }

  function startRound() {
    roundToken++;
    clearTimers();
    Audio.stopAll();
    fxLayer.innerHTML = '';
    celebratePieces.innerHTML = '';
    celebrateOverlay.classList.remove('show');
    startOverlay.classList.remove('show');

    cards = buildDeck();
    firstCard = null;
    isLocked = false;
    gameCompleted = false;
    renderBoard();
    Audio.preload(Array.from(new Set(cards.map(c => c.letter))));
  }

  function onCardClick(card) {
    if (isLocked || gameCompleted || !card.el) return;
    if (card.state === 'cleared' || card.state === 'matching') return;

    const now = performance.now();
    if (now - card.lastTap < 180) return; // 防止触摸事件重复触发
    card.lastTap = now;

    Audio.unlock();

    // 同一张卡片再点一次：只重播发音，不参与配对
    if (firstCard === card) {
      Audio.playLetter(card.letter, null);
      card.el.classList.remove('card-pop');
      void card.el.offsetWidth;
      card.el.classList.add('card-pop');
      return;
    }

    if (!firstCard) {
      firstCard = card;
      card.state = 'selected';
      card.el.classList.add('selected');
      Audio.playLetter(card.letter, null);
      return;
    }

    // 第二次点击：锁定状态，开始配对判断
    const a = firstCard;
    const b = card;
    const isMatch = a.letter === b.letter;
    firstCard = null;
    isLocked = true;

    const rectA = a.el.getBoundingClientRect();
    const rectB = b.el.getBoundingClientRect();

    if (isMatch) {
      a.state = 'matching';
      b.state = 'matching';
      a.el.classList.remove('selected');
      a.el.classList.add('matching');
      b.el.classList.add('matching');
      Audio.playLetter(b.letter, 'match');
      Anim.playMatchAnimation(b.letter, [rectA, rectB], () => {
        [a, b].forEach(c => {
          c.state = 'cleared';
          c.el.classList.remove('matching');
          c.el.classList.add('cleared');
        });
        if (cards.every(c => c.state === 'cleared')) {
          showCelebration();
        } else {
          isLocked = false;
        }
      });
    } else {
      a.el.classList.remove('selected');
      a.el.classList.add('nope');
      b.el.classList.add('nope');
      Audio.playLetter(b.letter, 'gentle');
      schedule(() => {
        [a, b].forEach(c => {
          c.el.classList.remove('nope');
          if (c.state === 'idle') c.el.classList.remove('selected');
          c.state = 'idle';
        });
        isLocked = false;
      }, MISMATCH_MS);
    }
  }

  function showCelebration() {
    gameCompleted = true;
    isLocked = true;
    Anim.celebrate(celebratePieces);
    celebrateOverlay.classList.add('show');
    Audio.playVictory();
  }

  function syncSoundIcon() {
    soundBtn.classList.toggle('off', !soundEnabled);
    soundBtn.setAttribute('aria-pressed', String(soundEnabled));
    soundBtn.setAttribute('aria-label', soundEnabled ? '关闭声音' : '打开声音');
    soundBtn.querySelector('.sound-wave').style.display = soundEnabled ? '' : 'none';
    soundBtn.querySelector('.sound-off').style.display = soundEnabled ? 'none' : '';
  }

  function isFullscreen() {
    return !!(document.fullscreenElement || document.webkitFullscreenElement);
  }
  function toggleFullscreen() {
    Audio.playEffect('pop', 0.5);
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
    fullBtn.querySelector('.fs-enter').style.display = on ? 'none' : '';
    fullBtn.querySelector('.fs-exit').style.display = on ? '' : 'none';
    fullBtn.setAttribute('aria-label', on ? '退出全屏' : '全屏');
  }

  /* 事件绑定 */
  startBtn.addEventListener('click', () => {
    Audio.unlock();
    Audio.playEffect('pop', 0.65);
    startRound();
  });
  restartBtn.addEventListener('click', () => {
    Audio.unlock();
    Audio.playEffect('pop', 0.65);
    startRound();
  });
  againBtn.addEventListener('click', () => {
    Audio.unlock();
    Audio.playEffect('pop', 0.65);
    startRound();
  });
  soundBtn.addEventListener('click', () => {
    Audio.unlock();
    soundEnabled = !soundEnabled;
    Audio.setMuted(!soundEnabled);
    saveMute();
    syncSoundIcon();
    if (soundEnabled) Audio.playEffect('pop', 0.6);
  });
  fullBtn.addEventListener('click', toggleFullscreen);
  document.addEventListener('fullscreenchange', syncFullscreenIcon);
  document.addEventListener('webkitfullscreenchange', syncFullscreenIcon);

  // 禁止双击缩放与长按选中，保证平板触摸顺畅
  document.addEventListener('dblclick', e => e.preventDefault(), { passive: false });
  document.addEventListener('touchmove', e => {
    if (e.target.closest('.card, button')) e.preventDefault();
  }, { passive: false });

  Audio.setMuted(!soundEnabled);
  syncSoundIcon();
  window.addEventListener('beforeunload', () => clearTimers());
})();
