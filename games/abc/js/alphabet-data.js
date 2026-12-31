/* =====================================================================
   ABC 快乐乐园 · 26 个字母数据
   每个字母包含：大小写、物品、图片、英式英语音频、配色与表情位置
   ===================================================================== */
window.ABC_DATA = [
  { upper: 'A', lower: 'a', word: 'Apple',       key: 'apple',       zh: '苹果',   c1: '#FF9A8B', c2: '#FF5E5B', c3: '#D93B42', faceY: 0,   narrow: false },
  { upper: 'B', lower: 'b', word: 'Ball',        key: 'ball',        zh: '球',     c1: '#FFD36B', c2: '#FFAA3B', c3: '#DE811C', faceY: 0,   narrow: false },
  { upper: 'C', lower: 'c', word: 'Cat',         key: 'cat',         zh: '猫',     c1: '#FFD98A', c2: '#F7A84B', c3: '#D17E2E', faceY: 0,   narrow: false },
  { upper: 'D', lower: 'd', word: 'Dog',         key: 'dog',         zh: '狗',     c1: '#C3E8A0', c2: '#88CE6A', c3: '#5EA348', faceY: 0,   narrow: false },
  { upper: 'E', lower: 'e', word: 'Elephant',    key: 'elephant',    zh: '大象',   c1: '#B9E1FA', c2: '#7CC0EE', c3: '#5297C9', faceY: 0,   narrow: false },
  { upper: 'F', lower: 'f', word: 'Fish',        key: 'fish',        zh: '鱼',     c1: '#FFBE7A', c2: '#FF8A4C', c3: '#DA642E', faceY: 0,   narrow: true  },
  { upper: 'G', lower: 'g', word: 'Giraffe',     key: 'giraffe',     zh: '长颈鹿', c1: '#FFE78A', c2: '#F5C34B', c3: '#D19A2A', faceY: 0,   narrow: false },
  { upper: 'H', lower: 'h', word: 'House',       key: 'house',       zh: '房子',   c1: '#C9B6FF', c2: '#9C82F0', c3: '#7459CC', faceY: 0,   narrow: false },
  { upper: 'I', lower: 'i', word: 'Ice cream',   key: 'icecream',    zh: '冰淇淋', c1: '#FFC2D1', c2: '#F485A6', c3: '#D15F83', faceY: 0,   narrow: true  },
  { upper: 'J', lower: 'j', word: 'Juice',       key: 'juice',       zh: '果汁',   c1: '#FFD37A', c2: '#FFA23B', c3: '#DB7A1F', faceY: 0,   narrow: true  },
  { upper: 'K', lower: 'k', word: 'Kite',        key: 'kite',        zh: '风筝',   c1: '#9BE5C2', c2: '#5BCB99', c3: '#38A375', faceY: 0,   narrow: false },
  { upper: 'L', lower: 'l', word: 'Lion',        key: 'lion',        zh: '狮子',   c1: '#FFD587', c2: '#F7B24B', c3: '#D28B2B', faceY: 0,   narrow: true  },
  { upper: 'M', lower: 'm', word: 'Monkey',      key: 'monkey',      zh: '猴子',   c1: '#D7AE8C', c2: '#B77D53', c3: '#8E5935', faceY: 6,   narrow: false },
  { upper: 'N', lower: 'n', word: 'Nose',        key: 'nose',        zh: '鼻子',   c1: '#FFC0C8', c2: '#F98FA4', c3: '#D96B84', faceY: 0,   narrow: false },
  { upper: 'O', lower: 'o', word: 'Orange',      key: 'orange',      zh: '橙子',   c1: '#FFD07A', c2: '#FF9F3B', c3: '#DE771C', faceY: 0,   narrow: false },
  { upper: 'P', lower: 'p', word: 'Panda',       key: 'panda',       zh: '熊猫',   c1: '#B8D4F0', c2: '#84B2E0', c3: '#5B8DBD', faceY: 0,   narrow: false },
  { upper: 'Q', lower: 'q', word: 'Queen',       key: 'queen',       zh: '女王',   c1: '#F5B7DB', c2: '#E185BA', c3: '#BC5F96', faceY: 4,   narrow: false },
  { upper: 'R', lower: 'r', word: 'Rabbit',      key: 'rabbit',      zh: '兔子',   c1: '#CBE9FF', c2: '#94CEF7', c3: '#69A6D6', faceY: 0,   narrow: false },
  { upper: 'S', lower: 's', word: 'Sun',         key: 'sun',         zh: '太阳',   c1: '#FFE98A', c2: '#FFCE46', c3: '#DFA521', faceY: 0,   narrow: false },
  { upper: 'T', lower: 't', word: 'Tiger',       key: 'tiger',       zh: '老虎',   c1: '#FFC06A', c2: '#F79437', c3: '#D36F23', faceY: 4,   narrow: true  },
  { upper: 'U', lower: 'u', word: 'Umbrella',    key: 'umbrella',    zh: '雨伞',   c1: '#99E0FB', c2: '#5FBDEC', c3: '#3D96C8', faceY: 0,   narrow: false },
  { upper: 'V', lower: 'v', word: 'Violin',      key: 'violin',      zh: '小提琴', c1: '#D7BAFF', c2: '#AF8BF0', c3: '#8564CD', faceY: 6,   narrow: false },
  { upper: 'W', lower: 'w', word: 'Watermelon',  key: 'watermelon',  zh: '西瓜',   c1: '#FFA3A3', c2: '#F46F78', c3: '#CE4C5A', faceY: 6,   narrow: false },
  { upper: 'X', lower: 'x', word: 'Xylophone',   key: 'xylophone',   zh: '木琴',   c1: '#A9E5B5', c2: '#71CE8A', c3: '#4BA567', faceY: 0,   narrow: false },
  { upper: 'Y', lower: 'y', word: 'Yo-yo',       key: 'yo-yo',       zh: '悠悠球', c1: '#FFD39A', c2: '#F7AA5C', c3: '#D18135', faceY: 4,   narrow: false },
  { upper: 'Z', lower: 'z', word: 'Zebra',       key: 'zebra',       zh: '斑马',   c1: '#BDE4FF', c2: '#85C6F2', c3: '#5A9FD1', faceY: 0,   narrow: false }
];
