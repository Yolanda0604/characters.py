# -*- coding:utf-8 -*-
"""
讯飞开放平台的签名工具。本课不用改。

三类鉴权：
    build_ws_url()        WebSocket 签名 URL（TTS 语音合成 / STT 语音听写）
    build_http_url()      HTTP 签名 URL（OCR 文字识别 / FACE 人脸比对）
    build_http_headers()  HTTP digest 鉴权头（ITS 机器翻译）
"""
import base64
import hashlib
import hmac
import time
from datetime import datetime
from time import mktime
from urllib.parse import urlencode
from wsgiref.handlers import format_date_time


def _httpdate(dt):
    """RFC1123 格式时间字符串"""
    weekday = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"][dt.weekday()]
    month = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep",
             "Oct", "Nov", "Dec"][dt.month - 1]
    return "%s, %02d %s %04d %02d:%02d:%02d GMT" % (
        weekday, dt.day, month, dt.year, dt.hour, dt.minute, dt.second)


def build_ws_url(host, path, api_key, api_secret):
    """生成带 HMAC-SHA256 鉴权的 WebSocket URL（TTS/STT 用）"""
    now = datetime.now()
    date = format_date_time(mktime(now.timetuple()))
    signature_origin = (
        "host: " + host + "\n"
        "date: " + date + "\n"
        "GET " + path + " HTTP/1.1"
    )
    signature_sha = base64.b64encode(hmac.new(
        api_secret.encode("utf-8"),
        signature_origin.encode("utf-8"),
        digestmod=hashlib.sha256,
    ).digest()).decode("utf-8")
    authorization_origin = (
        'api_key="%s", algorithm="%s", headers="%s", signature="%s"'
        % (api_key, "hmac-sha256", "host date request-line", signature_sha)
    )
    authorization = base64.b64encode(
        authorization_origin.encode("utf-8")).decode("utf-8")
    params = {"authorization": authorization, "date": date, "host": host}
    return "ws://" + host + path + "?" + urlencode(params)


def build_http_url(host, path, api_key, api_secret):
    """生成带鉴权 query 的 HTTP URL（OCR/FACE 用）"""
    now = datetime.now()
    date = format_date_time(mktime(now.timetuple()))
    signature_origin = (
        "host: " + host + "\n"
        "date: " + date + "\n"
        "POST " + path + " HTTP/1.1"
    )
    signature_sha = base64.b64encode(hmac.new(
        api_secret.encode("utf-8"),
        signature_origin.encode("utf-8"),
        digestmod=hashlib.sha256,
    ).digest()).decode("utf-8")
    authorization_origin = (
        'api_key="%s", algorithm="%s", headers="%s", signature="%s"'
        % (api_key, "hmac-sha256", "host date request-line", signature_sha)
    )
    authorization = base64.b64encode(
        authorization_origin.encode("utf-8")).decode("utf-8")
    params = {"authorization": authorization, "date": date, "host": host}
    return "https://" + host + path + "?" + urlencode(params)


def build_http_headers(host, path, api_key, api_secret, body_str):
    """构造带 digest 鉴权的请求头（ITS 翻译用）"""
    date = _httpdate(datetime.utcnow())
    digest = "SHA-256=" + base64.b64encode(
        hashlib.sha256(body_str.encode("utf-8")).digest()
    ).decode("utf-8")
    signature_str = (
        "host: " + host + "\n"
        "date: " + date + "\n"
        "POST " + path + " HTTP/1.1\n"
        "digest: " + digest
    )
    signature = base64.b64encode(hmac.new(
        api_secret.encode("utf-8"),
        signature_str.encode("utf-8"),
        digestmod=hashlib.sha256,
    ).digest()).decode("utf-8")
    # 注意：ITS 的 digest 鉴权 Authorization 是明文（不 base64），
    # 与 OCR/FACE 的 URL 参数 authorization（需 base64）不同。
    authorization = ('api_key="%s", algorithm="%s", '
                     'headers="%s", signature="%s"') % (
        api_key, "hmac-sha256",
        "host date request-line digest", signature)
    return {
        "Authorization": authorization,
        "content-type": "application/json",
        "host": host,
        "date": date,
        "digest": digest,
    }
