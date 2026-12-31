# -*- coding: utf-8 -*-
"""生成 26 个卡通物品 SVG（240x240，透明背景，3D 玩具质感）。

每个物品都是独立手绘矢量图形，互不重复；A / B / C 额外增加高光、表情与层次细节。
运行：python tools/build_art.py
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "images", "objects")
os.makedirs(OUT, exist_ok=True)


def wrap(defs, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 240" width="240" height="240" role="img">
<defs>
  <radialGradient id="shadow" cx="50%" cy="50%" r="50%">
    <stop offset="0%" stop-color="#5B6B7C" stop-opacity=".24"/>
    <stop offset="100%" stop-color="#5B6B7C" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="shine" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#FFFFFF" stop-opacity=".72"/>
    <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
  </linearGradient>
{defs}
</defs>
<ellipse cx="120" cy="214" rx="76" ry="13" fill="url(#shadow)"/>
{body}
</svg>
'''


def face(cx, cy, s=1.0, eye_color="#4A342C", smile="#9B4A3C", blush="#FF8F8F"):
    """通用可爱表情"""
    return f'''<g transform="translate({cx} {cy}) scale({s})">
  <circle cx="-19" cy="-4" r="5.4" fill="{eye_color}"/>
  <circle cx="19" cy="-4" r="5.4" fill="{eye_color}"/>
  <circle cx="-20.6" cy="-6" r="1.9" fill="#fff"/>
  <circle cx="17.4" cy="-6" r="1.9" fill="#fff"/>
  <ellipse cx="-32" cy="7" rx="7.5" ry="4.5" fill="{blush}" opacity=".65"/>
  <ellipse cx="32" cy="7" rx="7.5" ry="4.5" fill="{blush}" opacity=".65"/>
  <path d="M-10 8 Q0 19 10 8" fill="none" stroke="{smile}" stroke-width="3.6" stroke-linecap="round"/>
</g>'''


OBJECTS = {}

# ---------------------------------------------------------------- A Apple
OBJECTS["apple"] = wrap('''
  <radialGradient id="red" cx="35%" cy="28%" r="72%">
    <stop offset="0%" stop-color="#FF9D8E"/><stop offset="48%" stop-color="#F3554B"/><stop offset="100%" stop-color="#C93037"/>
  </radialGradient>
  <linearGradient id="leaf" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#A6EA8B"/><stop offset="100%" stop-color="#4EAC5A"/>
  </linearGradient>
  <linearGradient id="stem" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0%" stop-color="#9A6338"/><stop offset="100%" stop-color="#6D4022"/>
  </linearGradient>
''', f'''
  <path d="M121 66 C120 50 127 38 138 32" fill="none" stroke="url(#stem)" stroke-width="9" stroke-linecap="round"/>
  <path d="M126 60 C138 34 166 30 178 36 C174 58 152 70 126 60Z" fill="url(#leaf)" stroke="#3F944E" stroke-width="3.5" stroke-linejoin="round"/>
  <path d="M134 58 C148 48 160 42 171 39" fill="none" stroke="#D8F8C6" stroke-width="2.6" stroke-linecap="round" opacity=".8"/>
  <path d="M120 70 C104 54 74 56 58 76 C38 100 46 148 67 179 C82 201 101 206 120 199 C139 206 158 201 173 179 C194 148 202 100 182 76 C166 56 136 54 120 70Z"
        fill="url(#red)" stroke="#B62C34" stroke-width="4" stroke-linejoin="round"/>
  <path d="M62 88 C50 108 54 144 70 168" fill="none" stroke="#FFB6A8" stroke-width="9" stroke-linecap="round" opacity=".42"/>
  <ellipse cx="82" cy="94" rx="13" ry="24" transform="rotate(-24 82 94)" fill="url(#shine)" opacity=".85"/>
  <ellipse cx="158" cy="95" rx="6" ry="10" transform="rotate(18 158 95)" fill="#fff" opacity=".28"/>
  <path d="M120 73 C117 88 113 94 109 97" fill="none" stroke="#B62C34" stroke-width="4" stroke-linecap="round" opacity=".55"/>
  {face(120, 138, 1.05, "#4A2B2A", "#8C2B2E", "#FFA8A8")}
  <path d="M42 42l3 8 8 3-8 3-3 8-3-8-8-3 8-3Z" fill="#FFD86B" opacity=".9"/>
  <path d="M198 62l2.2 6 6 2.2-6 2.2-2.2 6-2.2-6-6-2.2 6-2.2Z" fill="#FFE79B" opacity=".9"/>
''')

# ---------------------------------------------------------------- B Ball
OBJECTS["ball"] = wrap('''
  <radialGradient id="ballbase" cx="34%" cy="28%" r="72%">
    <stop offset="0%" stop-color="#FFFDF2"/><stop offset="100%" stop-color="#E6E9F2"/>
  </radialGradient>
  <linearGradient id="panelR" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#FF8D7A"/><stop offset="100%" stop-color="#E64F4B"/>
  </linearGradient>
  <linearGradient id="panelB" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#7FD3FF"/><stop offset="100%" stop-color="#3B94E8"/>
  </linearGradient>
  <linearGradient id="panelY" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#FFE27A"/><stop offset="100%" stop-color="#F7B63C"/>
  </linearGradient>
  <clipPath id="ballclip"><circle cx="120" cy="132" r="76"/></clipPath>
''', f'''
  <circle cx="120" cy="132" r="76" fill="url(#ballbase)" stroke="#6C7C93" stroke-width="4"/>
  <g clip-path="url(#ballclip)">
    <path d="M120 132 L44 132 A76 76 0 0 1 120 56 Z" fill="url(#panelR)"/>
    <path d="M120 132 L196 132 A76 76 0 0 1 120 208 Z" fill="url(#panelB)"/>
    <path d="M120 132 L44 132 A76 76 0 0 0 120 208 Z" fill="url(#panelY)"/>
    <ellipse cx="120" cy="132" rx="20" ry="76" fill="#FFF7DF"/>
    <circle cx="120" cy="132" r="19" fill="#FFF9E8" stroke="#D8DCE8" stroke-width="2.5"/>
    <path d="M120 56 L120 208 M44 132 L196 132" stroke="#98A3B8" stroke-width="2" opacity=".45"/>
  </g>
  <circle cx="120" cy="132" r="76" fill="none" stroke="#6C7C93" stroke-width="4"/>
  <ellipse cx="88" cy="84" rx="20" ry="34" transform="rotate(-32 88 84)" fill="url(#shine)" opacity=".75"/>
  <ellipse cx="158" cy="178" rx="14" ry="8" transform="rotate(-25 158 178)" fill="#fff" opacity=".32"/>
  {face(120, 132, 0.92, "#3D4254", "#B95B4A", "#FF9B9B")}
  <path d="M32 52l3 8 8 3-8 3-3 8-3-8-8-3 8-3Z" fill="#FFD86B"/>
  <path d="M202 72l2.4 6.6 6.6 2.4-6.6 2.4-2.4 6.6-2.4-6.6-6.6-2.4 6.6-2.4Z" fill="#8BD8FF"/>
''')

# ---------------------------------------------------------------- C Cat
OBJECTS["cat"] = wrap('''
  <linearGradient id="fur" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#FFD48B"/><stop offset="100%" stop-color="#F0A148"/>
  </linearGradient>
  <linearGradient id="catface" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#FFE6B5"/><stop offset="100%" stop-color="#F8C077"/>
  </linearGradient>
''', f'''
  <path d="M172 178 C208 176 210 132 188 132 C178 132 174 142 174 152" fill="none" stroke="#E89742" stroke-width="14" stroke-linecap="round"/>
  <path d="M172 178 C204 174 205 138 188 136" fill="none" stroke="#FFD48B" stroke-width="6" stroke-linecap="round" opacity=".7"/>
  <ellipse cx="120" cy="172" rx="54" ry="42" fill="url(#fur)" stroke="#D48736" stroke-width="4"/>
  <ellipse cx="100" cy="199" rx="18" ry="10" fill="#FFE6B5" stroke="#D48736" stroke-width="3.4"/>
  <ellipse cx="140" cy="199" rx="18" ry="10" fill="#FFE6B5" stroke="#D48736" stroke-width="3.4"/>
  <path d="M74 84 L68 38 L104 62 Z" fill="url(#fur)" stroke="#D48736" stroke-width="4" stroke-linejoin="round"/>
  <path d="M166 84 L172 38 L136 62 Z" fill="url(#fur)" stroke="#D48736" stroke-width="4" stroke-linejoin="round"/>
  <path d="M78 76 L75 50 L97 64 Z" fill="#FFA9AE"/>
  <path d="M162 76 L165 50 L143 64 Z" fill="#FFA9AE"/>
  <path d="M72 112 C72 74 94 56 120 56 C146 56 168 74 168 112 C168 152 147 174 120 174 C93 174 72 152 72 112Z"
        fill="url(#catface)" stroke="#D48736" stroke-width="4"/>
  <path d="M108 59 L112 76 M120 57 L120 75 M132 59 L128 76" stroke="#E59842" stroke-width="5" stroke-linecap="round"/>
  <path d="M74 104 L50 99 M74 114 L50 116 M166 104 L190 99 M166 114 L190 116" stroke="#C98235" stroke-width="3" stroke-linecap="round"/>
  <ellipse cx="101" cy="108" rx="6.5" ry="8.5" fill="#3F312C"/>
  <ellipse cx="139" cy="108" rx="6.5" ry="8.5" fill="#3F312C"/>
  <circle cx="99" cy="105" r="2.4" fill="#fff"/><circle cx="137" cy="105" r="2.4" fill="#fff"/>
  <path d="M112 127 L128 127 L120 136 Z" fill="#F07E86"/>
  <path d="M120 136 Q113 146 105 140 M120 136 Q127 146 135 140" fill="none" stroke="#A65C32" stroke-width="3.2" stroke-linecap="round"/>
  <ellipse cx="86" cy="126" rx="9" ry="5.5" fill="#FF9696" opacity=".6"/>
  <ellipse cx="154" cy="126" rx="9" ry="5.5" fill="#FF9696" opacity=".6"/>
  <ellipse cx="92" cy="80" rx="10" ry="18" transform="rotate(-22 92 80)" fill="url(#shine)" opacity=".55"/>
''')

# ---------------------------------------------------------------- D Dog
OBJECTS["dog"] = wrap('''
  <linearGradient id="dogfur" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#E8B57C"/><stop offset="100%" stop-color="#C38349"/>
  </linearGradient>
  <linearGradient id="dogear" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#A96A3A"/><stop offset="100%" stop-color="#7F4A27"/>
  </linearGradient>
''', f'''
  <path d="M168 180 C206 174 204 136 184 138" fill="none" stroke="#C38349" stroke-width="13" stroke-linecap="round"/>
  <ellipse cx="120" cy="174" rx="50" ry="40" fill="url(#dogfur)" stroke="#A76B3B" stroke-width="4"/>
  <ellipse cx="99" cy="202" rx="17" ry="9" fill="#FFF0D8" stroke="#A76B3B" stroke-width="3"/>
  <ellipse cx="141" cy="202" rx="17" ry="9" fill="#FFF0D8" stroke="#A76B3B" stroke-width="3"/>
  <path d="M74 90 C48 82 42 128 58 152 C68 166 82 154 86 132 Z" fill="url(#dogear)" stroke="#8B532B" stroke-width="4" stroke-linejoin="round"/>
  <path d="M166 90 C192 82 198 128 182 152 C172 166 158 154 154 132 Z" fill="url(#dogear)" stroke="#8B532B" stroke-width="4" stroke-linejoin="round"/>
  <path d="M72 104 C72 70 94 54 120 54 C146 54 168 70 168 104 C168 146 148 170 120 170 C92 170 72 146 72 104Z"
        fill="url(#dogfur)" stroke="#A76B3B" stroke-width="4"/>
  <ellipse cx="120" cy="134" rx="38" ry="30" fill="#FFF2DE"/>
  <path d="M88 92 C92 78 104 70 114 72 C108 82 104 92 106 102 C98 100 92 96 88 92Z" fill="#B67440" opacity=".75"/>
  <circle cx="101" cy="108" r="6" fill="#3E2B23"/><circle cx="139" cy="108" r="6" fill="#3E2B23"/>
  <circle cx="99" cy="106" r="2.1" fill="#fff"/><circle cx="137" cy="106" r="2.1" fill="#fff"/>
  <ellipse cx="120" cy="126" rx="11" ry="8" fill="#4A342C"/>
  <path d="M120 134 Q111 148 102 139 M120 134 Q129 148 138 139" fill="none" stroke="#8B532B" stroke-width="3.2" stroke-linecap="round"/>
  <path d="M114 145 C114 160 126 160 126 145 Z" fill="#FF8D96" stroke="#E46A78" stroke-width="2.5"/>
  <ellipse cx="84" cy="126" rx="9" ry="5.5" fill="#FF9C9C" opacity=".55"/>
  <ellipse cx="156" cy="126" rx="9" ry="5.5" fill="#FF9C9C" opacity=".55"/>
''')

# ---------------------------------------------------------------- E Elephant
OBJECTS["elephant"] = wrap('''
  <linearGradient id="el" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#BFD8EC"/><stop offset="100%" stop-color="#8AAFCB"/>
  </linearGradient>
  <linearGradient id="elear" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#D3E6F5"/><stop offset="100%" stop-color="#9FC1DB"/>
  </linearGradient>
''', f'''
  <ellipse cx="56" cy="118" rx="34" ry="44" transform="rotate(-14 56 118)" fill="url(#elear)" stroke="#6F97B5" stroke-width="4"/>
  <ellipse cx="184" cy="118" rx="34" ry="44" transform="rotate(14 184 118)" fill="url(#elear)" stroke="#6F97B5" stroke-width="4"/>
  <ellipse cx="56" cy="120" rx="20" ry="28" transform="rotate(-14 56 120)" fill="#F8C5CE" opacity=".75"/>
  <ellipse cx="184" cy="120" rx="20" ry="28" transform="rotate(14 184 120)" fill="#F8C5CE" opacity=".75"/>
  <path d="M78 148 C78 88 96 62 120 62 C144 62 162 88 162 148 C162 186 146 204 120 204 C94 204 78 186 78 148Z"
        fill="url(#el)" stroke="#6F97B5" stroke-width="4"/>
  <path d="M104 150 C104 182 112 202 128 202 C144 202 150 182 142 162 C138 152 134 146 134 138"
        fill="none" stroke="#6F97B5" stroke-width="34" stroke-linecap="round"/>
  <path d="M104 150 C104 182 112 202 128 202 C144 202 150 182 142 162 C138 152 134 146 134 138"
        fill="none" stroke="#A8CBE4" stroke-width="26" stroke-linecap="round"/>
  <path d="M98 174 C100 188 104 196 110 199" fill="none" stroke="#D6EAF8" stroke-width="5" stroke-linecap="round" opacity=".7"/>
  <path d="M94 156 C86 164 86 176 94 180 C100 182 104 174 104 164Z" fill="#FFFDF4" stroke="#D9D3C3" stroke-width="2.5"/>
  <path d="M146 156 C154 164 154 176 146 180 C140 182 136 174 136 164Z" fill="#FFFDF4" stroke="#D9D3C3" stroke-width="2.5"/>
  <circle cx="101" cy="114" r="5.6" fill="#39495B"/><circle cx="139" cy="114" r="5.6" fill="#39495B"/>
  <circle cx="99.5" cy="112" r="2" fill="#fff"/><circle cx="137.5" cy="112" r="2" fill="#fff"/>
  <ellipse cx="88" cy="132" rx="9" ry="5.5" fill="#FFA6B4" opacity=".65"/>
  <ellipse cx="152" cy="132" rx="9" ry="5.5" fill="#FFA6B4" opacity=".65"/>
  <path d="M108 132 Q120 142 132 132" fill="none" stroke="#5F7C96" stroke-width="3" stroke-linecap="round"/>
''')

# ---------------------------------------------------------------- F Fish
OBJECTS["fish"] = wrap('''
  <linearGradient id="fishbody" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#FFC36A"/><stop offset="55%" stop-color="#FF8C42"/><stop offset="100%" stop-color="#E8682E"/>
  </linearGradient>
  <linearGradient id="fishtail" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#FFE08A"/><stop offset="100%" stop-color="#FF9C4D"/>
  </linearGradient>
''', f'''
  <circle cx="198" cy="66" r="10" fill="none" stroke="#9AD8F8" stroke-width="3" opacity=".8"/>
  <circle cx="214" cy="44" r="6" fill="none" stroke="#9AD8F8" stroke-width="2.5" opacity=".7"/>
  <circle cx="206" cy="30" r="3.5" fill="#B9E6FC" opacity=".8"/>
  <path d="M64 130 L24 92 C18 110 18 150 24 168 Z" fill="url(#fishtail)" stroke="#DA6C2F" stroke-width="4" stroke-linejoin="round"/>
  <path d="M64 130 L24 92 M64 130 L24 168" stroke="#F4A85A" stroke-width="3" opacity=".8"/>
  <path d="M104 82 C124 54 152 54 166 86" fill="url(#fishtail)" stroke="#DA6C2F" stroke-width="4" stroke-linejoin="round"/>
  <path d="M104 178 C124 206 152 206 166 174" fill="url(#fishtail)" stroke="#DA6C2F" stroke-width="4" stroke-linejoin="round"/>
  <path d="M60 130 C60 84 96 62 138 68 C172 73 194 98 194 130 C194 162 172 187 138 192 C96 198 60 176 60 130Z"
        fill="url(#fishbody)" stroke="#DA6C2F" stroke-width="4"/>
  <path d="M112 72 C104 102 104 158 112 188 M140 69 C132 102 132 158 140 191" fill="none" stroke="#FFF3D6" stroke-width="10" opacity=".72"/>
  <ellipse cx="96" cy="96" rx="20" ry="9" transform="rotate(-24 96 96)" fill="url(#shine)" opacity=".8"/>
  <circle cx="168" cy="114" r="11" fill="#fff" stroke="#DA6C2F" stroke-width="3"/>
  <circle cx="171" cy="114" r="5.5" fill="#3C2C26"/>
  <circle cx="169" cy="112" r="2" fill="#fff"/>
  <path d="M178 144 Q186 152 192 142" fill="none" stroke="#B64F26" stroke-width="3.5" stroke-linecap="round"/>
  <ellipse cx="170" cy="140" rx="8" ry="5" fill="#FF8D8D" opacity=".6"/>
''')

# ---------------------------------------------------------------- G Giraffe
OBJECTS["giraffe"] = wrap('''
  <linearGradient id="gir" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#FFE07D"/><stop offset="100%" stop-color="#F2B843"/>
  </linearGradient>
''', f'''
  <path d="M98 210 L98 124 C98 104 142 104 142 124 L142 210 Z" fill="url(#gir)" stroke="#D39430" stroke-width="4" stroke-linejoin="round"/>
  <g fill="#C77F2C" opacity=".85">
    <ellipse cx="114" cy="144" rx="10" ry="8"/><ellipse cx="132" cy="166" rx="9" ry="7"/>
    <ellipse cx="110" cy="190" rx="11" ry="8"/><ellipse cx="134" cy="204" rx="7" ry="6"/>
  </g>
  <path d="M96 74 L84 42 M144 74 L156 42" stroke="#D39430" stroke-width="8" stroke-linecap="round"/>
  <circle cx="84" cy="38" r="10" fill="#C77F2C" stroke="#A86920" stroke-width="3"/>
  <circle cx="156" cy="38" r="10" fill="#C77F2C" stroke="#A86920" stroke-width="3"/>
  <ellipse cx="72" cy="90" rx="24" ry="12" transform="rotate(-24 72 90)" fill="#FFE07D" stroke="#D39430" stroke-width="3.5"/>
  <ellipse cx="168" cy="90" rx="24" ry="12" transform="rotate(24 168 90)" fill="#FFE07D" stroke="#D39430" stroke-width="3.5"/>
  <path d="M76 102 C76 68 96 54 120 54 C144 54 164 68 164 102 C164 134 146 154 120 154 C94 154 76 134 76 102Z"
        fill="url(#gir)" stroke="#D39430" stroke-width="4"/>
  <ellipse cx="120" cy="134" rx="32" ry="22" fill="#FFF0C8"/>
  <ellipse cx="96" cy="74" rx="7" ry="6" fill="#C77F2C"/>
  <ellipse cx="144" cy="74" rx="7" ry="6" fill="#C77F2C"/>
  <circle cx="102" cy="100" r="5.5" fill="#3E2D24"/><circle cx="138" cy="100" r="5.5" fill="#3E2D24"/>
  <circle cx="100.5" cy="98" r="2" fill="#fff"/><circle cx="136.5" cy="98" r="2" fill="#fff"/>
  <circle cx="106" cy="126" r="2.5" fill="#B97A35"/><circle cx="134" cy="126" r="2.5" fill="#B97A35"/>
  <path d="M110 138 Q120 146 130 138" fill="none" stroke="#B97A35" stroke-width="3.2" stroke-linecap="round"/>
  <ellipse cx="86" cy="118" rx="8" ry="5" fill="#FF9C9C" opacity=".6"/>
  <ellipse cx="154" cy="118" rx="8" ry="5" fill="#FF9C9C" opacity=".6"/>
''')

# ---------------------------------------------------------------- H House
OBJECTS["house"] = wrap('''
  <linearGradient id="roof" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#FF8E7A"/><stop offset="100%" stop-color="#DD514A"/>
  </linearGradient>
  <linearGradient id="wall" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#FFF8E6"/><stop offset="100%" stop-color="#F5E3C3"/>
  </linearGradient>
  <linearGradient id="door" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#87D0FF"/><stop offset="100%" stop-color="#4A9EE6"/>
  </linearGradient>
''', f'''
  <rect x="158" y="52" width="24" height="52" rx="4" fill="#E9A07E" stroke="#C67455" stroke-width="3.5"/>
  <rect x="153" y="46" width="34" height="10" rx="4" fill="#FF9F88" stroke="#C67455" stroke-width="3"/>
  <rect x="54" y="106" width="132" height="100" rx="8" fill="url(#wall)" stroke="#D9B88C" stroke-width="4"/>
  <path d="M36 112 L120 44 L204 112 Z" fill="url(#roof)" stroke="#C2443D" stroke-width="4.5" stroke-linejoin="round"/>
  <path d="M52 108 L120 52" stroke="#FFB7A6" stroke-width="6" stroke-linecap="round" opacity=".6"/>
  <path d="M102 206 L102 152 C102 140 138 140 138 152 L138 206 Z" fill="url(#door)" stroke="#357FBF" stroke-width="4"/>
  <circle cx="128" cy="176" r="4" fill="#FFE07A"/>
  <rect x="66" y="130" width="26" height="26" rx="5" fill="#CDEEFF" stroke="#69A9D6" stroke-width="3.5"/>
  <path d="M79 130 L79 156 M66 143 L92 143" stroke="#69A9D6" stroke-width="2.5"/>
  <rect x="148" y="130" width="26" height="26" rx="5" fill="#CDEEFF" stroke="#69A9D6" stroke-width="3.5"/>
  <path d="M161 130 L161 156 M148 143 L174 143" stroke="#69A9D6" stroke-width="2.5"/>
  <rect x="62" y="154" width="34" height="8" rx="4" fill="#E59A6E"/>
  <circle cx="70" cy="151" r="6" fill="#FF8F9E"/><circle cx="82" cy="150" r="6" fill="#FFD86B"/><circle cx="92" cy="152" r="5" fill="#8ED8A0"/>
  <path d="M86 206 Q120 222 154 206" fill="#D8EAD0"/>
''')

# ---------------------------------------------------------------- I Ice cream
OBJECTS["icecream"] = wrap('''
  <linearGradient id="cone" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#F6C87D"/><stop offset="100%" stop-color="#D39348"/>
  </linearGradient>
  <radialGradient id="scoopV" cx="35%" cy="28%" r="72%">
    <stop offset="0%" stop-color="#FFFDF2"/><stop offset="100%" stop-color="#F5DFB8"/>
  </radialGradient>
  <radialGradient id="scoopS" cx="35%" cy="28%" r="72%">
    <stop offset="0%" stop-color="#FFC0CE"/><stop offset="100%" stop-color="#F47E9C"/>
  </radialGradient>
''', f'''
  <path d="M78 134 L120 216 L162 134 Z" fill="url(#cone)" stroke="#B97836" stroke-width="4" stroke-linejoin="round"/>
  <path d="M88 152 L152 152 M96 170 L144 170 M104 188 L136 188 M96 152 L128 216 M132 152 L112 216 M116 152 L120 216"
        stroke="#C48542" stroke-width="2.6" opacity=".6"/>
  <circle cx="120" cy="112" r="43" fill="url(#scoopV)" stroke="#DFC39A" stroke-width="4"/>
  <circle cx="120" cy="76" r="40" fill="url(#scoopS)" stroke="#DE6D8B" stroke-width="4"/>
  <path d="M84 96 C88 104 96 108 102 104 M140 100 C148 104 156 100 158 92" fill="none" stroke="#E88C9E" stroke-width="4" stroke-linecap="round"/>
  <ellipse cx="102" cy="60" rx="12" ry="7" transform="rotate(-28 102 60)" fill="url(#shine)" opacity=".85"/>
  <path d="M120 38 C120 26 126 20 134 18" fill="none" stroke="#7D5638" stroke-width="4" stroke-linecap="round"/>
  <circle cx="120" cy="36" r="11" fill="#F0444E" stroke="#C4303A" stroke-width="3"/>
  <circle cx="116" cy="32" r="3.5" fill="#FFB3B6" opacity=".9"/>
  <g stroke-width="3.5" stroke-linecap="round">
    <path d="M96 74l7 4" stroke="#7ED6A6"/><path d="M136 68l7-3" stroke="#FFD86B"/>
    <path d="M118 58l3 7" stroke="#84CFFF"/><path d="M110 90l-4 6" stroke="#FF9C6B"/>
    <path d="M142 88l-6 4" stroke="#B9A0FF"/>
  </g>
  {face(120, 116, 0.72, "#6B4B3D", "#C46A7B", "#FF9AAD")}
''')

# ---------------------------------------------------------------- J Juice
OBJECTS["juice"] = wrap('''
  <linearGradient id="glass" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0%" stop-color="#FFF4D6" stop-opacity=".85"/>
    <stop offset="100%" stop-color="#FFD98E" stop-opacity=".85"/>
  </linearGradient>
  <linearGradient id="oj" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#FFC24E"/><stop offset="100%" stop-color="#F58D27"/>
  </linearGradient>
''', f'''
  <path d="M132 80 L156 28" fill="none" stroke="#FF7C8B" stroke-width="9" stroke-linecap="round"/>
  <path d="M132 80 L156 28" fill="none" stroke="#FFB3BD" stroke-width="3" stroke-linecap="round"/>
  <path d="M68 82 L172 82 L160 204 C159 210 153 214 147 214 L93 214 C87 214 81 210 80 204 Z"
        fill="url(#glass)" stroke="#E0A85B" stroke-width="4" stroke-linejoin="round"/>
  <path d="M75 104 L165 104 L160 200 C159 205 154 208 149 208 L91 208 C86 208 81 205 80 200 Z" fill="url(#oj)"/>
  <ellipse cx="120" cy="104" rx="45" ry="9" fill="#FFD873"/>
  <circle cx="164" cy="84" r="24" fill="#FF9F2E" stroke="#E27B1C" stroke-width="3.5"/>
  <circle cx="164" cy="84" r="17" fill="#FFE29B"/>
  <path d="M164 67 L164 101 M147 84 L181 84 M152 72 L176 96 M176 72 L152 96" stroke="#F5A22E" stroke-width="2.4"/>
  <path d="M86 120 L92 182" stroke="#FFF4D2" stroke-width="7" stroke-linecap="round" opacity=".6"/>
  <circle cx="104" cy="140" r="5" fill="#FFE6A4" opacity=".7"/>
  <circle cx="138" cy="174" r="4" fill="#FFE6A4" opacity=".6"/>
  {face(120, 150, 0.85, "#6A3E1D", "#B85A1E", "#FF9E8C")}
''')

# ---------------------------------------------------------------- K Kite
OBJECTS["kite"] = wrap('''
  <linearGradient id="k1" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#FF9D8E"/><stop offset="100%" stop-color="#F2655E"/>
  </linearGradient>
  <linearGradient id="k2" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#FFE07A"/><stop offset="100%" stop-color="#F7B73C"/>
  </linearGradient>
  <linearGradient id="k3" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#8CD9FF"/><stop offset="100%" stop-color="#48A6EA"/>
  </linearGradient>
''', f'''
  <path d="M120 148 C126 176 102 182 96 204 C90 224 112 230 126 214" fill="none" stroke="#E88C6A" stroke-width="3.5" stroke-linecap="round"/>
  <g fill="#FF8FA8" stroke="#DB6683" stroke-width="2.5">
    <path d="M108 168 L88 160 L96 182 Z"/><path d="M108 168 L128 160 L120 182 Z"/>
  </g>
  <g fill="#8AD8A8" stroke="#5BAE7C" stroke-width="2.5">
    <path d="M100 192 L80 186 L88 206 Z"/><path d="M100 192 L120 186 L112 206 Z"/>
  </g>
  <path d="M120 26 L186 106 L120 168 L54 106 Z" fill="#fff" stroke="#798CA8" stroke-width="4" stroke-linejoin="round"/>
  <path d="M120 26 L186 106 L120 106 Z" fill="url(#k1)"/>
  <path d="M120 26 L54 106 L120 106 Z" fill="url(#k2)"/>
  <path d="M54 106 L120 168 L120 106 Z" fill="url(#k3)"/>
  <path d="M186 106 L120 168 L120 106 Z" fill="#9BE5B3"/>
  <path d="M120 26 L120 168 M54 106 L186 106" stroke="#798CA8" stroke-width="3" opacity=".65"/>
  <ellipse cx="90" cy="74" rx="10" ry="17" transform="rotate(-35 90 74)" fill="url(#shine)" opacity=".7"/>
  {face(120, 106, 0.78, "#464055", "#B95B52", "#FF9A9A")}
''')

# ---------------------------------------------------------------- L Lion
OBJECTS["lion"] = wrap('''
  <radialGradient id="mane" cx="40%" cy="35%" r="70%">
    <stop offset="0%" stop-color="#F4B35C"/><stop offset="100%" stop-color="#D77C2E"/>
  </radialGradient>
  <radialGradient id="lionface" cx="35%" cy="28%" r="72%">
    <stop offset="0%" stop-color="#FFE49B"/><stop offset="100%" stop-color="#F5C05D"/>
  </radialGradient>
''', f'''
  <g fill="url(#mane)" stroke="#C66D24" stroke-width="3.5">
    <circle cx="120" cy="42" r="27"/><circle cx="168" cy="58" r="27"/><circle cx="195" cy="104" r="27"/>
    <circle cx="188" cy="156" r="27"/><circle cx="152" cy="190" r="27"/><circle cx="88" cy="190" r="27"/>
    <circle cx="52" cy="156" r="27"/><circle cx="45" cy="104" r="27"/><circle cx="72" cy="58" r="27"/>
  </g>
  <circle cx="120" cy="118" r="66" fill="url(#lionface)" stroke="#C66D24" stroke-width="4"/>
  <circle cx="76" cy="74" r="15" fill="#EFAF50" stroke="#C66D24" stroke-width="3.5"/>
  <circle cx="164" cy="74" r="15" fill="#EFAF50" stroke="#C66D24" stroke-width="3.5"/>
  <ellipse cx="120" cy="146" rx="34" ry="24" fill="#FFF1CE"/>
  <path d="M69 104 L54 100 M69 114 L54 118 M171 104 L186 100 M171 114 L186 118" stroke="#C66D24" stroke-width="3" stroke-linecap="round"/>
  <circle cx="98" cy="108" r="6" fill="#3E2C22"/><circle cx="142" cy="108" r="6" fill="#3E2C22"/>
  <circle cx="96" cy="106" r="2.1" fill="#fff"/><circle cx="140" cy="106" r="2.1" fill="#fff"/>
  <path d="M110 134 L130 134 L120 144 Z" fill="#8A4C32"/>
  <path d="M120 144 Q110 155 101 148 M120 144 Q130 155 139 148" fill="none" stroke="#8A4C32" stroke-width="3.2" stroke-linecap="round"/>
  <ellipse cx="82" cy="130" rx="9" ry="5.5" fill="#FF9292" opacity=".6"/>
  <ellipse cx="158" cy="130" rx="9" ry="5.5" fill="#FF9292" opacity=".6"/>
''')

# ---------------------------------------------------------------- M Monkey
OBJECTS["monkey"] = wrap('''
  <radialGradient id="mk" cx="35%" cy="28%" r="72%">
    <stop offset="0%" stop-color="#C98F5E"/><stop offset="100%" stop-color="#9E653A"/>
  </radialGradient>
  <radialGradient id="mkface" cx="40%" cy="32%" r="70%">
    <stop offset="0%" stop-color="#FFE2BC"/><stop offset="100%" stop-color="#F4C392"/>
  </radialGradient>
''', f'''
  <path d="M172 180 C214 178 212 126 186 126 C170 126 170 146 180 148" fill="none" stroke="#A56B3D" stroke-width="11" stroke-linecap="round"/>
  <ellipse cx="120" cy="176" rx="46" ry="36" fill="url(#mk)" stroke="#8C562F" stroke-width="4"/>
  <circle cx="64" cy="112" r="24" fill="url(#mk)" stroke="#8C562F" stroke-width="4"/>
  <circle cx="176" cy="112" r="24" fill="url(#mk)" stroke="#8C562F" stroke-width="4"/>
  <circle cx="64" cy="112" r="13" fill="#F6CCA1"/>
  <circle cx="176" cy="112" r="13" fill="#F6CCA1"/>
  <path d="M72 102 C72 66 94 50 120 50 C146 50 168 66 168 102 C168 144 148 168 120 168 C92 168 72 144 72 102Z"
        fill="url(#mk)" stroke="#8C562F" stroke-width="4"/>
  <path d="M120 50 C108 40 116 28 128 34" fill="none" stroke="#8C562F" stroke-width="6" stroke-linecap="round"/>
  <ellipse cx="120" cy="126" rx="40" ry="34" fill="url(#mkface)" stroke="#C79263" stroke-width="3"/>
  <ellipse cx="102" cy="102" rx="7" ry="9" fill="#FFF6E6"/><ellipse cx="138" cy="102" rx="7" ry="9" fill="#FFF6E6"/>
  <circle cx="104" cy="103" r="4.5" fill="#3E2B23"/><circle cx="136" cy="103" r="4.5" fill="#3E2B23"/>
  <circle cx="103" cy="101" r="1.6" fill="#fff"/><circle cx="135" cy="101" r="1.6" fill="#fff"/>
  <circle cx="107" cy="128" r="2.8" fill="#A76D48"/><circle cx="133" cy="128" r="2.8" fill="#A76D48"/>
  <path d="M106 142 Q120 156 134 142" fill="none" stroke="#8C562F" stroke-width="3.8" stroke-linecap="round"/>
  <ellipse cx="84" cy="126" rx="9" ry="5.5" fill="#FF9C9C" opacity=".6"/>
  <ellipse cx="156" cy="126" rx="9" ry="5.5" fill="#FF9C9C" opacity=".6"/>
''')

# ---------------------------------------------------------------- N Nose
OBJECTS["nose"] = wrap('''
  <radialGradient id="nose" cx="35%" cy="28%" r="72%">
    <stop offset="0%" stop-color="#FFD0CC"/><stop offset="55%" stop-color="#FF9FA8"/><stop offset="100%" stop-color="#EB7286"/>
  </radialGradient>
''', f'''
  <path d="M120 44 C120 26 132 20 142 26" fill="none" stroke="#E89AA0" stroke-width="6" stroke-linecap="round" opacity=".7"/>
  <path d="M120 48 C96 48 64 84 56 126 C48 170 76 198 120 198 C164 198 192 170 184 126 C176 84 144 48 120 48Z"
        fill="url(#nose)" stroke="#D96A7E" stroke-width="4.5"/>
  <path d="M72 118 C66 142 74 166 90 178" fill="none" stroke="#FFE3DE" stroke-width="9" stroke-linecap="round" opacity=".55"/>
  <ellipse cx="96" cy="92" rx="15" ry="26" transform="rotate(-22 96 92)" fill="url(#shine)" opacity=".85"/>
  <ellipse cx="86" cy="158" rx="16" ry="11" transform="rotate(18 86 158)" fill="#C24E68" stroke="#A93D57" stroke-width="3"/>
  <ellipse cx="154" cy="158" rx="16" ry="11" transform="rotate(-18 154 158)" fill="#C24E68" stroke="#A93D57" stroke-width="3"/>
  <ellipse cx="82" cy="154" rx="5" ry="3" fill="#8E3149" opacity=".6"/>
  <ellipse cx="150" cy="154" rx="5" ry="3" fill="#8E3149" opacity=".6"/>
  <path d="M106 126 Q120 138 134 126" fill="none" stroke="#D25E77" stroke-width="3.2" stroke-linecap="round" opacity=".7"/>
  <path d="M40 62l3 8 8 3-8 3-3 8-3-8-8-3 8-3Z" fill="#FFD86B"/>
  <path d="M196 78l2.4 6.6 6.6 2.4-6.6 2.4-2.4 6.6-2.4-6.6-6.6-2.4 6.6-2.4Z" fill="#8BD8FF"/>
''')

# ---------------------------------------------------------------- O Orange
OBJECTS["orange"] = wrap('''
  <radialGradient id="orange" cx="34%" cy="28%" r="72%">
    <stop offset="0%" stop-color="#FFD07A"/><stop offset="52%" stop-color="#FF9F35"/><stop offset="100%" stop-color="#E7761B"/>
  </radialGradient>
  <linearGradient id="oleaf" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#9DE58A"/><stop offset="100%" stop-color="#4DA85A"/>
  </linearGradient>
''', f'''
  <path d="M120 56 C120 44 126 36 136 32" fill="none" stroke="#7A5A3A" stroke-width="7" stroke-linecap="round"/>
  <path d="M124 52 C138 30 164 28 176 34 C170 54 150 64 124 52Z" fill="url(#oleaf)" stroke="#419452" stroke-width="3.4"/>
  <circle cx="112" cy="132" r="72" fill="url(#orange)" stroke="#D96E18" stroke-width="4"/>
  <ellipse cx="84" cy="96" rx="14" ry="24" transform="rotate(-25 84 96)" fill="url(#shine)" opacity=".8"/>
  <g fill="#E98328" opacity=".32">
    <circle cx="156" cy="96" r="3"/><circle cx="164" cy="112" r="3"/><circle cx="150" cy="172" r="3"/>
    <circle cx="76" cy="158" r="3"/><circle cx="92" cy="180" r="3"/>
  </g>
  {face(112, 138, 1.0, "#633B1B", "#B85A1E", "#FF9C9C")}
  <g transform="translate(176 178) rotate(-12)">
    <path d="M-26 0 A26 26 0 0 0 26 0 Z" fill="#FF8D24" stroke="#D96E18" stroke-width="3"/>
    <path d="M-21 0 A21 21 0 0 0 21 0 Z" fill="#FFF0CE"/>
    <path d="M-17 0 A17 17 0 0 0 17 0 Z" fill="#FFB650"/>
    <path d="M0 0 L-12 -12 M0 0 L0 -17 M0 0 L12 -12" stroke="#FFF0CE" stroke-width="2.5"/>
  </g>
''')

# ---------------------------------------------------------------- P Panda
OBJECTS["panda"] = wrap('''
  <radialGradient id="pwhite" cx="35%" cy="28%" r="72%">
    <stop offset="0%" stop-color="#FFFFFF"/><stop offset="100%" stop-color="#E8EDF2"/>
  </radialGradient>
  <linearGradient id="bamboo" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0%" stop-color="#8CD88F"/><stop offset="100%" stop-color="#4EA860"/>
  </linearGradient>
''', f'''
  <g transform="translate(188 152) rotate(18)">
    <rect x="-7" y="-40" width="14" height="96" rx="6" fill="url(#bamboo)" stroke="#3F8D50" stroke-width="3"/>
    <path d="M-7 -12h14M-7 18h14M-7 44h14" stroke="#3F8D50" stroke-width="3"/>
    <path d="M6 -24 C22 -30 30 -20 24 -8 C14 -8 8 -14 6 -24Z" fill="#9EE59E" stroke="#3F8D50" stroke-width="2.5"/>
  </g>
  <ellipse cx="120" cy="176" rx="52" ry="38" fill="url(#pwhite)" stroke="#9BA6B2" stroke-width="4"/>
  <ellipse cx="88" cy="202" rx="18" ry="10" fill="#3D434C"/>
  <ellipse cx="152" cy="202" rx="18" ry="10" fill="#3D434C"/>
  <circle cx="74" cy="74" r="22" fill="#3D434C"/>
  <circle cx="166" cy="74" r="22" fill="#3D434C"/>
  <circle cx="120" cy="118" r="60" fill="url(#pwhite)" stroke="#9BA6B2" stroke-width="4"/>
  <ellipse cx="98" cy="110" rx="17" ry="21" transform="rotate(-18 98 110)" fill="#3D434C"/>
  <ellipse cx="142" cy="110" rx="17" ry="21" transform="rotate(18 142 110)" fill="#3D434C"/>
  <circle cx="100" cy="110" r="5" fill="#fff"/><circle cx="140" cy="110" r="5" fill="#fff"/>
  <circle cx="101" cy="111" r="2.6" fill="#2A2E35"/><circle cx="139" cy="111" r="2.6" fill="#2A2E35"/>
  <ellipse cx="120" cy="140" rx="13" ry="9" fill="#3D434C"/>
  <path d="M120 149 Q110 160 101 153 M120 149 Q130 160 139 153" fill="none" stroke="#3D434C" stroke-width="3.2" stroke-linecap="round"/>
  <ellipse cx="80" cy="138" rx="9" ry="5.5" fill="#FF9FA8" opacity=".7"/>
  <ellipse cx="160" cy="138" rx="9" ry="5.5" fill="#FF9FA8" opacity=".7"/>
''')

# ---------------------------------------------------------------- Q Queen
OBJECTS["queen"] = wrap('''
  <linearGradient id="crown" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#FFE985"/><stop offset="100%" stop-color="#F3B638"/>
  </linearGradient>
  <linearGradient id="dress" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#FFA6C8"/><stop offset="100%" stop-color="#E86B9E"/>
  </linearGradient>
''', f'''
  <path d="M54 210 C58 166 84 152 120 152 C156 152 182 166 186 210 Z" fill="url(#dress)" stroke="#C95387" stroke-width="4" stroke-linejoin="round"/>
  <path d="M74 208 Q120 184 166 208" fill="none" stroke="#FFD1E3" stroke-width="7" opacity=".7"/>
  <circle cx="120" cy="182" r="7" fill="#FFE07A" stroke="#D69A2E" stroke-width="2.5"/>
  <path d="M86 148 C86 114 100 96 120 96 C140 96 154 114 154 148 Z" fill="#FFE3C6" stroke="#D9A882" stroke-width="3.5"/>
  <path d="M74 78 L66 38 L96 58 L120 30 L144 58 L174 38 L166 78 Z" fill="url(#crown)" stroke="#CE932A" stroke-width="4" stroke-linejoin="round"/>
  <rect x="72" y="76" width="96" height="16" rx="6" fill="url(#crown)" stroke="#CE932A" stroke-width="3.5"/>
  <circle cx="66" cy="34" r="6" fill="#FFE985" stroke="#CE932A" stroke-width="3"/>
  <circle cx="120" cy="26" r="7" fill="#FF7B8E" stroke="#CE932A" stroke-width="3"/>
  <circle cx="174" cy="34" r="6" fill="#FFE985" stroke="#CE932A" stroke-width="3"/>
  <circle cx="120" cy="65" r="6" fill="#78CFFF" stroke="#CE932A" stroke-width="2.5"/>
  <circle cx="96" cy="68" r="4.5" fill="#FF7B8E"/>
  <circle cx="144" cy="68" r="4.5" fill="#FF7B8E"/>
  <circle cx="120" cy="126" r="38" fill="#FFE8CE" stroke="#D9A882" stroke-width="3.5"/>
  <path d="M84 118 C84 92 98 82 120 82 C142 82 156 92 156 118 C142 110 132 104 120 104 C108 104 98 110 84 118Z" fill="#8B5A3C"/>
  <circle cx="107" cy="130" r="4.8" fill="#4A342C"/><circle cx="133" cy="130" r="4.8" fill="#4A342C"/>
  <circle cx="105.5" cy="128" r="1.8" fill="#fff"/><circle cx="131.5" cy="128" r="1.8" fill="#fff"/>
  <ellipse cx="94" cy="142" rx="8" ry="5" fill="#FF9FA8" opacity=".6"/>
  <ellipse cx="146" cy="142" rx="8" ry="5" fill="#FF9FA8" opacity=".6"/>
  <path d="M112 146 Q120 154 128 146" fill="none" stroke="#C46D6D" stroke-width="3" stroke-linecap="round"/>
  <path d="M204 68l2.5 7 7 2.5-7 2.5-2.5 7-2.5-7-7-2.5 7-2.5Z" fill="#FFD86B"/>
''')

# ---------------------------------------------------------------- R Rabbit
OBJECTS["rabbit"] = wrap('''
  <radialGradient id="rb" cx="35%" cy="28%" r="72%">
    <stop offset="0%" stop-color="#FFFFFF"/><stop offset="100%" stop-color="#EDEFF5"/>
  </radialGradient>
''', f'''
  <circle cx="178" cy="184" r="20" fill="#FFFFFF" stroke="#C9CFDB" stroke-width="3.5"/>
  <ellipse cx="120" cy="176" rx="48" ry="38" fill="url(#rb)" stroke="#C9CFDB" stroke-width="4"/>
  <ellipse cx="96" cy="202" rx="17" ry="9" fill="#FFFFFF" stroke="#C9CFDB" stroke-width="3"/>
  <ellipse cx="144" cy="202" rx="17" ry="9" fill="#FFFFFF" stroke="#C9CFDB" stroke-width="3"/>
  <ellipse cx="94" cy="70" rx="17" ry="52" transform="rotate(-10 94 70)" fill="url(#rb)" stroke="#C9CFDB" stroke-width="4"/>
  <ellipse cx="146" cy="70" rx="17" ry="52" transform="rotate(10 146 70)" fill="url(#rb)" stroke="#C9CFDB" stroke-width="4"/>
  <ellipse cx="94" cy="72" rx="9" ry="36" transform="rotate(-10 94 72)" fill="#FFB8C6"/>
  <ellipse cx="146" cy="72" rx="9" ry="36" transform="rotate(10 146 72)" fill="#FFB8C6"/>
  <circle cx="120" cy="128" r="48" fill="url(#rb)" stroke="#C9CFDB" stroke-width="4"/>
  <circle cx="102" cy="120" r="5.6" fill="#463840"/><circle cx="138" cy="120" r="5.6" fill="#463840"/>
  <circle cx="100.5" cy="118" r="2" fill="#fff"/><circle cx="136.5" cy="118" r="2" fill="#fff"/>
  <path d="M114 140 L126 140 L120 149 Z" fill="#FF9AA8"/>
  <path d="M112 152 Q120 160 128 152" fill="none" stroke="#C88586" stroke-width="3" stroke-linecap="round"/>
  <ellipse cx="84" cy="138" rx="9" ry="5.5" fill="#FFA8B6" opacity=".65"/>
  <ellipse cx="156" cy="138" rx="9" ry="5.5" fill="#FFA8B6" opacity=".65"/>
  <path d="M70 132 L48 128 M70 142 L48 144 M170 132 L192 128 M170 142 L192 144" stroke="#BFC6D2" stroke-width="2.8" stroke-linecap="round"/>
''')

# ---------------------------------------------------------------- S Sun
OBJECTS["sun"] = wrap('''
  <radialGradient id="sun" cx="35%" cy="30%" r="72%">
    <stop offset="0%" stop-color="#FFF2A0"/><stop offset="55%" stop-color="#FFD24D"/><stop offset="100%" stop-color="#F7A927"/>
  </radialGradient>
''', f'''
  <g stroke="#FFC33F" stroke-width="13" stroke-linecap="round">
    <path d="M120 20v22M120 214v22M20 120h22M198 120h22"/>
    <path d="M49 49l16 16M175 175l16 16M191 49l-16 16M65 175l-16 16"/>
    <path d="M84 28l7 18M156 28l-7 18M84 212l7-18M156 212l-7-18"/>
    <path d="M28 84l18 7M28 156l18-7M212 84l-18 7M212 156l-18-7"/>
  </g>
  <circle cx="120" cy="120" r="65" fill="url(#sun)" stroke="#F2A926" stroke-width="4"/>
  <ellipse cx="94" cy="82" rx="15" ry="24" transform="rotate(-28 94 82)" fill="url(#shine)" opacity=".8"/>
  {face(120, 124, 1.3, "#7A4B1F", "#C77221", "#FF9494")}
''')

# ---------------------------------------------------------------- T Tiger
OBJECTS["tiger"] = wrap('''
  <radialGradient id="tig" cx="35%" cy="28%" r="72%">
    <stop offset="0%" stop-color="#FFC36A"/><stop offset="100%" stop-color="#F09034"/>
  </radialGradient>
''', f'''
  <circle cx="76" cy="72" r="22" fill="#F4A045" stroke="#CC7428" stroke-width="4"/>
  <circle cx="164" cy="72" r="22" fill="#F4A045" stroke="#CC7428" stroke-width="4"/>
  <circle cx="76" cy="72" r="11" fill="#FFD2C0"/>
  <circle cx="164" cy="72" r="11" fill="#FFD2C0"/>
  <path d="M68 110 C68 72 90 56 120 56 C150 56 172 72 172 110 C172 152 150 176 120 176 C90 176 68 152 68 110Z"
        fill="url(#tig)" stroke="#CC7428" stroke-width="4"/>
  <g stroke="#8A4B22" stroke-width="7" stroke-linecap="round">
    <path d="M112 60 L115 82 M128 60 L125 82"/>
    <path d="M72 92 L92 100 M168 92 L148 100"/>
    <path d="M70 116 L88 118 M170 116 L152 118"/>
    <path d="M76 140 L92 136 M164 140 L148 136"/>
  </g>
  <ellipse cx="120" cy="144" rx="36" ry="26" fill="#FFF1DA"/>
  <circle cx="100" cy="112" r="5.8" fill="#3D2B22"/><circle cx="140" cy="112" r="5.8" fill="#3D2B22"/>
  <circle cx="98.5" cy="110" r="2" fill="#fff"/><circle cx="138.5" cy="110" r="2" fill="#fff"/>
  <path d="M110 134 L130 134 L120 144 Z" fill="#D96B72"/>
  <path d="M120 144 Q110 155 102 148 M120 144 Q130 155 138 148" fill="none" stroke="#8A4B22" stroke-width="3.2" stroke-linecap="round"/>
  <path d="M76 130 L54 126 M76 140 L54 142 M164 130 L186 126 M164 140 L186 142" stroke="#CC7428" stroke-width="2.8" stroke-linecap="round"/>
  <ellipse cx="86" cy="132" rx="9" ry="5.5" fill="#FF9393" opacity=".6"/>
  <ellipse cx="154" cy="132" rx="9" ry="5.5" fill="#FF9393" opacity=".6"/>
''')

# ---------------------------------------------------------------- U Umbrella
OBJECTS["umbrella"] = wrap('''
  <linearGradient id="u1" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#FF9D8E"/><stop offset="100%" stop-color="#E85555"/>
  </linearGradient>
  <linearGradient id="u2" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#FFF0A6"/><stop offset="100%" stop-color="#F7C244"/>
  </linearGradient>
  <linearGradient id="u3" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#9ADFFF"/><stop offset="100%" stop-color="#4DA5E8"/>
  </linearGradient>
''', f'''
  <g fill="#A9DEFA" opacity=".85">
    <path d="M42 168 C36 180 36 188 42 188 C48 188 48 180 42 168Z"/>
    <path d="M198 168 C192 180 192 188 198 188 C204 188 204 180 198 168Z"/>
    <path d="M42 198 C38 206 38 212 42 212 C46 212 46 206 42 198Z"/>
    <path d="M198 198 C194 206 194 212 198 212 C202 212 202 206 198 198Z"/>
  </g>
  <path d="M120 42 L120 182 C120 202 146 206 150 186" fill="none" stroke="#8A5C3C" stroke-width="9" stroke-linecap="round"/>
  <path d="M120 42 L120 182 C120 202 146 206 150 186" fill="none" stroke="#C28A5C" stroke-width="3.5" stroke-linecap="round"/>
  <path d="M120 40 C96 40 68 56 52 86 C40 108 34 130 34 138 C48 138 60 130 70 138 C80 130 92 130 102 138 C112 130 128 130 138 138 C148 130 160 130 170 138 C180 130 192 138 206 138 C206 130 200 108 188 86 C172 56 144 40 120 40Z"
        fill="url(#u1)" stroke="#C24949" stroke-width="4" stroke-linejoin="round"/>
  <path d="M120 40 C96 40 68 56 52 86 C42 106 36 128 34 138 C48 138 60 130 70 138 C80 130 92 130 102 138 C106 108 112 70 120 40Z" fill="url(#u3)"/>
  <path d="M120 40 C144 40 172 56 188 86 C198 106 204 128 206 138 C192 138 180 130 170 138 C160 130 148 130 138 138 C134 108 128 70 120 40Z" fill="url(#u2)"/>
  <path d="M120 40 C106 70 102 108 102 138 M120 40 C134 70 138 108 138 138 M120 40 C92 52 76 92 70 138 M120 40 C148 52 164 92 170 138"
        fill="none" stroke="#FFFFFF" stroke-width="2.5" opacity=".55"/>
  <path d="M120 28 L120 44" stroke="#8A5C3C" stroke-width="6" stroke-linecap="round"/>
  <circle cx="120" cy="28" r="6" fill="#FFD86B" stroke="#D69A2E" stroke-width="2.5"/>
  <ellipse cx="88" cy="74" rx="13" ry="22" transform="rotate(-25 88 74)" fill="url(#shine)" opacity=".65"/>
''')

# ---------------------------------------------------------------- V Violin
OBJECTS["violin"] = wrap('''
  <linearGradient id="wood" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#F2B166"/><stop offset="55%" stop-color="#D47E38"/><stop offset="100%" stop-color="#A85B25"/>
  </linearGradient>
''', f'''
  <g transform="rotate(-18 120 120)">
    <path d="M168 210 L60 54" stroke="#8A5430" stroke-width="7" stroke-linecap="round"/>
    <path d="M168 210 L60 54" stroke="#F5E0C2" stroke-width="3" stroke-linecap="round"/>
    <path d="M120 34 C126 24 140 26 140 38 C140 48 128 52 124 60 L124 76 C142 78 150 92 142 106 C136 114 130 116 132 126 C134 136 148 142 148 160 C148 184 134 198 120 198 C106 198 92 184 92 160 C92 142 106 136 108 126 C110 116 104 114 98 106 C90 92 98 78 116 76 L116 60 C112 52 100 48 100 38 C100 26 114 24 120 34Z"
          fill="url(#wood)" stroke="#8C4B1F" stroke-width="4" stroke-linejoin="round"/>
    <path d="M116 76 L116 178 M120 76 L120 178 M124 76 L124 178" stroke="#FFF0D2" stroke-width="1.8" opacity=".9"/>
    <path d="M106 140 C100 146 102 156 108 160 M134 140 C140 146 138 156 132 160" fill="none" stroke="#6C3917" stroke-width="3.2" stroke-linecap="round"/>
    <path d="M108 164 L132 164" stroke="#5D3216" stroke-width="4" stroke-linecap="round"/>
    <ellipse cx="106" cy="98" rx="7" ry="13" transform="rotate(-18 106 98)" fill="url(#shine)" opacity=".65"/>
    <path d="M108 178 L100 208 L140 208 L132 178" fill="none" stroke="#4A2A16" stroke-width="5" stroke-linecap="round"/>
  </g>
  <path d="M40 48l2.5 7 7 2.5-7 2.5-2.5 7-2.5-7-7-2.5 7-2.5Z" fill="#FFD86B"/>
''')

# ---------------------------------------------------------------- W Watermelon
OBJECTS["watermelon"] = wrap('''
  <linearGradient id="rind" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#77CC78"/><stop offset="100%" stop-color="#3E9A55"/>
  </linearGradient>
  <linearGradient id="melon" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#FF8585"/><stop offset="100%" stop-color="#EB4D5C"/>
  </linearGradient>
''', f'''
  <path d="M30 152 A90 90 0 0 0 210 152 L30 152 Z" fill="url(#rind)" stroke="#34884A" stroke-width="4" stroke-linejoin="round"/>
  <path d="M40 152 A80 80 0 0 0 200 152 Z" fill="#E8F7D8"/>
  <path d="M48 152 A72 72 0 0 0 192 152 Z" fill="url(#melon)" stroke="#D94252" stroke-width="3"/>
  <g fill="#3B2C32">
    <ellipse cx="84" cy="122" rx="4.5" ry="7" transform="rotate(-18 84 122)"/>
    <ellipse cx="118" cy="104" rx="4.5" ry="7"/>
    <ellipse cx="152" cy="122" rx="4.5" ry="7" transform="rotate(18 152 122)"/>
    <ellipse cx="102" cy="140" rx="4" ry="6"/><ellipse cx="138" cy="140" rx="4" ry="6"/>
  </g>
  <path d="M62 134 C72 116 88 104 106 98" fill="none" stroke="#FFC0C0" stroke-width="6" stroke-linecap="round" opacity=".55"/>
  {face(120, 138, 0.75, "#5A2B32", "#B82F43", "#FFAFAF")}
  <path d="M206 52l3 8 8 3-8 3-3 8-3-8-8-3 8-3Z" fill="#FFD86B"/>
''')

# ---------------------------------------------------------------- X Xylophone
OBJECTS["xylophone"] = wrap('''
  <linearGradient id="frame" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#E4B47B"/><stop offset="100%" stop-color="#BA8148"/>
  </linearGradient>
''', f'''
  <path d="M34 150 L206 150 L194 182 L46 182 Z" fill="url(#frame)" stroke="#966233" stroke-width="4" stroke-linejoin="round"/>
  <g stroke="#694225" stroke-width="3">
    <rect x="42" y="84" width="22" height="70" rx="10" fill="#FF7A7A"/>
    <rect x="68" y="74" width="22" height="80" rx="10" fill="#FFAA5C"/>
    <rect x="94" y="66" width="22" height="88" rx="10" fill="#FFE06B"/>
    <rect x="120" y="74" width="22" height="80" rx="10" fill="#8DE0A5"/>
    <rect x="146" y="84" width="22" height="70" rx="10" fill="#7CCBFF"/>
    <rect x="172" y="94" width="22" height="60" rx="10" fill="#C3A2FF"/>
  </g>
  <g fill="url(#shine)" opacity=".65">
    <rect x="46" y="90" width="5" height="54" rx="2.5"/><rect x="72" y="80" width="5" height="64" rx="2.5"/>
    <rect x="98" y="72" width="5" height="72" rx="2.5"/><rect x="124" y="80" width="5" height="64" rx="2.5"/>
    <rect x="150" y="90" width="5" height="54" rx="2.5"/><rect x="176" y="100" width="5" height="44" rx="2.5"/>
  </g>
  <g stroke="#8A5C3C" stroke-width="5" stroke-linecap="round">
    <path d="M58 58 L92 34"/><path d="M182 58 L148 34"/>
  </g>
  <circle cx="92" cy="32" r="10" fill="#FFD76B" stroke="#D9A134" stroke-width="3"/>
  <circle cx="148" cy="32" r="10" fill="#FF9FA8" stroke="#D96C7C" stroke-width="3"/>
  <path d="M204 42 v-20 l14 -4 v20" fill="none" stroke="#69A9D6" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <ellipse cx="200" cy="44" rx="6" ry="4.5" transform="rotate(-20 200 44)" fill="#69A9D6"/>
  <ellipse cx="214" cy="40" rx="6" ry="4.5" transform="rotate(-20 214 40)" fill="#69A9D6"/>
''')

# ---------------------------------------------------------------- Y Yo-yo
OBJECTS["yo-yo"] = wrap('''
  <radialGradient id="yo" cx="35%" cy="28%" r="72%">
    <stop offset="0%" stop-color="#FF9B8E"/><stop offset="100%" stop-color="#E6565A"/>
  </radialGradient>
  <radialGradient id="yo2" cx="35%" cy="28%" r="72%">
    <stop offset="0%" stop-color="#8FD6FF"/><stop offset="100%" stop-color="#469CE6"/>
  </radialGradient>
''', f'''
  <path d="M120 114 C120 74 88 62 88 38 C88 22 110 18 120 30 C130 18 152 22 152 38 C152 62 120 74 120 114"
        fill="none" stroke="#E9B45C" stroke-width="6" stroke-linecap="round"/>
  <ellipse cx="120" cy="170" rx="74" ry="52" fill="url(#yo2)" stroke="#3B83C4" stroke-width="4"/>
  <ellipse cx="120" cy="152" rx="74" ry="52" fill="url(#yo)" stroke="#C64249" stroke-width="4"/>
  <ellipse cx="120" cy="152" rx="52" ry="36" fill="#FFD66B" stroke="#D9A134" stroke-width="3"/>
  <ellipse cx="120" cy="152" rx="26" ry="18" fill="#FFF2CF" stroke="#D9A134" stroke-width="2.5"/>
  <ellipse cx="92" cy="128" rx="14" ry="8" transform="rotate(-25 92 128)" fill="url(#shine)" opacity=".8"/>
  {face(120, 152, 0.62, "#6A2E2E", "#B84248", "#FF9E9E")}
  <path d="M196 70l2.5 7 7 2.5-7 2.5-2.5 7-2.5-7-7-2.5 7-2.5Z" fill="#FFD86B"/>
''')

# ---------------------------------------------------------------- Z Zebra
OBJECTS["zebra"] = wrap('''
  <radialGradient id="zwhite" cx="35%" cy="28%" r="72%">
    <stop offset="0%" stop-color="#FFFFFF"/><stop offset="100%" stop-color="#E4E8EE"/>
  </radialGradient>
''', f'''
  <path d="M142 46 C164 46 178 66 174 98 C170 126 156 148 148 166" fill="none" stroke="#3E434D" stroke-width="12" stroke-linecap="round"/>
  <path d="M76 78 L62 36 L96 58 Z" fill="url(#zwhite)" stroke="#454A55" stroke-width="4" stroke-linejoin="round"/>
  <path d="M164 78 L178 36 L144 58 Z" fill="url(#zwhite)" stroke="#454A55" stroke-width="4" stroke-linejoin="round"/>
  <path d="M70 64 L66 46 L86 58Z" fill="#FFB3BE"/><path d="M170 64 L174 46 L154 58Z" fill="#FFB3BE"/>
  <path d="M74 108 C74 70 94 54 120 54 C146 54 166 70 166 108 C166 142 156 172 140 194 C134 202 106 202 100 194 C84 172 74 142 74 108Z"
        fill="url(#zwhite)" stroke="#454A55" stroke-width="4"/>
  <g stroke="#3E434D" stroke-width="9" stroke-linecap="round">
    <path d="M112 58 L116 82 M128 58 L124 82"/>
    <path d="M78 92 L98 98 M162 92 L142 98"/>
    <path d="M76 116 L94 118 M164 116 L146 118"/>
    <path d="M82 140 L100 138 M158 140 L140 138"/>
    <path d="M96 164 L112 158 M144 164 L128 158"/>
  </g>
  <ellipse cx="120" cy="178" rx="26" ry="22" fill="#F3F5F8" stroke="#9DA6B3" stroke-width="3"/>
  <circle cx="102" cy="112" r="5.5" fill="#32373F"/><circle cx="138" cy="112" r="5.5" fill="#32373F"/>
  <circle cx="100.5" cy="110" r="1.9" fill="#fff"/><circle cx="136.5" cy="110" r="1.9" fill="#fff"/>
  <circle cx="110" cy="176" r="2.8" fill="#6A707B"/><circle cx="130" cy="176" r="2.8" fill="#6A707B"/>
  <path d="M111 188 Q120 194 129 188" fill="none" stroke="#6A707B" stroke-width="2.8" stroke-linecap="round"/>
  <ellipse cx="88" cy="134" rx="8" ry="5" fill="#FFA7B3" opacity=".6"/>
  <ellipse cx="152" cy="134" rx="8" ry="5" fill="#FFA7B3" opacity=".6"/>
''')


for key, svg in OBJECTS.items():
    with open(os.path.join(OUT, f"{key}.svg"), "w", encoding="utf-8") as f:
        f.write(svg)
print(f"wrote {len(OBJECTS)} object SVGs")
