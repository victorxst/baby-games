/* =====================================================================
   ABC 快乐乐园 · 主逻辑
   - 只有两个页面：首页 + 字母互动页
   - 没有答题、没有计分、没有失败提示
   ===================================================================== */
(function () {
  const DATA = window.ABC_DATA;
  const Audio = window.ABCAudio;
  const Anim = window.ABCAnim;
  const KEY_LETTER = 'abc_happy_world_letter';
  const KEY_MUTE = 'abc_happy_world_muted';

  const $ = id => document.getElementById(id);
  const homeView = $('homeView');
  const playView = $('playView');
  const homeHeroes = $('homeHeroes');
  const playBtn = $('playBtn');
  const backBtn = $('backBtn');
  const soundBtn = $('soundBtn');
  const fullBtn = $('fullBtn');
  const prevBtn = $('prevBtn');
  const nextBtn = $('nextBtn');
  const stageInner = $('stageInner');
  const letterZone = $('letterZone');
  const letterCharacter = $('letterCharacter');
  const letterBuddy = $('letterBuddy');
  const objectZone = $('objectZone');
  const objectImg = $('objectImg');
  const wordLabel = $('wordLabel');
  const fxLayer = $('fxLayer');

  let index = loadIndex();
  let combo = 0;
  let lastLetterTap = 0;
  let idleTimer = null;
  let transitioning = false;

  function loadIndex() {
    try {
      const v = parseInt(localStorage.getItem(KEY_LETTER) || '0', 10);
      return Number.isFinite(v) && v >= 0 && v < DATA.length ? v : 0;
    } catch (e) { return 0; }
  }
  function saveIndex() {
    try { localStorage.setItem(KEY_LETTER, String(index)); } catch (e) {}
  }
  function loadMute() {
    try { return localStorage.getItem(KEY_MUTE) === '1'; } catch (e) { return false; }
  }
  function saveMute(m) {
    try { localStorage.setItem(KEY_MUTE, m ? '1' : '0'); } catch (e) {}
  }

  /* 首页 A B C 三个字母角色（可点，会发声跳动） */
  function buildHomeHeroes() {
    homeHeroes.innerHTML = '';
    DATA.slice(0, 3).forEach((item, i) => {
      const el = document.createElement('div');
      el.className = 'home-char';
      el.innerHTML = Anim.buildLetterCharacter(item, 'home' + i);
      el.addEventListener('click', e => {
        Audio.unlock();
        Anim.letterTap(el, 1);
        Audio.playEffect('jump', .55);
        Audio.playSequence([{ kind: 'letters', file: item.upper, text: item.upper }]);
        Anim.stars(fxLayer, e.clientX, e.clientY, 5);
      });
      homeHeroes.appendChild(el);
    });
  }

  function showView(view) {
    homeView.classList.toggle('active', view === 'home');
    playView.classList.toggle('active', view === 'play');
    Audio.cancelSpeech();
    clearIdle();
    if (view === 'home') {
      Anim.setIdle(letterCharacter, false);
      Audio.playEffect('pop', .55);
    }
  }

  function renderLetter() {
    const item = DATA[index];
    letterCharacter.innerHTML = Anim.buildLetterCharacter(item, 'stage');
    letterBuddy.innerHTML = Anim.buildLowerBuddy(item);
    objectImg.src = 'assets/images/objects/' + item.key + '.svg';
    objectImg.alt = item.word;
    wordLabel.textContent = item.word;
    letterZone.setAttribute('aria-label', `字母 ${item.upper} ${item.lower}，点一点听发音`);
    objectZone.setAttribute('aria-label', `图片 ${item.word}，点一点听单词`);
    Audio.preload('letters', item.upper);
    Audio.preload('words', item.key);
  }

  /** 进入某个字母：弹跳出现 -> 播字母名 -> 物品蹦出 -> 播单词 */
  function playIntro() {
    const item = DATA[index];
    Anim.letterPop(letterCharacter);
    Audio.playEffect('jump', .6);
    Audio.playSequence([
      { kind: 'letters', file: item.upper, text: item.upper },
      {
        kind: 'words', file: item.key, text: item.word, gap: 200,
        onStart: () => {
          Anim.objectPop(objectImg);
          Audio.playEffect('pop', .5);
        }
      }
    ]);
    resetIdle();
  }

  function enterPlay() {
    Audio.unlock();
    Audio.playEffect('cheer', .55);
    showView('play');
    renderLetter();
    saveIndex();
    // 用户手势内立刻播首个字母，兼容 Safari / Chrome 自动播放限制
    setTimeout(playIntro, 120);
  }

  function onLetterTap(e) {
    Audio.unlock();
    const now = performance.now();
    combo = (now - lastLetterTap < 1500) ? combo + 1 : 1;
    lastLetterTap = now;
    const item = DATA[index];
    Anim.letterTap(letterCharacter, combo);
    Audio.playSequence([{ kind: 'letters', file: item.upper, text: item.upper }]);
    if (combo >= 3) {
      Audio.playEffect('cheer', .45);
      Anim.stars(fxLayer, e.clientX || window.innerWidth / 2, e.clientY || window.innerHeight / 2, 10);
    } else {
      Audio.playEffect('jump', .45);
    }
    resetIdle();
  }

  function onObjectTap(e) {
    Audio.unlock();
    const item = DATA[index];
    Anim.objectTap(objectImg);
    Audio.playEffect('sparkle', .55);
    Anim.stars(fxLayer, e.clientX || window.innerWidth / 2, e.clientY || window.innerHeight / 2, 8);
    Audio.playSequence([{ kind: 'words', file: item.key, text: item.word }]);
    resetIdle();
  }

  function go(delta) {
    if (transitioning) return;
    transitioning = true;
    Audio.unlock();
    Audio.cancelSpeech();
    clearIdle();
    Anim.setIdle(letterCharacter, false);
    Audio.playEffect('slide', .6);

    const outCls = delta > 0 ? 'slide-out-left' : 'slide-out-right';
    const inCls = delta > 0 ? 'slide-in-right' : 'slide-in-left';
    stageInner.classList.add(outCls);

    setTimeout(() => {
      index = (index + delta + DATA.length) % DATA.length;
      saveIndex();
      renderLetter();
      stageInner.classList.remove(outCls);
      stageInner.classList.add(inCls);
      playIntro();
      setTimeout(() => {
        stageInner.classList.remove(inCls);
        transitioning = false;
      }, 430);
    }, 290);
  }

  /* 长时间不操作：轻微眨眼、挥手 */
  function clearIdle() {
    if (idleTimer) clearTimeout(idleTimer);
    idleTimer = null;
    Anim.setIdle(letterCharacter, false);
  }
  function resetIdle() {
    clearIdle();
    idleTimer = setTimeout(() => Anim.setIdle(letterCharacter, true), 6500);
  }

  function syncSoundIcon() {
    const off = Audio.isMuted();
    soundBtn.classList.toggle('off', off);
    soundBtn.setAttribute('aria-pressed', String(!off));
    soundBtn.setAttribute('aria-label', off ? '打开声音' : '关闭声音');
    soundBtn.querySelector('.sound-wave').style.display = off ? 'none' : '';
    soundBtn.querySelector('.sound-off').style.display = off ? '' : 'none';
  }

  function isFullscreen() {
    return !!(document.fullscreenElement || document.webkitFullscreenElement);
  }
  function toggleFullscreen() {
    Audio.playEffect('pop', .45);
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
  playBtn.addEventListener('click', enterPlay);
  backBtn.addEventListener('click', () => { Audio.playEffect('pop', .5); showView('home'); });
  prevBtn.addEventListener('click', () => go(-1));
  nextBtn.addEventListener('click', () => go(1));
  letterZone.addEventListener('click', onLetterTap);
  objectZone.addEventListener('click', onObjectTap);
  letterZone.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); onLetterTap(e); } });
  objectZone.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); onObjectTap(e); } });

  soundBtn.addEventListener('click', () => {
    Audio.unlock();
    const next = !Audio.isMuted();
    Audio.setMuted(next);
    saveMute(next);
    syncSoundIcon();
    if (!next) Audio.playEffect('pop', .5);
  });
  fullBtn.addEventListener('click', toggleFullscreen);
  document.addEventListener('fullscreenchange', syncFullscreenIcon);
  document.addEventListener('webkitfullscreenchange', syncFullscreenIcon);
  document.addEventListener('keydown', e => {
    if (!playView.classList.contains('active')) return;
    if (e.key === 'ArrowRight') go(1);
    else if (e.key === 'ArrowLeft') go(-1);
    else if (e.key === 'Escape') showView('home');
  });

  Audio.setMuted(loadMute());
  syncSoundIcon();
  buildHomeHeroes();

  // 便于直接从外部链接进入字母页（无用户手势时不自动播放声音）
  if (location.search.indexOf('start=1') !== -1 || location.hash === '#play') {
    showView('play');
    renderLetter();
  }
})();
