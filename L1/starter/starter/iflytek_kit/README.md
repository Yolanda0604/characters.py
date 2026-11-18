# 讯飞能力（语音合成、星火）

本夹已经封装好两项能力，你不用改这里的文件。

| 函数 | 作用 |
| --- | --- |
| `tts_say(text)` | 把文字合成语音文件 |
| `spark_chat(prompt)` | 向星火提问，得到一段文字 |

## 钥匙加在哪（可选）

回到起步包这一层，把 `.env.example` 复制成 `.env`，按注释填。不填也能跑，会用预置的演示声音和文字。填好的 `.env` 不要发给别人。

语音合成填 `IFLYTEK_TTS_APPID`、`IFLYTEK_TTS_API_KEY`、`IFLYTEK_TTS_API_SECRET`。  
星火填 `IFLYTEK_SPARK_APPID`、`IFLYTEK_SPARK_API_KEY`、`IFLYTEK_SPARK_API_SECRET`。星火用 X2 地址时，模型名配 `spark-x`。

要用真声音，本机还要能装 `websocket-client` 和 `requests`。没装也不影响预置演示。
