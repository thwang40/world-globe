#!/usr/bin/env python3
"""Align football card nameZh with story 繁中 (Taiwan usage) and set nameZhAliases."""
from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STORY_DIR = ROOT / "scripts" / "football-stories"
LABELS_PATH = ROOT / "scripts" / "football-stadium-labels.json"
DATA_PATH = ROOT / "public" / "data" / "football.json"
OVERRIDES_PATH = ROOT / "scripts" / "football-stadium-name-zh-overrides.json"

_SUFFIXES = ("球場", "體育場", "競技場", "運動場", "公園", "體育館")


def load_manual() -> dict[str, dict]:
    base = dict(MANUAL)
    if OVERRIDES_PATH.exists():
        ov = json.loads(OVERRIDES_PATH.read_text(encoding="utf-8"))
        for sid, row in ov.items():
            base[sid] = {**base.get(sid, {}), **row}
    return base
_STOP = frozenset(
    {
        "比賽",
        "聯賽",
        "球隊",
        "球迷",
        "座位",
        "看臺",
        "球會",
        "主場",
        "球場",
        "體育場",
        "市立",
        "足球",
        "職業",
        "俱樂部",
        "世界盃",
        "歐洲",
    }
)

# Taiwan-usage display names (card title) and optional aliases used in prose.
MANUAL: dict[str, dict] = {
    "std-mestalla-stadium": {"nameZh": "梅斯塔利亞球場", "nameZhAliases": ["梅斯塔利亞"]},
    "std-est-dio-municipal-22-de-junho": {
        "nameZh": "六月二十二日市立球場",
        "nameZhAliases": ["市立球場"],
        "history_zh_replace": ("市立球場1952年", "六月二十二日市立球場於1952年"),
    },
    "std-est-dio-da-luz": {"nameZh": "光明球場", "nameZhAliases": ["盧斯球場"]},
    "std-est-dio-do-drag-o": {"nameZh": "龍球場", "nameZhAliases": ["巨龍球場"]},
    "std-est-dio-jos-alvalade": {"nameZh": "何塞·阿爾瓦拉德球場", "nameZhAliases": ["阿爾瓦拉德球場"]},
    "std-est-dio-municipal-de-braga": {"nameZh": "布拉加市立球場"},
    "std-est-dio-da-madeira": {"nameZh": "馬德拉球場"},
    "std-est-dio-do-fontelo": {"nameZh": "豐特盧球場"},
    "std-est-dio-municipal-de-arouca": {"nameZh": "阿羅卡市立球場"},
    "std-est-dio-municipal-de-rio-maior": {"nameZh": "里奧馬約爾市立球場"},
    "std-est-dio-ant-nio-coimbra-da-mota": {"nameZh": "安東尼奧·科英布拉·達莫塔球場"},
    "std-est-dio-jos-gomes": {"nameZh": "若澤·戈麥斯球場"},
    "std-est-dio-cidade-de-barcelos": {"nameZh": "巴塞洛斯市球場"},
    "std-est-dio-do-mar-timo": {"nameZh": "海事球場"},
    "std-parque-de-jogos-comendador-joaquim-de-almeida-freitas": {
        "nameZh": "若阿金·德阿爾梅達·弗雷塔斯球場",
        "nameZhAliases": ["莫雷拉球場"],
    },
    "std-est-dio-do-rio-ave-fc": {"nameZh": "里奧阿維球場"},
    "std-est-dio-de-s-o-miguel": {"nameZh": "聖米格爾球場"},
    "std-est-dio-d-afonso-henriques": {"nameZh": "阿方索·恩里克球場"},
    "std-american-express-stadium": {
        "nameZh": "法爾馬球場",
        "nameZhAliases": ["美國運通社區球場"],
    },
    "std-dean-court": {"nameZh": "活力球場", "nameZhAliases": ["迪恩考特", "Dean Court"]},
    "std-de-kuip": {"nameZh": "飛燕諾球場", "nameZhAliases": ["費耶諾德球場", "De Kuip"]},
    "std-celtic-park": {"nameZh": "凱爾特公園球場", "nameZhAliases": ["些路迪公園", "塞爾特公園"]},
    "std-anfield": {"nameZh": "安菲爾德球場", "nameZhAliases": ["安菲爾德"]},
    "std-craven-cottage": {"nameZh": "克拉文農舍球場", "nameZhAliases": ["卡雲農舍球場"]},
    "std-la-bombonera": {"nameZh": "糖果盒球場", "nameZhAliases": ["阿爾韋託·J·阿曼多體育場", "拉邦博內拉"]},
}


def stem(nz: str) -> str:
    for suf in _SUFFIXES:
        if nz.endswith(suf) and len(nz) > len(suf) + 1:
            return nz[: -len(suf)]
    return nz


def zh_all(raw: dict) -> str:
    return "".join(sec.get("zh") or "" for sec in (raw.get("sections") or {}).values())


def infer_aliases(name_zh: str, zh_text: str) -> list[str]:
    aliases: list[str] = []
    st = stem(name_zh)
    if st and st != name_zh and st in zh_text:
        aliases.append(st)
    if name_zh in zh_text and st in zh_text and st != name_zh:
        pass
    elif st and len(st) >= 2:
        for m in re.finditer(re.escape(st), zh_text):
            aliases.append(st)
            break
    # frequent venue-like tokens in story
    counts = Counter(
        t
        for t in re.findall(r"[\u4e00-\u9fff]{2,12}(?:球場|體育場|競技場|運動場|公園)?", zh_text)
        if t not in _STOP and len(t) >= 2
    )
    for tok, _ in counts.most_common(8):
        if tok == name_zh or tok in aliases:
            continue
        if tok in name_zh or name_zh in tok or stem(name_zh) in tok or tok in stem(name_zh):
            aliases.append(tok)
        elif stem(tok) == st and tok != name_zh:
            aliases.append(tok)
    # dedupe; drop accidental long phrase matches
    out = []
    max_len = max(len(name_zh), len(st) + 2, 10)
    for a in aliases:
        if not a or a == name_zh or a in out:
            continue
        if len(a) > max_len:
            continue
        if a.endswith(("於", "的", "在", "是", "也", "與")):
            continue
        if a not in zh_text:
            continue
        out.append(a)
    return out[:8]


def names_ok(name_zh: str, aliases: list[str], zh_text: str) -> bool:
    if name_zh and name_zh in zh_text:
        return True
    return any(a in zh_text for a in aliases if a)


def ensure_name_in_story(raw: dict, name_zh: str) -> None:
    """Insert card title (Taiwan usage) into history 繁中 when prose used only generic「球場」."""
    if not name_zh:
        return
    zh_text = zh_all(raw)
    if name_zh in zh_text:
        return
    st = stem(name_zh)
    if st and len(st) >= 2 and st in zh_text:
        return
    sec = raw.setdefault("sections", {}).setdefault("history", {})
    zh = (sec.get("zh") or "").strip()
    if not zh:
        sec["zh"] = f"{name_zh}為當地足球比賽場地。"
        return
    for prefix in ("這座球場", "这座球场"):
        if zh.startswith(prefix):
            sec["zh"] = name_zh + zh[len(prefix) :]
            return
    if zh.startswith("球場"):
        sec["zh"] = name_zh + zh[2:]
        return
    rest = re.sub(r"^[A-Za-z][A-Za-z0-9 .'’\-/&]*?(?=於)", "", zh.strip())
    if not rest:
        rest = zh.strip()
    if rest.startswith("於") or rest.startswith("在"):
        sec["zh"] = name_zh + rest
        return
    if re.match(r"[\u4e00-\u9fff]", rest):
        sec["zh"] = f"{name_zh}，{rest}"
        return
    sec["zh"] = f"{name_zh}——{rest}"


def normalize_label_name(name_zh: str) -> str:
    """Drop marketing suffixes that stories omit, e.g. stadium year tags."""
    name_zh = re.sub(r"\s*\((?:19|20)\d{2}年\)\s*$", "", name_zh)
    return name_zh.strip()


def _has_cjk(text: str) -> bool:
    return bool(re.search(r"[\u4e00-\u9fff]", text or ""))


def pick_name_zh(manual: dict, labels_row: dict, raw: dict, catalog_nz: str) -> str:
    if (manual.get("nameZh") or "").strip():
        return normalize_label_name(manual["nameZh"].strip())
    label = normalize_label_name((labels_row.get("nameZh") or "").strip())
    if label and _has_cjk(label) and not re.search(r"[（(]", label):
        return label
    raw_nz = normalize_label_name((raw.get("nameZh") or "").strip())
    if raw_nz and _has_cjk(raw_nz):
        return raw_nz
    return normalize_label_name(catalog_nz or label or raw_nz)


def main():
    import subprocess

    subprocess.check_call(
        [__import__("sys").executable, str(ROOT / "scripts/apply_football_stadium_name_zh_overrides.py")]
    )
    manual_all = load_manual()
    labels = json.loads(LABELS_PATH.read_text(encoding="utf-8"))
    payload = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    by_id = {s["id"]: s for s in payload.get("stadiums") or []}

    updated_stories = 0
    updated_labels = 0
    for path in sorted(STORY_DIR.glob("std-*.json")):
        sid = path.stem
        raw = json.loads(path.read_text(encoding="utf-8"))
        if raw.get("stadiumId") and raw["stadiumId"] != sid:
            continue
        manual = manual_all.get(sid, {})
        labels_row = labels.get(sid) or {}
        catalog_nz = (by_id.get(sid) or {}).get("nameZh") or ""
        name_zh = pick_name_zh(manual, labels_row, raw, catalog_nz)
        if not name_zh:
            continue

        zh_text = zh_all(raw)
        if manual.get("history_zh_replace"):
            old, new = manual["history_zh_replace"]
            sec = raw.setdefault("sections", {}).setdefault("history", {})
            if old in (sec.get("zh") or ""):
                sec["zh"] = sec["zh"].replace(old, new, 1)
                zh_text = zh_all(raw)

        if manual.get("nameZhAliases") == []:
            aliases = []
        else:
            aliases = list(manual.get("nameZhAliases") or [])
        for a in infer_aliases(name_zh, zh_text):
            if a not in aliases:
                aliases.append(a)

        zh_text = zh_all(raw)
        if not names_ok(name_zh, aliases, zh_text):
            st = stem(name_zh)
            if st and st not in aliases:
                aliases.insert(0, st)
        if not names_ok(name_zh, aliases, zh_all(raw)):
            ensure_name_in_story(raw, name_zh)
            zh_text = zh_all(raw)
            if st := stem(name_zh):
                if st not in aliases and st in zh_text:
                    aliases.insert(0, st)

        zh_text = zh_all(raw)
        aliases = [a for a in aliases if a in zh_text and a != name_zh]

        raw["nameZh"] = name_zh
        if aliases:
            raw["nameZhAliases"] = aliases
        else:
            raw.pop("nameZhAliases", None)

        before = path.read_text(encoding="utf-8")
        after = json.dumps(raw, ensure_ascii=False, indent=2) + "\n"
        if after != before:
            path.write_text(after, encoding="utf-8")
            updated_stories += 1

        if sid in labels and _has_cjk(name_zh) and not re.search(r"[（(]", name_zh):
            if labels[sid].get("nameZh") != name_zh:
                labels[sid]["nameZh"] = name_zh
                updated_labels += 1
        elif name_zh and manual.get("nameZh"):
            labels[sid] = {
                "name": (by_id.get(sid) or {}).get("name", sid),
                "nameZh": name_zh,
                "city": (by_id.get(sid) or {}).get("city", ""),
                "cityZh": (by_id.get(sid) or {}).get("cityZh", ""),
            }
            updated_labels += 1

    LABELS_PATH.write_text(json.dumps(labels, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("reconcile nameZh: stories touched", updated_stories, "label rows", updated_labels)


if __name__ == "__main__":
    main()