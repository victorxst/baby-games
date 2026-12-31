# -*- coding: utf-8 -*-
"""生成「汉字小乐园」所需的全部本地音频素材。

语音：edge-tts 在线 neural 音色生成后保存为本地 MP3，运行时完全离线。
  - zh-CN-XiaoxiaoNeural（标准普通话、亲切女声、语速稍慢）
  - 单字发音与场景短句文本直接从 js/hanzi-data.js 解析，保证与画面一致。
音效：numpy 合成柔和木琴 / 魔法闪烁 / 轻点等 WAV，音量克制、不刺耳。

运行：python tools/build_audio.py
"""
import asyncio
import os
import re
import wave

import edge_tts
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIO = os.path.join(ROOT, "assets", "audio")
VOICE = "zh-CN-XiaoxiaoNeural"

UI_PHRASES = {
    "welcome": "欢迎来到汉字小乐园，点一点，玩一玩吧",
    "great": "太棒啦！",
    "again": "再点一下，看看会发生什么",
    "garden": "我的小乐园",
    "scene_discovery": "认识新朋友",
    "scene_find": "找找小伙伴",
    "scene_magic": "汉字变魔法",
    "scene_play": "快乐大乐园",
    "tap": "点一点吧",
    "back": "回到乐园",
}


def load_characters():
    path = os.path.join(ROOT, "js", "hanzi-data.js")
    with open(path, encoding="utf-8") as f:
        text = f.read()
    rows = re.findall(r"c\('([^']+)',\s*'([^']+)',\s*'([^']+)',\s*'([^']+)',\s*'([^']+)'\)", text)
    if len(rows) != 100:
        raise RuntimeError(f"期望 100 个汉字，实际解析到 {len(rows)} 个")
    return rows


async def synth(text, out_path, rate="-12%", pitch="+2Hz"):
    if os.path.exists(out_path) and os.path.getsize(out_path) > 1000:
        return
    for attempt in range(4):
        try:
            comm = edge_tts.Communicate(text, VOICE, rate=rate, pitch=pitch)
            await comm.save(out_path)
            return
        except Exception as exc:
            if attempt == 3:
                raise
            print("retry", out_path, exc)
            await asyncio.sleep(1.0 + attempt)


async def main():
    for folder in ("characters", "sentences", "ui", "effects"):
        os.makedirs(os.path.join(AUDIO, folder), exist_ok=True)

    jobs = []
    for i, (word, sentence, *_rest) in enumerate(load_characters(), start=1):
        code = f"{i:03d}"
        jobs.append(synth(word, os.path.join(AUDIO, "characters", f"w{code}.mp3"), "-15%", "+2Hz"))
        jobs.append(synth(sentence, os.path.join(AUDIO, "sentences", f"s{code}.mp3"), "-10%", "+2Hz"))
    for key, text in UI_PHRASES.items():
        jobs.append(synth(text, os.path.join(AUDIO, "ui", f"{key}.mp3"), "-10%", "+2Hz"))

    total = len(jobs)
    for i in range(0, total, 6):
        await asyncio.gather(*jobs[i:i + 6])
        if (i + 6) % 30 == 0 or i + 6 >= total:
            print(f"speech {min(i + 6, total)}/{total}")
    make_effects()


SR = 22050


def envelope(n, attack=0.008, decay=4.0):
    t = np.arange(n, dtype=np.float64) / SR
    env = np.exp(-decay * t / max(n / SR, 0.01)) * np.minimum(1.0, t / attack)
    fade = min(160, n // 8)
    env[:fade] *= np.linspace(0, 1, fade)
    env[-fade:] *= np.linspace(1, 0, fade)
    return env


def tone(freq, dur, decay=4.5, amp=0.22, harmonic=0.16):
    n = int(SR * dur)
    t = np.arange(n, dtype=np.float64) / SR
    sig = np.sin(2 * np.pi * freq * t) + harmonic * np.sin(2 * np.pi * freq * 2 * t)
    return sig * envelope(n, decay=decay) * amp


def write_wav(path, samples, sr=SR):
    samples = np.clip(samples, -1.0, 1.0)
    pcm = (samples * 32767).astype("<i2")
    with wave.open(path, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())


def make_effects():
    out = os.path.join(AUDIO, "effects")

    # 柔和点击
    n = int(SR * 0.16)
    t = np.arange(n) / SR
    f = 430 + 540 * (1 - np.exp(-20 * t))
    pop = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-18 * t) * 0.22
    write_wav(os.path.join(out, "pop.wav"), pop)

    # 轻轻一碰（非目标物体的友好反馈，绝不刺耳）
    soft = np.zeros(int(SR * 0.36))
    s1 = tone(523.25, 0.22, decay=4.2, amp=0.15)
    s2 = tone(659.25, 0.18, decay=5.0, amp=0.08)
    soft[:len(s1)] += s1
    off = int(0.07 * SR)
    soft[off:off + len(s2)] += s2
    write_wav(os.path.join(out, "soft.wav"), soft)

    # 开心弹跳
    jump = np.zeros(int(SR * 0.42))
    for offset, freq in ((0.0, 523.25), (0.075, 659.25), (0.15, 783.99)):
        s = int(offset * SR)
        seg = tone(freq, 0.22, decay=4.0, amp=0.19, harmonic=0.14)
        jump[s:s + len(seg)] += seg
    write_wav(os.path.join(out, "jump.wav"), jump)

    # 星星闪烁 / 魔法
    sparkle = np.zeros(int(SR * 0.62))
    for offset, freq in ((0.0, 1046.5), (0.07, 1318.5), (0.14, 1568.0), (0.25, 2093.0)):
        s = int(offset * SR)
        seg = tone(freq, 0.26, decay=4.8, amp=0.11, harmonic=0.08)
        sparkle[s:s + len(seg)] += seg
    write_wav(os.path.join(out, "sparkle.wav"), sparkle)

    # 魔法出现（轻柔上行琶音 + 微光）
    magic = np.zeros(int(SR * 0.80))
    for offset, freq in ((0.0, 392.0), (0.08, 523.25), (0.16, 659.25), (0.24, 783.99), (0.34, 1046.5)):
        s = int(offset * SR)
        seg = tone(freq, 0.34, decay=3.6, amp=0.13, harmonic=0.12)
        magic[s:s + len(seg)] += seg
    write_wav(os.path.join(out, "magic.wav"), magic)

    # 切换滑音
    n = int(SR * 0.26)
    t = np.arange(n) / SR
    f = 340 + 230 * np.sin(np.pi * t / 0.26)
    slide = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / 0.26) * 0.13
    write_wav(os.path.join(out, "slide.wav"), slide)

    # 鼓励小和弦
    cheer = np.zeros(int(SR * 0.72))
    for offset, freq in ((0.0, 523.25), (0.06, 659.25), (0.12, 783.99), (0.20, 1046.5)):
        s = int(offset * SR)
        seg = tone(freq, 0.40, decay=3.2, amp=0.13, harmonic=0.15)
        cheer[s:s + len(seg)] += seg
    write_wav(os.path.join(out, "cheer.wav"), cheer)


if __name__ == "__main__":
    asyncio.run(main())
    print("all audio ready")
