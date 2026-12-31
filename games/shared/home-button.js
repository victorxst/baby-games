/* =====================================================================
   宝宝乐园 · 通用「返回首页」按钮
   ---------------------------------------------------------------------
   用法（所有小游戏页面都必须引入，放在 </body> 之前）：
     <script src="../shared/home-button.js"></script>      // games/<游戏名>/index.html
     <script src="shared/home-button.js"></script>         // games/xxx.html
   脚本会自动在页面左上角注入一个「首页」按钮，点击直接回到站点首页 index.html。
   按钮定位在左上角，页面左上角若已有其他控件，请用 var(--bgh-w) 预留空间：
     left: calc(原位置 + var(--bgh-w, 0px) + 间距)
   ===================================================================== */
(function () {
  if (window.__bgHomeButtonReady) return;
  window.__bgHomeButtonReady = true;

  var current = document.currentScript;
  if (!current) {
    var all = document.querySelectorAll('script[src*="home-button.js"]');
    current = all[all.length - 1];
  }

  /* 由脚本位置反推站点首页，兼容 games/<游戏>/index.html 与 games/xxx.html */
  var base = current && current.src ? current.src : location.href;
  var homeUrl = new URL('../../index.html', base).href;

  var css = [
    ':root {',
    '  --bgh-h: clamp(44px, min(7.2vh, 9vw), 62px);',
    '  --bgh-w: calc(var(--bgh-h) + 52px);',
    '}',
    '.bgh-btn {',
    '  position: fixed;',
    '  top: max(10px, env(safe-area-inset-top));',
    '  left: max(10px, env(safe-area-inset-left));',
    '  z-index: 2147483000;',
    '  box-sizing: border-box;',
    '  width: var(--bgh-w);',
    '  height: var(--bgh-h);',
    '  padding: 0 6px;',
    '  display: inline-flex;',
    '  align-items: center;',
    '  justify-content: center;',
    '  gap: 5px;',
    '  border: 3px solid #FFFFFF;',
    '  border-radius: 999px;',
    '  background: rgba(255, 255, 255, .95);',
    '  color: #FF7B62;',
    '  font-family: "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Arial Rounded MT Bold", "Comic Sans MS", system-ui, sans-serif;',
    '  font-size: clamp(15px, 2.2vh, 19px);',
    '  font-weight: 900;',
    '  line-height: 1;',
    '  letter-spacing: .04em;',
    '  text-decoration: none;',
    '  white-space: nowrap;',
    '  box-shadow: 0 4px 0 rgba(110, 104, 140, .14), 0 8px 16px rgba(110, 104, 140, .14);',
    '  cursor: pointer;',
    '  -webkit-tap-highlight-color: transparent;',
    '  -webkit-user-select: none;',
    '  user-select: none;',
    '  touch-action: manipulation;',
    '  transition: transform .12s ease, box-shadow .12s ease;',
    '}',
    '.bgh-btn:hover { transform: translateY(-2px); }',
    '.bgh-btn:active { transform: translateY(3px); box-shadow: 0 1px 0 rgba(110, 104, 140, .14), 0 3px 8px rgba(110, 104, 140, .12); }',
    '.bgh-btn:focus-visible { outline: 3px solid #FFC53D; outline-offset: 2px; }',
    '.bgh-btn svg { width: calc(var(--bgh-h) * .5); height: calc(var(--bgh-h) * .5); flex: 0 0 auto; display: block; }',
    '@media (max-width: 560px), (max-height: 430px) and (max-width: 700px) {',
    '  :root { --bgh-w: var(--bgh-h); }',
    '  .bgh-btn { padding: 0; }',
    '  .bgh-btn span { display: none; }',
    '}',
    '@media (prefers-reduced-motion: reduce) {',
    '  .bgh-btn { transition: none; }',
    '}'
  ].join('\n');

  var style = document.createElement('style');
  style.id = 'bg-home-button-style';
  style.textContent = css;
  (document.head || document.documentElement).appendChild(style);

  var link = document.createElement('a');
  link.id = 'bgHomeBtn';
  link.className = 'bgh-btn';
  link.href = homeUrl;
  link.setAttribute('aria-label', '返回首页');
  link.setAttribute('title', '返回首页');
  link.innerHTML =
    '<svg viewBox="0 0 32 32" fill="none" stroke="#FF7B62" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' +
      '<path d="M4.5 15.2 16 5.4l11.5 9.8" fill="#FFD9CC"/>' +
      '<path d="M7.6 14.6V26h16.8V14.6" fill="#FFFFFF"/>' +
      '<path d="M13 26v-6.6a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1V26" fill="#FFB39E"/>' +
    '</svg>' +
    '<span>首页</span>';

  function mount() {
    if (!document.body) return;
    document.body.appendChild(link);
  }
  if (document.body) mount();
  else document.addEventListener('DOMContentLoaded', mount, { once: true });
})();
