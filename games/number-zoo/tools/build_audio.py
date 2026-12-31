# -*- coding: utf-8 -*-
"""生成「数字动物乐园」所需的全部本地音频素材。

语音：edge-tts 在线 neural 音色，生成后保存为本地 MP3，运行时完全离线。
  - 中文：zh-CN-XiaoxiaoNeural（标准普通话、亲切女声，语速稍慢）
  - 英文：en-GB-HollieNeural（标准英式英语、亲切女声，语速稍慢）
音效：numpy 合成柔和木琴 / 泡泡 / 小动物叫声 WAV，音量克制、不刺耳。

运行：python tools/build_audio.py
"""
import asyncio
import os
import wave

import edge_tts
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIO = os.path.join(ROOT, "assets", "audio")
VOICE_ZH = "zh-CN-XiaoxiaoNeural"
VOICE_EN = "en-GB-HollieNeural"

ZH_DIGITS = ["零", "一", "二", "三", "四", "五", "六", "七", "八", "九"]
EN_DIGITS = ["Zero", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine"]

ZH_PHRASES = {
    "p0": "空空的盘子，什么也没有",
    "p1": "一只小鸡蹦出来",
    "p2": "两只蝴蝶飞出来",
    "p3": "三只小鸭子！",
    "p4": "四个气球飘起来",
    "p5": "五颗星星闪闪发光",
    "p6": "六条小鱼游来游去",
    "p7": "七朵小花一起绽放",
    "p8": "八个苹果滚出来",
    "p9": "九只瓢虫排排坐",
    "hello": "你好呀！我们一起玩数字吧！",
    "praise1": "真棒！",
    "praise2": "太棒啦！",
    "praise3": "你好厉害！",
    "zoo": "数字乐园",
    "bubbles": "数字泡泡",
    "tap_number": "点一点数字吧",
    "tap_bubble": "点一点泡泡吧",
}

EN_PHRASES = {
    "p0": "An empty plate, nothing at all!",
    "p1": "One little chick!",
    "p2": "Two butterflies!",
    "p3": "Three little ducks!",
    "p4": "Four balloons!",
    "p5": "Five shining stars!",
    "p6": "Six little fish!",
    "p7": "Seven pretty flowers!",
    "p8": "Eight red apples!",
    "p9": "Nine ladybugs!",
    "hello": "Hello! Let's play numbers!",
    "praise1": "Well done!",
    "praise2": "Great job!",
    "praise3": "Yay!",
    "zoo": "Number Zoo",
    "bubbles": "Number Bubbles",
    "tap_number": "Tap a number!",
    "tap_bubble": "Tap a bubble!",
}


async def synth(text, out_path, voice, rate="-10%", pitch="+2Hz"):
    if os.path.exists(out_path) and os.path.getsize(out_path) > 1000:
        return
    for attempt in range(3):
        try:
            comm = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch)
            await comm.save(out_path)
            return
        except Exception as exc:
            if attempt == 2:
                raise
            print("retry", out_path, exc)
            await asyncio.sleep(1.2)


async def main():
    os.makedirs(os.path.join(AUDIO, "zh"), exist_ok=True)
    os.makedirs(os.path.join(AUDIO, "en"), exist_ok=True)
    os.makedirs(os.path.join(AUDIO, "effects"), exist_ok=True)

    jobs = []
    for i, text in enumerate(ZH_DIGITS):
        jobs.append(synth(text, os.path.join(AUDIO, "zh", f"d{i}.mp3"), VOICE_ZH, "-12%", "+2Hz"))
    for i, text in enumerate(EN_DIGITS):
        jobs.append(synth(text, os.path.join(AUDIO, "en", f"d{i}.mp3"), VOICE_EN, "-10%", "+2Hz"))
    for key, text in ZH_PHRASES.items():
        jobs.append(synth(text, os.path.join(AUDIO, "zh", f"{key}.mp3"), VOICE_ZH, "-10%", "+2Hz"))
    for key, text in EN_PHRASES.items():
        jobs.append(synth(text, os.path.join(AUDIO, "en", f"{key}.mp3"), VOICE_EN, "-8%", "+2Hz"))

    # 分批，避免触发服务限流
    for i in range(0, len(jobs), 6):
        await asyncio.gather(*jobs[i:i + 6])
        print(f"speech {min(i + 6, len(jobs))}/{len(jobs)}")
    make_effects()


SR = 22050


def envelope(n, attack=0.008, decay=4.0):
    t = np.arange(n, dtype=np.float64) / SR
    env = np.exp(-decay * t / max(n / SR, 0.01)) * np.minimum(1.0, t / attack)
    fade = min(160, n // 8)
    env[:fade] *= np.linspace(0, 1, fade)
    env[-fade:] *= np.linspace(1, 0, fade)
    return env


def tone(freq, dur, decay=4.5, amp=0.24, harmonic=0.18):
    n = int(SR * dur)
    t = np.arange(n, dtype=np.float64) / SR
    sig = (np.sin(2 * np.pi * freq * t) + harmonic * np.sin(2 * np.pi * freq * 2 * t))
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

    # 1) 柔和泡泡破裂 / 点击
    n = int(SR * 0.17)
    t = np.arange(n) / SR
    f = 400 + 560 * (1 - np.exp(-20 * t))
    pop = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-18 * t) * 0.24
    write_wav(os.path.join(out, "pop.wav"), pop)

    # 2) 数字弹跳（上行三音木琴）
    jump = np.zeros(int(SR * 0.44))
    for offset, freq in ((0.0, 523.25), (0.075, 659.25), (0.15, 783.99)):
        s = int(offset * SR)
        seg = tone(freq, 0.22, decay=4.0, amp=0.20, harmonic=0.14)
        jump[s:s + len(seg)] += seg
    write_wav(os.path.join(out, "jump.wav"), jump)

    # 3) 星星闪烁
    sparkle = np.zeros(int(SR * 0.58))
    for offset, freq in ((0.0, 1046.5), (0.07, 1318.5), (0.14, 1568.0), (0.23, 2093.0)):
        s = int(offset * SR)
        seg = tone(freq, 0.24, decay=5.0, amp=0.12, harmonic=0.08)
        sparkle[s:s + len(seg)] += seg
    write_wav(os.path.join(out, "sparkle.wav"), sparkle)

    # 4) 切换滑音
    n = int(SR * 0.28)
    t = np.arange(n) / SR
    f = 330 + 240 * np.sin(np.pi * t / 0.28)
    slide = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / 0.28) * 0.15
    write_wav(os.path.join(out, "slide.wav"), slide)

    # 5) 鼓励小和弦
    cheer = np.zeros(int(SR * 0.72))
    for offset, freq in ((0.0, 523.25), (0.06, 659.25), (0.12, 783.99), (0.20, 1046.5)):
        s = int(offset * SR)
        seg = tone(freq, 0.40, decay=3.2, amp=0.14, harmonic=0.16)
        cheer[s:s + len(seg)] += seg
    write_wav(os.path.join(out, "cheer.wav"), cheer)

    # 6) 小鸭嘎嘎（柔和双声）
    quack = np.zeros(int(SR * 0.46))
    for offset in (0.0, 0.21):
        n = int(SR * 0.17)
        t = np.arange(n) / SR
        f = 470 - 150 * (t / 0.17) + 25 * np.sin(2 * np.pi * 24 * t)
        phase = 2 * np.pi * np.cumsum(f) / SR
        sig = (np.sin(phase) + 0.35 * np.sin(2 * phase) + 0.15 * np.sin(3 * phase))
        sig *= envelope(n, attack=0.012, decay=3.0) * 0.13
        s = int(offset * SR)
        quack[s:s + n] += sig
    write_wav(os.path.join(out, "quack.wav"), quack)

    # 7) 小鸡叽叽（两声轻快上滑）
    chirp = np.zeros(int(SR * 0.34))
    for offset in (0.0, 0.15):
        n = int(SR * 0.11)
        t = np.arange(n) / SR
        f = 1650 + 850 * np.sin(np.pi * t / 0.11)
        sig = np.sin(2 * np.pi * np.cumsum(f) / SR) * envelope(n, attack=0.006, decay=3.2) * 0.11
        s = int(offset * SR)
        chirp[s:s + n] += sig
    write_wav(os.path.join(out, "chirp.wav"), chirp)

    # 8) 蝴蝶 / 瓢虫轻柔振翅
    n = int(SR * 0.36)
    t = np.arange(n) / SR
    f = 620 + 90 * np.sin(2 * np.pi * 14 * t)
    am = 0.55 + 0.45 * np.sin(2 * np.pi * 16 * t)
    flutter = np.sin(2 * np.pi * np.cumsum(f) / SR) * am * envelope(n, decay=2.0) * 0.08
    write_wav(os.path.join(out, "flutter.wav"), flutter)

    # 9) 小鱼吐泡泡水声
    rng = np.random.default_rng(7)
    n = int(SR * 0.34)
    t = np.arange(n) / SR
    noise = rng.normal(0, 1, n)
    # 简单平滑，得到柔和的水流质感
    kernel = np.ones(24) / 24
    soft = np.convolve(noise, kernel, mode="same") * envelope(n, attack=0.02, decay=2.8) * 0.22
    bubbly = np.sin(2 * np.pi * np.cumsum(380 + 420 * t / 0.34) / SR) * envelope(n, decay=4.0) * 0.07
    write_wav(os.path.join(out, "splash.wav"), soft + bubbly)

    # 10) 气球 / 星星轻轻上飘
    n = int(SR * 0.32)
    t = np.arange(n) / SR
    f = 320 + 480 * (t / 0.32) ** 1.2
    whoosh = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / 0.32) * 0.12
    write_wav(os.path.join(out, "whoosh.wav"), whoosh)


if __name__ == "__main__":
    asyncio.run(main())
    print("all audio ready")
