# -*- coding: utf-8 -*-
"""生成「汉字小乐园」全部手绘卡通 SVG 素材（100 个汉字对象 + 小白兔伙伴）。

风格与 games/abc、games/number-zoo 一致：
柔和渐变、圆润粗描边、大眼睛带高光、腮红、软阴影、小星光。
所有 SVG 均为独立离线文件，不引用外部资源。

运行：python tools/build_art.py
"""
import math
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OBJ = os.path.join(ROOT, "assets", "images", "objects")
ANI = os.path.join(ROOT, "assets", "images", "animals")


def shadow(cx=120, cy=216, rx=66, ry=11):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#shadow)"/>'


def wrap(body, defs="", sh=True, size=240):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" width="{size}" height="{size}" role="img">
<defs>
  <radialGradient id="shadow" cx="50%" cy="50%" r="50%">
    <stop offset="0%" stop-color="#5B6B7C" stop-opacity=".20"/>
    <stop offset="100%" stop-color="#5B6B7C" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="shine" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#FFFFFF" stop-opacity=".72"/>
    <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
  </linearGradient>
{defs}
</defs>
{shadow() if sh else ''}
{body}
</svg>
'''


def face(cx, cy, s=1.0, eye='#4A2B2A', smile='#8C3B3C', blush='#FF9EA8', mouth=1.0):
    return f'''<g transform="translate({cx} {cy}) scale({s})">
  <circle cx="-20" cy="-4" r="5.4" fill="{eye}"/><circle cx="20" cy="-4" r="5.4" fill="{eye}"/>
  <circle cx="-21.5" cy="-6" r="2" fill="#fff"/><circle cx="18.5" cy="-6" r="2" fill="#fff"/>
  <ellipse cx="-34" cy="8" rx="7.5" ry="4.5" fill="{blush}" opacity=".65"/>
  <ellipse cx="34" cy="8" rx="7.5" ry="4.5" fill="{blush}" opacity=".65"/>
  <path d="M-11 8 Q0 {8 + 12 * mouth} 11 8" fill="none" stroke="{smile}" stroke-width="3.6" stroke-linecap="round"/>
</g>'''


def sparkle(x, y, s=1.0, color='#FFD86B'):
    return f'<path d="M{x} {y - 10 * s}l{2.8 * s} {7.2 * s} {7.2 * s} {2.8 * s} -{7.2 * s} {2.8 * s} -{2.8 * s} {7.2 * s} -{2.8 * s} -{7.2 * s} -{7.2 * s} -{2.8 * s} {7.2 * s} -{2.8 * s}Z" fill="{color}"/>'


def star(x, y, r, fill='#FFD45C', stroke='#F2B63C'):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.46
        pts.append(f'{x + rr * math.cos(ang):.1f},{y + rr * math.sin(ang):.1f}')
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{stroke}" stroke-width="3" stroke-linejoin="round"/>'


def heart(x, y, s=1.0, fill='#FF7F9A', stroke='#E85C7B'):
    return (f'<path transform="translate({x} {y}) scale({s})" '
            'd="M0 28 C-38 4 -38 -22 -18 -24 C-7 -25 0 -16 0 -10 '
            'C0 -16 7 -25 18 -24 C38 -22 38 4 0 28Z" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="3.5" stroke-linejoin="round"/>')


def placed(content, x, y, s=1.0, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s}) translate(-120 -120)">{content}</g>'


# ----------------------------------------------------------------------------
# 可复用的小精灵（中心约 120,120，尺寸约 150~170）
# ----------------------------------------------------------------------------
def sp_sun():
    rays = []
    for i in range(8):
        a = i * math.pi / 4
        x1, y1 = 120 + 60 * math.cos(a), 120 + 60 * math.sin(a)
        x2, y2 = 120 + 80 * math.cos(a), 120 + 80 * math.sin(a)
        rays.append(f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="#FFCB4C" stroke-width="8" stroke-linecap="round"/>')
    return (''.join(rays)
            + '<circle cx="120" cy="120" r="56" fill="url(#sun)" stroke="#F5B63F" stroke-width="4"/>'
            + '<ellipse cx="96" cy="92" rx="16" ry="24" transform="rotate(-24 96 92)" fill="url(#shine)"/>'
            + face(120, 116, 1.05, eye='#B96C27', smile='#B96C27', blush='#FF9B8A'))


def sp_moon():
    return ('''<path d="M152 48 A72 72 0 1 0 182 174 A58 58 0 1 1 152 48Z"
      fill="url(#moon)" stroke="#F2BA4B" stroke-width="4.5" stroke-linejoin="round"/>
      <ellipse cx="99" cy="96" rx="12" ry="20" transform="rotate(-28 99 96)" fill="url(#shine)"/>
      ''' + face(108, 124, 0.86, eye='#9A6A2B', smile='#9A6A2B', blush='#FFAEA0'))


def sp_cloud(fill='#FFFFFF', stroke='#A9D9FA'):
    return (f'''<path d="M52 164 h136 a30 30 0 0 0 4 -60 a44 44 0 0 0 -82 -14 a34 34 0 0 0 -62 26 a25 25 0 0 0 4 48Z"
      fill="{fill}" stroke="{stroke}" stroke-width="4.5" stroke-linejoin="round"/>
      <path d="M62 132 a30 30 0 0 1 46 -32" fill="none" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round" opacity=".8"/>
      ''' + face(120, 140, 0.88, eye='#5D7E9B', smile='#6C90AE', blush='#FFB4C4', mouth=0.8))


def sp_bunny(fill='#FFFFFF', stroke='#E5B9C8', inner='#FFC0D3'):
    return (f'''<ellipse cx="94" cy="62" rx="17" ry="42" transform="rotate(-12 94 62)" fill="{fill}" stroke="{stroke}" stroke-width="4"/>
      <ellipse cx="94" cy="64" rx="9" ry="28" transform="rotate(-12 94 64)" fill="{inner}"/>
      <ellipse cx="146" cy="62" rx="17" ry="42" transform="rotate(12 146 62)" fill="{fill}" stroke="{stroke}" stroke-width="4"/>
      <ellipse cx="146" cy="64" rx="9" ry="28" transform="rotate(12 146 64)" fill="{inner}"/>
      <ellipse cx="120" cy="142" rx="58" ry="56" fill="{fill}" stroke="{stroke}" stroke-width="4.5"/>
      <ellipse cx="92" cy="108" rx="13" ry="20" transform="rotate(-22 92 108)" fill="url(#shine)"/>
      <ellipse cx="120" cy="158" rx="26" ry="18" fill="{inner}" opacity=".45"/>
      ''' + face(120, 138, 0.95, blush='#FFAFC2'))


def sp_duck():
    return '''<path d="M100 186 l-4 18 M140 186 l4 18" stroke="#F09A3E" stroke-width="7" stroke-linecap="round"/>
      <path d="M96 204 l-22 4 q-5 6 5 7 h24 Z" fill="#FFA244" stroke="#E27C24" stroke-width="3" stroke-linejoin="round"/>
      <path d="M144 204 l22 4 q5 6 -5 7 h-24 Z" fill="#FFA244" stroke="#E27C24" stroke-width="3" stroke-linejoin="round"/>
      <ellipse cx="120" cy="154" rx="62" ry="50" fill="url(#duck)" stroke="#E7A836" stroke-width="4.5"/>
      <path d="M72 146 q24 -14 50 8 q-18 24 -48 10 Z" fill="#FFE88C" stroke="#E7A836" stroke-width="3.5" stroke-linejoin="round"/>
      <circle cx="120" cy="112" r="42" fill="url(#duck)" stroke="#E7A836" stroke-width="4.5"/>
      <ellipse cx="106" cy="88" rx="11" ry="16" transform="rotate(-24 106 88)" fill="url(#shine)"/>
      <path d="M104 126 q16 13 32 0 q-16 -8 -32 0 Z" fill="#FF9C42" stroke="#E07B23" stroke-width="3" stroke-linejoin="round"/>
      ''' + face(120, 106, 0.85, eye='#4A2B2A', smile='#B96B27')


def sp_flower(petal='#FF9CC2', core='#FFD65C', stem='#64C47E'):
    return f'''<path d="M120 152 q4 38 -2 60" fill="none" stroke="{stem}" stroke-width="7" stroke-linecap="round"/>
      <path d="M120 186 q-26 -18 -34 -2 q14 14 34 8Z" fill="#7FD894" stroke="#4EAE69" stroke-width="3"/>
      <path d="M120 178 q26 -20 34 -2 q-14 14 -34 8Z" fill="#7FD894" stroke="#4EAE69" stroke-width="3"/>
      <g stroke="#E878A6" stroke-width="3.5">
        <ellipse cx="120" cy="74" rx="24" ry="30" fill="{petal}"/>
        <ellipse cx="120" cy="74" rx="24" ry="30" fill="{petal}" transform="rotate(72 120 112)"/>
        <ellipse cx="120" cy="74" rx="24" ry="30" fill="{petal}" transform="rotate(144 120 112)"/>
        <ellipse cx="120" cy="74" rx="24" ry="30" fill="{petal}" transform="rotate(216 120 112)"/>
        <ellipse cx="120" cy="74" rx="24" ry="30" fill="{petal}" transform="rotate(288 120 112)"/>
      </g>
      <circle cx="120" cy="112" r="28" fill="{core}" stroke="#F0B63D" stroke-width="3.5"/>
      ''' + face(120, 110, 0.62, eye='#8A5625', smile='#8A5625', blush='#FF9B8A', mouth=0.8)


def sp_fish(body='#FF9D7A', fin='#FF7B64'):
    return f'''<path d="M62 120 q-34 -30 -42 0 q8 30 42 0Z" fill="{fin}" stroke="#E86E58" stroke-width="4" stroke-linejoin="round"/>
      <path d="M108 82 q12 -26 28 -4Z" fill="{fin}" stroke="#E86E58" stroke-width="3.5" stroke-linejoin="round"/>
      <ellipse cx="124" cy="120" rx="68" ry="48" fill="{body}" stroke="#E8755C" stroke-width="4.5"/>
      <ellipse cx="100" cy="94" rx="16" ry="10" transform="rotate(-22 100 94)" fill="url(#shine)"/>
      <path d="M132 116 q14 12 28 0" fill="none" stroke="#E8755C" stroke-width="3.5" stroke-linecap="round"/>
      <circle cx="158" cy="112" r="5.5" fill="#4A2B2A"/><circle cx="156.5" cy="110.5" r="2" fill="#fff"/>
      <ellipse cx="170" cy="126" rx="7" ry="4.5" fill="#FFB0B8" opacity=".7"/>
      <path d="M154 128 q6 6 12 0" fill="none" stroke="#8C3B3C" stroke-width="3" stroke-linecap="round"/>'''


def sp_candy(fill='#FF8FB8', wrapcol='#FFE08A'):
    return f'''<path d="M74 120 l-28 -20 q-14 20 0 40Z" fill="{wrapcol}" stroke="#E8B95C" stroke-width="3.5" stroke-linejoin="round"/>
      <path d="M166 120 l28 -20 q14 20 0 40Z" fill="{wrapcol}" stroke="#E8B95C" stroke-width="3.5" stroke-linejoin="round"/>
      <rect x="74" y="86" width="92" height="68" rx="30" fill="{fill}" stroke="#DE6D9B" stroke-width="4"/>
      <path d="M96 98 q24 -8 48 0" fill="none" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round" opacity=".65"/>
      <path d="M100 126 l10 7 10 -7 10 7 10 -7" fill="none" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" opacity=".8"/>
      ''' + face(120, 128, 0.52, eye='#7C3E59', smile='#7C3E59', mouth=0.7)


def sp_balloon(fill='#6EC2FF', stroke='#3D95DE', s=1.0):
    return f'''<path d="M120 166 q-6 22 4 34 q10 12 0 24" fill="none" stroke="#B6A6C9" stroke-width="3.5" stroke-linecap="round"/>
      <path d="M112 164 h16 l-8 10Z" fill="{stroke}"/>
      <ellipse cx="120" cy="106" rx="54" ry="62" fill="{fill}" stroke="{stroke}" stroke-width="4.5"/>
      <ellipse cx="98" cy="78" rx="13" ry="22" transform="rotate(-24 98 78)" fill="url(#shine)"/>
      ''' + face(120, 112, 0.82, eye='#3F5A70', smile='#3F5A70', blush='#FFB0C0', mouth=0.8)


def sp_apple(fill='#FF706B', stroke='#DF554F'):
    return f'''<path d="M120 70 q4 -22 22 -28" fill="none" stroke="#846042" stroke-width="6" stroke-linecap="round"/>
      <path d="M124 54 q18 -18 36 -10 q-4 20 -36 10Z" fill="#74CC8E" stroke="#4EA86A" stroke-width="3.5" stroke-linejoin="round"/>
      <path d="M120 74 C104 60 70 62 62 92 C52 126 76 184 102 190 C110 192 116 187 120 187 C124 187 130 192 138 190 C164 184 188 126 178 92 C170 62 136 60 120 74Z"
        fill="{fill}" stroke="{stroke}" stroke-width="4.5" stroke-linejoin="round"/>
      <ellipse cx="90" cy="104" rx="10" ry="18" transform="rotate(-18 90 104)" fill="url(#shine)"/>
      ''' + face(120, 132, 0.85, eye='#6A3432', smile='#6A3432', blush='#FFA7A7')


def sp_bear(fill='#D3A472', stroke='#AB7C4E'):
    return f'''<circle cx="76" cy="72" r="22" fill="{fill}" stroke="{stroke}" stroke-width="4"/>
      <circle cx="76" cy="72" r="11" fill="#F6D6BC"/>
      <circle cx="164" cy="72" r="22" fill="{fill}" stroke="{stroke}" stroke-width="4"/>
      <circle cx="164" cy="72" r="11" fill="#F6D6BC"/>
      <ellipse cx="120" cy="140" rx="66" ry="62" fill="{fill}" stroke="{stroke}" stroke-width="4.5"/>
      <ellipse cx="120" cy="156" rx="28" ry="22" fill="#F7DEC6"/>
      <ellipse cx="96" cy="106" rx="13" ry="20" transform="rotate(-22 96 106)" fill="url(#shine)"/>
      <ellipse cx="120" cy="148" rx="8" ry="6" fill="#6B4A36"/>
      ''' + face(120, 126, 0.92, smile='#6B4A36')


def sp_cat(fill='#FFCE8A', stroke='#E6A658', stripe='#E8A657'):
    return f'''<path d="M70 92 L60 38 l38 24 a46 46 0 0 1 44 0 l38 -24 -10 54Z" fill="{fill}" stroke="{stroke}" stroke-width="4.5" stroke-linejoin="round"/>
      <path d="M72 82 L68 54 l20 14 M168 82 l4 -28 -20 14" fill="#FFB4BC" stroke="none"/>
      <ellipse cx="120" cy="142" rx="62" ry="58" fill="{fill}" stroke="{stroke}" stroke-width="4.5"/>
      <path d="M96 96 v18 M120 90 v18 M144 96 v18" stroke="{stripe}" stroke-width="5" stroke-linecap="round"/>
      <ellipse cx="94" cy="112" rx="12" ry="19" transform="rotate(-22 94 112)" fill="url(#shine)"/>
      <path d="M114 142 l6 6 6 -6 Z" fill="#FF8D9B" stroke="#D96C7A" stroke-width="2"/>
      <path d="M108 152 q12 10 24 0" fill="none" stroke="#9A5A3C" stroke-width="3.4" stroke-linecap="round"/>
      <path d="M52 144 h28 M54 158 h26 M160 144 h28 M160 158 h26" stroke="{stripe}" stroke-width="3" stroke-linecap="round"/>
      ''' + face(120, 130, 0.9, smile='#9A5A3C')


# ----------------------------------------------------------------------------
# 100 个汉字对象
# ----------------------------------------------------------------------------
ART = {}

# 第 1 阶段：日 月 天 云 雨
ART["sun"] = wrap(sp_sun(), '''<radialGradient id="sun" cx="35%" cy="28%" r="75%">
  <stop offset="0%" stop-color="#FFF3A8"/><stop offset="55%" stop-color="#FFE06A"/><stop offset="100%" stop-color="#FFC543"/>
</radialGradient>''', sh=False)
ART["moon"] = wrap(sp_moon(), '''<linearGradient id="moon" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0%" stop-color="#FFF6C4"/><stop offset="100%" stop-color="#FFDA73"/>
</linearGradient>''', sh=False)
ART["sky"] = wrap('''<rect x="28" y="48" width="184" height="144" rx="38" fill="url(#sky)" stroke="#77C8FA" stroke-width="4.5"/>
  <path d="M40 152 q40 -22 80 0 t80 0 v26 a20 20 0 0 1 -20 20 H60 a20 20 0 0 1 -20 -20Z" fill="#C6F0FF" opacity=".8"/>
  <g transform="translate(72 -22) scale(.46)">''' + sp_sun() + '''</g>
  ''' + sparkle(72, 88, .7, '#FFF8C8') + sparkle(162, 158, .55, '#FFFFFF')
  + face(110, 132, 0.82, eye='#4C86B5', smile='#4C86B5'), '''<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0%" stop-color="#9EDCFF"/><stop offset="100%" stop-color="#D8F3FF"/>
</linearGradient>
  <radialGradient id="sun" cx="35%" cy="28%" r="75%">
    <stop offset="0%" stop-color="#FFF3A8"/><stop offset="55%" stop-color="#FFE06A"/><stop offset="100%" stop-color="#FFC543"/>
  </radialGradient>''', sh=False)
ART["cloud"] = wrap(sp_cloud(), sh=False)
ART["rain"] = wrap('''<path d="M48 128 h144 a28 28 0 0 0 4 -56 a42 42 0 0 0 -78 -12 a33 33 0 0 0 -60 25 a24 24 0 0 0 -10 43Z"
  fill="#E8F5FF" stroke="#9CC8EA" stroke-width="4.5" stroke-linejoin="round"/>
  <g fill="#6CC4FF" stroke="#3D9AE0" stroke-width="3">
    <path d="M74 152 q-10 18 0 26 q10 -8 0 -26Z"/><path d="M108 166 q-10 18 0 26 q10 -8 0 -26Z"/>
    <path d="M142 152 q-10 18 0 26 q10 -8 0 -26Z"/><path d="M172 168 q-10 18 0 26 q10 -8 0 -26Z"/>
  </g>''' + face(120, 108, 0.8, eye='#5D7E9B', smile='#6C90AE'), sh=False)

# 第 2 阶段：人 口 手 足 目
ART["person"] = wrap('''<circle cx="120" cy="76" r="36" fill="#FFE0BC" stroke="#E5AE82" stroke-width="4"/>
  <path d="M84 70 q4 -36 36 -36 t36 36 q-16 -14 -36 -10 q-20 -4 -36 10Z" fill="#7B5A45"/>
  <path d="M120 114 q-42 4 -48 44 l-4 42 q0 10 12 10 h80 q12 0 12 -10 l-4 -42 q-6 -40 -48 -44Z" fill="url(#shirt)" stroke="#E98270" stroke-width="4.5" stroke-linejoin="round"/>
  <path d="M78 140 q-20 14 -20 38 M162 140 q20 14 20 38" fill="none" stroke="#FFE0BC" stroke-width="14" stroke-linecap="round"/>
  <path d="M104 208 v-34 M136 208 v-34" stroke="#7FAFE8" stroke-width="15" stroke-linecap="round"/>
  <path d="M96 212 h20 M124 212 h20" stroke="#5A87C6" stroke-width="9" stroke-linecap="round"/>
  ''' + face(120, 80, 0.72), '''<linearGradient id="shirt" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0%" stop-color="#FFB09B"/><stop offset="100%" stop-color="#FF8C7A"/>
</linearGradient>''')
ART["mouth"] = wrap('''<ellipse cx="120" cy="128" rx="72" ry="56" fill="#FF9FA8" stroke="#E8747F" stroke-width="4.5"/>
  <ellipse cx="120" cy="132" rx="54" ry="38" fill="#B84C5C" stroke="#8F3845" stroke-width="3.5"/>
  <path d="M76 126 q44 -14 88 0 q-44 8 -88 0Z" fill="#FFFFFF"/>
  <path d="M92 160 q28 14 56 0 q-28 -10 -56 0Z" fill="#FF8C9B"/>
  <ellipse cx="96" cy="98" rx="12" ry="18" transform="rotate(-24 96 98)" fill="url(#shine)"/>
  ''' + sparkle(196, 66, .7, '#FFD86B'))
ART["hand"] = wrap('''<path d="M96 200 v-58 q-10 -4 -14 -16 l-6 -34 q-2 -10 8 -11 q9 0 12 10 l8 30 v-58 q0 -11 10 -11 t10 11 v52 q2 -62 12 -62 t12 62 v40 q14 -6 22 4 q8 10 -2 20 q-10 12 -30 14 H112 q-14 -2 -16 -13Z"
  fill="#FFE0BC" stroke="#E5AE82" stroke-width="4.5" stroke-linejoin="round"/>
  <path d="M92 152 q-18 6 -22 22 M156 168 q14 2 18 14" fill="none" stroke="#E5AE82" stroke-width="3" stroke-linecap="round"/>
  ''' + face(126, 174, 0.62, eye='#7B523D', smile='#9A5A45', mouth=0.8) + sparkle(194, 78, .8, '#FFD86B'))
ART["foot"] = wrap('''<path d="M96 70 q-6 36 -18 58 q-24 26 -22 56 q2 30 42 30 h48 q24 0 28 -24 q4 -24 -16 -40 q-16 -14 -16 -42 q0 -16 -14 -16 h-20 q-10 0 -12 18Z"
  fill="#FFE0BC" stroke="#E5AE82" stroke-width="4.5" stroke-linejoin="round"/>
  <ellipse cx="120" cy="182" rx="54" ry="28" fill="#FFD1A5" opacity=".5"/>
  <circle cx="74" cy="176" r="11" fill="#FFD7B2" stroke="#E5AE82" stroke-width="3"/>
  <circle cx="86" cy="200" r="10" fill="#FFD7B2" stroke="#E5AE82" stroke-width="3"/>
  <circle cx="110" cy="210" r="9" fill="#FFD7B2" stroke="#E5AE82" stroke-width="3"/>
  <circle cx="134" cy="208" r="8" fill="#FFD7B2" stroke="#E5AE82" stroke-width="3"/>
  ''' + face(132, 130, 0.62, eye='#7B523D', smile='#9A5A45'))
ART["eye"] = wrap('''<path d="M34 124 q86 -68 172 0 q-86 68 -172 0Z" fill="#FFFFFF" stroke="#7FBDEB" stroke-width="5" stroke-linejoin="round"/>
  <circle cx="120" cy="124" r="40" fill="#69C4F5" stroke="#4BA3DC" stroke-width="3.5"/>
  <circle cx="120" cy="124" r="22" fill="#3A3A52"/>
  <circle cx="112" cy="114" r="9" fill="#FFFFFF"/><circle cx="130" cy="134" r="4" fill="#FFFFFF" opacity=".8"/>
  <path d="M40 78 q18 -16 36 -14 M180 78 q-18 -16 -36 -14" fill="none" stroke="#9B8265" stroke-width="5" stroke-linecap="round"/>
  ''' + sparkle(196, 68, .7, '#FFD86B'), sh=False)

# 第 3 阶段：山 水 火 木 石
ART["mountain"] = wrap('''<path d="M20 196 L88 74 q8 -14 18 -14 q10 0 18 14 l68 122Z" fill="url(#mtn)" stroke="#6FA88C" stroke-width="4.5" stroke-linejoin="round"/>
  <path d="M88 74 q8 -14 18 -14 q10 0 18 14 l-10 14 q-8 -8 -16 0Z" fill="#FFFDF5" stroke="#D5E9DF" stroke-width="3"/>
  <path d="M144 196 l36 -62 q6 -10 14 -10 t14 10 l24 62Z" fill="#9FD2B4" stroke="#6FA88C" stroke-width="4" stroke-linejoin="round"/>
  <ellipse cx="106" cy="146" rx="12" ry="18" transform="rotate(-18 106 146)" fill="url(#shine)"/>
  ''' + face(106, 138, 0.75, eye='#4B7663', smile='#4B7663'), '''<linearGradient id="mtn" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0%" stop-color="#B6E0C2"/><stop offset="100%" stop-color="#82C39D"/>
</linearGradient>''')
ART["water"] = wrap('''<path d="M30 112 q30 -28 60 0 t60 0 t60 0 v56 q-30 28 -60 0 t-60 0 t-60 0Z" fill="url(#water)" stroke="#52B2E8" stroke-width="4.5" stroke-linejoin="round"/>
  <path d="M46 116 q24 -18 48 0 t48 0 t48 0" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" opacity=".75"/>
  <circle cx="186" cy="74" r="12" fill="#8BD8FF" stroke="#52B2E8" stroke-width="3"/>
  <circle cx="66" cy="72" r="8" fill="#8BD8FF" stroke="#52B2E8" stroke-width="3"/>
  ''' + face(120, 148, 0.78, eye='#367EA8', smile='#367EA8'), '''<linearGradient id="water" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0%" stop-color="#9EE0FF"/><stop offset="100%" stop-color="#62C2F5"/>
</linearGradient>''', sh=False)
ART["fire"] = wrap('''<path d="M120 34 q34 40 26 70 q22 -10 24 -34 q30 40 16 84 q-14 42 -66 42 q-52 0 -66 -42 q-14 -44 16 -84 q2 24 24 34 q-8 -30 26 -70Z"
  fill="url(#fire)" stroke="#F07A3E" stroke-width="4.5" stroke-linejoin="round"/>
  <path d="M120 118 q22 26 16 46 q-6 18 -16 18 q-10 0 -16 -18 q-6 -20 16 -46Z" fill="#FFE98A"/>
  ''' + face(120, 158, 0.7, eye='#9E4B25', smile='#9E4B25', blush='#FFA18A', mouth=0.8), '''<radialGradient id="fire" cx="50%" cy="70%" r="75%">
  <stop offset="0%" stop-color="#FFE07A"/><stop offset="60%" stop-color="#FF9E4D"/><stop offset="100%" stop-color="#FF6B46"/>
</radialGradient>''')
ART["wood"] = wrap('''<rect x="82" y="52" width="76" height="156" rx="18" fill="url(#wood)" stroke="#A6734A" stroke-width="4.5"/>
  <ellipse cx="120" cy="58" rx="38" ry="15" fill="#F3D2A6" stroke="#A6734A" stroke-width="4"/>
  <ellipse cx="120" cy="58" rx="24" ry="8" fill="none" stroke="#C79A6B" stroke-width="3"/>
  <ellipse cx="120" cy="58" rx="11" ry="4" fill="none" stroke="#C79A6B" stroke-width="2.5"/>
  <path d="M96 106 q22 10 48 0 M96 154 q22 10 48 0" fill="none" stroke="#C79A6B" stroke-width="3.5" stroke-linecap="round"/>
  ''' + face(120, 132, 0.62, eye='#6B4630', smile='#6B4630'), '''<linearGradient id="wood" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0%" stop-color="#D8A873"/><stop offset="100%" stop-color="#BA8455"/>
</linearGradient>''')
ART["stone"] = wrap('''<path d="M52 162 q-12 -46 22 -72 q32 -26 72 -18 q40 8 44 48 q4 40 -28 56 q-38 18 -82 6 q-22 -6 -28 -20Z"
  fill="url(#stone)" stroke="#8FA2B5" stroke-width="4.5" stroke-linejoin="round"/>
  <path d="M74 116 q24 -26 56 -24" fill="none" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round" opacity=".65"/>
  <circle cx="176" cy="186" r="14" fill="#C9D5E0" stroke="#8FA2B5" stroke-width="3"/>
  ''' + face(120, 144, 0.85, eye='#5D6B7A', smile='#5D6B7A'), '''<linearGradient id="stone" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0%" stop-color="#E4EDF5"/><stop offset="100%" stop-color="#B8C8D8"/>
</linearGradient>''')

# 第 4 阶段：花 草 树 叶 果
ART["flower"] = wrap(sp_flower(), sh=False)
ART["grass"] = wrap('''<path d="M120 206 q-24 -74 -62 -96 q4 44 22 96Z" fill="#7BD68B" stroke="#4EAE69" stroke-width="4" stroke-linejoin="round"/>
  <path d="M120 206 q24 -84 62 -106 q-4 50 -22 106Z" fill="#8EE09A" stroke="#4EAE69" stroke-width="4" stroke-linejoin="round"/>
  <path d="M120 206 q-8 -108 4 -134 q16 36 8 134Z" fill="#6CC881" stroke="#4EAE69" stroke-width="4" stroke-linejoin="round"/>
  ''' + face(124, 158, 0.62, eye='#3E7C50', smile='#3E7C50') + sparkle(190, 66, .7, '#FFE07A'), sh=False)
ART["tree"] = wrap('''<path d="M106 148 h28 l6 64 q0 8 -10 8 h-20 q-10 0 -10 -8Z" fill="#C48C5E" stroke="#9A6740" stroke-width="4"/>
  <circle cx="120" cy="102" r="58" fill="url(#tree)" stroke="#4EAE69" stroke-width="4.5"/>
  <circle cx="78" cy="126" r="34" fill="url(#tree)" stroke="#4EAE69" stroke-width="4"/>
  <circle cx="162" cy="126" r="34" fill="url(#tree)" stroke="#4EAE69" stroke-width="4"/>
  <ellipse cx="94" cy="78" rx="15" ry="22" transform="rotate(-24 94 78)" fill="url(#shine)"/>
  <circle cx="84" cy="112" r="7" fill="#FF8E8E"/><circle cx="158" cy="100" r="7" fill="#FFD25C"/>
  ''' + face(120, 130, 0.9, eye='#3B7A4E', smile='#3B7A4E'), '''<radialGradient id="tree" cx="35%" cy="25%" r="80%">
  <stop offset="0%" stop-color="#A6EBA8"/><stop offset="100%" stop-color="#62C47E"/>
</radialGradient>''')
ART["leaf"] = wrap('''<path d="M186 54 q-26 128 -134 134 q-4 -86 54 -116 q40 -18 80 -18Z" fill="url(#leaf)" stroke="#5FB453" stroke-width="4.5" stroke-linejoin="round"/>
  <path d="M186 54 q-62 60 -134 134" fill="none" stroke="#5FB453" stroke-width="4" stroke-linecap="round"/>
  <path d="M138 98 l-8 -26 M112 126 l-26 -6 M92 152 l-6 -24" stroke="#5FB453" stroke-width="3" stroke-linecap="round"/>
  ''' + face(118, 128, 0.62, eye='#3E7C50', smile='#3E7C50'), '''<linearGradient id="leaf" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0%" stop-color="#C5EE8A"/><stop offset="100%" stop-color="#7FD06C"/>
</linearGradient>''', sh=False)
ART["fruit"] = wrap('''<path d="M120 68 q4 -20 20 -26" fill="none" stroke="#846042" stroke-width="6" stroke-linecap="round"/>
  <path d="M124 54 q16 -16 34 -8 q-4 18 -34 8Z" fill="#74CC8E" stroke="#4EA86A" stroke-width="3.5"/>
  <path d="M120 72 C100 56 68 68 66 102 C64 144 88 188 112 190 C120 191 124 183 132 186 C158 182 176 140 174 102 C172 68 140 56 120 72Z"
    fill="url(#fruit)" stroke="#EC8A5A" stroke-width="4.5"/>
  <ellipse cx="92" cy="106" rx="10" ry="16" transform="rotate(-20 92 106)" fill="url(#shine)"/>
  ''' + face(120, 132, 0.8, eye='#8A4A2B', smile='#8A4A2B'), '''<radialGradient id="fruit" cx="35%" cy="25%" r="75%">
  <stop offset="0%" stop-color="#FFD28A"/><stop offset="60%" stop-color="#FFA96B"/><stop offset="100%" stop-color="#FA8658"/>
</radialGradient>''')

# 第 5 阶段：猫 狗 鸟 鱼 虫
ART["cat"] = wrap(sp_cat(), sh=False)
ART["dog"] = wrap('''<path d="M72 104 q-34 -8 -36 -44 q26 0 42 26Z" fill="#C98F5A" stroke="#9A663D" stroke-width="4" stroke-linejoin="round"/>
  <path d="M168 104 q34 -8 36 -44 q-26 0 -42 26Z" fill="#C98F5A" stroke="#9A663D" stroke-width="4" stroke-linejoin="round"/>
  <ellipse cx="120" cy="152" rx="62" ry="56" fill="url(#dog)" stroke="#B37B4B" stroke-width="4.5"/>
  <ellipse cx="120" cy="112" rx="56" ry="52" fill="url(#dog)" stroke="#B37B4B" stroke-width="4.5"/>
  <ellipse cx="96" cy="126" rx="26" ry="22" fill="#F6DCB9" opacity=".7"/>
  <ellipse cx="100" cy="88" rx="12" ry="18" transform="rotate(-22 100 88)" fill="url(#shine)"/>
  <ellipse cx="120" cy="132" rx="15" ry="11" fill="#5B3B2E"/>
  <path d="M106 150 q14 12 28 0" fill="none" stroke="#7A4A36" stroke-width="3.5" stroke-linecap="round"/>
  <ellipse cx="120" cy="160" rx="9" ry="7" fill="#FF93A3"/>
  ''' + face(120, 106, 0.78, smile='#7A4A36'), '''<radialGradient id="dog" cx="35%" cy="25%" r="75%">
  <stop offset="0%" stop-color="#F6D5A8"/><stop offset="100%" stop-color="#D9A16A"/>
</radialGradient>''')
ART["bird"] = wrap('''<path d="M164 122 q44 -22 44 6 q-20 26 -44 12Z" fill="#4FB4E8" stroke="#328FC5" stroke-width="3.5" stroke-linejoin="round"/>
  <ellipse cx="114" cy="132" rx="58" ry="48" fill="url(#bird)" stroke="#4BA3DC" stroke-width="4.5"/>
  <path d="M80 136 q24 -16 48 8 q-18 22 -46 8Z" fill="#C4EEFF" stroke="#4BA3DC" stroke-width="3.5" stroke-linejoin="round"/>
  <circle cx="142" cy="96" r="38" fill="url(#bird)" stroke="#4BA3DC" stroke-width="4"/>
  <path d="M176 96 l26 8 -26 10Z" fill="#FFB04C" stroke="#E28A2E" stroke-width="3" stroke-linejoin="round"/>
  <ellipse cx="126" cy="76" rx="11" ry="16" transform="rotate(-24 126 76)" fill="url(#shine)"/>
  ''' + face(144, 96, 0.7, eye='#355B73', smile='#355B73'), '''<radialGradient id="bird" cx="35%" cy="25%" r="75%">
  <stop offset="0%" stop-color="#BCEBFF"/><stop offset="100%" stop-color="#6CC6F5"/>
</radialGradient>''', sh=False)
ART["fish"] = wrap(sp_fish(), sh=False)
ART["bug"] = wrap('''<path d="M112 76 q-18 -28 -34 -24 M128 76 q18 -28 34 -24" fill="none" stroke="#5C8E45" stroke-width="4" stroke-linecap="round"/>
  <circle cx="76" cy="50" r="5" fill="#FF9A8B"/><circle cx="164" cy="50" r="5" fill="#FF9A8B"/>
  <ellipse cx="120" cy="146" rx="50" ry="60" fill="url(#bug)" stroke="#69AE4C" stroke-width="4.5"/>
  <path d="M120 120 v86" stroke="#69AE4C" stroke-width="3.5"/>
  <circle cx="88" cy="136" r="9" fill="#E86A6A" opacity=".75"/><circle cx="152" cy="136" r="9" fill="#E86A6A" opacity=".75"/>
  <circle cx="88" cy="168" r="9" fill="#E86A6A" opacity=".75"/><circle cx="152" cy="168" r="9" fill="#E86A6A" opacity=".75"/>
  <path d="M86 134 h-22 M86 164 h-22 M154 134 h22 M154 164 h22" stroke="#5C8E45" stroke-width="4" stroke-linecap="round"/>
  <circle cx="120" cy="94" r="34" fill="url(#bug)" stroke="#69AE4C" stroke-width="4"/>
  ''' + face(120, 92, 0.62, eye='#3F5636', smile='#3F5636'), '''<radialGradient id="bug" cx="35%" cy="25%" r="75%">
  <stop offset="0%" stop-color="#D4F49B"/><stop offset="100%" stop-color="#96D469"/>
</radialGradient>''')

# 第 6 阶段：牛 马 羊 鸡 鸭
ART["cow"] = wrap('''<path d="M72 88 q-28 -24 -34 4 q-2 22 26 22 M168 88 q28 -24 34 4 q2 22 -26 22" fill="#F7E3D4" stroke="#9AAEC2" stroke-width="4" stroke-linejoin="round"/>
  <path d="M68 76 q-14 -22 -26 -14 M172 76 q14 -22 26 -14" fill="none" stroke="#9AAEC2" stroke-width="7" stroke-linecap="round"/>
  <ellipse cx="120" cy="150" rx="64" ry="58" fill="#FFFFFF" stroke="#9AAEC2" stroke-width="4.5"/>
  <ellipse cx="74" cy="146" rx="22" ry="28" fill="#8FA5BF" stroke="#7A91AC" stroke-width="3.5" transform="rotate(16 74 146)"/>
  <ellipse cx="120" cy="108" rx="56" ry="48" fill="#FFFFFF" stroke="#9AAEC2" stroke-width="4.5"/>
  <path d="M92 78 q22 20 8 42 q-22 -4 -30 -18Z" fill="#8FA5BF"/>
  <ellipse cx="120" cy="146" rx="30" ry="22" fill="#FFC4CC" stroke="#E89AA8" stroke-width="3"/>
  <circle cx="110" cy="142" r="3.5" fill="#C97D8B"/><circle cx="130" cy="142" r="3.5" fill="#C97D8B"/>
  ''' + face(120, 106, 0.78, smile='#6C7F96'))
ART["horse"] = wrap('''<path d="M78 96 q-24 -12 -28 -44 q20 -4 36 22Z" fill="#A86C44" stroke="#84512F" stroke-width="3.5"/>
  <path d="M162 96 q24 -12 28 -44 q-20 -4 -36 22Z" fill="#A86C44" stroke="#84512F" stroke-width="3.5"/>
  <path d="M90 176 q-6 34 -14 38 M150 176 q6 34 14 38" stroke="#9C623C" stroke-width="12" stroke-linecap="round"/>
  <ellipse cx="120" cy="156" rx="56" ry="50" fill="url(#horse)" stroke="#9C623C" stroke-width="4.5"/>
  <path d="M96 116 q-10 -66 26 -76 q32 -8 38 26 q4 26 -12 44Z" fill="url(#horse)" stroke="#9C623C" stroke-width="4.5" stroke-linejoin="round"/>
  <path d="M98 50 q-12 -20 6 -26 q18 0 18 22" fill="#6E432B"/>
  <path d="M112 46 q-8 -28 12 -28 q14 4 10 28" fill="#6E432B"/>
  <ellipse cx="150" cy="118" rx="18" ry="14" fill="#E3B48A" stroke="#9C623C" stroke-width="3"/>
  <circle cx="144" cy="114" r="3" fill="#9C623C"/><circle cx="154" cy="120" r="3" fill="#9C623C"/>
  ''' + face(126, 94, 0.68, smile='#6E432B'), '''<linearGradient id="horse" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0%" stop-color="#DFA877"/><stop offset="100%" stop-color="#C78A59"/>
</linearGradient>''')
ART["sheep"] = wrap('''<path d="M86 66 q-16 -16 -24 4 M154 66 q16 -16 24 4" fill="none" stroke="#C9A88A" stroke-width="8" stroke-linecap="round"/>
  <path d="M98 184 v28 M142 184 v28" stroke="#C9A88A" stroke-width="11" stroke-linecap="round"/>
  <g fill="#FFFDF8" stroke="#D7D3CC" stroke-width="3.5">
    <circle cx="80" cy="140" r="30"/><circle cx="160" cy="140" r="30"/>
    <circle cx="120" cy="158" r="36"/><circle cx="82" cy="108" r="28"/><circle cx="158" cy="108" r="28"/>
    <circle cx="120" cy="116" r="38"/>
  </g>
  <ellipse cx="120" cy="106" rx="38" ry="34" fill="#FFE4C8" stroke="#D9B99A" stroke-width="3.5"/>
  <ellipse cx="120" cy="88" rx="20" ry="14" fill="#FFFDF8" stroke="#D7D3CC" stroke-width="3"/>
  ''' + face(120, 110, 0.65, smile='#9A7A62', mouth=0.8))
ART["chick"] = wrap('''<path d="M96 190 l-8 20 M144 190 l8 20" stroke="#F29B3D" stroke-width="7" stroke-linecap="round"/>
  <path d="M88 210 l-16 4 q-4 5 4 6 h18 Z" fill="#FFAE4B" stroke="#E2842A" stroke-width="3" stroke-linejoin="round"/>
  <path d="M152 210 l16 4 q4 5 -4 6 h-18 Z" fill="#FFAE4B" stroke="#E2842A" stroke-width="3" stroke-linejoin="round"/>
  <ellipse cx="70" cy="152" rx="22" ry="30" transform="rotate(24 70 152)" fill="url(#chick)" stroke="#E8A432" stroke-width="4"/>
  <ellipse cx="170" cy="152" rx="22" ry="30" transform="rotate(-24 170 152)" fill="url(#chick)" stroke="#E8A432" stroke-width="4"/>
  <ellipse cx="120" cy="140" rx="68" ry="70" fill="url(#chick)" stroke="#E8A432" stroke-width="4.5"/>
  <path d="M112 52 q8 -16 20 -16 q-2 12 -10 18" fill="#FFD65C" stroke="#E8A432" stroke-width="3.5" stroke-linecap="round"/>
  <ellipse cx="96" cy="102" rx="14" ry="22" transform="rotate(-22 96 102)" fill="url(#shine)"/>
  <path d="M108 140 l12 12 12 -12 q-12 -7 -24 0 Z" fill="#FF9D3D" stroke="#E07B23" stroke-width="3" stroke-linejoin="round"/>
  ''' + face(120, 116, 1.0), '''<radialGradient id="chick" cx="35%" cy="25%" r="75%">
  <stop offset="0%" stop-color="#FFF2A6"/><stop offset="55%" stop-color="#FFDC62"/><stop offset="100%" stop-color="#FFC338"/>
</radialGradient>''')
ART["duck"] = wrap(sp_duck(), '''<radialGradient id="duck" cx="35%" cy="25%" r="75%">
  <stop offset="0%" stop-color="#FFF1A8"/><stop offset="55%" stop-color="#FFDA6A"/><stop offset="100%" stop-color="#FFC247"/>
</radialGradient>''')

# 第 7 阶段：红 黄 蓝 白 黑
ART["redapple"] = wrap(sp_apple('#FF6666', '#E04E4E'))
ART["banana"] = wrap('''<path d="M52 96 q28 96 128 74 q-26 42 -82 28 q-62 -16 -62 -86Z"
  fill="url(#banana)" stroke="#E5B53C" stroke-width="4.5" stroke-linejoin="round"/>
  <path d="M52 96 l-10 -14 M178 170 l12 10" stroke="#9B7642" stroke-width="7" stroke-linecap="round"/>
  <path d="M66 108 q30 62 92 66" fill="none" stroke="#FFF3BF" stroke-width="7" stroke-linecap="round" opacity=".7"/>
  ''' + face(114, 146, 0.68, eye='#8A632B', smile='#8A632B'), '''<linearGradient id="banana" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0%" stop-color="#FFF0A0"/><stop offset="100%" stop-color="#FFD147"/>
</linearGradient>''')
ART["blueballoon"] = wrap(sp_balloon('#5FB8FF', '#3794DF'))
ART["whitecloud"] = wrap(sp_cloud('#FFFFFF', '#B8DDF7'), sh=False)
ART["blackcat"] = wrap(sp_cat('#5B5F78', '#43475E', '#7C819C'), sh=False)

# 第 8 阶段：一 二 三 四 五（数量场景）
ART["oneapple"] = wrap(sp_apple('#FF706B', '#DF554F'))
ART["twoducks"] = wrap(placed(sp_duck(), 76, 146, .52) + placed(sp_duck(), 166, 142, .52)
                       + sparkle(120, 52, .7, '#FFD86B'),
                       '''<radialGradient id="duck" cx="35%" cy="25%" r="75%">
  <stop offset="0%" stop-color="#FFF1A8"/><stop offset="55%" stop-color="#FFDA6A"/><stop offset="100%" stop-color="#FFC247"/>
</radialGradient>''')
ART["threeflowers"] = wrap(placed(sp_flower('#FF9CC2', '#FFD65C'), 58, 146, .42)
                           + placed(sp_flower('#FFD36B', '#FF9B84'), 122, 112, .50)
                           + placed(sp_flower('#A9C8FF', '#FFE07A'), 182, 150, .42))
ART["fourbunnies"] = wrap(placed(sp_bunny('#FFFFFF', '#E5B9C8', '#FFC0D3'), 66, 92, .36)
                          + placed(sp_bunny('#FFF2E4', '#E3C0A4', '#FFB5B5'), 174, 92, .36)
                          + placed(sp_bunny('#FFFFFF', '#E5B9C8', '#FFC0D3'), 66, 178, .36)
                          + placed(sp_bunny('#FFF6E8', '#E8C5AA', '#FFB8C8'), 174, 178, .36),
                          sh=False)
ART["fivestars"] = wrap(''.join([
    star(120, 62, 24), star(64, 112, 22), star(176, 112, 22),
    star(88, 178, 22), star(152, 178, 22)
]) + face(120, 122, 0.45, eye='#9A6A2B', smile='#9A6A2B'), sh=False)

# 第 9 阶段：六 七 八 九 十
ART["sixfish"] = wrap(''.join([
    placed(sp_fish('#FF9D7A', '#FF7B64'), x, y, .32)
    for x, y in ((66, 78), (120, 78), (174, 78), (66, 166), (120, 166), (174, 166))
]), sh=False)
ART["sevenballoons"] = wrap(''.join([
    placed(sp_balloon(col, stroke), x, y, .32)
    for (x, y), col, stroke in [
        ((54, 78), '#FF8FA8', '#DF6683'), ((104, 62), '#FFD15C', '#E8AF3C'),
        ((154, 74), '#7BCBFF', '#4BA3DE'), ((198, 100), '#9DE0A8', '#5FB874'),
        ((78, 158), '#C4A6F7', '#9875D6'), ((134, 158), '#FFAD7A', '#E08552'),
        ((190, 166), '#FF9DC8', '#E06FA5')
    ]
]), sh=False)
ART["eightclouds"] = wrap(''.join([
    placed(sp_cloud('#FFFFFF', '#A9D9FA'), x, y, .28)
    for x, y in ((58, 66), (122, 66), (186, 66), (58, 128), (122, 128), (186, 128), (90, 186), (154, 186))
]), sh=False)
ART["ninecandies"] = wrap(''.join([
    placed(sp_candy(col, '#FFE08A'), x, y, .28)
    for (x, y), col in [((58, 64), '#FF8FB8'), ((120, 64), '#FFD06A'), ((182, 64), '#8BD3F7'),
                        ((58, 124), '#A8E3A0'), ((120, 124), '#FF8FB8'), ((182, 124), '#FFD06A'),
                        ((58, 184), '#8BD3F7'), ((120, 184), '#A8E3A0'), ((182, 184), '#FF9D7A')]
]), sh=False)
ART["tendots"] = wrap(''.join([
    f'<circle cx="{x}" cy="{y}" r="17" fill="{col}" stroke="#FFFFFF" stroke-width="3.5"/>'
    for (x, y), col in [((50, 88), '#FF8E8E'), ((94, 88), '#FFC65C'), ((138, 88), '#FFE07A'),
                        ((182, 88), '#8CD9A8'), ((226 - 8, 88), '#7BCBFF'),
                        ((50, 160), '#9EC9F7'), ((94, 160), '#C4A6F7'), ((138, 160), '#FF9FC8'),
                        ((182, 160), '#FFAE85'), ((218, 160), '#8BD9C8')]
]) + face(134, 124, 0.45, eye='#6C5B6E', smile='#6C5B6E'), sh=False)

# 第 10 阶段：米 饭 面 肉 蛋
ART["ricegrain"] = wrap('''<g fill="#FFFDF6" stroke="#DCCEB4" stroke-width="3">
  <ellipse cx="92" cy="96" rx="14" ry="27" transform="rotate(-24 92 96)"/>
  <ellipse cx="140" cy="88" rx="14" ry="27" transform="rotate(18 140 88)"/>
  <ellipse cx="116" cy="146" rx="14" ry="27" transform="rotate(-8 116 146)"/>
  <ellipse cx="164" cy="152" rx="14" ry="27" transform="rotate(32 164 152)"/>
  <ellipse cx="76" cy="166" rx="14" ry="27" transform="rotate(-38 76 166)"/>
</g>''' + face(116, 146, 0.42, eye='#8C7A62', smile='#8C7A62'))
ART["ricebowl"] = wrap('''<path d="M56 128 h128 q-6 66 -44 74 h-40 q-38 -8 -44 -74Z" fill="url(#bowl)" stroke="#E68A6A" stroke-width="4.5" stroke-linejoin="round"/>
  <path d="M62 128 q58 -54 116 0 q-58 22 -116 0Z" fill="#FFFDF7" stroke="#E4D8C2" stroke-width="3.5"/>
  <ellipse cx="120" cy="206" rx="46" ry="8" fill="#F0C3AC"/>
  <path d="M94 78 q-8 -16 4 -26 M126 74 q-8 -18 4 -28 M154 80 q-8 -16 4 -26" fill="none" stroke="#CBDDEA" stroke-width="4" stroke-linecap="round"/>
  ''' + face(120, 164, 0.72, eye='#9A5D45', smile='#9A5D45'), '''<linearGradient id="bowl" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0%" stop-color="#FFC3A5"/><stop offset="100%" stop-color="#FF9C7A"/>
</linearGradient>''')
ART["noodles"] = wrap('''<path d="M56 126 h128 q-8 68 -44 76 h-40 q-36 -8 -44 -76Z" fill="#8ED0F7" stroke="#4EA6DA" stroke-width="4.5" stroke-linejoin="round"/>
  <g fill="none" stroke="#FFD77A" stroke-width="8" stroke-linecap="round">
    <path d="M76 122 q22 -44 44 -10 t44 -6"/><path d="M80 132 q28 -30 52 0 t32 -12"/>
    <path d="M92 112 q10 -48 28 -20 t28 18"/>
  </g>
  <circle cx="94" cy="118" r="6" fill="#FF9E8E"/><circle cx="146" cy="116" r="6" fill="#8ED89A"/>
  ''' + face(120, 168, 0.7, eye='#36779C', smile='#36779C'))
ART["meat"] = wrap('''<path d="M64 98 q-14 -36 30 -42 q26 -4 42 18 q34 -20 56 12 q22 34 -8 66 q-26 26 -66 22 q-52 -4 -54 -48Z"
  fill="url(#meat)" stroke="#C96B55" stroke-width="4.5" stroke-linejoin="round"/>
  <ellipse cx="124" cy="132" rx="22" ry="16" fill="#FFF0E6" stroke="#E7BAAE" stroke-width="3"/>
  <ellipse cx="92" cy="82" rx="12" ry="18" transform="rotate(-24 92 82)" fill="url(#shine)"/>
  ''' + face(122, 154, 0.6, eye='#8A4638', smile='#8A4638'), '''<radialGradient id="meat" cx="35%" cy="25%" r="75%">
  <stop offset="0%" stop-color="#F7B196"/><stop offset="100%" stop-color="#E2866C"/>
</radialGradient>''')
ART["egg"] = wrap('''<path d="M120 48 C88 48 62 106 62 148 C62 184 88 204 120 204 C152 204 178 184 178 148 C178 106 152 48 120 48Z"
  fill="url(#egg)" stroke="#E0B87B" stroke-width="4.5"/>
  <ellipse cx="96" cy="104" rx="12" ry="22" transform="rotate(-20 96 104)" fill="url(#shine)"/>
  ''' + face(120, 148, 0.82, eye='#8A6740', smile='#8A6740'), '''<radialGradient id="egg" cx="35%" cy="25%" r="75%">
  <stop offset="0%" stop-color="#FFF8E6"/><stop offset="100%" stop-color="#F7DCAD"/>
</radialGradient>''')

# 第 11 阶段：苹 桃 梨 瓜 枣
ART["apple"] = wrap(sp_apple('#FF6F68', '#DF514D'))
ART["peach"] = wrap('''<path d="M120 70 q4 -22 22 -28" fill="none" stroke="#846042" stroke-width="6" stroke-linecap="round"/>
  <path d="M124 54 q18 -18 36 -10 q-4 20 -36 10Z" fill="#74CC8E" stroke="#4EA86A" stroke-width="3.5"/>
  <path d="M120 74 C96 58 62 74 64 112 C66 156 94 190 120 190 C146 190 174 156 176 112 C178 74 144 58 120 74Z"
    fill="url(#peach)" stroke="#EA8398" stroke-width="4.5"/>
  <path d="M120 74 q-6 48 0 116" fill="none" stroke="#EA8398" stroke-width="3" opacity=".7"/>
  <ellipse cx="94" cy="108" rx="11" ry="18" transform="rotate(-20 94 108)" fill="url(#shine)"/>
  ''' + face(120, 136, 0.8, eye='#8A4A5C', smile='#8A4A5C'), '''<radialGradient id="peach" cx="35%" cy="25%" r="75%">
  <stop offset="0%" stop-color="#FFF0D4"/><stop offset="55%" stop-color="#FFC4C8"/><stop offset="100%" stop-color="#FF9BB2"/>
</radialGradient>''')
ART["pear"] = wrap('''<path d="M120 52 q6 -20 22 -22" fill="none" stroke="#846042" stroke-width="6" stroke-linecap="round"/>
  <path d="M124 44 q16 -14 30 -8 q-4 16 -30 8Z" fill="#74CC8E" stroke="#4EA86A" stroke-width="3"/>
  <path d="M120 56 C98 56 94 88 88 108 C70 134 64 174 90 190 C106 200 134 200 150 190 C176 174 170 134 152 108 C146 88 142 56 120 56Z"
    fill="url(#pear)" stroke="#E2B946" stroke-width="4.5"/>
  <ellipse cx="98" cy="116" rx="10" ry="16" transform="rotate(-20 98 116)" fill="url(#shine)"/>
  ''' + face(120, 150, 0.72, eye='#8A6A2B', smile='#8A6A2B'), '''<radialGradient id="pear" cx="35%" cy="25%" r="75%">
  <stop offset="0%" stop-color="#FFF4B0"/><stop offset="100%" stop-color="#F5CE59"/>
</radialGradient>''')
ART["watermelon"] = wrap('''<path d="M38 146 a82 82 0 0 0 164 0Z" fill="#66C77B" stroke="#439F59" stroke-width="4.5" stroke-linejoin="round"/>
  <path d="M50 146 a70 70 0 0 0 140 0Z" fill="#FFF8EE" stroke="#D9E8C8" stroke-width="3"/>
  <path d="M60 146 a60 60 0 0 0 120 0Z" fill="#FF7783" stroke="#E85F6D" stroke-width="3"/>
  <g fill="#5A3B38"><ellipse cx="92" cy="168" rx="4" ry="7" transform="rotate(-16 92 168)"/>
    <ellipse cx="120" cy="180" rx="4" ry="7"/><ellipse cx="148" cy="168" rx="4" ry="7" transform="rotate(16 148 168)"/>
    <ellipse cx="78" cy="150" rx="3.5" ry="6"/><ellipse cx="162" cy="150" rx="3.5" ry="6"/></g>
  ''' + face(120, 118, 0.45, eye='#7A3D44', smile='#7A3D44') + sparkle(196, 66, .7, '#FFD86B'), sh=False)
ART["jujube"] = wrap('''<path d="M120 62 q4 -18 18 -22" fill="none" stroke="#846042" stroke-width="5" stroke-linecap="round"/>
  <ellipse cx="120" cy="134" rx="52" ry="66" fill="url(#jujube)" stroke="#BC4B4B" stroke-width="4.5"/>
  <ellipse cx="98" cy="100" rx="11" ry="20" transform="rotate(-20 98 100)" fill="url(#shine)"/>
  ''' + face(120, 142, 0.75, eye='#7A3434', smile='#7A3434'), '''<radialGradient id="jujube" cx="35%" cy="25%" r="75%">
  <stop offset="0%" stop-color="#F08C7A"/><stop offset="100%" stop-color="#D75959"/>
</radialGradient>''')

# 第 12 阶段：家 门 车 灯 床
ART["house"] = wrap('''<path d="M40 118 L120 48 l80 70Z" fill="#FF9A76" stroke="#DE7455" stroke-width="4.5" stroke-linejoin="round"/>
  <rect x="56" y="116" width="128" height="90" rx="10" fill="#FFF3DC" stroke="#E0B98D" stroke-width="4.5"/>
  <rect x="104" y="150" width="32" height="56" rx="6" fill="#C98A5B" stroke="#9F653E" stroke-width="3.5"/>
  <circle cx="128" cy="180" r="3" fill="#FFE08A"/>
  <rect x="70" y="138" width="24" height="24" rx="5" fill="#A9DEFF" stroke="#6FBADF" stroke-width="3"/>
  <rect x="146" y="138" width="24" height="24" rx="5" fill="#A9DEFF" stroke="#6FBADF" stroke-width="3"/>
  <rect x="132" y="62" width="22" height="34" rx="3" fill="#FFD8A8" stroke="#DE7455" stroke-width="3"/>
  ''' + face(86, 194, 0.4, eye='#8A6740', smile='#8A6740'))
ART["door"] = wrap('''<rect x="56" y="38" width="128" height="178" rx="12" fill="#F3D8B4" stroke="#C99A6B" stroke-width="4.5"/>
  <rect x="70" y="52" width="100" height="164" rx="8" fill="url(#door)" stroke="#A86F43" stroke-width="4"/>
  <path d="M142 134 q20 -8 20 18" fill="none" stroke="#8C5733" stroke-width="4" stroke-linecap="round"/>
  <circle cx="148" cy="150" r="6" fill="#FFD35C" stroke="#D9A63C" stroke-width="2.5"/>
  <rect x="84" y="72" width="28" height="36" rx="5" fill="#FFE6AE" stroke="#B77E4F" stroke-width="3"/>
  ''' + face(114, 146, 0.65, eye='#6C442C', smile='#6C442C') + sparkle(196, 66, .7, '#FFD86B'),
  '''<linearGradient id="door" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0%" stop-color="#DCA774"/><stop offset="100%" stop-color="#C58855"/>
</linearGradient>''')
ART["car"] = wrap('''<path d="M46 152 h148 q14 0 14 14 v22 q0 8 -10 8 H42 q-10 0 -10 -8 v-22 q0 -14 14 -14Z"
  fill="url(#car)" stroke="#3D96D8" stroke-width="4.5" stroke-linejoin="round"/>
  <path d="M72 152 l20 -42 q4 -8 14 -8 h44 q10 0 14 8 l20 42Z" fill="#BDE8FF" stroke="#3D96D8" stroke-width="4" stroke-linejoin="round"/>
  <path d="M120 104 v48" stroke="#3D96D8" stroke-width="3.5"/>
  <circle cx="72" cy="194" r="20" fill="#5B6478" stroke="#3E465A" stroke-width="4"/>
  <circle cx="72" cy="194" r="9" fill="#DCE6F2"/>
  <circle cx="168" cy="194" r="20" fill="#5B6478" stroke="#3E465A" stroke-width="4"/>
  <circle cx="168" cy="194" r="9" fill="#DCE6F2"/>
  <circle cx="48" cy="164" r="7" fill="#FFF0A8"/><circle cx="192" cy="164" r="7" fill="#FFF0A8"/>
  ''' + face(120, 174, 0.62, eye='#2C5878', smile='#2C5878'), '''<linearGradient id="car" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0%" stop-color="#8BD6FF"/><stop offset="100%" stop-color="#55B3F5"/>
</linearGradient>''')
ART["lamp"] = wrap('''<path d="M120 158 v44 M90 204 h60" stroke="#B6A08A" stroke-width="8" stroke-linecap="round"/>
  <path d="M64 144 l18 -66 q2 -8 12 -8 h52 q10 0 12 8 l18 66Z" fill="url(#lamp)" stroke="#E8B446" stroke-width="4.5" stroke-linejoin="round"/>
  <ellipse cx="120" cy="144" rx="56" ry="10" fill="#FFF4B8" stroke="#E8B446" stroke-width="3"/>
  <path d="M120 28 v12 M44 76 l10 6 M196 76 l-10 6" stroke="#FFD35C" stroke-width="5" stroke-linecap="round"/>
  ''' + face(120, 110, 0.72, eye='#A06B2B', smile='#A06B2B'), '''<linearGradient id="lamp" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0%" stop-color="#FFF0A8"/><stop offset="100%" stop-color="#FFD35C"/>
</linearGradient>''')
ART["bed"] = wrap('''<rect x="42" y="86" width="16" height="116" rx="6" fill="#C99362" stroke="#9E6C42" stroke-width="3.5"/>
  <rect x="42" y="174" width="156" height="30" rx="8" fill="#D9A672" stroke="#9E6C42" stroke-width="4"/>
  <rect x="54" y="130" width="134" height="44" rx="12" fill="#B8DCFF" stroke="#6FB0E8" stroke-width="4"/>
  <rect x="54" y="148" width="134" height="30" rx="10" fill="#FFF8EC" stroke="#D9CCB8" stroke-width="3"/>
  <rect x="60" y="112" width="44" height="30" rx="10" fill="#FFFFFF" stroke="#D9CCB8" stroke-width="3"/>
  <circle cx="182" cy="192" r="10" fill="#9E6C42"/><circle cx="58" cy="192" r="10" fill="#9E6C42"/>
  ''' + face(142, 136, 0.42, eye='#4C7FA8', smile='#4C7FA8') + sparkle(196, 60, .6, '#C4E6FF'))

# 第 13 阶段：书 纸 笔 杯 包
ART["book"] = wrap('''<path d="M120 76 C98 58 60 56 38 64 v122 c22 -8 60 -6 82 12 c22 -18 60 -20 82 -12 V64 c-22 -8 -60 -6 -82 12Z"
  fill="#FFF8E8" stroke="#E89372" stroke-width="4.5" stroke-linejoin="round"/>
  <path d="M120 76 v122" stroke="#E89372" stroke-width="4"/>
  <path d="M56 96 h44 M56 118 h44 M140 96 h44 M140 118 h44" stroke="#C6DDF0" stroke-width="4" stroke-linecap="round"/>
  <circle cx="72" cy="152" r="9" fill="#FFD35C"/><circle cx="168" cy="152" r="9" fill="#8CD9A8"/>
  ''' + face(120, 64, 0.5, eye='#9A6644', smile='#9A6644'))
ART["paper"] = wrap('''<path d="M58 42 h92 l32 32 v124 q0 8 -8 8 H58 q-8 0 -8 -8 V50 q0 -8 8 -8Z"
  fill="#FFFFFF" stroke="#A9D2EE" stroke-width="4.5" stroke-linejoin="round"/>
  <path d="M150 42 v32 h32" fill="#EAF6FF" stroke="#A9D2EE" stroke-width="4" stroke-linejoin="round"/>
  <path d="M72 106 h96 M72 130 h96 M72 154 h66" stroke="#C8E2F4" stroke-width="5" stroke-linecap="round"/>
  ''' + face(108, 178, 0.5, eye='#5D8AAE', smile='#5D8AAE'), sh=False)
ART["pen"] = wrap('''<path d="M164 38 l38 38 -100 100 -46 8 8 -46Z" fill="url(#pen)" stroke="#DF6E9C" stroke-width="4.5" stroke-linejoin="round"/>
  <path d="M164 38 l24 24 -16 16 -24 -24Z" fill="#FFD86B" stroke="#DFAE45" stroke-width="3"/>
  <path d="M56 184 l-8 22 22 -8Z" fill="#4A4A5E"/>
  <path d="M96 148 l38 38" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" opacity=".7"/>
  ''' + face(120, 124, 0.55, eye='#7A3E5A', smile='#7A3E5A'), '''<linearGradient id="pen" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0%" stop-color="#FFB3D6"/><stop offset="100%" stop-color="#FF80B5"/>
</linearGradient>''')
ART["cup"] = wrap('''<path d="M170 96 q30 0 30 28 t-30 28" fill="none" stroke="#5DB5E8" stroke-width="10" stroke-linecap="round"/>
  <path d="M62 76 h108 l-10 118 q-2 12 -14 12 H86 q-12 0 -14 -12Z" fill="url(#cup)" stroke="#4BA3DC" stroke-width="4.5" stroke-linejoin="round"/>
  <ellipse cx="116" cy="76" rx="54" ry="12" fill="#D6F2FF" stroke="#4BA3DC" stroke-width="3.5"/>
  <path d="M78 102 q4 44 8 76" fill="none" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round" opacity=".65"/>
  ''' + face(118, 144, 0.72, eye='#36779C', smile='#36779C'), '''<linearGradient id="cup" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0%" stop-color="#C4EAFF"/><stop offset="100%" stop-color="#7FCBF8"/>
</linearGradient>''')
ART["bag"] = wrap('''<path d="M84 88 q0 -42 36 -42 t36 42" fill="none" stroke="#D99642" stroke-width="10" stroke-linecap="round"/>
  <rect x="52" y="86" width="136" height="122" rx="22" fill="url(#bag)" stroke="#DE9B4C" stroke-width="4.5"/>
  <path d="M52 132 h136" stroke="#DE9B4C" stroke-width="4"/>
  <rect x="92" y="132" width="56" height="32" rx="10" fill="#FFF0C4" stroke="#DE9B4C" stroke-width="3.5"/>
  <path d="M120 136 v24" stroke="#DE9B4C" stroke-width="3"/>
  ''' + face(120, 180, 0.6, eye='#8A5A2B', smile='#8A5A2B'), '''<linearGradient id="bag" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0%" stop-color="#FFD98A"/><stop offset="100%" stop-color="#FFBA63"/>
</linearGradient>''')

# 第 14 阶段：衣 帽 鞋 袜 裤
ART["shirt"] = wrap('''<path d="M82 56 l38 16 38 -16 38 30 -22 28 -14 -10 v100 q0 8 -10 8 H90 q-10 0 -10 -8 V104 l-14 10 -22 -28Z"
  fill="url(#shirt)" stroke="#E8836E" stroke-width="4.5" stroke-linejoin="round"/>
  <path d="M104 60 q16 18 32 0" fill="none" stroke="#E8836E" stroke-width="4" stroke-linecap="round"/>
  <circle cx="120" cy="126" r="7" fill="#FFF4D0"/><circle cx="120" cy="154" r="7" fill="#FFF4D0"/>
  ''' + face(120, 126, 0.42, eye='#9A5242', smile='#9A5242'), '''<linearGradient id="shirt" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0%" stop-color="#FFC1AB"/><stop offset="100%" stop-color="#FF9B86"/>
</linearGradient>''')
ART["hat"] = wrap('''<path d="M64 148 q-8 -78 56 -78 t56 78Z" fill="url(#hat)" stroke="#E2AF43" stroke-width="4.5" stroke-linejoin="round"/>
  <ellipse cx="120" cy="152" rx="98" ry="20" fill="#FFE28A" stroke="#E2AF43" stroke-width="4.5"/>
  <path d="M64 126 h112" stroke="#FF8E98" stroke-width="14"/>
  <circle cx="120" cy="64" r="11" fill="#FF8E98" stroke="#E06A7A" stroke-width="3"/>
  ''' + face(120, 106, 0.55, eye='#9A6A2B', smile='#9A6A2B'), '''<linearGradient id="hat" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0%" stop-color="#FFF0A8"/><stop offset="100%" stop-color="#FFD35C"/>
</linearGradient>''')
ART["shoe"] = wrap('''<path d="M48 148 q16 -12 36 -12 l20 -40 q6 -10 18 -4 l14 24 q34 6 56 28 q12 12 4 30 q-6 14 -26 14 H60 q-18 0 -20 -18Z"
  fill="url(#shoe)" stroke="#4B9DD8" stroke-width="4.5" stroke-linejoin="round"/>
  <path d="M48 178 h164" stroke="#FFFFFF" stroke-width="9" stroke-linecap="round"/>
  <path d="M102 122 l14 16 M116 114 l14 18" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round"/>
  ''' + face(134, 158, 0.5, eye='#2E648A', smile='#2E648A'), '''<linearGradient id="shoe" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0%" stop-color="#AEE0FF"/><stop offset="100%" stop-color="#6BC0F7"/>
</linearGradient>''')
ART["sock"] = wrap('''<path d="M88 46 h56 v76 q0 16 20 26 q26 14 16 40 q-12 26 -46 16 q-26 -8 -46 -34Z"
  fill="url(#sock)" stroke="#E489AE" stroke-width="4.5" stroke-linejoin="round"/>
  <path d="M88 68 h56 M88 84 h56" stroke="#FFFFFF" stroke-width="8"/>
  <path d="M92 52 h48" stroke="#FF8FB8" stroke-width="10" stroke-linecap="round"/>
  ''' + face(116, 158, 0.5, eye='#8A4A68', smile='#8A4A68'), '''<linearGradient id="sock" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0%" stop-color="#FFE1EE"/><stop offset="100%" stop-color="#FFB8D4"/>
</linearGradient>''')
ART["pants"] = wrap('''<path d="M70 48 h100 v56 l-10 106 q-2 8 -12 8 h-16 q-10 0 -12 -8 l-8 -66 -8 66 q-2 8 -12 8 H82 q-10 0 -12 -8 L60 104Z"
  fill="url(#pants)" stroke="#5C9DD9" stroke-width="4.5" stroke-linejoin="round"/>
  <rect x="70" y="48" width="100" height="18" rx="6" fill="#A8D8FF" stroke="#5C9DD9" stroke-width="3.5"/>
  <path d="M80 96 h80" stroke="#5C9DD9" stroke-width="3" stroke-dasharray="5 5"/>
  ''' + face(120, 80, 0.45, eye='#326A99', smile='#326A99'), '''<linearGradient id="pants" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0%" stop-color="#BCE2FF"/><stop offset="100%" stop-color="#86C4F7"/>
</linearGradient>''')

# 第 15 阶段：走 跑 跳 坐 站
def sp_action_person(pose='walk', shirt='#FF9E85'):
    if pose == 'walk':
        limbs = '''<path d="M96 152 l-20 44 M144 152 l22 44" stroke="#7FAFE8" stroke-width="14" stroke-linecap="round"/>
          <path d="M84 124 l-24 22 M156 124 l24 -14" stroke="#FFE0BC" stroke-width="12" stroke-linecap="round"/>'''
    elif pose == 'run':
        limbs = '''<path d="M98 152 l-34 34 M142 152 l34 22" stroke="#7FAFE8" stroke-width="14" stroke-linecap="round"/>
          <path d="M84 124 l-30 -8 M156 124 l28 -22" stroke="#FFE0BC" stroke-width="12" stroke-linecap="round"/>'''
    elif pose == 'jump':
        limbs = '''<path d="M96 152 l-24 24 M144 152 l24 24" stroke="#7FAFE8" stroke-width="14" stroke-linecap="round"/>
          <path d="M84 124 l-28 -30 M156 124 l28 -30" stroke="#FFE0BC" stroke-width="12" stroke-linecap="round"/>'''
    elif pose == 'sit':
        limbs = '''<path d="M96 152 l0 42 h34 M144 152 l0 42" stroke="#7FAFE8" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>
          <path d="M84 124 l-12 26 M156 124 l12 26" stroke="#FFE0BC" stroke-width="12" stroke-linecap="round"/>
          <rect x="64" y="180" width="112" height="14" rx="6" fill="#C99362" stroke="#9E6C42" stroke-width="3"/>
          <path d="M76 194 v18 M164 194 v18" stroke="#9E6C42" stroke-width="8" stroke-linecap="round"/>'''
    else:
        limbs = '''<path d="M102 152 v54 M138 152 v54" stroke="#7FAFE8" stroke-width="14" stroke-linecap="round"/>
          <path d="M84 124 l-26 12 M156 124 l26 -12" stroke="#FFE0BC" stroke-width="12" stroke-linecap="round"/>'''
    return ('''<circle cx="120" cy="72" r="32" fill="#FFE0BC" stroke="#E5AE82" stroke-width="4"/>
      <path d="M88 68 q4 -32 32 -32 t32 32 q-14 -12 -32 -8 q-18 -4 -32 8Z" fill="#7B5A45"/>
      ''' + limbs + f'''
      <path d="M120 110 q-38 4 -42 40 l-2 12 q0 8 10 8 h68 q10 0 10 -8 l-2 -12 q-4 -36 -42 -40Z"
        fill="{shirt}" stroke="#E57F6B" stroke-width="4" stroke-linejoin="round"/>
      ''' + face(120, 76, 0.66))

ART["walking"] = wrap(sp_action_person('walk'))
ART["running"] = wrap(sp_action_person('run', '#FFA9C4'), sh=False)
ART["jumping"] = wrap('''<ellipse cx="74" cy="164" rx="44" ry="36" fill="url(#frog)" stroke="#4EAE69" stroke-width="4.5"/>
  <ellipse cx="166" cy="164" rx="44" ry="36" fill="url(#frog)" stroke="#4EAE69" stroke-width="4.5"/>
  <ellipse cx="120" cy="124" rx="58" ry="50" fill="url(#frog)" stroke="#4EAE69" stroke-width="4.5"/>
  <circle cx="94" cy="80" r="18" fill="url(#frog)" stroke="#4EAE69" stroke-width="4"/>
  <circle cx="146" cy="80" r="18" fill="url(#frog)" stroke="#4EAE69" stroke-width="4"/>
  <circle cx="94" cy="80" r="9" fill="#FFFFFF"/><circle cx="146" cy="80" r="9" fill="#FFFFFF"/>
  <circle cx="96" cy="82" r="5" fill="#3A3A50"/><circle cx="144" cy="82" r="5" fill="#3A3A50"/>
  <ellipse cx="144" cy="186" rx="16" ry="10" fill="#B9EB9C"/>
  <ellipse cx="96" cy="186" rx="16" ry="10" fill="#B9EB9C"/>
  ''' + face(120, 132, 0.82, eye='#3E7C50', smile='#3E7C50'), '''<radialGradient id="frog" cx="35%" cy="25%" r="75%">
  <stop offset="0%" stop-color="#C9F098"/><stop offset="100%" stop-color="#7BD07C"/>
</radialGradient>''')
ART["sitting"] = wrap(sp_action_person('sit', '#96C4F7'))
ART["standing"] = wrap(sp_action_person('stand', '#FFC878'))

# 第 16 阶段：笑 哭 吃 喝 睡
ART["smileface"] = wrap('''<circle cx="120" cy="126" r="78" fill="url(#smile)" stroke="#EBB84A" stroke-width="4.5"/>
  <ellipse cx="96" cy="94" rx="14" ry="20" transform="rotate(-20 96 94)" fill="url(#shine)"/>
  <path d="M82 112 q12 -14 24 0 M134 112 q12 -14 24 0" fill="none" stroke="#8C5A2B" stroke-width="5" stroke-linecap="round"/>
  <path d="M82 148 q38 38 76 0Z" fill="#FF8B8B" stroke="#B95A4A" stroke-width="4" stroke-linejoin="round"/>
  <path d="M92 150 q28 8 56 0" fill="#FFFFFF"/>
  <ellipse cx="64" cy="138" rx="12" ry="7" fill="#FF9E9E" opacity=".7"/>
  <ellipse cx="176" cy="138" rx="12" ry="7" fill="#FF9E9E" opacity=".7"/>
  ''' + sparkle(196, 56, .8, '#FFD86B') + sparkle(44, 62, .6, '#FFE9A0'),
  '''<radialGradient id="smile" cx="35%" cy="25%" r="75%">
  <stop offset="0%" stop-color="#FFF4B0"/><stop offset="100%" stop-color="#FFD65C"/>
</radialGradient>''', sh=False)
ART["cryface"] = wrap('''<circle cx="120" cy="126" r="74" fill="#BFE6FF" stroke="#7CBEEB" stroke-width="4.5"/>
  <path d="M80 104 q14 -14 28 0 M132 104 q14 -14 28 0" fill="none" stroke="#4C7FA8" stroke-width="5" stroke-linecap="round"/>
  <path d="M94 116 q-10 26 0 36 q10 -10 0 -36Z" fill="#7CCBFB" stroke="#4AA6E0" stroke-width="2.5"/>
  <path d="M146 116 q-10 26 0 36 q10 -10 0 -36Z" fill="#7CCBFB" stroke="#4AA6E0" stroke-width="2.5"/>
  <path d="M98 166 q22 -22 44 0" fill="none" stroke="#4C7FA8" stroke-width="5" stroke-linecap="round"/>
  <ellipse cx="64" cy="140" rx="11" ry="6" fill="#9AD4FA" opacity=".8"/>
  <ellipse cx="176" cy="140" rx="11" ry="6" fill="#9AD4FA" opacity=".8"/>
  ''' + sparkle(194, 60, .5, '#FFFFFF'), sh=False)
ART["eating"] = wrap('''<circle cx="120" cy="118" r="64" fill="#FFE0BC" stroke="#E5AE82" stroke-width="4.5"/>
  <path d="M88 72 q4 -28 32 -28 t32 28 q-14 -10 -32 -8 q-18 -2 -32 8Z" fill="#7B5A45"/>
  <ellipse cx="120" cy="142" rx="26" ry="20" fill="#A84C50" stroke="#7C3438" stroke-width="3"/>
  <circle cx="120" cy="136" r="14" fill="#FF8B80" stroke="#DF655D" stroke-width="3"/>
  <path d="M84 104 q12 -10 24 0 M132 104 q12 -10 24 0" fill="none" stroke="#5B4636" stroke-width="5" stroke-linecap="round"/>
  <path d="M186 152 l-38 -16" stroke="#846042" stroke-width="6" stroke-linecap="round"/>
  <circle cx="192" cy="156" r="18" fill="#FF706B" stroke="#DF554F" stroke-width="3.5"/>
  <ellipse cx="76" cy="130" rx="10" ry="6" fill="#FF9EA8" opacity=".7"/>
  <ellipse cx="164" cy="130" rx="10" ry="6" fill="#FF9EA8" opacity=".7"/>''')
ART["drinking"] = wrap('''<circle cx="112" cy="118" r="60" fill="#FFE0BC" stroke="#E5AE82" stroke-width="4.5"/>
  <path d="M80 74 q4 -26 32 -26 t32 26 q-14 -10 -32 -8 q-18 -2 -32 8Z" fill="#7B5A45"/>
  <path d="M78 102 q10 -10 20 0 M126 102 q10 -10 20 0" fill="none" stroke="#5B4636" stroke-width="5" stroke-linecap="round"/>
  <path d="M112 142 q12 10 24 0" fill="none" stroke="#8C3B3C" stroke-width="4" stroke-linecap="round"/>
  <path d="M164 118 h30 l-6 62 h-18Z" fill="#B8E4FF" stroke="#5FB8EA" stroke-width="4" stroke-linejoin="round"/>
  <path d="M172 112 h14" stroke="#5FB8EA" stroke-width="5" stroke-linecap="round"/>
  <path d="M160 142 l-14 4" stroke="#8BD5FF" stroke-width="5" stroke-linecap="round"/>''')
ART["sleeping"] = wrap('''<ellipse cx="120" cy="186" rx="84" ry="26" fill="#E8DCFA" stroke="#C0A9E8" stroke-width="4"/>
  <ellipse cx="104" cy="150" rx="58" ry="48" fill="#D3A472" stroke="#AB7C4E" stroke-width="4.5"/>
  <circle cx="68" cy="116" r="18" fill="#D3A472" stroke="#AB7C4E" stroke-width="4"/>
  <circle cx="128" cy="110" r="18" fill="#D3A472" stroke="#AB7C4E" stroke-width="4"/>
  <ellipse cx="104" cy="158" rx="24" ry="17" fill="#F7DEC6"/>
  <path d="M86 146 q8 8 16 0 M112 142 q8 8 16 0" fill="none" stroke="#6B4A36" stroke-width="3.5" stroke-linecap="round"/>
  <ellipse cx="104" cy="164" rx="6" ry="5" fill="#6B4A36"/>
  <text x="158" y="86" font-size="28" font-weight="900" fill="#A88CE0" font-family="sans-serif">z</text>
  <text x="182" y="62" font-size="22" font-weight="900" fill="#C0A9E8" font-family="sans-serif">z</text>''', sh=False)

# 第 17 阶段：大 小 多 少 长
ART["bigballoon"] = wrap(sp_balloon('#FF8B8B', '#E56262'))
ART["smallballoon"] = wrap(placed(sp_balloon('#8AC9FF', '#4EA6E0'), 120, 132, .58) + sparkle(178, 84, .6, '#FFD86B'))
ART["manycandies"] = wrap(''.join([
    placed(sp_candy(col, '#FFE08A'), x, y, .30)
    for (x, y), col in [((56, 72), '#FF8FB8'), ((118, 62), '#FFD06A'), ((182, 76), '#8BD3F7'),
                        ((74, 138), '#A8E3A0'), ((142, 138), '#FF9D7A'), ((104, 192), '#C6A9F5'),
                        ((176, 186), '#FF8FB8')]
]), sh=False)
ART["onecandy"] = wrap(sp_candy('#FFD06A', '#FFE9AE') + sparkle(192, 68, .5, '#FFD86B'))
ART["longtail"] = wrap('''<path d="M60 152 q-30 32 6 46 q34 12 62 -14 q22 -22 54 -4 q34 20 48 -12"
  fill="none" stroke="url(#tail)" stroke-width="26" stroke-linecap="round"/>
  <path d="M60 152 q-30 32 6 46 q34 12 62 -14 q22 -22 54 -4 q34 20 48 -12"
  fill="none" stroke="#A67B54" stroke-width="3" stroke-linecap="round" opacity=".45"/>
  <ellipse cx="80" cy="86" rx="46" ry="42" fill="#D9A877" stroke="#AB7C4E" stroke-width="4.5"/>
  <path d="M52 62 l-14 -20 M108 62 l14 -20" stroke="#AB7C4E" stroke-width="9" stroke-linecap="round"/>
  <circle cx="66" cy="82" r="5" fill="#4A2B2A"/><circle cx="95" cy="82" r="5" fill="#4A2B2A"/>
  <ellipse cx="80" cy="98" rx="8" ry="5" fill="#FF9EA8" opacity=".7"/>
  <path d="M72 98 q8 8 16 0" fill="none" stroke="#8C3B3C" stroke-width="3" stroke-linecap="round"/>
  ''' + sparkle(196, 62, .7, '#FFD86B'),
  '''<linearGradient id="tail" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0%" stop-color="#E3B88C"/><stop offset="100%" stop-color="#C99263"/>
</linearGradient>''', sh=False)

# 第 18 阶段：上 下 左 右 中
ART["birdup"] = wrap('''<path d="M62 186 h116" stroke="#A8DC94" stroke-width="8" stroke-linecap="round"/>
  <path d="M120 186 v-22" stroke="#9AC488" stroke-width="5" stroke-linecap="round"/>
  ''' + placed(ART["bird"].replace('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 240" width="240" height="240" role="img">', '')
               .replace('</svg>', ''), 120, 86, .55)
  + '<path d="M120 132 v34" stroke="#FFB35C" stroke-width="4" stroke-dasharray="6 7" stroke-linecap="round"/>'
  + sparkle(186, 60, .6, '#FFD86B'), sh=False)
ART["fishdown"] = wrap('''<path d="M52 56 h136" stroke="#8BCBF0" stroke-width="8" stroke-linecap="round"/>
  <path d="M120 64 v34" stroke="#63B4E5" stroke-width="4" stroke-dasharray="6 7" stroke-linecap="round"/>
  ''' + placed(sp_fish('#FF9D7A', '#FF7B64'), 120, 162, .58)
  + '<ellipse cx="186" cy="86" rx="6" ry="8" fill="#8BD8FF"/>'
  + '<ellipse cx="64" cy="102" rx="5" ry="7" fill="#8BD8FF"/>', sh=False)
ART["rabbitleft"] = wrap(placed(sp_bunny(), 74, 120, .72)
                         + '<path d="M176 120 h-40" stroke="#FF9EB8" stroke-width="7" stroke-linecap="round"/>'
                         + '<path d="M146 104 l-16 16 16 16" fill="none" stroke="#FF9EB8" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
                         + '<circle cx="200" cy="120" r="9" fill="#FFD86B"/>', sh=False)
ART["rabbitright"] = wrap('<circle cx="40" cy="120" r="9" fill="#FFD86B"/>'
                          + '<path d="M64 120 h40" stroke="#FF9EB8" stroke-width="7" stroke-linecap="round"/>'
                          + '<path d="M94 104 l16 16 -16 16" fill="none" stroke="#FF9EB8" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
                          + placed(sp_bunny(), 166, 120, .72), sh=False)
ART["bearmiddle"] = wrap(placed(sp_bear(), 120, 120, .92)
                         + '<circle cx="38" cy="120" r="8" fill="#FFC0D3"/><circle cx="202" cy="120" r="8" fill="#FFC0D3"/>'
                         + sparkle(44, 62, .6, '#FFD86B') + sparkle(198, 62, .6, '#FFD86B'), sh=False)

# 第 19 阶段：爸 妈 爷 奶 友
def sp_adult(hair='#6B4E3D', shirt='#6FAEEA', glasses=False, gray=False):
    h = '#B8BEC8' if gray else hair
    return (f'''<circle cx="120" cy="78" r="38" fill="#FFE0BC" stroke="#E5AE82" stroke-width="4"/>
      <path d="M82 72 q2 -38 38 -38 t38 38 q-12 -14 -38 -12 q-26 -2 -38 12Z" fill="{h}"/>
      ''' + ('''<circle cx="105" cy="78" r="10" fill="none" stroke="#6C6C80" stroke-width="3"/>
      <circle cx="135" cy="78" r="10" fill="none" stroke="#6C6C80" stroke-width="3"/>
      <path d="M115 78 h10" stroke="#6C6C80" stroke-width="3"/>''' if glasses else '')
      + f'''<path d="M120 118 q-46 6 -52 48 l-4 48 q0 10 12 10 h88 q12 0 12 -10 l-4 -48 q-6 -42 -52 -48Z"
        fill="{shirt}" stroke="#5B8BC0" stroke-width="4" stroke-linejoin="round"/>
      <path d="M72 148 l-24 32 M168 148 l24 32" stroke="#FFE0BC" stroke-width="13" stroke-linecap="round"/>
      ''' + face(120, 82, 0.68))

ART["dad"] = wrap(sp_adult('#5B4334', '#6FAEEA'))
ART["mom"] = wrap('''<path d="M88 78 q-8 -44 32 -44 t32 44 q-10 -18 -32 -14 q-22 -4 -32 14Z" fill="#6B4A3E"/>
  ''' + sp_adult('#6B4A3E', '#F58FB4'), sh=False)
ART["grandpa"] = wrap(sp_adult('#B8BEC8', '#9FB7D4', glasses=True, gray=True) + '''<path d="M102 102 q18 22 36 0 q-18 8 -36 0Z" fill="#E8EDF2" stroke="#C5CDD8" stroke-width="2"/>''')
ART["grandma"] = wrap(sp_adult('#C5C9D2', '#C9A5D8', glasses=True, gray=True)
                      + '<circle cx="84" cy="72" r="12" fill="#C5C9D2"/><circle cx="156" cy="72" r="12" fill="#C5C9D2"/>')
ART["friend"] = wrap('''<ellipse cx="74" cy="152" rx="42" ry="48" fill="url(#shirt)" stroke="#E5826E" stroke-width="4"/>
      ''' + sp_bunny('#FFFFFF', '#E5B9C8', '#FFC0D3')
      + '''<path d="M148 168 q16 -14 32 0" fill="none" stroke="#FF9EB8" stroke-width="6" stroke-linecap="round"/>''',
      '''<linearGradient id="shirt" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0%" stop-color="#FFC1AB"/><stop offset="100%" stop-color="#FF9B86"/>
</linearGradient>''', sh=False)

# 第 20 阶段：好 爱 玩 来 去
ART["happyheart"] = wrap(heart(120, 126, 1.75) + sparkle(54, 72, .7, '#FFD86B') + sparkle(190, 68, .7, '#FFD86B')
                         + face(120, 130, 0.55, eye='#A63C58', smile='#A63C58'), sh=False)
ART["lovehug"] = wrap(placed(sp_bear(), 96, 134, .68)
                      + placed(sp_bunny(), 150, 134, .62)
                      + heart(120, 62, .52, '#FF7F9A', '#E85C7B') + sparkle(186, 86, .55, '#FFD86B'), sh=False)
ART["toy"] = wrap('''<rect x="56" y="138" width="128" height="68" rx="14" fill="url(#toy)" stroke="#E09C52" stroke-width="4.5"/>
  <circle cx="88" cy="132" r="30" fill="#FF8FA8" stroke="#DF6683" stroke-width="4"/>
  <rect x="124" y="100" width="34" height="44" rx="7" fill="#8BD3F7" stroke="#4EA6DA" stroke-width="3.5"/>
  <circle cx="176" cy="116" r="22" fill="#FFD35C" stroke="#E5AE3C" stroke-width="3.5"/>
  ''' + face(120, 174, 0.58, eye='#8A5A2B', smile='#8A5A2B'),
  '''<linearGradient id="toy" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0%" stop-color="#FFE0A8"/><stop offset="100%" stop-color="#FFC066"/>
</linearGradient>''')
ART["comebunny"] = wrap(placed(sp_bunny(), 142, 120, .82)
                        + '<path d="M84 120 h-30" stroke="#FFA8C0" stroke-width="7" stroke-linecap="round"/>'
                        + '<path d="M68 104 l-16 16 16 16" fill="none" stroke="#FFA8C0" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
                        + sparkle(48, 70, .6, '#FFD86B'), sh=False)
ART["gobunny"] = wrap(placed(sp_bunny(), 94, 120, .82)
                      + '<path d="M158 120 h30" stroke="#9CC9F7" stroke-width="7" stroke-linecap="round"/>'
                      + '<path d="M174 104 l16 16 -16 16" fill="none" stroke="#9CC9F7" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
                      + sparkle(196, 70, .6, '#FFD86B'), sh=False)


def main():
    os.makedirs(OBJ, exist_ok=True)
    os.makedirs(ANI, exist_ok=True)

    data_js = os.path.join(ROOT, "js", "hanzi-data.js")
    with open(data_js, encoding="utf-8") as f:
        keys = re.findall(r"c\('[^']+',\s*'[^']+',\s*'([^']+)'", f.read())
    if len(keys) != 100:
        raise RuntimeError(f"配置中应有 100 个汉字，实际 {len(keys)}")

    missing = [k for k in keys if k not in ART]
    if missing:
        raise RuntimeError("缺少插画定义: " + ", ".join(missing))

    for key in sorted(set(keys)):
        with open(os.path.join(OBJ, key + ".svg"), "w", encoding="utf-8") as f:
            f.write(ART[key])

    # 贯穿 20 个阶段的小伙伴：小白兔
    bunny = wrap(sp_bunny(), sh=True)
    with open(os.path.join(ANI, "bunny.svg"), "w", encoding="utf-8") as f:
        f.write(bunny)

    print(f"generated {len(set(keys))} object SVGs + bunny.svg")


if __name__ == "__main__":
    main()
