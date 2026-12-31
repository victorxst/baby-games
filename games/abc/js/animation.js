/* =====================================================================
   ABC 快乐乐园 · 字母角色生成与动画控制
   ===================================================================== */
window.ABCAnim = (function () {
  const FONT = "'Arial Rounded MT Bold', 'Comic Sans MS', 'Trebuchet MS', system-ui, sans-serif";
  let uid = 0;

  /** 生成有眼睛、嘴巴、小手小脚的 3D 卡通大写字母角色 */
  function buildLetterCharacter(item, tag = '') {
    const id = 'L' + item.upper + (tag || '') + (++uid);
    const fy = 162 + (item.faceY || 0);
    const narrow = !!item.narrow;
    const ex = narrow ? 21 : 32;     // 眼睛水平间距
    const bx = narrow ? 36 : 56;     // 腮红水平间距
    const sx = narrow ? 112 : 76;    // 手臂起点 x
    const lx = narrow ? 126 : 116;   // 腿起点 x
    const rx = 300 - lx;
    const handL = narrow ? 82 : 44;
    const handR = 300 - handL;
    const eyeR = narrow ? 13 : 15;
    const smileW = narrow ? 11 : 16;
    return `
<svg class="letter-svg" viewBox="0 0 300 340" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
  <defs>
    <linearGradient id="g-${id}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="${item.c1}"/>
      <stop offset="52%" stop-color="${item.c2}"/>
      <stop offset="100%" stop-color="${item.c3}"/>
    </linearGradient>
    <linearGradient id="s-${id}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity=".68"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <filter id="d-${id}" x="-25%" y="-25%" width="150%" height="150%">
      <feDropShadow dx="0" dy="9" stdDeviation="7" flood-color="${item.c3}" flood-opacity=".30"/>
    </filter>
  </defs>

  <ellipse class="char-shadow" cx="150" cy="320" rx="72" ry="12" fill="#5B6B7C" opacity=".18"/>

  <g class="char-limbs">
    <!-- 小手 -->
    <g class="arm arm-left" style="transform-origin:${sx + 10}px 196px">
      <path d="M${sx + 10} 196 Q${sx - 18} 206 ${handL} 184" fill="none" stroke="${item.c3}" stroke-width="17" stroke-linecap="round"/>
      <path d="M${sx + 10} 196 Q${sx - 18} 206 ${handL} 184" fill="none" stroke="${item.c2}" stroke-width="12" stroke-linecap="round"/>
      <circle cx="${handL}" cy="182" r="13" fill="${item.c1}" stroke="${item.c3}" stroke-width="3.5"/>
    </g>
    <g class="arm arm-right" style="transform-origin:${300 - sx - 10}px 196px">
      <path d="M${300 - sx - 10} 196 Q${300 - sx + 18} 206 ${handR} 184" fill="none" stroke="${item.c3}" stroke-width="17" stroke-linecap="round"/>
      <path d="M${300 - sx - 10} 196 Q${300 - sx + 18} 206 ${handR} 184" fill="none" stroke="${item.c2}" stroke-width="12" stroke-linecap="round"/>
      <circle cx="${handR}" cy="182" r="13" fill="${item.c1}" stroke="${item.c3}" stroke-width="3.5"/>
    </g>
    <!-- 小脚 -->
    <path d="M${lx} 242 L${lx - 4} 292" stroke="${item.c3}" stroke-width="16" stroke-linecap="round"/>
    <path d="M${lx} 242 L${lx - 4} 292" stroke="${item.c2}" stroke-width="11" stroke-linecap="round"/>
    <path d="M${rx} 242 L${rx + 4} 292" stroke="${item.c3}" stroke-width="16" stroke-linecap="round"/>
    <path d="M${rx} 242 L${rx + 4} 292" stroke="${item.c2}" stroke-width="11" stroke-linecap="round"/>
    <ellipse cx="${lx - 10}" cy="298" rx="19" ry="11" fill="#FFFDF7" stroke="${item.c3}" stroke-width="3.5"/>
    <ellipse cx="${rx + 10}" cy="298" rx="19" ry="11" fill="#FFFDF7" stroke="${item.c3}" stroke-width="3.5"/>
  </g>

  <g class="char-body" filter="url(#d-${id})">
    <!-- 3D 厚度 -->
    <text class="glyph" x="150" y="256" text-anchor="middle"
          font-family="${FONT}" font-size="230" font-weight="900"
          fill="${item.c3}" stroke="${item.c3}" stroke-width="15" stroke-linejoin="round" paint-order="stroke">${item.upper}</text>
    <!-- 主体 -->
    <text class="glyph" x="150" y="248" text-anchor="middle"
          font-family="${FONT}" font-size="230" font-weight="900"
          fill="url(#g-${id})" stroke="${item.c3}" stroke-width="11" stroke-linejoin="round" paint-order="stroke">${item.upper}</text>
    <!-- 顶部柔光 -->
    <text x="150" y="248" text-anchor="middle"
          font-family="${FONT}" font-size="230" font-weight="900"
          fill="url(#s-${id})" opacity=".45">${item.upper}</text>
  </g>

  <g class="char-face">
    <ellipse cx="${150 - bx}" cy="${fy + 22}" rx="11" ry="6.5" fill="#FF8E9B" opacity=".72"/>
    <ellipse cx="${150 + bx}" cy="${fy + 22}" rx="11" ry="6.5" fill="#FF8E9B" opacity=".72"/>
    <g class="eye eye-left" style="transform-origin:${150 - ex}px ${fy}px">
      <ellipse cx="${150 - ex}" cy="${fy}" rx="${eyeR}" ry="${eyeR + 3}" fill="#FFFFFF" stroke="${item.c3}" stroke-width="2"/>
      <circle cx="${150 - ex + 1.5}" cy="${fy + 2}" r="7.5" fill="#3A2B2B"/>
      <circle cx="${150 - ex - 1.5}" cy="${fy - 2}" r="3" fill="#FFFFFF"/>
    </g>
    <g class="eye eye-right" style="transform-origin:${150 + ex}px ${fy}px">
      <ellipse cx="${150 + ex}" cy="${fy}" rx="${eyeR}" ry="${eyeR + 3}" fill="#FFFFFF" stroke="${item.c3}" stroke-width="2"/>
      <circle cx="${150 + ex + 1.5}" cy="${fy + 2}" r="7.5" fill="#3A2B2B"/>
      <circle cx="${150 + ex - 1.5}" cy="${fy - 2}" r="3" fill="#FFFFFF"/>
    </g>
    <path d="M${150 - smileW} ${fy + 29} Q150 ${fy + 47} ${150 + smileW} ${fy + 29} Q150 ${fy + 35} ${150 - smileW} ${fy + 29} Z"
          fill="#7A3B3D" stroke="#5E2D2F" stroke-width="2" stroke-linejoin="round"/>
    <path d="M${150 - 6} ${fy + 38} Q150 ${fy + 44} ${150 + 6} ${fy + 38} Z" fill="#FF8E9B"/>
  </g>
</svg>`;
  }

  /** 小写字母小伙伴（带小表情） */
  function buildLowerBuddy(item) {
    const id = 'b' + item.lower + (++uid);
    return `
<svg class="buddy-svg" viewBox="0 0 130 150" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
  <defs>
    <linearGradient id="g-${id}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="${item.c1}"/><stop offset="100%" stop-color="${item.c2}"/>
    </linearGradient>
  </defs>
  <ellipse cx="65" cy="138" rx="34" ry="7" fill="#5B6B7C" opacity=".16"/>
  <text x="65" y="112" text-anchor="middle" font-family="${FONT}" font-size="122" font-weight="900"
        fill="${item.c3}" stroke="${item.c3}" stroke-width="10" stroke-linejoin="round" paint-order="stroke">${item.lower}</text>
  <text x="65" y="108" text-anchor="middle" font-family="${FONT}" font-size="122" font-weight="900"
        fill="url(#g-${id})" stroke="${item.c3}" stroke-width="7" stroke-linejoin="round" paint-order="stroke">${item.lower}</text>
  <circle cx="53" cy="74" r="4" fill="#3A2B2B"/><circle cx="77" cy="74" r="4" fill="#3A2B2B"/>
  <circle cx="52" cy="72.8" r="1.4" fill="#fff"/><circle cx="76" cy="72.8" r="1.4" fill="#fff"/>
  <ellipse cx="42" cy="84" rx="6" ry="3.5" fill="#FF8E9B" opacity=".7"/>
  <ellipse cx="88" cy="84" rx="6" ry="3.5" fill="#FF8E9B" opacity=".7"/>
  <path d="M59 85 Q65 92 71 85" fill="none" stroke="#7A3B3D" stroke-width="2.8" stroke-linecap="round"/>
</svg>`;
  }

  /** 重新触发一次性动画（支持快速连续点击） */
  function restart(el, cls, duration) {
    if (!el) return;
    el.classList.remove(cls);
    void el.offsetWidth;
    el.classList.add(cls);
    if (el._animTimers && el._animTimers[cls]) clearTimeout(el._animTimers[cls]);
    el._animTimers = el._animTimers || {};
    el._animTimers[cls] = setTimeout(() => el.classList.remove(cls), duration);
  }

  function letterPop(el) { restart(el, 'is-pop', 950); }
  function letterTap(el, combo) { restart(el, combo >= 3 ? 'is-spin' : 'is-jump', combo >= 3 ? 1100 : 720); }
  function objectPop(el) { restart(el, 'is-pop', 850); }
  function objectTap(el) { restart(el, 'is-jump-spin', 950); }
  function setIdle(el, on) { if (el) el.classList.toggle('is-idle', !!on); }

  /** 点击时的星星 / 彩色纸屑小爆炸 */
  function stars(layer, x, y, count = 9) {
    if (!layer) return;
    const box = layer.getBoundingClientRect();
    const cx = x - box.left;
    const cy = y - box.top;
    const colors = ['#FFD65C', '#FF8E9B', '#8CD9FF', '#A4E6A6', '#C9A6FF', '#FFAE6B'];
    for (let i = 0; i < count; i++) {
      const el = document.createElement('span');
      el.className = 'star-particle';
      const angle = (Math.PI * 2 * i) / count + (Math.random() - 0.5) * 0.4;
      const dist = 65 + Math.random() * 65;
      el.style.left = cx + 'px';
      el.style.top = cy + 'px';
      el.style.setProperty('--dx', Math.cos(angle) * dist + 'px');
      el.style.setProperty('--dy', Math.sin(angle) * dist + 'px');
      el.style.setProperty('--rot', (Math.random() * 520 - 260) + 'deg');
      el.style.background = colors[i % colors.length];
      el.style.animationDelay = (Math.random() * 0.06) + 's';
      layer.appendChild(el);
      setTimeout(() => el.remove(), 950);
    }
  }

  return { buildLetterCharacter, buildLowerBuddy, restart, letterPop, letterTap, objectPop, objectTap, setIdle, stars };
})();
