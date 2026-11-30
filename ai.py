"""Gemini API とのやりとり。キーがないときは「お試しモード」で見本の文章を返す。"""
import os
import time

from dotenv import load_dotenv

load_dotenv()

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
# メインのモデルが混んでいるときに、順に試すモデル
FALLBACKS = ["gemini-3.6-flash", "gemini-3.5-flash-lite"]
last_model = None  # 最後に文章を書いたモデル


def get_api_key():
    return os.getenv("GEMINI_API_KEY", "").strip()


def is_demo():
    return not get_api_key()


def stream_text(system, prompt, temperature=0.7):
    """文章を少しずつ返す（画面に流れるように表示するため）。"""
    if is_demo():
        yield from _demo_stream(prompt)
        return

    from google import genai
    from google.genai import types

    global last_model
    client = genai.Client(api_key=get_api_key())
    config = types.GenerateContentConfig(
        system_instruction=system,
        temperature=temperature,
    )
    models = [MODEL] + [m for m in FALLBACKS if m != MODEL]
    for i, model in enumerate(models):
        started = False
        try:
            for chunk in client.models.generate_content_stream(
                model=model, contents=prompt, config=config
            ):
                if chunk.text:
                    started = True
                    last_model = model
                    yield chunk.text
            return
        except Exception as e:  # noqa: BLE001
            # 書き始める前に「混んでいる・回数の上限」で失敗したときだけ、次のモデルで試す
            busy = any(s in str(e) for s in ("503", "UNAVAILABLE", "429", "RESOURCE_EXHAUSTED"))
            if started or not busy or i == len(models) - 1:
                raise


def _demo_stream(prompt):
    text = (
        "### 𓋹 お試しモードの見本です\n\n"
        "Gemini API のキーがまだ設定されていないので、AIの代わりにこの見本を表示しています。"
        "キーを `.env` に書くと、ここに本物の文章が出ます。\n\n"
        "---\n\n"
        "**AIに送る予定だった依頼文：**\n\n"
        + "\n".join("> " + line if line else ">" for line in prompt.splitlines())
    )
    for i in range(0, len(text), 6):
        yield text[i : i + 6]
        time.sleep(0.01)
