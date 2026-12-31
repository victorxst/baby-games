/* =====================================================================
   字母消消乐 · 26 个字母的固定配色与专属动画主题
   - A~E 使用方案指定颜色，其余字母从柔和色板中固定分配
   - 同一字母在同一局中颜色始终一致；颜色只作辅助，识别靠大字母本身
   - animation 字段与 css/animations.css 中的 .fx-anim-X 一一对应
   ===================================================================== */
window.POP_DATA = (function () {
  const RAW = [
    ['A', '蝴蝶飞舞', '#FFD9E8', '#FF9AC0', '#9C3E66'],
    ['B', '气球升空', '#D9EEFF', '#7CC6FF', '#2B6CA0'],
    ['C', '小鸡出壳', '#DCF6E2', '#7CDD9E', '#2D7D4A'],
    ['D', '恐龙蹦跳', '#E9E0FF', '#B69BFF', '#5B44A0'],
    ['E', '彩虹出现', '#FFF3C6', '#FFD35C', '#9A6B17'],
    ['F', '火箭发射', '#FFE2D4', '#FFA77E', '#A0502E'],
    ['G', '青蛙跳跃', '#DFF7F2', '#74D9C6', '#277A6B'],
    ['H', '爱心跳动', '#FFE1E7', '#FF94A8', '#A23E56'],
    ['I', '冰淇淋',   '#E4EEFF', '#92B9FF', '#3E60A8'],
    ['J', '水母漂浮', '#F0E2FF', '#C79BFF', '#6845A0'],
    ['K', '袋鼠跳跃', '#FFF0D6', '#FFC46B', '#9A5E1B'],
    ['L', '瓢虫飞行', '#FFE4D6', '#FF9E7A', '#A34B2B'],
    ['M', '月亮眨眼', '#E7F4FF', '#88C8FF', '#35699E'],
    ['N', '小鱼游泳', '#E3F7E8', '#82D99A', '#2E7A45'],
    ['O', '章鱼挥手', '#FFEBD9', '#FFB877', '#9A571F'],
    ['P', '企鹅走路', '#E6E8FF', '#A0A8FF', '#454DA8'],
    ['Q', '小鸭游泳', '#E4F6FF', '#7FD4FF', '#2A6E94'],
    ['R', '兔子蹦跳', '#FCE6F2', '#F29BCD', '#963C72'],
    ['S', '星星旋转', '#FFF5CC', '#FFD95E', '#966B15'],
    ['T', '小火车',   '#E0F5F2', '#73D8CC', '#27766B'],
    ['U', '雨伞打开', '#EFE6FF', '#B99BFF', '#5C43A0'],
    ['V', '风筝飞翔', '#FFE8DF', '#FFA88A', '#A1492B'],
    ['W', '鲸鱼喷水', '#E2F0FF', '#8CC6FF', '#2F66A6'],
    ['X', '木琴演奏', '#F5E9FF', '#CFA8FF', '#7046A6'],
    ['Y', '小鸭摇摆', '#ECF8DE', '#AEE07A', '#4D7D24'],
    ['Z', '斑马奔跑', '#FFE6E6', '#FF9999', '#A33E3E']
  ];

  const LETTERS = RAW.map(([upper, theme, bg, accent, ink]) => ({
    upper,
    theme,
    bg,
    accent,
    ink,
    animation: 'fx-anim-' + upper,
    svg: 'assets/animations/' + upper + '.svg',
    audio: 'assets/audio/letters/' + upper + '.mp3'
  }));

  const BY_LETTER = Object.create(null);
  LETTERS.forEach(item => { BY_LETTER[item.upper] = item; });

  return { LETTERS, BY_LETTER };
})();
