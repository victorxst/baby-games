# ABC 快乐乐园 · My Little ABC World

面向 2～3 岁宝宝的英式英语字母启蒙互动玩具。只有两个页面：**游戏首页**和**字母互动页**，没有答题、计分、登录或广告。

## 本地运行

- **最简单**：直接双击 `games/abc/index.html`，用 Chrome / Edge / Safari 打开即可；所有素材均在本地，无需联网。
- **本地服务**（推荐在 iPad 上通过局域网访问）：

```bash
cd D:/WorkBuddy/html小游戏
python -m http.server 8000
```

然后在平板浏览器打开 `http://<电脑局域网IP>:8000/games/abc/index.html`（或先打开首页 `http://<IP>:8000/index.html` 点击「ABC 字母」卡片）。

## 目录结构

```
games/abc/
├── index.html                  # 两个页面：首页 + 字母互动页
├── css/
│   ├── style.css               # 布局、视觉与平板横屏适配
│   └── animations.css          # 弹跳、浮动、跳跃、转圈、滑动、眨眼、挥手、星星
├── js/
│   ├── alphabet-data.js        # 26 个字母的大小写、单词、配色与表情位置
│   ├── audio.js                # 本地音频播放、防重叠、静音、缺失回退
│   ├── animation.js            # 字母角色 SVG 生成与动画控制
│   └── app.js                  # 主流程、交互与 localStorage 进度
├── assets/
│   ├── images/objects/         # 26 个独立手绘卡通物品 SVG
│   └── audio/
│       ├── letters/            # A.mp3 ~ Z.mp3（26 个英式英语字母名称）
│       ├── words/              # 26 个英式英语单词发音
│       ├── praise/             # 4 句简短英式鼓励语
│       └── effects/            # 5 个柔和合成音效 WAV
└── tools/
    ├── build_audio.py          # 重新生成全部音频（需 edge-tts + numpy）
    └── build_art.py            # 重新生成 26 个物品 SVG
```

## 音频说明

- 全部语音使用 `en-GB-HollieNeural`（标准英式英语、亲切女声）预先生成并保存为本地 MP3，共 26 个字母名 + 26 个单词 + 4 句鼓励语。
- 音效为本地合成的柔和木琴/泡泡音 WAV，不是静音占位文件。
- 连续点击时会先停止上一段语音再播放新语音，避免声音严重重叠。
- 若某个 MP3 文件缺失，会在浏览器控制台明确输出 `[ABC 音频缺失] <路径>` 并临时回退到 `en-GB` 语音合成，不会假装已实现。
- `Z` 按英式英语读作 "zed"。

## 进度与适配

- 使用 `localStorage` 记住上次学习到的字母与声音开关状态；首次进入从 A 开始。
- 以 iPad 横屏 1024×768（4:3）为基准，兼容 1280×800、1366×1024 及 Android 平板横屏；竖屏也不会出现滚动条。
- 所有触摸按钮尺寸约 84～118px，不依赖悬停与拖拽。
