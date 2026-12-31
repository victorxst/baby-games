/* =====================================================================
   字母消消乐 · 统一消除动画接口
   playMatchAnimation(letter, positions, onDone)
   - 根据字母自动调用对应的专属动画（A~Z 共 26 套）
   - 两张卡片各生成一个角色，动画限制在各自卡片范围内，不遮挡其他字母
   - 任何资源加载失败都会切换通用消除动画，并按固定时长回调，绝不卡住游戏
   ===================================================================== */
window.POPAnim = (function () {
  const DATA = window.POP_DATA;
  const DURATION = 1180;   // 与 animations.css 中动画时长一致
  const CLEANUP_MS = 1320; // 略长于动画，留一点余量

  const FALLBACK_SVG = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">' +
    '<path d="M100 26 L120 72 L170 78 L133 112 L143 162 L100 138 L57 162 L67 112 L30 78 L80 72 Z" ' +
    'fill="#FFE27A" stroke="#5B4A54" stroke-width="5" stroke-linejoin="round"/>' +
    '<circle cx="87" cy="100" r="5" fill="#46353F"/><circle cx="113" cy="100" r="5" fill="#46353F"/>' +
    '<path d="M88 116 Q100 128 112 116" fill="none" stroke="#5B4A54" stroke-width="4" stroke-linecap="round"/>' +
    '</svg>'
  );

  function makeCharacter(letter, rect) {
    const item = DATA.BY_LETTER[letter];
    const el = document.createElement('div');
    el.className = 'fx-char ' + ((item && item.animation) || 'fx-anim-generic');
    el.style.left = rect.left + 'px';
    el.style.top = rect.top + 'px';
    el.style.width = rect.width + 'px';
    el.style.height = rect.height + 'px';

    const img = document.createElement('img');
    img.alt = '';
    img.draggable = false;
    img.src = (item && item.svg) || FALLBACK_SVG;
    img.addEventListener('error', () => {
      if (img.src === FALLBACK_SVG) return;
      el.classList.remove((item && item.animation) || 'fx-anim-generic');
      el.classList.add('fx-anim-generic');
      img.src = FALLBACK_SVG;
    });
    el.appendChild(img);
    return el;
  }

  /**
   * @param {string} letter 配对字母 A-Z
   * @param {DOMRect|Array<DOMRect>|Array<{left,top,width,height}>} position 一张或两张卡片的位置
   * @param {Function} [onDone] 动画结束回调（必定调用一次）
   */
  function playMatchAnimation(letter, position, onDone) {
    const layer = document.getElementById('fxLayer');
    const list = Array.isArray(position) ? position : [position];
    const nodes = [];
    let finished = false;

    function done() {
      if (finished) return;
      finished = true;
      nodes.forEach(n => { if (n.parentNode) n.parentNode.removeChild(n); });
      if (typeof onDone === 'function') onDone();
    }

    try {
      list.filter(Boolean).forEach(rect => {
        const node = makeCharacter(letter, rect);
        layer.appendChild(node);
        nodes.push(node);
      });
    } catch (e) {
      console.warn('[字母消消乐 动画回退]', e);
      if (nodes.length === 0 && layer) {
        const rect = (list[0] || { left: window.innerWidth / 2 - 60, top: window.innerHeight / 2 - 60, width: 120, height: 120 });
        const node = makeCharacter(null, rect);
        layer.appendChild(node);
        nodes.push(node);
      }
    }

    // 用定时器而非 animationend 结束流程：即使浏览器跳过动画或图片加载失败也不会卡住
    setTimeout(done, CLEANUP_MS);
    return done;
  }

  /** 庆祝画面：彩色星星 + 泡泡 */
  function celebrate(container) {
    const colors = ['#FF9EB5', '#FFE27A', '#9BD8FF', '#A6E6B8', '#D8BAFF', '#FFC48A'];
    const frag = document.createDocumentFragment();
    for (let i = 0; i < 26; i++) {
      const isStar = i % 3 !== 0;
      const el = document.createElement('div');
      el.className = 'cele-piece ' + (isStar ? 'cele-star' : 'cele-bubble');
      el.style.left = (4 + Math.random() * 92) + '%';
      el.style.top = (10 + Math.random() * 90) + '%';
      el.style.background = colors[i % colors.length];
      el.style.animationDelay = (Math.random() * 1.8) + 's';
      el.style.animationDuration = (2.6 + Math.random() * 1.8) + 's';
      if (isStar) {
        el.style.setProperty('--star-color', colors[i % colors.length]);
      } else {
        el.style.width = el.style.height = (14 + Math.random() * 16) + 'px';
      }
      frag.appendChild(el);
    }
    container.appendChild(frag);
  }

  return { playMatchAnimation, celebrate, DURATION, CLEANUP_MS };
})();
