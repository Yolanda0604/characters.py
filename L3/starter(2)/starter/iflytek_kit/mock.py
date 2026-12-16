# -*- coding:utf-8 -*-
"""
没填钥匙、断网或额度用尽时，返回预置的声音和文字。
环境变量 IFLYTEK_MOCK=1 也会改用预置内容。
"""
import math
import os
import struct

# ---------- 触发开关 ----------
def forced():
    """是否被环境变量强制改用预置内容"""
    return os.environ.get("IFLYTEK_MOCK") == "1"


# ---------- 预置数据 ----------
MOCK_STT_TEXT = "夸夸我，今天也要加油哦"
MOCK_OCR_TEXT = "初音未来 手办 售价 168 元 货号 XXX001 系列 VOCALOID"
MOCK_TRANS_TEXT = "Hatsune Miku"
MOCK_TRANS_DICT = {
    "初音未来": "Hatsune Miku",
    "手办": "figure",
    "谷子": "merch",
    "你好": "Hello",
    "再见": "Goodbye",
}
MOCK_FACE_SCORE = 86.5
MOCK_SPARK_TEXT = ("数据亮眼！本期应援总次数突破3000，最火的应援词是「小星冲鸭」，"
                   "人气一路上扬，期待你们继续闪耀！")


def translate_fallback(text):
    """内置小词典，翻不到就原样返回"""
    for k, v in MOCK_TRANS_DICT.items():
        if k in text:
            return v
    return text


# ---------- MOCK 音频（真实可播的一小段"滴"声） ----------
def mock_pcm(save_path, seconds=0.6):
    """生成一段 16k 采样率、16bit 的 PCM 短音，写到 save_path，返回 True"""
    rate = 16000
    n = int(rate * seconds)
    freq = 660.0
    frames = bytearray()
    for i in range(n):
        t = i / rate
        env = 1.0 - (i / n) ** 2            # 渐弱包络，避免爆音
        v = int(12000 * env * math.sin(2 * math.pi * freq * t))
        frames += struct.pack("<h", v)
    with open(save_path, "wb") as f:
        f.write(bytes(frames))
    return True


def say_fallback(text, save_path):
    """TTS 兜底：生成模拟音频"""
    return mock_pcm(save_path)
