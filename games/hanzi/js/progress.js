/* =====================================================================
   汉字小乐园 · 轻量进度保存
   - 只记录「看过哪些字 / 逛过哪些主题 / 上次玩到哪里 / 声音开关」
   - 不记分数、不做解锁门槛、不催促、不生成任务
   ===================================================================== */
window.HanziProgress = (function () {
  const KEY = 'baby_hanzi_paradise_v1';
  const DEFAULT = {
    chars: [],
    stages: [],
    lastStage: 1,
    lastScene: 'discovery',
    lastChar: 1,
    muted: false
  };

  let state = load();

  function load() {
    try {
      const raw = localStorage.getItem(KEY);
      if (!raw) return { ...DEFAULT, chars: [], stages: [] };
      const parsed = JSON.parse(raw);
      return {
        chars: Array.isArray(parsed.chars) ? parsed.chars : [],
        stages: Array.isArray(parsed.stages) ? parsed.stages : [],
        lastStage: Number(parsed.lastStage) || 1,
        lastScene: parsed.lastScene || 'discovery',
        lastChar: Number(parsed.lastChar) || 1,
        muted: !!parsed.muted
      };
    } catch (e) {
      return { ...DEFAULT, chars: [], stages: [] };
    }
  }

  function save() {
    try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {}
  }

  function touchChar(id) {
    id = Number(id);
    if (!state.chars.includes(id)) { state.chars.push(id); save(); }
  }
  function touchStage(id) {
    id = Number(id);
    if (!state.stages.includes(id)) { state.stages.push(id); save(); }
  }
  function setPosition(stageId, sceneKey, charId) {
    let changed = false;
    if (state.lastStage !== stageId) { state.lastStage = stageId; changed = true; }
    if (state.lastScene !== sceneKey) { state.lastScene = sceneKey; changed = true; }
    if (charId && state.lastChar !== charId) { state.lastChar = charId; changed = true; }
    if (changed) save();
  }
  function setMuted(v) { state.muted = !!v; save(); }

  return {
    get: () => state,
    touchChar, touchStage, setPosition, setMuted,
    hasChar: id => state.chars.includes(Number(id)),
    hasStage: id => state.stages.includes(Number(id)),
    charCount: () => state.chars.length,
    stageCount: () => state.stages.length
  };
})();
