# -*- coding:utf-8 -*-
"""
config.py — 读取 .env 中的讯飞凭证
==================================
用法：
    from iflytek_kit import config
    appid, api_key, api_secret = config.get_creds("tts")

.env 模板：
    IFLYTEK_TTS_APPID=...
    IFLYTEK_TTS_API_KEY=...
    IFLYTEK_TTS_API_SECRET=...
    其余服务同理：_ASR_ / _OCR_ / _TRANS_ / _FACE_ / _SPARK_

查找规则：从本文件所在目录开始，逐级向上收集所有 .env。
只读入已经填了值的项；值为空的项当作没写，继续看上一层。
先读远处的，再读近处的，近处填了的项覆盖远处。
整夹换到别的位置时：本夹填好就能用；本夹是空的，不会挡住上一层已经填好的钥匙。

优先级：系统环境变量 > 近处已填的 .env > 远处已填的 .env。
都没有时返回空，门面层自动切 MOCK。
（不依赖 python-dotenv，手工解析，少一个安装项。）
"""
import os
from pathlib import Path

_SERVICES = {
    "tts":   ("IFLYTEK_TTS_APPID",   "IFLYTEK_TTS_API_KEY",   "IFLYTEK_TTS_API_SECRET"),
    "stt":   ("IFLYTEK_ASR_APPID",   "IFLYTEK_ASR_API_KEY",   "IFLYTEK_ASR_API_SECRET"),
    "ocr":   ("IFLYTEK_OCR_APPID",   "IFLYTEK_OCR_API_KEY",   "IFLYTEK_OCR_API_SECRET"),
    "trans": ("IFLYTEK_TRANS_APPID", "IFLYTEK_TRANS_API_KEY", "IFLYTEK_TRANS_API_SECRET"),
    "face":  ("IFLYTEK_FACE_APPID",  "IFLYTEK_FACE_API_KEY",  "IFLYTEK_FACE_API_SECRET"),
    "spark": ("IFLYTEK_SPARK_APPID", "IFLYTEK_SPARK_API_KEY", "IFLYTEK_SPARK_API_SECRET"),
}

_loaded = False


def _iter_env_files():
    """从 kit 所在目录逐级向上，近处在前、远处在后。"""
    d = Path(__file__).resolve().parent
    seen = set()
    while True:
        cand = d / ".env"
        key = str(cand.resolve()) if cand.exists() else str(cand)
        if cand.is_file() and key not in seen:
            seen.add(key)
            yield cand
        if d.parent == d:
            break
        d = d.parent


def _parse_pairs(path):
    """手工解析 .env：KEY=VALUE，支持引号与注释。"""
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key:
            yield key, value


def load():
    """加载 .env（只执行一次）"""
    global _loaded
    if _loaded:
        return
    _loaded = True
    preset = {k for k, v in os.environ.items() if v}
    files = list(_iter_env_files())
    for path in reversed(files):
        for key, value in _parse_pairs(path):
            if not value:
                continue
            if key in preset:
                continue
            os.environ[key] = value


def get_creds(service):
    """返回 (appid, api_key, api_secret)；未配置对应项为 None"""
    load()
    keys = _SERVICES.get(service)
    if not keys:
        return None, None, None
    return tuple(os.environ.get(k) for k in keys)


def has_creds(service):
    """该服务在环境变量 / .env 里是否配齐了三个值"""
    appid, key, secret = get_creds(service)
    return bool(appid and key and secret)
