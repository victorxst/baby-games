# -*- coding: utf-8 -*-
"""生成「字母消消乐」26 个字母的专属卡通角色 SVG。

每个角色为独立 SVG 文件（assets/animations/A.svg ~ Z.svg），
内置该角色自身的小动作 CSS（扇翅膀、吐泡泡、晃触手等），
配合 animations.css 中 26 套整体运动动画，保证 26 个字母各不相同。
全部为本地矢量素材，无外部依赖，离线可用。

运行：python tools/build_art.py
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "animations")

INK = "#5B4A54"
BLUSH = "#FF9AA8"
EYE = "#46353F"


def face(cx, cy, scale=1.0, blush_dx=20, eye_dx=10, mouth="smile"):
    """通用可爱表情：大眼睛 + 高光 + 腮红 + 微笑"""
    s = scale
    bd = blush_dx * s
    ed = eye_dx * s
    er = 5.2 * s
    mouth_svg = (
        f'<path d="M{cx - 9*s:.1f} {cy + 13*s:.1f} Q{cx:.1f} {cy + 23*s:.1f} {cx + 9*s:.1f} {cy + 13*s:.1f}" '
        f'fill="none" stroke="{INK}" stroke-width="{3.2*s:.1f}" stroke-linecap="round"/>'
        if mouth == "smile" else
        f'<path d="M{cx - 7*s:.1f} {cy + 14*s:.1f} Q{cx:.1f} {cy + 23*s:.1f} {cx + 7*s:.1f} {cy + 14*s:.1f} Z" '
        f'fill="#FF8E9B" stroke="{INK}" stroke-width="{2*s:.1f}"/>'
    )
    return f'''<g class="f">
    <ellipse cx="{cx-bd:.1f}" cy="{cy+8*s:.1f}" rx="{7.5*s:.1f}" ry="{4.5*s:.1f}" fill="{BLUSH}" opacity=".75"/>
    <ellipse cx="{cx+bd:.1f}" cy="{cy+8*s:.1f}" rx="{7.5*s:.1f}" ry="{4.5*s:.1f}" fill="{BLUSH}" opacity=".75"/>
    <circle cx="{cx-ed:.1f}" cy="{cy:.1f}" r="{er:.1f}" fill="{EYE}"/>
    <circle cx="{cx+ed:.1f}" cy="{cy:.1f}" r="{er:.1f}" fill="{EYE}"/>
    <circle cx="{cx-ed-1.7*s:.1f}" cy="{cy-2*s:.1f}" r="{2*s:.1f}" fill="#fff"/>
    <circle cx="{cx+ed-1.7*s:.1f}" cy="{cy-2*s:.1f}" r="{2*s:.1f}" fill="#fff"/>
    {mouth_svg}
  </g>'''


def svg(body, css="", title=""):
    style = f"<style>{css}</style>" if css.strip() else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" role="img" aria-label="{title}">
  {style}
  <g stroke="{INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">
{body}
  </g>
</svg>
'''


ART = {}

# A · 蝴蝶飞舞
ART["A"] = svg(f'''  <g class="wing wing-l">
    <path d="M96 96 C58 42 18 48 28 88 C34 112 66 118 96 104 Z" fill="#FFB3D1"/>
    <path d="M96 108 C58 118 30 140 46 160 C64 178 90 148 98 118 Z" fill="#FFD0E4"/>
    <circle cx="56" cy="82" r="8" fill="#FFF3B0" stroke="none"/>
    <circle cx="64" cy="140" r="6" fill="#FFF3B0" stroke="none"/>
  </g>
  <g class="wing wing-r">
    <path d="M104 96 C142 42 182 48 172 88 C166 112 134 118 104 104 Z" fill="#FFB3D1"/>
    <path d="M104 108 C142 118 170 140 154 160 C136 178 110 148 102 118 Z" fill="#FFD0E4"/>
    <circle cx="144" cy="82" r="8" fill="#FFF3B0" stroke="none"/>
    <circle cx="136" cy="140" r="6" fill="#FFF3B0" stroke="none"/>
  </g>
  <path d="M92 66 Q84 42 72 38M108 66 Q116 42 128 38" fill="none"/>
  <circle cx="72" cy="37" r="5" fill="#FFD35C"/>
  <circle cx="128" cy="37" r="5" fill="#FFD35C"/>
  <ellipse cx="100" cy="108" rx="14" ry="40" fill="#FFE29E"/>
  {face(100, 88, .78, 13, 6)}''',
    ".wing-l{transform-origin:96px 104px;animation:fl 0.22s ease-in-out infinite alternate}"
    ".wing-r{transform-origin:104px 104px;animation:fr 0.22s ease-in-out infinite alternate}"
    "@keyframes fl{from{transform:scaleX(1)}to{transform:scaleX(.55)}}"
    "@keyframes fr{from{transform:scaleX(1)}to{transform:scaleX(.55)}}", "蝴蝶")

# B · 气球升空
ART["B"] = svg(f'''  <path d="M100 146 Q108 166 96 184" fill="none" stroke="#8C7A86" stroke-width="3"/>
  <path d="M90 152 L100 146 L110 152" fill="#FF8FA3"/>
  <ellipse cx="100" cy="86" rx="52" ry="62" fill="#9BD8FF"/>
  <path d="M78 44 Q66 64 70 88" fill="none" stroke="#fff" stroke-width="7" opacity=".8"/>
  {face(100, 86, 1.05, 22, 12)}''', "", "气球")

# C · 小鸡出壳
ART["C"] = svg(f'''  <path d="M46 128 C46 164 72 178 100 178 C128 178 154 164 154 128 Z" fill="#FFF6E0"/>
  <path d="M46 128 L62 140 L78 126 L94 142 L110 126 L126 140 L142 126 L154 136" fill="none"/>
  <circle cx="100" cy="98" r="42" fill="#FFE27A"/>
  <path d="M96 56 Q100 42 112 44" fill="none" stroke="#F2A93B" stroke-width="4"/>
  <path d="M84 58 Q90 46 100 48" fill="none" stroke="#F2A93B" stroke-width="4"/>
  <path d="M140 100 L158 106 L140 114 Z" fill="#FFA64D"/>
  {face(100, 96, .92, 18, 10, "open")}''', "", "小鸡出壳")

# D · 恐龙蹦跳
ART["D"] = svg(f'''  <path d="M132 138 Q170 142 176 112 Q160 118 146 110" fill="#7CD9A0"/>
  <path d="M62 128 A38 38 0 0 1 138 128 L138 156 A38 18 0 0 1 62 156 Z" fill="#7CD9A0"/>
  <ellipse cx="100" cy="100" rx="36" ry="32" fill="#8EE4B0"/>
  <path d="M78 70 L72 56 L90 66 L96 50 L108 64 L122 54 L120 72" fill="#FFD35C"/>
  <rect x="78" y="152" width="16" height="22" rx="8" fill="#6ECB92"/>
  <rect x="108" y="152" width="16" height="22" rx="8" fill="#6ECB92"/>
  <ellipse cx="132" cy="102" rx="4" ry="3" fill="#fff" stroke="none"/>
  {face(98, 96, .85, 16, 9)}''', "", "小恐龙")

# E · 彩虹与星星
ART["E"] = svg(f'''  <path d="M26 152 A74 74 0 0 1 174 152" fill="none" stroke="#FF9E9E" stroke-width="15"/>
  <path d="M41 152 A59 59 0 0 1 159 152" fill="none" stroke="#FFD98E" stroke-width="15"/>
  <path d="M56 152 A44 44 0 0 1 144 152" fill="none" stroke="#A6E6B8" stroke-width="15"/>
  <path d="M71 152 A29 29 0 0 1 129 152" fill="none" stroke="#9CD6FF" stroke-width="15"/>
  <g class="st1"><path d="M100 36 L106 52 L122 58 L106 64 L100 80 L94 64 L78 58 L94 52 Z" fill="#FFE27A"/></g>
  <g class="st2"><path d="M36 108 L39 117 L48 120 L39 123 L36 132 L33 123 L24 120 L33 117 Z" fill="#FFE27A"/></g>
  <g class="st3"><path d="M164 108 L167 117 L176 120 L167 123 L164 132 L161 123 L152 120 L161 117 Z" fill="#FFE27A"/></g>
  {face(100, 122, .7, 13, 7)}''',
    ".st1,.st2,.st3{animation:tw .9s ease-in-out infinite alternate;transform-origin:center}"
    ".st2{animation-delay:.2s}.st3{animation-delay:.4s}"
    "@keyframes tw{from{transform:scale(.85) rotate(-10deg)}to{transform:scale(1.15) rotate(10deg)}}", "彩虹星星")

# F · 火箭发射
ART["F"] = svg(f'''  <g class="flame">
    <path d="M84 146 Q100 184 116 146 Z" fill="#FF9C59"/>
    <path d="M92 146 Q100 172 108 146 Z" fill="#FFE27A"/>
  </g>
  <path d="M72 126 L50 146 L72 146 Z" fill="#FF8FA3"/>
  <path d="M128 126 L150 146 L128 146 Z" fill="#FF8FA3"/>
  <path d="M100 24 C130 52 134 106 128 146 L72 146 C66 106 70 52 100 24 Z" fill="#FFF8F0"/>
  <path d="M100 24 C116 40 124 58 127 78 L73 78 C76 58 84 40 100 24 Z" fill="#FF8FA3"/>
  <circle cx="100" cy="104" r="21" fill="#9BD8FF"/>
  {face(100, 104, .72, 14, 7)}''',
    ".flame{transform-origin:100px 146px;animation:flm .18s ease-in-out infinite alternate}"
    "@keyframes flm{from{transform:scaleY(.75)}to{transform:scaleY(1.2)}}", "小火箭")

# G · 青蛙跳跃
ART["G"] = svg(f'''  <ellipse cx="100" cy="166" rx="66" ry="18" fill="#8CD99A"/>
  <path d="M118 166 L134 156 L146 166" fill="#A6E6B8"/>
  <path d="M56 138 Q44 156 62 162 M144 138 Q156 156 138 162" fill="none"/>
  <ellipse cx="68" cy="148" rx="18" ry="11" fill="#7CD994"/>
  <ellipse cx="132" cy="148" rx="18" ry="11" fill="#7CD994"/>
  <ellipse cx="100" cy="118" rx="46" ry="38" fill="#8CE4A4"/>
  <ellipse cx="100" cy="134" rx="30" ry="20" fill="#D9F7D6" stroke="none"/>
  <circle cx="78" cy="78" r="18" fill="#8CE4A4"/>
  <circle cx="122" cy="78" r="18" fill="#8CE4A4"/>
  <circle cx="78" cy="78" r="10" fill="#fff"/>
  <circle cx="122" cy="78" r="10" fill="#fff"/>
  <circle cx="80" cy="79" r="5" fill="{EYE}"/><circle cx="120" cy="79" r="5" fill="{EYE}"/>
  <ellipse cx="62" cy="112" rx="7" ry="4" fill="{BLUSH}" stroke="none"/>
  <ellipse cx="138" cy="112" rx="7" ry="4" fill="{BLUSH}" stroke="none"/>
  <path d="M84 112 Q100 126 116 112" fill="none" stroke="{INK}" stroke-width="3.5"/>''', "", "小青蛙")

# H · 爱心跳动
ART["H"] = svg(f'''  <path d="M100 164 C54 132 30 106 30 78 C30 52 50 38 72 38 C86 38 95 46 100 56 C105 46 114 38 128 38 C150 38 170 52 170 78 C170 106 146 132 100 164 Z" fill="#FF9EB5"/>
  <path d="M58 62 Q66 50 80 52" fill="none" stroke="#fff" stroke-width="7" opacity=".7"/>
  {face(100, 96, 1.05, 24, 13)}''', "", "爱心")

# I · 冰淇淋
ART["I"] = svg(f'''  <path d="M70 118 L100 180 L130 118 Z" fill="#F4C27E"/>
  <path d="M80 134 L120 134M88 150 L112 150" stroke="#D69B56" stroke-width="3"/>
  <circle cx="100" cy="104" r="36" fill="#FFD0E4"/>
  <circle cx="80" cy="78" r="24" fill="#FFF3B8"/>
  <circle cx="120" cy="78" r="24" fill="#B8E8FF"/>
  <circle cx="100" cy="60" r="22" fill="#FFD0E4"/>
  <circle cx="100" cy="38" r="9" fill="#FF7B8A"/>
  <path d="M100 30 Q106 20 114 20" fill="none" stroke="#6BBF7A" stroke-width="3"/>
  {face(100, 102, .85, 17, 9)}''', "", "冰淇淋")

# J · 水母漂浮
ART["J"] = svg(f'''  <g class="tent">
    <path d="M66 118 Q58 148 68 174M86 122 Q80 154 88 180M114 122 Q120 154 112 180M134 118 Q142 148 132 174" fill="none" stroke="#C79BFF" stroke-width="7"/>
  </g>
  <path d="M42 112 C42 60 66 36 100 36 C134 36 158 60 158 112 C140 124 122 112 100 120 C78 112 60 124 42 112 Z" fill="#D8BAFF"/>
  <path d="M62 62 Q74 48 88 48" fill="none" stroke="#fff" stroke-width="6" opacity=".7"/>
  {face(100, 86, .95, 20, 11)}''',
    ".tent{transform-origin:100px 118px;animation:sw .7s ease-in-out infinite alternate}"
    "@keyframes sw{from{transform:rotate(-5deg)}to{transform:rotate(5deg)}}", "水母")

# K · 袋鼠跳跃
ART["K"] = svg(f'''  <path d="M126 148 Q166 154 176 126 Q160 132 140 122" fill="#F4B174"/>
  <ellipse cx="104" cy="132" rx="34" ry="38" fill="#F4B174"/>
  <ellipse cx="104" cy="140" rx="20" ry="22" fill="#FFE2BE" stroke="none"/>
  <ellipse cx="92" cy="78" rx="28" ry="26" fill="#F4B174"/>
  <path d="M76 58 L66 26 L88 48M108 56 L120 26 L122 58" fill="#F4B174"/>
  <path d="M80 50 L74 34 L88 48M110 50 L118 34 L120 52" fill="#FFC8B0" stroke="none"/>
  <ellipse cx="74" cy="168" rx="16" ry="9" fill="#F4B174"/>
  <ellipse cx="130" cy="168" rx="18" ry="9" fill="#F4B174"/>
  <circle cx="124" cy="72" r="8" fill="#FFF8F0"/>
  {face(88, 80, .75, 14, 7)}''', "", "袋鼠")

# L · 瓢虫飞行
ART["L"] = svg(f'''  <g class="lw">
    <path d="M98 100 C66 52 26 58 34 92 C40 114 72 118 98 108 Z" fill="#FFF6E6"/>
    <path d="M102 100 C134 52 174 58 166 92 C160 114 128 118 102 108 Z" fill="#FFF6E6"/>
  </g>
  <ellipse cx="100" cy="114" rx="42" ry="46" fill="#FF7B69"/>
  <path d="M100 70 L100 158" stroke="{INK}" stroke-width="3.5"/>
  <ellipse cx="100" cy="70" rx="20" ry="16" fill="#4A3E48"/>
  <circle cx="80" cy="108" r="8" fill="#4A3E48"/><circle cx="120" cy="108" r="8" fill="#4A3E48"/>
  <circle cx="82" cy="136" r="7" fill="#4A3E48"/><circle cx="118" cy="136" r="7" fill="#4A3E48"/>
  <path d="M92 56 Q86 42 78 40M108 56 Q114 42 122 40" fill="none"/>
  <circle cx="78" cy="39" r="4" fill="{INK}"/><circle cx="122" cy="39" r="4" fill="{INK}"/>
  {face(100, 84, .68, 12, 6)}''',
    ".lw{transform-origin:100px 104px;animation:lf .18s ease-in-out infinite alternate}"
    "@keyframes lf{from{transform:scaleY(1)}to{transform:scaleY(.55)}}", "瓢虫")

# M · 月亮眨眼
ART["M"] = svg(f'''  <path d="M126 30 A70 70 0 1 0 166 148 A56 56 0 1 1 126 30 Z" fill="#FFE27A"/>
  <path d="M150 38 L155 50 L167 55 L155 60 L150 72 L145 60 L133 55 L145 50 Z" fill="#FFD35C"/>
  <g class="wink"><path d="M78 92 Q86 84 94 92" fill="none" stroke="{INK}" stroke-width="4"/></g>
  <circle cx="112" cy="92" r="5" fill="{EYE}"/>
  <ellipse cx="78" cy="108" rx="7" ry="4" fill="{BLUSH}" stroke="none"/>
  <ellipse cx="118" cy="108" rx="7" ry="4" fill="{BLUSH}" stroke="none"/>
  <path d="M90 114 Q100 124 110 114" fill="none" stroke="{INK}" stroke-width="3.5"/>''',
    ".wink{animation:wk 1.2s ease-in-out infinite}"
    "@keyframes wk{0%,80%,100%{opacity:1}85%,92%{opacity:.15}}", "月亮")

# N · 小鱼游泳
ART["N"] = svg(f'''  <g class="bub"><circle cx="46" cy="62" r="7" fill="#B8E8FF"/><circle cx="32" cy="42" r="4" fill="#B8E8FF"/></g>
  <path d="M142 100 L176 74 L176 126 Z" fill="#75C9FF"/>
  <ellipse cx="100" cy="102" rx="52" ry="38" fill="#9BD8FF"/>
  <path d="M96 68 Q110 50 124 68" fill="#75C9FF"/>
  <path d="M98 138 Q110 154 124 138" fill="#75C9FF"/>
  <path d="M62 88 Q82 78 96 88" fill="none" stroke="#fff" stroke-width="5" opacity=".7"/>
  {face(84, 100, .85, 16, 8)}''',
    ".bub{animation:bb 1s ease-in-out infinite alternate}"
    "@keyframes bb{from{transform:translateY(4px)}to{transform:translateY(-6px)}}", "小鱼")

# O · 章鱼挥手
ART["O"] = svg(f'''  <g class="arms">
    <path d="M62 118 Q42 146 52 172M80 126 Q72 158 78 178M100 128 Q100 160 100 180M120 126 Q128 158 122 178M138 118 Q158 146 148 172" fill="none" stroke="#FFA8C5" stroke-width="12"/>
  </g>
  <ellipse cx="100" cy="92" rx="52" ry="50" fill="#FFBBD3"/>
  <ellipse cx="82" cy="62" rx="12" ry="7" fill="#FFE3EE" stroke="none" transform="rotate(-25 82 62)"/>
  {face(100, 92, 1.0, 22, 12)}''',
    ".arms{transform-origin:100px 120px;animation:oc .55s ease-in-out infinite alternate}"
    "@keyframes oc{from{transform:rotate(-6deg) scaleY(.95)}to{transform:rotate(6deg) scaleY(1.05)}}", "章鱼")

# P · 企鹅走路
ART["P"] = svg(f'''  <path d="M70 160 L58 178 L86 178 M130 160 L142 178 L114 178" fill="#FFB457"/>
  <ellipse cx="100" cy="110" rx="46" ry="58" fill="#586C8C"/>
  <ellipse cx="100" cy="122" rx="30" ry="40" fill="#FFF9F0" stroke="none"/>
  <g class="fl"><path d="M56 106 Q30 124 44 144" fill="#586C8C"/></g>
  <g class="fr"><path d="M144 106 Q170 124 156 144" fill="#586C8C"/></g>
  <path d="M90 76 L100 88 L110 76 Z" fill="#FFB457"/>
  {face(100, 94, .85, 16, 8)}''',
    ".fl{transform-origin:58px 108px;animation:pl .5s ease-in-out infinite alternate}"
    ".fr{transform-origin:142px 108px;animation:pr .5s ease-in-out infinite alternate}"
    "@keyframes pl{from{transform:rotate(-12deg)}to{transform:rotate(16deg)}}"
    "@keyframes pr{from{transform:rotate(12deg)}to{transform:rotate(-16deg)}}", "企鹅")

# Q · 小鸭游泳
ART["Q"] = svg(f'''  <path d="M24 156 Q60 144 100 156 T176 156" fill="none" stroke="#8CD9FF" stroke-width="7"/>
  <path d="M40 172 Q80 162 120 172" fill="none" stroke="#B8E8FF" stroke-width="5"/>
  <ellipse cx="102" cy="122" rx="48" ry="32" fill="#FFE27A"/>
  <path d="M138 116 Q162 102 158 126 Q146 134 136 126" fill="#FFE27A"/>
  <circle cx="76" cy="86" r="32" fill="#FFE27A"/>
  <path d="M56 90 L34 98 L56 106 Z" fill="#FFA64D"/>
  {face(80, 82, .8, 15, 8)}''', "", "小鸭游泳")

# R · 兔子蹦跳
ART["R"] = svg(f'''  <g class="ears">
    <ellipse cx="80" cy="44" rx="13" ry="34" fill="#FFF8F2" transform="rotate(-12 80 44)"/>
    <ellipse cx="80" cy="44" rx="6" ry="23" fill="#FFC8D6" stroke="none" transform="rotate(-12 80 44)"/>
    <ellipse cx="120" cy="44" rx="13" ry="34" fill="#FFF8F2" transform="rotate(12 120 44)"/>
    <ellipse cx="120" cy="44" rx="6" ry="23" fill="#FFC8D6" stroke="none" transform="rotate(12 120 44)"/>
  </g>
  <circle cx="156" cy="146" r="14" fill="#FFF8F2"/>
  <ellipse cx="100" cy="128" rx="40" ry="42" fill="#FFF8F2"/>
  <circle cx="100" cy="90" r="38" fill="#FFF8F2"/>
  <ellipse cx="78" cy="166" rx="16" ry="9" fill="#FFF8F2"/>
  <ellipse cx="122" cy="166" rx="16" ry="9" fill="#FFF8F2"/>
  <path d="M94 104 L100 110 L106 104 Z" fill="#FF9AA8"/>
  {face(100, 88, .9, 18, 10)}''',
    ".ears{transform-origin:100px 74px;animation:er .5s ease-in-out infinite alternate}"
    "@keyframes er{from{transform:rotate(-7deg)}to{transform:rotate(7deg)}}", "小兔子")

# S · 星星旋转
ART["S"] = svg(f'''  <path d="M100 24 L119 70 L169 76 L132 110 L142 160 L100 136 L58 160 L68 110 L31 76 L81 70 Z" fill="#FFE27A"/>
  {face(100, 100, 1.0, 20, 11)}''', "", "星星")

# T · 小火车
ART["T"] = svg(f'''  <g class="smoke"><circle cx="66" cy="60" r="11" fill="#fff" opacity=".9"/><circle cx="48" cy="42" r="8" fill="#fff" opacity=".7"/></g>
  <rect x="54" y="64" width="26" height="44" rx="6" fill="#FF8FA3"/>
  <rect x="80" y="92" width="80" height="52" rx="12" fill="#8CD9FF"/>
  <rect x="92" y="102" width="26" height="22" rx="5" fill="#FFF3B8"/>
  <rect x="126" y="102" width="24" height="22" rx="5" fill="#FFF3B8"/>
  <rect x="36" y="108" width="24" height="36" rx="6" fill="#FFD35C"/>
  <circle cx="58" cy="150" r="14" fill="#586C8C"/>
  <circle cx="100" cy="150" r="14" fill="#586C8C"/>
  <circle cx="142" cy="150" r="14" fill="#586C8C"/>
  <circle cx="58" cy="150" r="5" fill="#FFF8F0"/>
  <circle cx="100" cy="150" r="5" fill="#FFF8F0"/>
  <circle cx="142" cy="150" r="5" fill="#FFF8F0"/>
  {face(54, 86, .55, 10, 5)}''',
    ".smoke{animation:sm 1s ease-in-out infinite alternate}"
    "@keyframes sm{from{transform:translateY(4px);opacity:.7}to{transform:translateY(-6px);opacity:1}}", "小火车")

# U · 雨伞打开
ART["U"] = svg(f'''  <path d="M100 118 L100 164 Q100 180 84 176" fill="none" stroke="#8C7A86" stroke-width="7"/>
  <path d="M26 118 A74 74 0 0 1 174 118 Z" fill="#FF9EB5"/>
  <path d="M26 118 A74 74 0 0 1 100 44 L100 118 Z" fill="#9BD8FF"/>
  <path d="M100 44 A74 74 0 0 1 174 118 L132 118 A32 32 0 0 0 100 82 Z" fill="#FFE27A"/>
  <path d="M26 118 Q38 134 50 118 Q62 134 74 118 Q86 134 100 118 Q114 134 126 118 Q138 134 150 118 Q162 134 174 118" fill="none"/>
  {face(100, 98, .72, 14, 7)}''', "", "雨伞")

# V · 风筝飞翔
ART["V"] = svg(f'''  <path d="M100 148 Q120 166 100 178 Q80 190 100 196" fill="none" stroke="#FF8FA3" stroke-width="4"/>
  <path d="M116 158 L132 152 L128 168 Z" fill="#FF8FA3"/>
  <path d="M84 166 L68 160 L72 176 Z" fill="#FF8FA3"/>
  <path d="M100 24 L148 82 L100 148 L52 82 Z" fill="#FFD35C"/>
  <path d="M100 24 L100 148M52 82 L148 82" stroke="#FF9EB5" stroke-width="4" fill="none"/>
  {face(100, 82, .85, 16, 8)}''', "", "风筝")

# W · 鲸鱼喷水
ART["W"] = svg(f'''  <g class="spout">
    <path d="M100 52 Q88 28 78 24M100 52 Q100 22 100 18M100 52 Q112 28 122 24" fill="none" stroke="#8CD9FF" stroke-width="6"/>
    <circle cx="74" cy="20" r="4" fill="#8CD9FF" stroke="none"/>
    <circle cx="126" cy="20" r="4" fill="#8CD9FF" stroke="none"/>
  </g>
  <path d="M40 112 Q20 88 28 74 Q46 84 54 108" fill="#7CC6FF"/>
  <ellipse cx="104" cy="116" rx="62" ry="42" fill="#8CD9FF"/>
  <path d="M56 130 Q104 154 156 128 Q146 156 104 158 Q68 158 56 130 Z" fill="#D8F3FF" stroke="none"/>
  <path d="M138 112 Q158 118 168 102 Q164 128 142 130" fill="#7CC6FF"/>
  {face(86, 108, .9, 18, 9)}''',
    ".spout{transform-origin:100px 52px;animation:sp .65s ease-in-out infinite alternate}"
    "@keyframes sp{from{transform:scaleY(.7);opacity:.7}to{transform:scaleY(1.15);opacity:1}}", "鲸鱼")

# X · 木琴演奏
ART["X"] = svg(f'''  <g class="notes"><text x="152" y="44" font-size="26" fill="{INK}" stroke="none">♪</text><text x="34" y="56" font-size="22" fill="{INK}" stroke="none">♫</text></g>
  <path d="M46 150 L58 96 L154 96 L166 150 Z" fill="#F4C27E"/>
  <rect x="52" y="94" width="24" height="58" rx="7" fill="#FF9EB5"/>
  <rect x="79" y="90" width="24" height="58" rx="7" fill="#FFE27A"/>
  <rect x="106" y="86" width="24" height="58" rx="7" fill="#9BD8FF"/>
  <rect x="133" y="82" width="24" height="58" rx="7" fill="#A6E6B8"/>
  <g class="mallet"><path d="M62 62 L86 88" stroke="#8C7A86" stroke-width="5"/><circle cx="88" cy="90" r="9" fill="#FF7B69"/></g>
  {face(100, 148, .6, 11, 5)}''',
    ".notes{animation:nt .8s ease-in-out infinite alternate}"
    ".mallet{transform-origin:62px 62px;animation:ml .3s ease-in-out infinite alternate}"
    "@keyframes nt{from{transform:translateY(5px);opacity:.6}to{transform:translateY(-5px);opacity:1}}"
    "@keyframes ml{from{transform:rotate(-14deg)}to{transform:rotate(14deg)}}", "木琴")

# Y · 小鸭摇摆
ART["Y"] = svg(f'''  <path d="M74 166 L66 182 L88 182M126 166 L134 182 L112 182" fill="#FFA64D"/>
  <ellipse cx="100" cy="134" rx="42" ry="36" fill="#FFE27A"/>
  <g class="wy"><path d="M62 126 Q38 112 48 146" fill="#FFD35C"/></g>
  <g class="wyy"><path d="M138 126 Q162 112 152 146" fill="#FFD35C"/></g>
  <circle cx="100" cy="84" r="34" fill="#FFE27A"/>
  <path d="M84 52 Q100 36 116 52" fill="none" stroke="#FF8FA3" stroke-width="6"/>
  <circle cx="100" cy="46" r="7" fill="#FF8FA3"/>
  <path d="M80 90 L62 98 L80 106 Z" fill="#FFA64D"/>
  {face(102, 82, .8, 15, 8)}''',
    ".wy{transform-origin:64px 128px;animation:wa .45s ease-in-out infinite alternate}"
    ".wyy{transform-origin:136px 128px;animation:wb .45s ease-in-out infinite alternate}"
    "@keyframes wa{from{transform:rotate(-16deg)}to{transform:rotate(16deg)}}"
    "@keyframes wb{from{transform:rotate(16deg)}to{transform:rotate(-16deg)}}", "摇摆小鸭")

# Z · 斑马奔跑
ART["Z"] = svg(f'''  <path d="M50 96 Q44 74 56 62" fill="none" stroke="#5B4A54" stroke-width="10"/>
  <path d="M136 140 Q172 140 176 118" fill="none" stroke="#fff" stroke-width="11"/>
  <rect x="64" y="118" width="14" height="44" rx="6" fill="#fff"/>
  <rect x="94" y="118" width="14" height="44" rx="6" fill="#fff"/>
  <rect x="122" y="118" width="14" height="44" rx="6" fill="#fff"/>
  <ellipse cx="104" cy="118" rx="48" ry="32" fill="#fff"/>
  <path d="M78 90 L86 126M104 88 L112 126M130 94 L136 124" stroke="#5B4A54" stroke-width="8" fill="none"/>
  <ellipse cx="56" cy="82" rx="28" ry="22" fill="#fff"/>
  <path d="M50 62 L44 44 L62 58" fill="#fff"/>
  <path d="M62 60 L68 44 L76 62" fill="#fff"/>
  <path d="M46 78 L64 74M48 92 L66 90" stroke="#5B4A54" stroke-width="6"/>
  {face(52, 84, .65, 12, 6)}''', "", "小斑马")


def main():
    os.makedirs(OUT, exist_ok=True)
    for letter, markup in ART.items():
        with open(os.path.join(OUT, letter + ".svg"), "w", encoding="utf-8") as f:
            f.write(markup)
    print("generated", len(ART), "character SVGs")


if __name__ == "__main__":
    main()
