# -*- coding:utf-8 -*-
"""
core_tts.py — TTS 语音合成内核（讯飞 WebSocket API）
====================================================
能力：把文字合成语音，保存为 PCM 音频文件（可选自动播放）。
入口：speak(text, save_path="./output.pcm", vcn="x4_yezi",
      speed=50, volume=50, pitch=50, play=True)
凭证：.env 中 IFLYTEK_TTS_APPID / IFLYTEK_TTS_API_KEY / IFLYTEK_TTS_API_SECRET
依赖：真声音需要 pip install websocket-client；预置演示不需要
鉴权：HMAC-SHA256 签名 URL，原理见 auth.py

一般由门面调用：from iflytek_kit import tts_say
"""
import base64
import hashlib
import hmac
import json
import os
import ssl
import wave
import _thread as thread
from datetime import datetime
from time import mktime
from urllib.parse import urlencode
from wsgiref.handlers import format_date_time

from . import client

_APPID, _API_KEY, _API_SECRET = client.creds("tts")

_HOST = "tts-api.xfyun.cn"
_PATH = "/v2/tts"


def _build_url(appid, api_key, api_secret):
    """生成带 HMAC-SHA256 鉴权的 WebSocket URL"""
    now = datetime.now()
    date = format_date_time(mktime(now.timetuple()))
    signature_origin = (
        "host: " + _HOST + "\n"
        "date: " + date + "\n"
        "GET " + _PATH + " HTTP/1.1"
    )
    signature_sha = hmac.new(
        api_secret.encode("utf-8"),
        signature_origin.encode("utf-8"),
        digestmod=hashlib.sha256,
    ).digest()
    signature_sha = base64.b64encode(signature_sha).decode("utf-8")
    authorization_origin = (
        'api_key="%s", algorithm="%s", headers="%s", signature="%s"'
        % (api_key, "hmac-sha256", "host date request-line", signature_sha)
    )
    authorization = base64.b64encode(authorization_origin.encode("utf-8")).decode("utf-8")
    params = {"authorization": authorization, "date": date, "host": _HOST}
    return "wss://" + _HOST + _PATH + "?" + urlencode(params)


# ================================================================
# 播放工具（零第三方依赖）
# ================================================================
def _pcm_to_wav(pcm_path, wav_path, sample_rate=16000):
    """PCM 原始音频 → WAV：补上文件头，播放器才能识别

    wave 是 Python 内置模块，用它写入 WAV 文件头：
      单声道(1) + 16位采样(2) + 16kHz采样率
    """
    with open(pcm_path, "rb") as f:
        pcm_data = f.read()
    with wave.open(wav_path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sample_rate)
        w.writeframes(pcm_data)


def play_pcm(pcm_path):
    """播放一段 PCM 音频（先转 WAV，再用系统内置播放）

    winsound 是 Windows 内置模块，PlaySound 直接调用系统声音播放，
    无需安装任何第三方库。
    """
    try:
        import winsound
    except ImportError:
        print("[播放提示] 当前系统不支持 winsound，可手动打开转换出的 WAV 文件")
        return False
    wav_path = os.path.splitext(pcm_path)[0] + ".play.wav"
    try:
        _pcm_to_wav(pcm_path, wav_path)
        winsound.PlaySound(wav_path, winsound.SND_FILENAME)
        return True
    except Exception as e:
        print(f"[播放提示] 播放失败（可手动打开 WAV）：{e}")
        return False
    finally:
        if os.path.exists(wav_path):
            os.remove(wav_path)


# ================================================================
# 主接口
# ================================================================
def speak(text, appid=None, api_key=None, api_secret=None, save_path="./output.pcm",
          vcn="x4_yezi", speed=50, volume=50, pitch=50, play=True):
    """把文字合成语音，保存为 PCM 文件，并默认自动播放。

    参数:
        text          -- 要合成的文字（str）
        appid / api_key / api_secret -- 讯飞凭证，不传则用顶部默认值
        save_path     -- 音频保存路径（str，PCM格式）
        vcn           -- 发音人（str），如 x4_yezi / x4_xiaoyan
        speed / volume / pitch -- 语速 / 音量 / 音调（0~100）
        play          -- True 时合成完成后自动播放出来（直观听效果）

    返回:
        成功返回 True，失败返回 None
    """
    _appid = appid or _APPID
    _api_key = api_key or _API_KEY
    _api_secret = api_secret or _API_SECRET

    if not text or not text.strip():
        print("[TTS错误] 要合成的文字不能为空")
        return None
    if not (_appid and _api_key and _api_secret):
        print("[TTS错误] 讯飞凭证未填写")
        return None

    ws_url = _build_url(_appid, _api_key, _api_secret)
    state = {"ok": False}

    def on_open(ws):
        def run(*args):
            body = {
                "common": {"app_id": _appid},
                "business": {
                    "aue": "raw",
                    "auf": "audio/L16;rate=16000",
                    "vcn": vcn,
                    "tte": "utf8",
                    "speed": speed,
                    "volume": volume,
                    "pitch": pitch,
                },
                "data": {
                    "status": 2,
                    "text": str(base64.b64encode(text.encode("utf-8")), "utf-8"),
                },
            }
            ws.send(json.dumps(body))
        thread.start_new_thread(run, ())

    def on_message(ws, message):
        try:
            if isinstance(message, (bytes, bytearray)):
                return
            msg = json.loads(message)
            code = msg.get("code", -1)
            data = msg.get("data", {})
            if code != 0:
                print(f"[TTS错误] 服务返回 code={code}")
                ws.close()
            else:
                audio = data.get("audio", "")
                if audio:
                    with open(save_path, "ab") as f:
                        f.write(base64.b64decode(audio))
                if data.get("status") == 2:
                    state["ok"] = True
                    ws.close()
        except Exception as e:
            print(f"[TTS错误] 处理响应失败: {e}")
            ws.close()

    def on_error(ws, error):
        print(f"[TTS错误] {error}")

    if os.path.exists(save_path):
        os.remove(save_path)

    websocket = client.lazy_import("websocket", "websocket-client")
    ws = websocket.WebSocketApp(ws_url, on_open=on_open,
                                on_message=on_message, on_error=on_error)
    try:
        ws.run_forever(sslopt={"cert_reqs": ssl.CERT_NONE})
    except Exception as e:
        print(f"[TTS错误] {e}")
        return None

    ok = state["ok"]
    if ok and play:
        play_pcm(save_path)
    return True if ok else None


if __name__ == "__main__":
    ok = speak("你好，我是你的AI伙伴！", save_path="./demo_output.pcm")
    print("合成成功" if ok else "合成失败")
