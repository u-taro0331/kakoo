"""お試しモード（APIキーなし）で、全ページが表示でき、文章が出ることを確かめる。
実行：.venv/bin/python tests/test_app.py
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)
os.environ["GEMINI_API_KEY"] = ""

import history  # noqa: E402

history.PATH = ROOT / "tests" / "history_test.json"  # 本物の履歴は使わない

from streamlit.testing.v1 import AppTest  # noqa: E402

from tools import TOOLS  # noqa: E402


def make():
    at = AppTest.from_file(str(ROOT / "app.py"), default_timeout=20)
    return at


def main():
    for page in list(TOOLS) + ["history"]:
        at = make()
        at.run()
        at.sidebar.radio[0].set_value(page).run()
        assert not at.exception, (page, at.exception)
        if page != "history":
            box = at.text_input[0] if page == "blog" else at.text_area[0]
            box.input("テスト用の文章です。在宅ワークについて。").run()
            btn = [b for b in at.button if "ファラオ" in b.label][0]
            assert not btn.disabled, page
            btn.click().run()
            assert not at.exception, (page, at.exception)
            assert any("お試しモードの見本" in m.value for m in at.markdown), page
        print("OK", page, flush=True)
    print("履歴の件数:", len(history.load()))
    history.PATH.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
