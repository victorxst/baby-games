/* =====================================================================
   数字动物乐园 · 0~9 数据（每个数字一种颜色、一个卡通伙伴、一段惊喜）
   ===================================================================== */
window.NUMBER_DATA = [
  {
    n: 0, object: 'plate', c1: '#FFC0B2', c2: '#FF8D7B', c3: '#E1604F',
    soft: '#FFF1ED', bubble: ['#FFD8D0', '#FF9A87', '#E96452'],
    fx: 'sparkle', faceY: 6, ex: 18, bx: 30, narrow: false, single: true
  },
  {
    n: 1, object: 'chick', c1: '#FFE98F', c2: '#FFCC4A', c3: '#DFA120',
    soft: '#FFF9E4', bubble: ['#FFF0AE', '#FFD354', '#E8A622'],
    fx: 'chirp', faceY: 14, ex: 11, bx: 21, narrow: true
  },
  {
    n: 2, object: 'butterfly', c1: '#DBBDFF', c2: '#B58BF2', c3: '#8B5ED1',
    soft: '#F6F0FF', bubble: ['#E4CAFF', '#BC93F5', '#9164D9'],
    fx: 'flutter', faceY: 10, ex: 18, bx: 30, narrow: false
  },
  {
    n: 3, object: 'duck', c1: '#FFEA8A', c2: '#FFD04A', c3: '#E5A41F',
    soft: '#FFF8E2', bubble: ['#FFF1A8', '#FFD251', '#E9A722'],
    fx: 'quack', faceY: 8, ex: 18, bx: 30, narrow: false
  },
  {
    n: 4, object: 'balloon', c1: '#B3E2FF', c2: '#6EC0FF', c3: '#3D93E0',
    soft: '#EDF8FF', bubble: ['#C4E9FF', '#74C6FF', '#3F98E8'],
    fx: 'whoosh', faceY: 16, ex: 18, bx: 30, narrow: false
  },
  {
    n: 5, object: 'star', c1: '#FFE98D', c2: '#FFCB46', c3: '#E3A01D',
    soft: '#FFF8E3', bubble: ['#FFEEA8', '#FFD052', '#E8A622'],
    fx: 'sparkle', faceY: 10, ex: 18, bx: 30, narrow: false
  },
  {
    n: 6, object: 'fish', c1: '#A5EDE0', c2: '#5FD2BE', c3: '#32A998',
    soft: '#EAFBF7', bubble: ['#BAF2E7', '#69D8C4', '#36AE9C'],
    fx: 'splash', faceY: 14, ex: 18, bx: 30, narrow: false
  },
  {
    n: 7, object: 'flower', c1: '#FFC8E2', c2: '#FF96C6', c3: '#E36BA3',
    soft: '#FFF0F8', bubble: ['#FFD5EA', '#FFA2CF', '#E673AC'],
    fx: 'whoosh', faceY: 4, ex: 16, bx: 27, narrow: false
  },
  {
    n: 8, object: 'apple', c1: '#FFAEA1', c2: '#F46C61', c3: '#D44A46',
    soft: '#FFF0EE', bubble: ['#FFC0B6', '#F6786C', '#D84E4A'],
    fx: 'sparkle', faceY: 12, ex: 18, bx: 30, narrow: false
  },
  {
    n: 9, object: 'ladybug', c1: '#BCEBA9', c2: '#80D47A', c3: '#52A85A',
    soft: '#F0FBE9', bubble: ['#CCF2BC', '#8ADB84', '#56AE5E'],
    fx: 'flutter', faceY: 6, ex: 18, bx: 30, narrow: false
  }
];

window.NUMBER_I18N = {
  zh: {
    title: '数字动物乐园',
    zoo: '数字乐园',
    bubbles: '数字泡泡',
    hello: '你好呀！我们一起玩数字吧！',
    praise: ['praise1', 'praise2', 'praise3'],
    tapNumber: 'tap_number',
    tapBubble: 'tap_bubble',
    backHome: '回到数字动物乐园',
    leftHub: '返回宝宝乐园',
    soundOn: '打开声音',
    soundOff: '关闭声音',
    tapNumAria: n => `数字 ${NUMBER_DATA[n].zh}，点一点听发音`,
    tapBubbleAria: n => `数字泡泡 ${NUMBER_DATA[n].zh}，点一点`
  },
  en: {
    title: 'Number Zoo',
    zoo: 'Number Zoo',
    bubbles: 'Number Bubbles',
    hello: 'Hello! Let\'s play numbers!',
    praise: ['praise1', 'praise2', 'praise3'],
    tapNumber: 'tap_number',
    tapBubble: 'tap_bubble',
    backHome: 'Back to Number Zoo',
    leftHub: 'Back to Baby Hub',
    soundOn: 'Turn sound on',
    soundOff: 'Turn sound off',
    tapNumAria: n => `Number ${n}, tap to hear it`,
    tapBubbleAria: n => `Number bubble ${n}, tap to pop`
  }
};
