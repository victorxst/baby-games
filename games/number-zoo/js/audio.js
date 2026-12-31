/* =====================================================================
   数字动物乐园 · 音频管理
   - 本地 zh / en 真人感 MP3 + 本地合成音效 WAV，离线可玩
   - 语音与音效严格按顺序播放，互不重叠，避免声音混乱
   - 连续点击时先停止上一段语音，再播新内容
   - 音频缺失时明确输出控制台警告并回退到浏览器语音合成
   ===================================================================== */
window.ZooAudio = (function () {
  const BASE = 'assets/audio/';
  const cache = new Map();
  let muted = false;
  let token = 0;
  let currentVoice = null;
  let currentEffect = null;
  let unlocked = false;

  function get(id, url) {
    if (!cache.has(id)) {
      const a = new Audio(url);
      a.preload = 'auto';
      cache.set(id, a);
    }
    return cache.get(id);
  }

  /** 在用户手势里调用，解锁 iOS Safari / Chrome 的音频播放限制 */
  function unlock() {
    if (unlocked) return;
    unlocked = true;
    const a = get('fx:pop', BASE + 'effects/pop.wav');
    a.volume = 0.001;
    a.play().then(() => { a.pause(); a.currentTime = 0; a.volume = 0.72; }).catch(() => {});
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

  function fallbackSpeak(text, lang) {
    if (!text || muted || !('speechSynthesis' in window)) return;
    try {
      window.speechSynthesis.cancel();
      const u = new SpeechSynthesisUtterance(text);
      u.lang = lang === 'en' ? 'en-GB' : 'zh-CN';
      u.rate = 0.82;
      u.pitch = 1.18;
      u.volume = 0.95;
      const voices = window.speechSynthesis.getVoices();
      const target = u.lang.toLowerCase();
      const v = voices.find(x => (x.lang || '').toLowerCase().replace('_', '-') === target)
             || voices.find(x => (x.lang || '').toLowerCase().startsWith(target.slice(0, 2)));
      if (v) u.voice = v;
      window.speechSynthesis.speak(u);
    } catch (e) { /* 不支持语音合成时静默 */ }
  }

  function playOne(item, myToken) {
    return new Promise(resolve => {
      if (muted || myToken !== token) return resolve();
      const isFx = item.kind === 'effect';
      const url = isFx
        ? BASE + 'effects/' + item.name + '.wav'
        : BASE + item.lang + '/' + item.file + '.mp3';
      const key = isFx ? 'fx:' + item.name : 'voice:' + item.lang + ':' + item.file;
      const a = get(key, url);
      if (isFx) currentEffect = a; else currentVoice = a;
      let settled = false;
      const timer = setTimeout(finish, isFx ? 1500 : 5000);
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
        console.warn('[数字动物乐园 音频缺失] ' + url);
        finish();
        if (!isFx) fallbackSpeak(item.text || '', item.lang);
      }
      a.addEventListener('ended', finish, { once: true });
      a.addEventListener('error', onError, { once: true });
      try {
        a.currentTime = 0;
        a.volume = isFx ? (item.volume == null ? 0.72 : item.volume) : 1;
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

  /** 仅供单独的非语音按钮反馈使用（不会与已排队的语音抢播：若正在播语音则跳过） */
  function playEffectAlone(name, volume = 0.7) {
    if (muted || currentVoice) return;
    playEffect(name, volume);
  }

  function playEffect(name, volume = 0.72) {
    if (muted) return;
    const a = get('fx:' + name, BASE + 'effects/' + name + '.wav');
    try {
      stopElement(a);
      a.volume = volume;
      const p = a.play();
      if (p && p.catch) p.catch(() => {});
    } catch (e) {}
  }

  function preload(lang, file) {
    get('voice:' + lang + ':' + file, BASE + lang + '/' + file + '.mp3');
  }

  return {
    unlock, setMuted, isMuted, cancel, playSequence, playEffect, playEffectAlone,
    fallbackSpeak, preload
  };
})();
