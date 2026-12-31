/* =====================================================================
   汉字小乐园 · 音频管理
   - 100 个单字发音 + 100 个场景短句 + 界面语音全部为本地 MP3，离线可玩
   - 柔和合成音效为本地 WAV
   - 语音与音效严格按队列顺序播放，绝不重叠；新点击会先停止上一段
   - 音频缺失时输出明确的控制台警告并回退到浏览器语音合成
   ===================================================================== */
window.HanziAudio = (function () {
  const BASE = 'assets/audio/';
  const cache = new Map();
  let muted = false;
  let token = 0;
  let currentVoice = null;
  let currentEffect = null;
  let unlocked = false;

  function get(key, url) {
    if (!cache.has(key)) {
      const a = new Audio(url);
      a.preload = 'auto';
      cache.set(key, a);
    }
    return cache.get(key);
  }

  /** 在用户手势中调用，解锁 iOS Safari / Chrome 的音频限制 */
  function unlock() {
    if (unlocked) return;
    unlocked = true;
    const a = get('fx:pop', BASE + 'effects/pop.wav');
    a.volume = 0.001;
    a.play().then(() => { a.pause(); a.currentTime = 0; a.volume = 0.68; }).catch(() => {});
  }

  function setMuted(v) {
    muted = !!v;
    if (muted) cancel();
  }
  function isMuted() { return muted; }

  function stopElement(a) {
    if (!a) return;
    try { a.pause(); a.currentTime = 0; } catch (e) {}
  }

  function cancel() {
    token++;
    stopElement(currentVoice);
    stopElement(currentEffect);
    currentVoice = null;
    currentEffect = null;
    if ('speechSynthesis' in window) {
      try { window.speechSynthesis.cancel(); } catch (e) {}
    }
  }

  function fallbackSpeak(text) {
    if (!text || muted || !('speechSynthesis' in window)) return;
    try {
      window.speechSynthesis.cancel();
      const u = new SpeechSynthesisUtterance(text);
      u.lang = 'zh-CN';
      u.rate = 0.82;
      u.pitch = 1.18;
      u.volume = 0.95;
      const voices = window.speechSynthesis.getVoices();
      const v = voices.find(x => (x.lang || '').toLowerCase().replace('_', '-').startsWith('zh'));
      if (v) u.voice = v;
      window.speechSynthesis.speak(u);
    } catch (e) { /* 浏览器不支持语音合成时静默 */ }
  }

  function playOne(item, myToken) {
    return new Promise(resolve => {
      if (muted || myToken !== token) return resolve();
      const isFx = item.kind === 'effect';
      const url = isFx
        ? BASE + 'effects/' + item.name + '.wav'
        : BASE + (item.folder || 'ui') + '/' + item.file + '.mp3';
      const key = isFx ? 'fx:' + item.name : 'v:' + url;
      const a = get(key, url);
      if (isFx) currentEffect = a; else currentVoice = a;
      let settled = false;
      const timer = setTimeout(finish, isFx ? 1500 : 6000);
      function finish() {
        if (settled) return;
        settled = true;
        clearTimeout(timer);
        a.removeEventListener('ended', finish);
        a.removeEventListener('error', onError);
        if (myToken === token) {
          if (isFx && currentEffect === a) currentEffect = null;
          if (!isFx && currentVoice === a) currentVoice = null;
        }
        resolve();
      }
      function onError() {
        console.warn('[汉字小乐园 音频缺失] ' + url);
        finish();
        if (!isFx) fallbackSpeak(item.text || '');
      }
      a.addEventListener('ended', finish, { once: true });
      a.addEventListener('error', onError, { once: true });
      try {
        a.currentTime = 0;
        a.volume = isFx ? (item.volume == null ? 0.68 : item.volume) : 1;
        const p = a.play();
        if (p && p.catch) p.catch(onError);
      } catch (e) { onError(); }
    });
  }

  function wait(ms, myToken) {
    return new Promise(resolve => setTimeout(resolve, ms)).then(() => myToken === token);
  }

  /** 顺序播放一串 {kind:'effect'|'voice'|'gap'|'callback'}，互不重叠 */
  async function playSequence(items) {
    cancel();
    const myToken = token;
    for (const item of items) {
      if (myToken !== token) return;
      if (item.kind === 'gap') {
        if (!(await wait(item.ms, myToken))) return;
      } else if (item.kind === 'callback') {
        if (typeof item.fn === 'function') item.fn();
      } else {
        await playOne(item, myToken);
      }
    }
  }

  function playEffect(name, volume = 0.68) {
    if (muted) return;
    const a = get('fx:' + name, BASE + 'effects/' + name + '.wav');
    try {
      stopElement(a);
      a.volume = volume;
      const p = a.play();
      if (p && p.catch) p.catch(() => {});
    } catch (e) {}
  }

  /** 单独按钮反馈：正在播语音时跳过，避免抢播 */
  function playEffectAlone(name, volume = 0.6) {
    if (muted || currentVoice) return;
    playEffect(name, volume);
  }

  function ui(file, text) {
    playSequence([{ kind: 'voice', folder: 'ui', file, text }]);
  }

  /** 汉字「单字发音 + 场景短句」标准序列 */
  function sayChar(ch, effectName = 'pop', gapAfterFx = 90) {
    if (!ch) return;
    const items = [];
    if (effectName) items.push({ kind: 'effect', name: effectName }, { kind: 'gap', ms: gapAfterFx });
    items.push(
      { kind: 'voice', folder: 'characters', file: ch.audio, text: ch.w },
      { kind: 'gap', ms: 140 },
      { kind: 'voice', folder: 'sentences', file: ch.sentAudio, text: ch.sentence }
    );
    playSequence(items);
  }

  return {
    unlock, setMuted, isMuted, cancel, playSequence, playEffect, playEffectAlone,
    ui, sayChar, fallbackSpeak
  };
})();
