/* =====================================================================
   数字动物乐园 · 数字角色 SVG 生成与动画控制
   ===================================================================== */
window.ZooAnim = (function () {
  const FONT = "'Arial Rounded MT Bold', 'Comic Sans MS', 'Trebuchet MS', system-ui, sans-serif";
  let uid = 0;

  /** 生成带大眼睛、笑脸、小手小脚的 3D 圆润数字角色 */
  function buildNumberCharacter(item, tag = '') {
    const id = 'N' + item.n + (tag || '') + (++uid);
    const fy = 112 + (item.faceY || 0);
    const ex = item.ex || 18;
    const bx = item.bx || 30;
    const narrow = !!item.narrow;
    const ax = narrow ? 62 : 34;     // 手臂起点
    const hx = narrow ? 36 : 12;     // 小手位置
    const lx = narrow ? 84 : 76;     // 小脚起点
    const rx = 200 - lx;
    const eyeR = narrow ? 10 : 11.5;

    return `
<svg class="num-svg" viewBox="0 0 200 230" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
  <defs>
    <linearGradient id="g-${id}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="${item.c1}"/>
      <stop offset="52%" stop-color="${item.c2}"/>
      <stop offset="100%" stop-color="${item.c3}"/>
    </linearGradient>
    <linearGradient id="s-${id}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity=".70"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <filter id="d-${id}" x="-25%" y="-25%" width="150%" height="150%">
      <feDropShadow dx="0" dy="7" stdDeviation="5" flood-color="${item.c3}" flood-opacity=".28"/>
    </filter>
  </defs>

  <ellipse cx="100" cy="216" rx="52" ry="9" fill="#5B6B7C" opacity=".16"/>

  <g class="char-limbs">
    <path d="M${ax} 150 Q${ax - 16} 156 ${hx} 138" fill="none" stroke="${item.c3}" stroke-width="12" stroke-linecap="round"/>
    <path d="M${ax} 150 Q${ax - 16} 156 ${hx} 138" fill="none" stroke="${item.c2}" stroke-width="8" stroke-linecap="round"/>
    <circle cx="${hx}" cy="136" r="9" fill="${item.c1}" stroke="${item.c3}" stroke-width="2.6"/>
    <path d="M${200 - ax} 150 Q${216 - ax} 156 ${200 - hx} 138" fill="none" stroke="${item.c3}" stroke-width="12" stroke-linecap="round"/>
    <path d="M${200 - ax} 150 Q${216 - ax} 156 ${200 - hx} 138" fill="none" stroke="${item.c2}" stroke-width="8" stroke-linecap="round"/>
    <circle cx="${200 - hx}" cy="136" r="9" fill="${item.c1}" stroke="${item.c3}" stroke-width="2.6"/>
    <path d="M${lx} 186 L${lx - 3} 206" stroke="${item.c3}" stroke-width="11" stroke-linecap="round"/>
    <path d="M${lx} 186 L${lx - 3} 206" stroke="${item.c2}" stroke-width="7" stroke-linecap="round"/>
    <path d="M${rx} 186 L${rx + 3} 206" stroke="${item.c3}" stroke-width="11" stroke-linecap="round"/>
    <path d="M${rx} 186 L${rx + 3} 206" stroke="${item.c2}" stroke-width="7" stroke-linecap="round"/>
    <ellipse cx="${lx - 7}" cy="209" rx="13" ry="7.5" fill="#FFFDF7" stroke="${item.c3}" stroke-width="2.6"/>
    <ellipse cx="${rx + 7}" cy="209" rx="13" ry="7.5" fill="#FFFDF7" stroke="${item.c3}" stroke-width="2.6"/>
  </g>

  <g filter="url(#d-${id})">
    <text x="100" y="184" text-anchor="middle" font-family="${FONT}" font-size="178" font-weight="900"
          fill="${item.c3}" stroke="${item.c3}" stroke-width="15" stroke-linejoin="round" paint-order="stroke">${item.n}</text>
    <text x="100" y="179" text-anchor="middle" font-family="${FONT}" font-size="178" font-weight="900"
          fill="url(#g-${id})" stroke="${item.c3}" stroke-width="9" stroke-linejoin="round" paint-order="stroke">${item.n}</text>
    <text x="100" y="179" text-anchor="middle" font-family="${FONT}" font-size="178" font-weight="900"
          fill="url(#s-${id})" opacity=".38">${item.n}</text>
  </g>

  <g class="char-face">
    <ellipse cx="${100 - bx}" cy="${fy + 17}" rx="8.5" ry="5" fill="#FF8E9B" opacity=".72"/>
    <ellipse cx="${100 + bx}" cy="${fy + 17}" rx="8.5" ry="5" fill="#FF8E9B" opacity=".72"/>
    <ellipse cx="${100 - ex}" cy="${fy}" rx="${eyeR}" ry="${eyeR + 2.5}" fill="#FFFFFF" stroke="${item.c3}" stroke-width="1.6"/>
    <circle cx="${100 - ex + 1.2}" cy="${fy + 1.5}" r="6.2" fill="#3A2B2B"/>
    <circle cx="${100 - ex - 1.2}" cy="${fy - 2}" r="2.4" fill="#FFFFFF"/>
    <ellipse cx="${100 + ex}" cy="${fy}" rx="${eyeR}" ry="${eyeR + 2.5}" fill="#FFFFFF" stroke="${item.c3}" stroke-width="1.6"/>
    <circle cx="${100 + ex + 1.2}" cy="${fy + 1.5}" r="6.2" fill="#3A2B2B"/>
    <circle cx="${100 + ex - 1.2}" cy="${fy - 2}" r="2.4" fill="#FFFFFF"/>
    <path d="M${100 - 12} ${fy + 23} Q100 ${fy + 38} ${100 + 12} ${fy + 23} Q100 ${fy + 29} ${100 - 12} ${fy + 23} Z"
          fill="#7A3B3D" stroke="#5E2D2F" stroke-width="1.6" stroke-linejoin="round"/>
    <path d="M${100 - 4} ${fy + 30} Q100 ${fy + 35} ${100 + 4} ${fy + 30} Z" fill="#FF8E9B"/>
  </g>
</svg>`;
  }

  /** 重新触发一次性动画，支持快速连点 */
  function restart(el, cls, duration) {
    if (!el) return;
    el.classList.remove(cls);
    void el.offsetWidth;
    el.classList.add(cls);
    if (el._timers && el._timers[cls]) clearTimeout(el._timers[cls]);
    el._timers = el._timers || {};
    el._timers[cls] = setTimeout(() => el.classList.remove(cls), duration);
  }

  /** 点击处的星星 / 泡泡碎片小爆炸 */
  function burst(layer, x, y, count = 9, type = 'star') {
    if (!layer) return;
    const box = layer.getBoundingClientRect();
    const cx = x - box.left;
    const cy = y - box.top;
    const colors = ['#FFD65C', '#FF8E9B', '#8CD9FF', '#A4E6A6', '#C9A6FF', '#FFAE6B'];
    for (let i = 0; i < count; i++) {
      const el = document.createElement('span');
      el.className = type === 'bubble' ? 'bubble-bit' : 'star-particle';
      const angle = (Math.PI * 2 * i) / count + (Math.random() - 0.5) * 0.45;
      const dist = 55 + Math.random() * 70;
      el.style.left = cx + 'px';
      el.style.top = cy + 'px';
      el.style.setProperty('--dx', Math.cos(angle) * dist + 'px');
      el.style.setProperty('--dy', Math.sin(angle) * dist + 'px');
      el.style.setProperty('--rot', (Math.random() * 500 - 250) + 'deg');
      if (type === 'bubble') el.style.background = colors[i % colors.length];
      else el.style.background = colors[i % colors.length];
      el.style.animationDelay = (Math.random() * 0.05) + 's';
      layer.appendChild(el);
      setTimeout(() => el.remove(), 1000);
    }
  }

  return { buildNumberCharacter, restart, burst };
})();
