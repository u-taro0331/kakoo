"""作った文章の履歴を Mac の中の history.json に保存する（Git には入れない）。"""
import json
import uuid
from datetime import datetime
from pathlib import Path

PATH = Path(__file__).parent / "history.json"
MAX_ITEMS = 200


def load():
    try:
        return json.loads(PATH.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def _save(items):
    PATH.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")


def add(tool, title, output):
    items = load()
    items.insert(
        0,
        {
            "id": uuid.uuid4().hex,
            "tool": tool,
            "title": title[:40],
            "output": output,
            "at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        },
    )
    _save(items[:MAX_ITEMS])


def delete(item_id):
    _save([x for x in load() if x["id"] != item_id])


def clear():
    _save([])
