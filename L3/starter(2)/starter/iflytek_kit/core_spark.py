# -*- coding:utf-8 -*-
"""
core_spark.py — 星火大模型内核（讯飞 OpenAI 兼容 API）
======================================================
能力：调用星火大模型完成一次对话，返回 AI 回复文本。
入口：spark_chat(question, model=None, max_tokens=1024, temperature=0.5)
凭证：.env 中 IFLYTEK_SPARK_APPID / IFLYTEK_SPARK_API_KEY / IFLYTEK_SPARK_API_SECRET
模型：.env 里 IFLYTEK_SPARK_MODEL 写成 spark-x 或 lite。lite 走 v1 地址。
依赖：真提问需要 pip install requests；预置演示不需要
鉴权：Bearer api_key:api_secret；返回含思维链，本内核只取最终 content

一般由门面调用：from iflytek_kit import spark_chat
"""
import json
import os

from . import client, config

config.load()
_APPID, _API_KEY, _API_SECRET = client.creds("spark")

_URL_X2 = "https://spark-api-open.xf-yun.com/x2/chat/completions"
_URL_V1 = "https://spark-api-open.xf-yun.com/v1/chat/completions"


def spark_chat(question, appid=None, api_key=None, api_secret=None,
               model=None, max_tokens=1024, temperature=0.5, url=None):
    """向星火大模型提问，返回 AI 回复。

    参数:
        question     -- 用户的问题（str）
        appid        -- 讯飞 APPID（str）；HTTP 端点用不到，保留以统一签名
        api_key / api_secret -- 讯飞 APIKey / APISecret（str），不传则用顶部默认值
        model        -- 模型名（str）。不传则读 IFLYTEK_SPARK_MODEL，再没有就用 spark-x
        max_tokens   -- 最大输出长度（int）
        temperature  -- 采样温度 0~1（float），越高越发散
        url          -- 服务地址（str）。不传时 spark-x 走 X2，其余走 v1

    返回:
        成功返回 AI 回复文本（str），失败返回 None
    """
    _api_key = api_key or _API_KEY
    _api_secret = api_secret or _API_SECRET
    model = model or os.environ.get("IFLYTEK_SPARK_MODEL") or "spark-x"
    _url = url or (_URL_X2 if model == "spark-x" else _URL_V1)

    if not question or not question.strip():
        print("[星火错误] 问题不能为空")
        return None
    if not (_api_key and _api_secret):
        print("[星火错误] 讯飞凭证未填写")
        return None

    headers = {
        "Authorization": f"Bearer {_api_key}:{_api_secret}",
        "Content-Type": "application/json",
        "Accept": "application/json",
    }
    body = {
        "model": model,
        "messages": [{"role": "user", "content": question}],
        "max_tokens": max_tokens,
        "temperature": temperature,
        "stream": False,
    }

    try:
        requests = client.lazy_import("requests")
        resp = requests.post(_url, headers=headers, json=body, timeout=60)
        result = json.loads(resp.content.decode("utf-8"))
        if resp.status_code != 200 or result.get("code", 0) != 0:
            message = result.get("message") or result.get("error", {}).get("message") or result
            print(f"[星火错误] {message}")
            return None
        choices = result.get("choices", [])
        if choices:
            return choices[0].get("message", {}).get("content", "")
        return None
    except Exception as e:
        print(f"[星火错误] {e}")
        return None


if __name__ == "__main__":
    reply = spark_chat("用一句话介绍你自己")
    print(f"星火回复：{reply}")
