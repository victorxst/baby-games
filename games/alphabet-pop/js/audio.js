/* =====================================================================
   字母消消乐 · 音频管理
   - 26 个英式英语字母名称 MP3（en-GB-HollieNeural，本地离线）
   - 本地合成音效：pop / gentle / match / victory
   - 同一时间只播放一段语音，连续点击先停止上一段，互不覆盖
   - 音频缺失时回退到 en-GB 语音合成，并在控制台明确提示
   ===================================================================== */
window.POPAudio = (function () {
  const BASE = 'assets/audio/';
  const cache = new Map();
  const lastEffect = Object.create(null);
  let muted = false;
  let unlocked = false;
  let token = 0;
  let currentVoice = null;
  let effectTimer = null;

  function get(id, url) {
    if (!cache.has(id)) {
      const a = new Audio(url);
      a.preload = 'auto';
      cache.set(id, a);
    }
    return cache.get(id);
  }

  function unlock() {
    if (unlocked) return;
    unlocked = true;
    const a = get('fx:pop', BASE + 'effects/pop.wav');
    a.volume = 0.001;
    const p = a.play();
    if (p && p.then) {
      p.then(() => { a.pause(); a.currentTime = 0; a.volume = 0.7; }).catch(() => { a.volume = 0.7; });
    } else {
      a.volume = 0.7;
    }
  }

  function setMuted(value) {
    muted = !!value;
    if (muted) stopAll();
  }
  function isMuted() { return muted; }

  function stopVoice() {
    token++;
    if (currentVoice) {
      try { currentVoice.pause(); currentVoice.currentTime = 0; } catch (e) {}
      currentVoice = null;
    }
    if ('speechSynthesis' in window) {
      try { window.speechSynthesis.cancel(); } catch (e) {}
    }
  }

  function stopAll() {
    stopVoice();
    if (effectTimer) { clearTimeout(effectTimer); effectTimer = null; }
    for (const [id, a] of cache) {
      if (id.indexOf('fx:') === 0) {
        try { a.pause(); a.currentTime = 0; } catch (e) {}
      }
    }
  }

  function playEffect(name, volume = 0.7) {
    if (muted) return;
    const now = performance.now();
    if (now - (lastEffect[name] || 0) < 110) return;
    lastEffect[name] = now;
    const a = get('fx:' + name, BASE + 'effects/' + name + '.wav');
    try {
      a.currentTime = 0;
      a.volume = volume;
      const p = a.play();
      if (p && p.catch) p.catch(() => {});
    } catch (e) { /* 忽略浏览器自动播放限制 */ }
  }

  function fallbackSpeak(text) {
    if (muted || !text || !('speechSynthesis' in window)) return;
    try {
      window.speechSynthesis.cancel();
      const u = new SpeechSynthesisUtterance(text);
      u.lang = 'en-GB';
      u.rate = 0.78;
      u.pitch = 1.12;
      const voices = window.speechSynthesis.getVoices();
      const v = voices.find(x => (x.lang || '').toLowerCase().replace('_', '-') === 'en-gb');
      if (v) u.voice = v;
      window.speechSynthesis.speak(u);
    } catch (e) { /* 不支持语音合成时静默 */ }
  }

  /** 播放某个字母的英式英语名称；结束时可选播放一个轻柔音效 */
  function playLetter(letter, afterEffect) {
    if (muted || !letter) return;
    stopVoice();
    const myToken = token;
    const url = BASE + 'letters/' + letter + '.mp3';
    const a = get('letter:' + letter, url);
    currentVoice = a;
    let settled = false;

    function finish(failed) {
      if (settled) return;
      settled = true;
      clearTimeout(timer);
      a.removeEventListener('ended', finish);
      a.removeEventListener('error', onError);
      if (myToken === token && currentVoice === a) currentVoice = null;
      if (myToken !== token) return;
      if (failed) {
        console.warn('[字母消消乐 音频缺失] ' + url + '，已回退到 en-GB 语音合成');
        fallbackSpeak(letter);
      }
      if (afterEffect) playEffect(afterEffect, 0.62);
    }
    function onError() { finish(true); }
    const timer = setTimeout(() => finish(false), 2600);

    a.addEventListener('ended', () => finish(false), { once: true });
    a.addEventListener('error', onError, { once: true });
    try {
      a.currentTime = 0;
      a.volume = 1;
      const p = a.play();
      if (p && p.catch) p.catch(onError);
    } catch (e) { onError(); }
  }

  /** 全部消除：先放庆祝小旋律，再放英式 "Well done!"（不重叠） */
  function playVictory() {
    if (muted) return;
    stopAll();
    const myToken = token;
    const music = get('fx:victory', BASE + 'effects/victory.wav');
    try {
      music.currentTime = 0;
      music.volume = 0.72;
      const p = music.play();
      if (p && p.catch) p.catch(() => {});
    } catch (e) { /* 忽略 */ }
    effectTimer = setTimeout(() => {
      effectTimer = null;
      if (muted || myToken !== token) return;
      const praise = get('praise:well_done', BASE + 'praise/well_done.mp3');
      const q = praise.play();
      if (q && q.catch) q.catch(() => fallbackSpeak('Well done!'));
    }, 1200);
  }

  function preload(letters) {
    letters.forEach(letter => get('letter:' + letter, BASE + 'letters/' + letter + '.mp3'));
  }

  return { unlock, setMuted, isMuted, stopAll, playEffect, playLetter, playVictory, preload };
})();
