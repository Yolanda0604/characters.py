# -*- coding:utf-8 -*-
"""
讯飞能力：tts_say 合成语音，spark_chat 向星火提问。
钥匙写在起步包里的 .env。不填也能跑，会用预置的演示声音和文字。
"""
from . import auth, client, config, mock
from .api_func import spark_chat, tts_say

__all__ = ["tts_say", "spark_chat", "auth", "client", "config", "mock"]
