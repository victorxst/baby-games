# -*- coding: utf-8 -*-
"""生成 ABC 快乐乐园所需的全部本地音频素材。

语音：Microsoft Edge 在线 neural 英式英语音色 en-GB-HollieNeural（Friendly, Positive），
      生成后保存为本地 MP3，游戏运行时完全离线播放，不依赖网络。
音效：使用 numpy 合成柔和的木琴 / 泡泡音，保存为本地 WAV。

运行：python tools/build_audio.py
"""
import asyncio
import math
import os
import struct
import wave

import edge_tts
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIO = os.path.join(ROOT, "assets", "audio")
VOICE = "en-GB-HollieNeural"

LETTERS = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
WORDS = [
    ("A", "apple", "Apple"),
    ("B", "ball", "Ball"),
    ("C", "cat", "Cat"),
    ("D", "dog", "Dog"),
    ("E", "elephant", "Elephant"),
    ("F", "fish", "Fish"),
    ("G", "giraffe", "Giraffe"),
    ("H", "house", "House"),
    ("I", "icecream", "Ice cream"),
    ("J", "juice", "Juice"),
    ("K", "kite", "Kite"),
    ("L", "lion", "Lion"),
    ("M", "monkey", "Monkey"),
    ("N", "nose", "Nose"),
    ("O", "orange", "Orange"),
    ("P", "panda", "Panda"),
    ("Q", "queen", "Queen"),
    ("R", "rabbit", "Rabbit"),
    ("S", "sun", "Sun"),
    ("T", "tiger", "Tiger"),
    ("U", "umbrella", "Umbrella"),
    ("V", "violin", "Violin"),
    ("W", "watermelon", "Watermelon"),
    ("X", "xylophone", "Xylophone"),
    ("Y", "yo-yo", "Yo-yo"),
    ("Z", "zebra", "Zebra"),
]
PRAISE = [
    ("well_done", "Well done!"),
    ("great_job", "Great job!"),
    ("yay", "Yay!"),
    ("super", "Super!"),
]


async def synth(text, out_path, rate="-8%", pitch="+0Hz"):
    if os.path.exists(out_path) and os.path.getsize(out_path) > 1000:
        return
    for attempt in range(3):
        try:
            comm = edge_tts.Communicate(text, VOICE, rate=rate, pitch=pitch)
            await comm.save(out_path)
            return
        except Exception as exc:
            if attempt == 2:
                raise
            print("retry", out_path, exc)
            await asyncio.sleep(1.0)


async def main():
    for sub in ("letters", "words", "effects", "praise"):
        os.makedirs(os.path.join(AUDIO, sub), exist_ok=True)

    jobs = []
    for letter in LETTERS:
        jobs.append(synth(letter, os.path.join(AUDIO, "letters", f"{letter}.mp3"), rate="-6%", pitch="+2Hz"))
    for _, key, spoken in WORDS:
        jobs.append(synth(spoken, os.path.join(AUDIO, "words", f"{key}.mp3"), rate="-10%", pitch="+2Hz"))
    for key, spoken in PRAISE:
        jobs.append(synth(spoken, os.path.join(AUDIO, "praise", f"{key}.mp3"), rate="-4%", pitch="+4Hz"))

    # 分批处理，避免触发服务限流
    for i in range(0, len(jobs), 6):
        await asyncio.gather(*jobs[i:i + 6])
        print(f"speech {min(i + 6, len(jobs))}/{len(jobs)}")
    make_effects()


def tone(freq, dur, sr=22050, decay=5.0, amp=0.28, harmonic=0.22):
    n = int(sr * dur)
    t = np.arange(n, dtype=np.float64) / sr
    env = np.exp(-decay * t / dur) * np.minimum(1.0, t / 0.008)
    sig = (np.sin(2 * np.pi * freq * t) + harmonic * np.sin(2 * np.pi * freq * 2 * t)) * env * amp
    # 柔和起止，避免爆音
    fade = min(160, n // 8)
    sig[:fade] *= np.linspace(0, 1, fade)
    sig[-fade:] *= np.linspace(1, 0, fade)
    return sig


def write_wav(path, samples, sr=22050):
    samples = np.clip(samples, -1.0, 1.0)
    pcm = (samples * 32767).astype("<i2")
    with wave.open(path, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())


def make_effects():
    out = os.path.join(AUDIO, "effects")
    sr = 22050

    # 轻柔泡泡点击音
    n = int(sr * 0.16)
    t = np.arange(n) / sr
    f = 420 + 520 * (1 - np.exp(-18 * t))
    pop = np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-16 * t) * 0.26
    write_wav(os.path.join(out, "pop.wav"), pop, sr)

    # 跳跃音（上行三音木琴）
    jump = np.zeros(int(sr * 0.42))
    for offset, freq in ((0.0, 523.25), (0.075, 659.25), (0.15, 783.99)):
        s = int(offset * sr)
        seg = tone(freq, 0.20, sr, decay=4.2, amp=0.22, harmonic=0.15)
        jump[s:s + len(seg)] += seg
    write_wav(os.path.join(out, "jump.wav"), jump, sr)

    # 星星闪烁音
    sparkle = np.zeros(int(sr * 0.60))
    for offset, freq in ((0.0, 1046.5), (0.07, 1318.5), (0.14, 1568.0), (0.23, 2093.0)):
        s = int(offset * sr)
        seg = tone(freq, 0.24, sr, decay=5.0, amp=0.14, harmonic=0.08)
        sparkle[s:s + len(seg)] += seg
    write_wav(os.path.join(out, "sparkle.wav"), sparkle, sr)

    # 切换滑音
    n = int(sr * 0.26)
    t = np.arange(n) / sr
    f = 330 + 240 * np.sin(np.pi * t / 0.26)
    slide = np.sin(2 * np.pi * np.cumsum(f) / sr) * np.sin(np.pi * t / 0.26) * 0.16
    write_wav(os.path.join(out, "slide.wav"), slide, sr)

    # 欢呼小和弦
    cheer = np.zeros(int(sr * 0.75))
    for offset, freq in ((0.0, 523.25), (0.06, 659.25), (0.12, 783.99), (0.20, 1046.5)):
        s = int(offset * sr)
        seg = tone(freq, 0.42, sr, decay=3.2, amp=0.16, harmonic=0.18)
        cheer[s:s + len(seg)] += seg
    write_wav(os.path.join(out, "cheer.wav"), cheer, sr)


if __name__ == "__main__":
    asyncio.run(main())
    print("all audio ready")
