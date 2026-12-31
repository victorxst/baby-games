# -*- coding: utf-8 -*-
"""生成「字母消消乐」所需的全部本地音频素材。

字母发音：en-GB-HollieNeural（标准英式英语、亲切女声，语速稍慢），
          已预先生成并保存在 assets/audio/letters/A.mp3 ~ Z.mp3，运行时完全离线。
音效：numpy 合成柔和木琴 / 泡泡音，保存为本地 WAV。

运行：python tools/build_audio.py
（如需重新合成英式语音，加参数 --speech，需联网且安装 edge-tts）
"""
import asyncio
import os
import shutil
import sys
import wave

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIO = os.path.join(ROOT, "assets", "audio")
VOICE = "en-GB-HollieNeural"
LETTERS = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
SR = 22050


def tone(freq, dur, sr=SR, decay=5.0, amp=0.26, harmonic=0.18):
    n = int(sr * dur)
    t = np.arange(n, dtype=np.float64) / sr
    env = np.exp(-decay * t / dur) * np.minimum(1.0, t / 0.008)
    sig = (np.sin(2 * np.pi * freq * t) + harmonic * np.sin(2 * np.pi * freq * 2 * t)) * env * amp
    fade = min(160, n // 8)
    sig[:fade] *= np.linspace(0, 1, fade)
    sig[-fade:] *= np.linspace(1, 0, fade)
    return sig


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
    os.makedirs(out, exist_ok=True)

    # 轻柔泡泡点击音（按钮 / 进入）
    n = int(SR * 0.16)
    t = np.arange(n) / SR
    f = 430 + 520 * (1 - np.exp(-18 * t))
    pop = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-16 * t) * 0.24
    write_wav(os.path.join(out, "pop.wav"), pop)

    # 配对失败：温柔的双音弹动，绝无刺耳警告感
    gentle = np.zeros(int(SR * 0.42))
    for offset, freq in ((0.0, 392.0), (0.11, 349.23)):
        s = int(offset * SR)
        seg = tone(freq, 0.24, decay=4.6, amp=0.15, harmonic=0.08)
        gentle[s:s + len(seg)] += seg
    write_wav(os.path.join(out, "gentle.wav"), gentle)

    # 配对成功：轻快上行木琴三音
    match = np.zeros(int(SR * 0.58))
    for offset, freq in ((0.0, 523.25), (0.075, 659.25), (0.155, 880.0)):
        s = int(offset * SR)
        seg = tone(freq, 0.28, decay=4.2, amp=0.18, harmonic=0.16)
        match[s:s + len(seg)] += seg
    write_wav(os.path.join(out, "match.wav"), match)

    # 全部完成：欢快庆祝小旋律
    victory = np.zeros(int(SR * 1.75))
    melody = (
        (0.00, 523.25, 0.24), (0.14, 659.25, 0.24), (0.28, 783.99, 0.28),
        (0.46, 1046.50, 0.42), (0.74, 880.00, 0.24), (0.90, 1046.50, 0.28),
        (1.12, 1318.51, 0.50),
    )
    for offset, freq, dur in melody:
        s = int(offset * SR)
        seg = tone(freq, dur, decay=3.4, amp=0.15, harmonic=0.22)
        victory[s:s + len(seg)] += seg
    # 柔和收尾和弦
    for freq in (523.25, 659.25, 783.99):
        s = int(1.18 * SR)
        seg = tone(freq, 0.52, decay=3.0, amp=0.055, harmonic=0.1)
        victory[s:s + len(seg)] += seg
    write_wav(os.path.join(out, "victory.wav"), victory)


async def synth(text, out_path, rate="-6%", pitch="+2Hz"):
    import edge_tts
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


async def ensure_speech():
    letters_dir = os.path.join(AUDIO, "letters")
    praise_dir = os.path.join(AUDIO, "praise")
    os.makedirs(letters_dir, exist_ok=True)
    os.makedirs(praise_dir, exist_ok=True)
    neighbor = os.path.join(os.path.dirname(ROOT), "abc", "assets", "audio")

    for letter in LETTERS:
        out = os.path.join(letters_dir, letter + ".mp3")
        if os.path.exists(out) and os.path.getsize(out) > 1000:
            continue
        src = os.path.join(neighbor, "letters", letter + ".mp3")
        if os.path.exists(src):
            shutil.copyfile(src, out)
        elif "--speech" in sys.argv:
            await synth(letter, out)
        else:
            print("[warn] missing", out)

    well_done = os.path.join(praise_dir, "well_done.mp3")
    if not (os.path.exists(well_done) and os.path.getsize(well_done) > 1000):
        src = os.path.join(neighbor, "praise", "well_done.mp3")
        if os.path.exists(src):
            shutil.copyfile(src, well_done)
        elif "--speech" in sys.argv:
            await synth("Well done!", well_done, rate="-4%", pitch="+4Hz")


if __name__ == "__main__":
    asyncio.run(ensure_speech())
    make_effects()
    print("audio ready")
