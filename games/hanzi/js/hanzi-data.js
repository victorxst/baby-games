/* =====================================================================
   汉字小乐园 · 全部 20 个主题 / 100 个汉字配置（数据驱动）
   ---------------------------------------------------------------------
   每个汉字字段：
     w       汉字
     sentence 场景短句（本地普通话语音 + 画面轻提示）
     art     对应手绘 SVG 名称（assets/images/objects/<art>.svg）
     anim    点击后的专属动画名（对应 css/animations.css）
     color   该字的主色（用于汉字光晕、气泡等）
     audio   单字发音文件 id（assets/audio/characters/w001.mp3）
     sentAudio 场景短句文件 id（assets/audio/sentences/s001.mp3）
     id      1~100 全局序号

   新增/修改汉字只需编辑本文件，再运行 tools/build_audio.py 与
   tools/build_art.py 补齐对应素材，无需改动游戏逻辑。
   ===================================================================== */
window.HANZI_DATA = (function () {
  let seq = 0;
  const c = (w, sentence, art, anim, color) => {
    seq += 1;
    const id = String(seq).padStart(3, '0');
    return {
      id: seq,
      w,
      sentence,
      art,
      anim,
      color,
      audio: 'w' + id,
      sentAudio: 's' + id,
      image: 'assets/images/objects/' + art + '.svg'
    };
  };

  const stages = [
    {
      id: 1, title: '太阳出来啦', theme: 'sky', accent: '#FF9A4D',
      bg: ['#DFF4FF', '#FFF7DC'], ground: '#B8E99B',
      decor: ['sun', 'moon', 'cloud'],
      chars: [
        c('日', '太阳出来啦', 'sun', 'shine', '#FFC93C'),
        c('月', '月亮出来啦', 'moon', 'glow', '#FFD972'),
        c('天', '蓝蓝的天空', 'sky', 'sway', '#69C4FF'),
        c('云', '白云飘呀飘', 'cloud', 'drift', '#8CD6FF'),
        c('雨', '下雨啦', 'rain', 'fall', '#62B8F5')
      ]
    },
    {
      id: 2, title: '我的身体', theme: 'body', accent: '#FF8A9B',
      bg: ['#FFF1F0', '#FFF9E8'], ground: '#FFD8C4',
      decor: ['person', 'hand', 'eye'],
      chars: [
        c('人', '可爱的小朋友', 'person', 'wave', '#FF9C8A'),
        c('口', '张开小嘴巴', 'mouth', 'pop', '#FF7F88'),
        c('手', '挥挥小手', 'hand', 'wave', '#FFC08A'),
        c('足', '跺跺小脚丫', 'foot', 'hop', '#FFB27A'),
        c('目', '眨眨小眼睛', 'eye', 'wink', '#79C7F5')
      ]
    },
    {
      id: 3, title: '自然真奇妙', theme: 'nature', accent: '#62C08A',
      bg: ['#E4F7FF', '#E9FAE4'], ground: '#9BD986',
      decor: ['mountain', 'water', 'fire'],
      chars: [
        c('山', '高高的大山', 'mountain', 'rise', '#86BFA2'),
        c('水', '小河哗啦啦', 'water', 'sway', '#6BC8F7'),
        c('火', '小火苗跳呀跳', 'fire', 'wiggle', '#FF8B50'),
        c('木', '大树摇一摇', 'wood', 'sway', '#A67952'),
        c('石', '圆圆的小石头', 'stone', 'hop', '#A9B6C6')
      ]
    },
    {
      id: 4, title: '花园真漂亮', theme: 'garden', accent: '#F58BB6',
      bg: ['#FFF0F7', '#EEFBE8'], ground: '#A8E58E',
      decor: ['flower', 'grass', 'tree'],
      chars: [
        c('花', '花儿开啦', 'flower', 'bloom', '#FF8AB6'),
        c('草', '小草长高啦', 'grass', 'sway', '#6CC881'),
        c('树', '大树真茂盛', 'tree', 'sway', '#58BA7B'),
        c('叶', '叶子飘下来', 'leaf', 'flutter', '#8BD36A'),
        c('果', '果子熟啦', 'fruit', 'pop', '#FF9A6B')
      ]
    },
    {
      id: 5, title: '可爱的小动物', theme: 'pets', accent: '#FFA96B',
      bg: ['#FFF6E4', '#E9F9FF'], ground: '#AEE39A',
      decor: ['cat', 'dog', 'bird'],
      chars: [
        c('猫', '小猫喵喵叫', 'cat', 'wag', '#FFBA7A'),
        c('狗', '小狗汪汪叫', 'dog', 'hop', '#D9A46B'),
        c('鸟', '小鸟飞起来', 'bird', 'flutter', '#73C7F5'),
        c('鱼', '小鱼游呀游', 'fish', 'swim', '#FF9D7A'),
        c('虫', '小虫爬呀爬', 'bug', 'wiggle', '#9CD96F')
      ]
    },
    {
      id: 6, title: '动物乐园', theme: 'farm', accent: '#EAAB59',
      bg: ['#FFF7E2', '#E8F8E6'], ground: '#A9E18B',
      decor: ['cow', 'horse', 'sheep'],
      chars: [
        c('牛', '奶牛哞哞叫', 'cow', 'nod', '#8FA5BF'),
        c('马', '小马跑起来', 'horse', 'hop', '#C78A59'),
        c('羊', '小羊咩咩叫', 'sheep', 'hop', '#FFF0D8'),
        c('鸡', '小鸡叽叽叫', 'chick', 'hop', '#FFD15C'),
        c('鸭', '小鸭嘎嘎叫', 'duck', 'hop', '#FFC15A')
      ]
    },
    {
      id: 7, title: '认识颜色', theme: 'colors', accent: '#FF7B7B',
      bg: ['#FFF0F3', '#EAF4FF'], ground: '#FFDCE6',
      decor: ['redapple', 'banana', 'blueballoon'],
      chars: [
        c('红', '红红的大苹果', 'redapple', 'pop', '#FF6B6B'),
        c('黄', '黄黄的香蕉', 'banana', 'sway', '#FFD047'),
        c('蓝', '蓝色气球飞起来', 'blueballoon', 'rise', '#5FB8FF'),
        c('白', '白白的云朵', 'whitecloud', 'drift', '#A6D8FA'),
        c('黑', '黑黑的小猫咪', 'blackcat', 'wag', '#5E627A')
      ]
    },
    {
      id: 8, title: '数字宝宝', theme: 'count1', accent: '#5EB4FF',
      bg: ['#E8F6FF', '#FFF7E6'], ground: '#B9E7A2',
      decor: ['oneapple', 'twoducks', 'fivestars'],
      chars: [
        c('一', '一个苹果', 'oneapple', 'pop', '#FF7B6B'),
        c('二', '两只小鸭', 'twoducks', 'hop', '#FFC65A'),
        c('三', '三朵小花', 'threeflowers', 'bloom', '#F58BB6'),
        c('四', '四只小兔', 'fourbunnies', 'hop', '#FFA8C0'),
        c('五', '五颗星星', 'fivestars', 'shine', '#FFD35C')
      ]
    },
    {
      id: 9, title: '数字继续玩', theme: 'count2', accent: '#B38BFF',
      bg: ['#F1ECFF', '#EAF8FF'], ground: '#C9E9BD',
      decor: ['sixfish', 'sevenballoons', 'ninecandies'],
      chars: [
        c('六', '六条小鱼', 'sixfish', 'swim', '#FF9C7A'),
        c('七', '七个气球', 'sevenballoons', 'rise', '#6EC2FF'),
        c('八', '八朵白云', 'eightclouds', 'drift', '#9DD8FF'),
        c('九', '九颗糖果', 'ninecandies', 'pop', '#FF8FB8'),
        c('十', '十个小圆点', 'tendots', 'shine', '#FFCF5C')
      ]
    },
    {
      id: 10, title: '吃饭啦', theme: 'food', accent: '#F59A62',
      bg: ['#FFF4E4', '#FFF9EE'], ground: '#FFE0C2',
      decor: ['ricegrain', 'ricebowl', 'noodles'],
      chars: [
        c('米', '白白的米粒', 'ricegrain', 'pop', '#F5EAD2'),
        c('饭', '香喷喷的米饭', 'ricebowl', 'sway', '#FFB27A'),
        c('面', '面条长长哒', 'noodles', 'sway', '#FFD078'),
        c('肉', '香香的肉块', 'meat', 'pop', '#E9866B'),
        c('蛋', '圆圆的鸡蛋', 'egg', 'wiggle', '#F6C87E')
      ]
    },
    {
      id: 11, title: '好吃的水果', theme: 'fruits', accent: '#FF8A6B',
      bg: ['#FFF0E8', '#F1FBE8'], ground: '#B9E69B',
      decor: ['apple', 'peach', 'watermelon'],
      chars: [
        c('苹', '红红的大苹果', 'apple', 'pop', '#FF6F68'),
        c('桃', '甜甜的大桃子', 'peach', 'pop', '#FF9EB5'),
        c('梨', '黄黄的大梨子', 'pear', 'sway', '#F7D45B'),
        c('瓜', '甜甜的西瓜', 'watermelon', 'pop', '#63C77A'),
        c('枣', '红红的小枣子', 'jujube', 'pop', '#D65B5B')
      ]
    },
    {
      id: 12, title: '我的家', theme: 'home', accent: '#F29A6D',
      bg: ['#FFF4E6', '#E9F6FF'], ground: '#B3E29A',
      decor: ['house', 'car', 'lamp'],
      chars: [
        c('家', '温馨的小房子', 'house', 'pop', '#FF9A76'),
        c('门', '大门打开啦', 'door', 'pop', '#C98A5B'),
        c('车', '小汽车嘀嘀嘀', 'car', 'hop', '#62B6F5'),
        c('灯', '灯亮起来啦', 'lamp', 'shine', '#FFD35C'),
        c('床', '软软的小床', 'bed', 'sway', '#9EC9F7')
      ]
    },
    {
      id: 13, title: '生活用品', theme: 'things', accent: '#78AEF7',
      bg: ['#ECF5FF', '#FFF8EA'], ground: '#C8E6B4',
      decor: ['book', 'pen', 'cup'],
      chars: [
        c('书', '打开小绘本', 'book', 'pop', '#FF9E7A'),
        c('纸', '白白的纸', 'paper', 'flutter', '#A7D8FA'),
        c('笔', '彩色画笔画一画', 'pen', 'wiggle', '#FF8CB8'),
        c('杯', '用水杯喝水', 'cup', 'pop', '#7BC7F5'),
        c('包', '背起小书包', 'bag', 'hop', '#FFC066')
      ]
    },
    {
      id: 14, title: '穿衣服', theme: 'clothes', accent: '#B58CF5',
      bg: ['#F5EEFF', '#FFF5EC'], ground: '#D5E8BF',
      decor: ['shirt', 'hat', 'shoe'],
      chars: [
        c('衣', '穿上小衣服', 'shirt', 'sway', '#FF9F8A'),
        c('帽', '戴上小帽子', 'hat', 'hop', '#FFD15C'),
        c('鞋', '穿上小鞋子', 'shoe', 'hop', '#7CBDF7'),
        c('袜', '穿上小袜子', 'sock', 'wiggle', '#FFA9C4'),
        c('裤', '穿上小裤子', 'pants', 'sway', '#89B8F2')
      ]
    },
    {
      id: 15, title: '动作真有趣', theme: 'actions', accent: '#7EC98A',
      bg: ['#EAF9EC', '#FFF8E4'], ground: '#A6E28F',
      decor: ['walking', 'jumping', 'standing'],
      chars: [
        c('走', '小朋友走一走', 'walking', 'hop', '#FF9E85'),
        c('跑', '小兔子跑起来', 'running', 'hop', '#FFB2C8'),
        c('跳', '小青蛙跳一跳', 'jumping', 'hop', '#78D08C'),
        c('坐', '坐在小椅子上', 'sitting', 'nod', '#96C4F7'),
        c('站', '站起来啦', 'standing', 'rise', '#FFC878')
      ]
    },
    {
      id: 16, title: '开心的一天', theme: 'moods', accent: '#FFAD78',
      bg: ['#FFF3E6', '#F0F9FF'], ground: '#C6E8AD',
      decor: ['smileface', 'sleeping', 'eating'],
      chars: [
        c('笑', '哈哈笑起来', 'smileface', 'pop', '#FFD15C'),
        c('哭', '哇哇哭一哭', 'cryface', 'wiggle', '#8FC9F7'),
        c('吃', '啊呜吃一口', 'eating', 'nod', '#FF9B7B'),
        c('喝', '咕咚喝口水', 'drinking', 'nod', '#77C9F5'),
        c('睡', '小熊睡觉啦', 'sleeping', 'sway', '#C4A5E8')
      ]
    },
    {
      id: 17, title: '大小多少', theme: 'size', accent: '#FF9C6E',
      bg: ['#FFF4E8', '#EAF6FF'], ground: '#BCE7A4',
      decor: ['bigballoon', 'manycandies', 'longtail'],
      chars: [
        c('大', '大大的气球', 'bigballoon', 'rise', '#FF8B8B'),
        c('小', '小小的气球', 'smallballoon', 'rise', '#8AC9FF'),
        c('多', '好多糖果呀', 'manycandies', 'pop', '#FF98C0'),
        c('少', '只有一颗糖', 'onecandy', 'pop', '#FFD06A'),
        c('长', '长长的尾巴', 'longtail', 'wag', '#C99A6A')
      ]
    },
    {
      id: 18, title: '位置和方向', theme: 'direction', accent: '#6FC3E8',
      bg: ['#E9F8FF', '#FFF8E8'], ground: '#B2E59A',
      decor: ['birdup', 'fishdown', 'bearmiddle'],
      chars: [
        c('上', '小鸟在上面', 'birdup', 'flutter', '#73C5F7'),
        c('下', '小鱼在下面', 'fishdown', 'swim', '#FFA07A'),
        c('左', '小兔在左边', 'rabbitleft', 'hop', '#FFAEC5'),
        c('右', '小兔在右边', 'rabbitright', 'hop', '#FFC48A'),
        c('中', '小熊在中间', 'bearmiddle', 'nod', '#D0A373')
      ]
    },
    {
      id: 19, title: '亲近的人', theme: 'family', accent: '#F58FA8',
      bg: ['#FFF0F4', '#FFF9E8'], ground: '#C6E8B0',
      decor: ['dad', 'mom', 'friend'],
      chars: [
        c('爸', '爸爸抱抱', 'dad', 'wave', '#6FAEEA'),
        c('妈', '妈妈亲亲', 'mom', 'wave', '#F58FB4'),
        c('爷', '爷爷笑眯眯', 'grandpa', 'nod', '#A9B8C9'),
        c('奶', '奶奶笑眯眯', 'grandma', 'nod', '#C9A5D8'),
        c('友', '好朋友握手', 'friend', 'wave', '#7ED09A')
      ]
    },
    {
      id: 20, title: '快乐大集合', theme: 'happy', accent: '#FF8EA8',
      bg: ['#FFF0F6', '#EAF7FF'], ground: '#B8E79F',
      decor: ['happyheart', 'lovehug', 'toy'],
      chars: [
        c('好', '好开心呀', 'happyheart', 'pop', '#FF8BA8'),
        c('爱', '爱的抱抱', 'lovehug', 'pop', '#FF7595'),
        c('玩', '一起玩玩具', 'toy', 'hop', '#FFC25C'),
        c('来', '小兔子跑过来', 'comebunny', 'hop', '#FFB3C8'),
        c('去', '小兔子走出去', 'gobunny', 'hop', '#9CC9F7')
      ]
    }
  ];

  const allChars = stages.flatMap(s => s.chars);
  const byId = new Map(allChars.map(ch => [ch.id, ch]));

  return {
    stages,
    allChars,
    getChar: id => byId.get(Number(id)) || null,
    getStage: id => stages.find(s => s.id === Number(id)) || stages[0],
    scenes: [
      { key: 'discovery', title: '认识新朋友' },
      { key: 'find',      title: '找找小伙伴' },
      { key: 'magic',     title: '汉字变魔法' },
      { key: 'play',      title: '快乐大乐园' }
    ]
  };
})();
