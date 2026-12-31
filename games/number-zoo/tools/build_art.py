# -*- coding: utf-8 -*-
"""生成「数字动物乐园」全部手绘卡通 SVG 素材。

- assets/images/objects/：0~9 对应的 10 种计数物品（每个都是独立可爱的角色）
- assets/images/animals/：首页打招呼的小动物
风格与 games/abc 保持一致：柔和渐变、圆润描边、大眼睛、腮红、高光、软阴影。

运行：python tools/build_art.py
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OBJ = os.path.join(ROOT, "assets", "images", "objects")
ANI = os.path.join(ROOT, "assets", "images", "animals")


def wrap(body, defs="", size=240, role="img"):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" width="{size}" height="{size}" role="{role}">
<defs>
  <radialGradient id="shadow" cx="50%" cy="50%" r="50%">
    <stop offset="0%" stop-color="#5B6B7C" stop-opacity=".22"/>
    <stop offset="100%" stop-color="#5B6B7C" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="shine" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#FFFFFF" stop-opacity=".72"/>
    <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
  </linearGradient>
{defs}
</defs>
{body}
</svg>
'''


def face(cx, cy, scale=1.0, eye='#4A2B2A', smile='#8C3B3C', blush='#FF9EA8', mouth=1.0):
    return f'''<g transform="translate({cx} {cy}) scale({scale})">
  <circle cx="-20" cy="-4" r="5.5" fill="{eye}"/>
  <circle cx="20" cy="-4" r="5.5" fill="{eye}"/>
  <circle cx="-21.6" cy="-6" r="2" fill="#fff"/>
  <circle cx="18.4" cy="-6" r="2" fill="#fff"/>
  <ellipse cx="-34" cy="8" rx="7.5" ry="4.5" fill="{blush}" opacity=".65"/>
  <ellipse cx="34" cy="8" rx="7.5" ry="4.5" fill="{blush}" opacity=".65"/>
  <path d="M-11 8 Q0 {8 + 12 * mouth} 11 8" fill="none" stroke="{smile}" stroke-width="3.6" stroke-linecap="round"/>
</g>'''


OBJECTS = {}

# 0：空空的盘子（中心是空的，盘子本身带笑脸）
OBJECTS["plate"] = wrap('''<ellipse cx="120" cy="206" rx="88" ry="15" fill="url(#shadow)"/>
  <ellipse cx="120" cy="140" rx="94" ry="72" fill="#DCECFF" stroke="#7FB8EE" stroke-width="5"/>
  <ellipse cx="120" cy="134" rx="94" ry="72" fill="#FFFFFF" stroke="#88C2F5" stroke-width="4.5"/>
  <ellipse cx="120" cy="134" rx="68" ry="50" fill="#F4FAFF" stroke="#BDDDFA" stroke-width="4"/>
  <path d="M58 108 A70 52 0 0 1 152 88" fill="none" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round" opacity=".8"/>
  <!-- 空空的中心：轻轻的虚线圆，表示什么也没有 -->
  <circle cx="120" cy="134" r="24" fill="none" stroke="#C6E1FA" stroke-width="3" stroke-dasharray="5 7"/>
  <path d="M112 128 q8-7 16 0" fill="none" stroke="#C6E1FA" stroke-width="3" stroke-linecap="round"/>
  <g transform="translate(0 16)">
    <circle cx="98" cy="178" r="4.6" fill="#4A2B2A"/><circle cx="142" cy="178" r="4.6" fill="#4A2B2A"/>
    <circle cx="96.6" cy="176.5" r="1.7" fill="#fff"/><circle cx="140.6" cy="176.5" r="1.7" fill="#fff"/>
    <ellipse cx="86" cy="184" rx="6" ry="3.5" fill="#FF9EA8" opacity=".6"/>
    <ellipse cx="154" cy="184" rx="6" ry="3.5" fill="#FF9EA8" opacity=".6"/>
    <path d="M111 185 Q120 191 129 185" fill="none" stroke="#8C3B3C" stroke-width="3" stroke-linecap="round"/>
  </g>
  <path d="M42 48l2.6 7.4L52 58l-7.4 2.6L42 68l-2.6-7.4L32 58l7.4-2.6Z" fill="#FFD86B"/>
''', '''  <linearGradient id="plate" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#FFFFFF"/><stop offset="100%" stop-color="#E8F4FF"/>
  </linearGradient>''')

# 1：一只小鸡
OBJECTS["chick"] = wrap('''<ellipse cx="120" cy="214" rx="66" ry="12" fill="url(#shadow)"/>
  <path d="M96 186 l-8 22 M144 186 l8 22" stroke="#F29B3D" stroke-width="7" stroke-linecap="round"/>
  <path d="M88 208 l-16 4 q-4 5 4 6 h18 Z" fill="#FFAE4B" stroke="#E2842A" stroke-width="3" stroke-linejoin="round"/>
  <path d="M152 208 l16 4 q4 5 -4 6 h-18 Z" fill="#FFAE4B" stroke="#E2842A" stroke-width="3" stroke-linejoin="round"/>
  <ellipse cx="70" cy="152" rx="22" ry="30" transform="rotate(24 70 152)" fill="url(#chick)" stroke="#E8A432" stroke-width="4"/>
  <ellipse cx="170" cy="152" rx="22" ry="30" transform="rotate(-24 170 152)" fill="url(#chick)" stroke="#E8A432" stroke-width="4"/>
  <ellipse cx="120" cy="140" rx="68" ry="70" fill="url(#chick)" stroke="#E8A432" stroke-width="4.5"/>
  <path d="M112 52 q8-16 20-16 q-2 12 -10 18" fill="#FFD65C" stroke="#E8A432" stroke-width="3.5" stroke-linecap="round"/>
  <ellipse cx="96" cy="102" rx="14" ry="22" transform="rotate(-22 96 102)" fill="url(#shine)" opacity=".8"/>
  <path d="M108 140 l12 12 12-12 q-12-7 -24 0 Z" fill="#FF9D3D" stroke="#E07B23" stroke-width="3" stroke-linejoin="round"/>
  <path d="M110 150 q10 9 20 0" fill="#FF7F3F" stroke="#E07B23" stroke-width="2.5"/>
''' + face(120, 116, 1.0), '''  <radialGradient id="chick" cx="35%" cy="25%" r="75%">
    <stop offset="0%" stop-color="#FFF2A6"/><stop offset="55%" stop-color="#FFDC62"/><stop offset="100%" stop-color="#FFC338"/>
  </radialGradient>''')

# 2：两只蝴蝶中的一只
OBJECTS["butterfly"] = wrap('''<ellipse cx="120" cy="214" rx="58" ry="11" fill="url(#shadow)"/>
  <!-- 上翅 -->
  <path d="M116 116 C96 62 44 44 34 76 C24 108 66 132 114 130 Z" fill="url(#wing)" stroke="#D46BA8" stroke-width="4"/>
  <path d="M124 116 C144 62 196 44 206 76 C216 108 174 132 126 130 Z" fill="url(#wing)" stroke="#D46BA8" stroke-width="4"/>
  <!-- 下翅 -->
  <path d="M114 130 C84 136 46 158 58 184 C70 208 106 186 118 152 Z" fill="url(#wing2)" stroke="#C767A6" stroke-width="4"/>
  <path d="M126 130 C156 136 194 158 182 184 C170 208 134 186 122 152 Z" fill="url(#wing2)" stroke="#C767A6" stroke-width="4"/>
  <circle cx="68" cy="88" r="11" fill="#FFF3C6" opacity=".85"/>
  <circle cx="172" cy="88" r="11" fill="#FFF3C6" opacity=".85"/>
  <circle cx="82" cy="172" r="7" fill="#FFF3C6" opacity=".8"/>
  <circle cx="158" cy="172" r="7" fill="#FFF3C6" opacity=".8"/>
  <!-- 触角 -->
  <path d="M112 98 C104 76 92 68 84 66 M128 98 C136 76 148 68 156 66" fill="none" stroke="#7B557E" stroke-width="4" stroke-linecap="round"/>
  <circle cx="83" cy="65" r="5" fill="#FF9E8B"/><circle cx="157" cy="65" r="5" fill="#FF9E8B"/>
  <!-- 身体 -->
  <ellipse cx="120" cy="140" rx="17" ry="44" fill="url(#body)" stroke="#9A64A6" stroke-width="4"/>
  <circle cx="120" cy="106" r="22" fill="url(#body)" stroke="#9A64A6" stroke-width="4"/>
''' + face(120, 106, 0.62, mouth=0.8), '''  <linearGradient id="wing" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#FFB3D9"/><stop offset="100%" stop-color="#E97CC0"/>
  </linearGradient>
  <linearGradient id="wing2" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#FFD1A9"/><stop offset="100%" stop-color="#FF9FC4"/>
  </linearGradient>
  <linearGradient id="body" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#C79BE0"/><stop offset="100%" stop-color="#9A6EC4"/>
  </linearGradient>''')

# 3：一只小鸭
OBJECTS["duck"] = wrap('''<ellipse cx="120" cy="214" rx="70" ry="12" fill="url(#shadow)"/>
  <path d="M100 192 l-4 18 M140 192 l4 18" stroke="#F29B3D" stroke-width="7" stroke-linecap="round"/>
  <path d="M96 210 l-22 4 q-5 6 5 7 h24 Z" fill="#FF9F43" stroke="#E27C24" stroke-width="3" stroke-linejoin="round"/>
  <path d="M144 210 l22 4 q5 6 -5 7 h-24 Z" fill="#FF9F43" stroke="#E27C24" stroke-width="3" stroke-linejoin="round"/>
  <ellipse cx="120" cy="158" rx="64" ry="52" fill="url(#duck)" stroke="#E7A836" stroke-width="4.5"/>
  <path d="M74 150 q24-14 50 8 q-18 24 -48 10 Z" fill="#FFE88C" stroke="#E7A836" stroke-width="3.5" stroke-linejoin="round"/>
  <circle cx="120" cy="92" r="46" fill="url(#duck)" stroke="#E7A836" stroke-width="4.5"/>
  <path d="M114 48 q10-14 22-8 q-4 10 -14 12" fill="#FFE37A" stroke="#E7A836" stroke-width="3.5" stroke-linecap="round"/>
  <ellipse cx="100" cy="74" rx="11" ry="16" transform="rotate(-20 100 74)" fill="url(#shine)" opacity=".8"/>
  <path d="M92 106 q28-14 56 0 q-6 18 -28 18 q-22 0 -28-18 Z" fill="#FF9E44" stroke="#DF7A21" stroke-width="3.5" stroke-linejoin="round"/>
  <path d="M100 112 q20 7 40 0" fill="none" stroke="#E5842A" stroke-width="2.6" stroke-linecap="round"/>
''' + face(120, 84, 0.82, mouth=0.0).replace('M-11 8 Q0 8 11 8', 'M-11 8 Q0 13 11 8'), '''  <radialGradient id="duck" cx="35%" cy="25%" r="75%">
    <stop offset="0%" stop-color="#FFF4AD"/><stop offset="55%" stop-color="#FFDD68"/><stop offset="100%" stop-color="#FFC33E"/>
  </radialGradient>''')

# 4：一个气球
OBJECTS["balloon"] = wrap('''<ellipse cx="120" cy="226" rx="50" ry="9" fill="url(#shadow)"/>
  <path d="M120 178 C116 196 132 202 124 222" fill="none" stroke="#C98A9A" stroke-width="3.5" stroke-linecap="round"/>
  <path d="M112 176 l8 10 8-10 Z" fill="#F26F7E" stroke="#D55264" stroke-width="3" stroke-linejoin="round"/>
  <path d="M120 148 C60 146 44 96 54 62 C64 26 100 16 120 16 C140 16 176 26 186 62 C196 96 180 146 120 148 Z"
        fill="url(#balloon)" stroke="#D55264" stroke-width="4.5"/>
  <ellipse cx="88" cy="56" rx="14" ry="26" transform="rotate(-22 88 56)" fill="url(#shine)" opacity=".82"/>
  <ellipse cx="154" cy="62" rx="5" ry="10" transform="rotate(20 154 62)" fill="#fff" opacity=".3"/>
''' + face(120, 90, 1.05), '''  <radialGradient id="balloon" cx="34%" cy="28%" r="76%">
    <stop offset="0%" stop-color="#FFB6BE"/><stop offset="55%" stop-color="#FF7C8C"/><stop offset="100%" stop-color="#EF5A70"/>
  </radialGradient>''')

# 5：一颗星星
OBJECTS["star"] = wrap('''<ellipse cx="120" cy="216" rx="62" ry="11" fill="url(#shadow)"/>
  <path d="M120 22 L145 78 L206 86 L161 129 L173 190 L120 160 L67 190 L79 129 L34 86 L95 78 Z"
        fill="url(#star)" stroke="#EBAE2D" stroke-width="5" stroke-linejoin="round"/>
  <path d="M120 36 L139 83 L186 90 L148 125 L157 174 L120 150 L83 174 L92 125 L54 90 L101 83 Z"
        fill="none" stroke="#FFF2B2" stroke-width="3" stroke-linejoin="round" opacity=".75"/>
  <ellipse cx="96" cy="82" rx="10" ry="18" transform="rotate(-28 96 82)" fill="url(#shine)" opacity=".7"/>
''' + face(120, 112, 0.95, mouth=1.15) + '''
  <path d="M34 36l3 8 8 3-8 3-3 8-3-8-8-3 8-3Z" fill="#FFE07A"/>
  <path d="M204 44l2.4 6.6L213 53l-6.6 2.4L204 62l-2.4-6.6L195 53l6.6-2.4Z" fill="#FFF0AE"/>
''', '''  <radialGradient id="star" cx="36%" cy="26%" r="78%">
    <stop offset="0%" stop-color="#FFF4A8"/><stop offset="55%" stop-color="#FFD452"/><stop offset="100%" stop-color="#FFBC2E"/>
  </radialGradient>''')

# 6：一条小鱼
OBJECTS["fish"] = wrap('''<ellipse cx="116" cy="212" rx="68" ry="11" fill="url(#shadow)"/>
  <path d="M170 132 L214 94 Q222 132 214 170 Z" fill="url(#fish)" stroke="#E37A45" stroke-width="4.5" stroke-linejoin="round"/>
  <path d="M112 88 Q128 58 154 66 Q150 88 136 98 Z" fill="#FFA478" stroke="#E37A45" stroke-width="3.5" stroke-linejoin="round"/>
  <path d="M110 176 Q126 204 152 192 Q146 172 134 166 Z" fill="#FFA478" stroke="#E37A45" stroke-width="3.5" stroke-linejoin="round"/>
  <ellipse cx="116" cy="132" rx="72" ry="54" fill="url(#fish)" stroke="#E37A45" stroke-width="4.5"/>
  <path d="M78 104 q24-16 54-8" fill="none" stroke="#FFD9BD" stroke-width="8" stroke-linecap="round" opacity=".6"/>
  <path d="M146 120 q16 12 0 24" fill="none" stroke="#E37A45" stroke-width="3" stroke-linecap="round" opacity=".55"/>
  <path d="M146 146 q16 12 0 24" fill="none" stroke="#E37A45" stroke-width="3" stroke-linecap="round" opacity=".55"/>
''' + face(94, 128, 0.88, mouth=0.8) + '''
  <circle cx="42" cy="62" r="9" fill="#BEEAFF" stroke="#79C8F5" stroke-width="2.5"/>
  <circle cx="28" cy="38" r="5" fill="#D8F3FF" stroke="#79C8F5" stroke-width="2"/>
''', '''  <radialGradient id="fish" cx="32%" cy="26%" r="78%">
    <stop offset="0%" stop-color="#FFD1A8"/><stop offset="55%" stop-color="#FFA370"/><stop offset="100%" stop-color="#F27E4F"/>
  </radialGradient>''')

# 7：一朵小花
OBJECTS["flower"] = wrap('''<ellipse cx="120" cy="216" rx="56" ry="10" fill="url(#shadow)"/>
  <path d="M120 148 C120 178 116 196 118 214" fill="none" stroke="#59B467" stroke-width="9" stroke-linecap="round"/>
  <path d="M118 188 C92 174 76 178 70 186 C78 204 100 204 118 192 Z" fill="#8EE08E" stroke="#4EA85E" stroke-width="3.5" stroke-linejoin="round"/>
  <path d="M120 178 C146 162 162 164 170 172 C162 190 140 192 120 182 Z" fill="#8EE08E" stroke="#4EA85E" stroke-width="3.5" stroke-linejoin="round"/>
  <g fill="url(#petal)" stroke="#E87BA8" stroke-width="4">
    <ellipse cx="120" cy="56" rx="28" ry="38"/>
    <ellipse cx="179" cy="98" rx="28" ry="38" transform="rotate(72 179 98)"/>
    <ellipse cx="156" cy="164" rx="28" ry="38" transform="rotate(144 156 164)"/>
    <ellipse cx="84" cy="164" rx="28" ry="38" transform="rotate(216 84 164)"/>
    <ellipse cx="61" cy="98" rx="28" ry="38" transform="rotate(288 61 98)"/>
  </g>
  <circle cx="120" cy="116" r="43" fill="url(#center)" stroke="#E5A529" stroke-width="4"/>
''' + face(120, 114, 0.78, smile='#9C5B25', blush='#FFAE9A'), '''  <radialGradient id="petal" cx="35%" cy="28%" r="78%">
    <stop offset="0%" stop-color="#FFD7EA"/><stop offset="100%" stop-color="#FF9CC8"/>
  </radialGradient>
  <radialGradient id="center" cx="35%" cy="28%" r="75%">
    <stop offset="0%" stop-color="#FFF1A8"/><stop offset="100%" stop-color="#FFD354"/>
  </radialGradient>''')

# 8：一个苹果
OBJECTS["apple"] = wrap('''<ellipse cx="120" cy="214" rx="72" ry="12" fill="url(#shadow)"/>
  <path d="M120 66 C120 48 128 36 140 30" fill="none" stroke="#9A6338" stroke-width="9" stroke-linecap="round"/>
  <path d="M126 58 C138 32 168 28 180 34 C176 58 152 70 126 58 Z" fill="#8BE08C" stroke="#4EA85E" stroke-width="3.5" stroke-linejoin="round"/>
  <path d="M134 56 C148 46 162 40 174 37" fill="none" stroke="#DAF8C6" stroke-width="2.6" stroke-linecap="round"/>
  <path d="M120 70 C104 54 74 56 58 76 C38 100 46 148 67 179 C82 201 101 206 120 199 C139 206 158 201 173 179 C194 148 202 100 182 76 C166 56 136 54 120 70 Z"
        fill="url(#red)" stroke="#C6373E" stroke-width="4" stroke-linejoin="round"/>
  <path d="M62 88 C50 108 54 144 70 168" fill="none" stroke="#FFB6A8" stroke-width="9" stroke-linecap="round" opacity=".42"/>
  <ellipse cx="82" cy="94" rx="13" ry="24" transform="rotate(-24 82 94)" fill="url(#shine)" opacity=".85"/>
''' + face(120, 138, 1.02), '''  <radialGradient id="red" cx="35%" cy="28%" r="72%">
    <stop offset="0%" stop-color="#FF9D8E"/><stop offset="48%" stop-color="#F3554B"/><stop offset="100%" stop-color="#C93037"/>
  </radialGradient>''')

# 9：一只瓢虫
OBJECTS["ladybug"] = wrap('''<ellipse cx="120" cy="212" rx="68" ry="11" fill="url(#shadow)"/>
  <g stroke="#5E4B4A" stroke-width="5" stroke-linecap="round">
    <path d="M76 166 l-18 14 M164 166 l18 14 M70 136 l-20 4 M170 136 l20 4 M78 110 l-18 -8 M162 110 l18 -8"/>
  </g>
  <path d="M112 66 C102 48 88 44 78 42 M128 66 C138 48 152 44 162 42" fill="none" stroke="#5E4B4A" stroke-width="4" stroke-linecap="round"/>
  <circle cx="77" cy="41" r="5" fill="#5E4B4A"/><circle cx="163" cy="41" r="5" fill="#5E4B4A"/>
  <ellipse cx="120" cy="140" rx="68" ry="62" fill="url(#bug)" stroke="#C93E45" stroke-width="4.5"/>
  <path d="M120 80 L120 200" stroke="#5E4B4A" stroke-width="5" stroke-linecap="round"/>
  <g fill="#5E4B4A">
    <circle cx="88" cy="118" r="10"/><circle cx="152" cy="118" r="10"/>
    <circle cx="80" cy="156" r="8"/><circle cx="160" cy="156" r="8"/>
    <circle cx="100" cy="178" r="6.5"/><circle cx="140" cy="178" r="6.5"/>
  </g>
  <ellipse cx="88" cy="104" rx="9" ry="15" transform="rotate(-24 88 104)" fill="url(#shine)" opacity=".6"/>
  <ellipse cx="120" cy="82" rx="38" ry="30" fill="#5E4B4A"/>
  <circle cx="106" cy="76" r="7" fill="#fff"/><circle cx="134" cy="76" r="7" fill="#fff"/>
  <circle cx="107" cy="77" r="3.6" fill="#3A2B2B"/><circle cx="133" cy="77" r="3.6" fill="#3A2B2B"/>
  <ellipse cx="94" cy="88" rx="6" ry="3.6" fill="#FF9EA8" opacity=".7"/>
  <ellipse cx="146" cy="88" rx="6" ry="3.6" fill="#FF9EA8" opacity=".7"/>
  <path d="M113 90 Q120 96 127 90" fill="none" stroke="#FFB3B8" stroke-width="2.8" stroke-linecap="round"/>
''', '''  <radialGradient id="bug" cx="34%" cy="25%" r="78%">
    <stop offset="0%" stop-color="#FF9C93"/><stop offset="55%" stop-color="#F05A5A"/><stop offset="100%" stop-color="#D93C4A"/>
  </radialGradient>''')

ANIMALS = {}

# 首页：小猫
ANIMALS["cat"] = wrap('''<ellipse cx="120" cy="218" rx="66" ry="11" fill="url(#shadow)"/>
  <path d="M62 92 L54 30 L94 58 Q120 48 146 58 L186 30 L178 92 Q192 116 186 150 Q176 200 120 202 Q64 200 54 150 Q48 116 62 92 Z"
        fill="url(#fur)" stroke="#D99A4E" stroke-width="4.5" stroke-linejoin="round"/>
  <path d="M66 82 L62 48 L86 66 Z" fill="#FFC4C9"/><path d="M174 82 L178 48 L154 66 Z" fill="#FFC4C9"/>
  <ellipse cx="86" cy="132" rx="11" ry="6" fill="#FF9EA8" opacity=".65"/>
  <ellipse cx="154" cy="132" rx="11" ry="6" fill="#FF9EA8" opacity=".65"/>
  <circle cx="94" cy="118" r="7" fill="#4A2B2A"/><circle cx="146" cy="118" r="7" fill="#4A2B2A"/>
  <circle cx="92" cy="115.5" r="2.4" fill="#fff"/><circle cx="144" cy="115.5" r="2.4" fill="#fff"/>
  <path d="M113 138 l7 6 7-6 Z" fill="#F0898E"/>
  <path d="M120 144 q-9 10 -17 3 M120 144 q9 10 17 3" fill="none" stroke="#8C5B3C" stroke-width="3" stroke-linecap="round"/>
  <g stroke="#D99A4E" stroke-width="3" stroke-linecap="round">
    <path d="M36 132 h32 M34 146 h34 M172 132 h32 M172 146 h34"/>
  </g>
''', '''  <linearGradient id="fur" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#FFE6AE"/><stop offset="100%" stop-color="#FFCA72"/>
  </linearGradient>''')

# 首页：小熊
ANIMALS["bear"] = wrap('''<ellipse cx="120" cy="218" rx="66" ry="11" fill="url(#shadow)"/>
  <circle cx="64" cy="66" r="26" fill="url(#fur)" stroke="#B87A4A" stroke-width="4.5"/>
  <circle cx="176" cy="66" r="26" fill="url(#fur)" stroke="#B87A4A" stroke-width="4.5"/>
  <circle cx="64" cy="66" r="13" fill="#FFC4B6"/><circle cx="176" cy="66" r="13" fill="#FFC4B6"/>
  <ellipse cx="120" cy="136" rx="72" ry="68" fill="url(#fur)" stroke="#B87A4A" stroke-width="4.5"/>
  <ellipse cx="120" cy="158" rx="32" ry="24" fill="#FFE7CD"/>
  <ellipse cx="86" cy="126" rx="11" ry="6" fill="#FF9EA8" opacity=".65"/>
  <ellipse cx="154" cy="126" rx="11" ry="6" fill="#FF9EA8" opacity=".65"/>
  <circle cx="94" cy="112" r="7" fill="#4A2B2A"/><circle cx="146" cy="112" r="7" fill="#4A2B2A"/>
  <circle cx="92" cy="109.5" r="2.4" fill="#fff"/><circle cx="144" cy="109.5" r="2.4" fill="#fff"/>
  <ellipse cx="120" cy="148" rx="10" ry="7" fill="#7A4A3A"/>
  <path d="M120 155 q-9 10 -17 3 M120 155 q9 10 17 3" fill="none" stroke="#7A4A3A" stroke-width="3" stroke-linecap="round"/>
''', '''  <linearGradient id="fur" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#E6B98A"/><stop offset="100%" stop-color="#C79261"/>
  </linearGradient>''')

# 首页：小兔
ANIMALS["bunny"] = wrap('''<ellipse cx="120" cy="218" rx="62" ry="11" fill="url(#shadow)"/>
  <ellipse cx="90" cy="58" rx="20" ry="54" transform="rotate(-10 90 58)" fill="#FFFDF8" stroke="#E5C9C0" stroke-width="4"/>
  <ellipse cx="150" cy="58" rx="20" ry="54" transform="rotate(10 150 58)" fill="#FFFDF8" stroke="#E5C9C0" stroke-width="4"/>
  <ellipse cx="90" cy="60" rx="10" ry="36" transform="rotate(-10 90 60)" fill="#FFC3CC"/>
  <ellipse cx="150" cy="60" rx="10" ry="36" transform="rotate(10 150 60)" fill="#FFC3CC"/>
  <ellipse cx="120" cy="148" rx="68" ry="60" fill="#FFFDF8" stroke="#E5C9C0" stroke-width="4.5"/>
  <ellipse cx="86" cy="140" rx="11" ry="6" fill="#FF9EA8" opacity=".65"/>
  <ellipse cx="154" cy="140" rx="11" ry="6" fill="#FF9EA8" opacity=".65"/>
  <circle cx="96" cy="126" r="7" fill="#4A2B2A"/><circle cx="144" cy="126" r="7" fill="#4A2B2A"/>
  <circle cx="94" cy="123.5" r="2.4" fill="#fff"/><circle cx="142" cy="123.5" r="2.4" fill="#fff"/>
  <path d="M113 148 l7 5 7-5 Z" fill="#FF9EA8"/>
  <path d="M120 153 q-9 9 -15 3 M120 153 q9 9 15 3" fill="none" stroke="#B57878" stroke-width="3" stroke-linecap="round"/>
  <circle cx="60" cy="180" r="14" fill="#FFFDF8" stroke="#E5C9C0" stroke-width="3.5"/>
  <circle cx="180" cy="180" r="14" fill="#FFFDF8" stroke="#E5C9C0" stroke-width="3.5"/>
''')

# 首页：熊猫
ANIMALS["panda"] = wrap('''<ellipse cx="120" cy="218" rx="64" ry="11" fill="url(#shadow)"/>
  <circle cx="66" cy="66" r="25" fill="#4A4A58"/><circle cx="174" cy="66" r="25" fill="#4A4A58"/>
  <ellipse cx="120" cy="138" rx="70" ry="66" fill="#FFFDF8" stroke="#D9D9E4" stroke-width="4.5"/>
  <ellipse cx="94" cy="118" rx="20" ry="24" transform="rotate(-18 94 118)" fill="#4A4A58"/>
  <ellipse cx="146" cy="118" rx="20" ry="24" transform="rotate(18 146 118)" fill="#4A4A58"/>
  <circle cx="98" cy="118" r="6" fill="#fff"/><circle cx="142" cy="118" r="6" fill="#fff"/>
  <circle cx="99" cy="119" r="3" fill="#3A2B2B"/><circle cx="141" cy="119" r="3" fill="#3A2B2B"/>
  <ellipse cx="72" cy="150" rx="10" ry="6" fill="#FF9EA8" opacity=".65"/>
  <ellipse cx="168" cy="150" rx="10" ry="6" fill="#FF9EA8" opacity=".65"/>
  <ellipse cx="120" cy="148" rx="10" ry="7" fill="#4A4A58"/>
  <path d="M120 155 q-9 9 -16 3 M120 155 q9 9 16 3" fill="none" stroke="#4A4A58" stroke-width="3" stroke-linecap="round"/>
''')


def main():
    os.makedirs(OBJ, exist_ok=True)
    os.makedirs(ANI, exist_ok=True)
    for name, svg in OBJECTS.items():
        with open(os.path.join(OBJ, name + ".svg"), "w", encoding="utf-8") as f:
            f.write(svg)
    for name, svg in ANIMALS.items():
        with open(os.path.join(ANI, name + ".svg"), "w", encoding="utf-8") as f:
            f.write(svg)
    print(f"art ready: {len(OBJECTS)} objects, {len(ANIMALS)} animals")


if __name__ == "__main__":
    main()
