# -*- coding:utf-8 -*-
"""
读取钥匙，并判断要不要改用预置演示。
没装 websocket-client / requests 时，仍可用预置演示。
"""
from . import config, mock


def creds(service):
    """读取某服务的讯飞凭证，返回 (appid, api_key, api_secret)"""
    return config.get_creds(service)


def mock_mode(service, appid=None, api_key=None, api_secret=None):
    """没填齐钥匙，或环境变量要求用预置内容时，返回 True。"""
    if mock.forced():
        return True
    if appid or api_key or api_secret:
        return not (appid and api_key and api_secret)
    return not config.has_creds(service)


def lazy_import(package, pip_name=None):
    """用到才导入第三方库；没装时给出明确的 pip 安装提示"""
    try:
        return __import__(package)
    except ImportError as e:
        name = pip_name or package
        raise RuntimeError(f"[依赖缺失] 真实调用需要第三方库，请先安装：pip install {name}") from e
