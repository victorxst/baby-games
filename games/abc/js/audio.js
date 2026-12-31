/* =====================================================================
   ABC 快乐乐园 · 音频管理
   -primary: 本地 en-GB 英式英语 MP3 + 本地合成音效 WAV（离线可用）
   -连续点击时先停止当前语音再播放，避免重叠
   -若某个音频文件缺失，会在控制台明确列出，并临时回退到 en-GB 语音合成
   ===================================================================== */
window.ABCAudio = (function () {
  const BASE = 'assets/audio/';
  const cache = new Map();
  const lastEffect = Object.create(null);
  let muted = false;
  let speechToken = 0;
  let currentSpeech = null;
  let unlocked = false;

  function get(id, url) {
    if (!cache.has(id)) {
      const a = new Audio(url);
      a.preload = 'auto';
      cache.set(id, a);
    }
    return cache.get(id);
  }

  /** 在用户手势中调用，解锁 iOS Safari 等浏览器的音频播放限制 */
  function unlock() {
    if (unlocked) return;
    unlocked = true;
    const a = get('fx:pop', BASE + 'effects/pop.wav');
    a.volume = 0.001;
    a.play().then(() => { a.pause(); a.currentTime = 0; a.volume = 0.75; }).catch(() => {});
  }

  function setMuted(value) {
    muted = !!value;
    if (muted) cancelSpeech();
  }
  function isMuted() { return muted; }

  function playEffect(name, volume = 0.78) {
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
    if (!text || muted || !('speechSynthesis' in window)) return;
    try {
      window.speechSynthesis.cancel();
      const u = new SpeechSynthesisUtterance(text);
      u.lang = 'en-GB';
      u.rate = 0.8;
      u.pitch = 1.15;
      const voices = window.speechSynthesis.getVoices();
      const v = voices.find(x => (x.lang || '').toLowerCase().replace('_', '-') === 'en-gb');
      if (v) u.voice = v;
      window.speechSynthesis.speak(u);
    } catch (e) { /* 不支持语音合成时静默 */ }
  }

  function cancelSpeech() {
    speechToken++;
    if (currentSpeech) {
      try { currentSpeech.pause(); currentSpeech.currentTime = 0; } catch (e) {}
      currentSpeech = null;
    }
    if ('speechSynthesis' in window) {
      try { window.speechSynthesis.cancel(); } catch (e) {}
    }
  }

  function playOne(item, token) {
    return new Promise(resolve => {
      if (muted || token !== speechToken) return resolve();
      const url = BASE + item.kind + '/' + item.file + '.mp3';
      const a = get(item.kind + ':' + item.file, url);
      currentSpeech = a;
      let settled = false;
      const timer = setTimeout(finish, 5000);
      function finish() {
        if (settled) return;
        settled = true;
        clearTimeout(timer);
        a.removeEventListener('ended', finish);
        a.removeEventListener('error', onError);
        if (token === speechToken && currentSpeech === a) currentSpeech = null;
        resolve();
      }
      function onError() {
        console.warn('[ABC 音频缺失] ' + url + '，已临时回退到 en-GB 语音合成');
        finish();
        fallbackSpeak(item.text || '');
      }
      a.addEventListener('ended', finish, { once: true });
      a.addEventListener('error', onError, { once: true });
      try {
        a.currentTime = 0;
        a.volume = 1;
        const p = a.play();
        if (p && p.catch) p.catch(onError);
      } catch (e) { onError(); }
    });
  }

  function wait(ms, token) {
    return new Promise(resolve => setTimeout(resolve, ms)).then(() => token === speechToken);
  }

  /** 顺序播放语音，互不重叠；可通过 cancelSpeech() 中断 */
  async function playSequence(items) {
    cancelSpeech();
    const token = speechToken;
    for (const item of items) {
      if (token !== speechToken) return;
      if (item.gap) {
        const ok = await wait(item.gap, token);
        if (!ok) return;
      }
      if (token !== speechToken) return;
      if (typeof item.onStart === 'function') item.onStart();
      await playOne(item, token);
    }
  }

  function letterFile(letter) { return letter; }
  function wordFile(key) { return key; }

  function preload(kind, file) {
    get(kind + ':' + file, BASE + kind + '/' + file + '.mp3');
  }

  return {
    unlock, setMuted, isMuted, playEffect, cancelSpeech, playSequence,
    letterFile, wordFile, fallbackSpeak, preload,
    /** 调试用：检查所有本地音频是否存在 */
    assetList(data) {
      const list = [];
      data.forEach(d => {
        list.push(BASE + 'letters/' + d.upper + '.mp3');
        list.push(BASE + 'words/' + d.key + '.mp3');
      });
      ['well_done', 'great_job', 'yay', 'super'].forEach(n => list.push(BASE + 'praise/' + n + '.mp3'));
      ['pop', 'jump', 'sparkle', 'slide', 'cheer'].forEach(n => list.push(BASE + 'effects/' + n + '.wav'));
      return list;
    }
  };
})();
