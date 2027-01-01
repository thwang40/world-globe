#!/usr/bin/env python3
"""Merge per-venue football story JSON into public/data/football.json (partial OK)."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STORY_DIR = ROOT / "scripts" / "football-stories"
OUT = ROOT / "public" / "data" / "football.json"

sys.path.insert(0, str(ROOT / "scripts"))
from sports_story_common import (  # noqa: E402
    assert_football_stadium_name_zh_catalog,
    flatten_story_sections,
    normalized_story_sections,
    stadium_detail,
    validate_stadium_stories,
)
from sports_wiki_common import intro_capacity_numbers  # noqa: E402

NAME_ZH_OVERRIDES_PATH = ROOT / "scripts" / "football-stadium-name-zh-overrides.json"
FACT_OVERRIDES_PATH = ROOT / "scripts" / "football-stadium-fact-overrides.json"
LABELS_PATH = ROOT / "scripts" / "football-stadium-labels.json"

FOOTBALL_FLAGSHIP = {
    "std-camp-nou",
    "std-bernab-u-stadium",
    "std-old-trafford",
    "std-anfield",
    "std-san-siro",
    "std-allianz-arena",
    "std-westfalenstadion",
    "std-maracan-stadium",
    "std-la-bombonera",
    "std-wembley-stadium",
    "std-emirates-stadium",
    "std-tottenham-hotspur-stadium",
    "std-parc-des-princes",
    "std-stamford-bridge-stadium",
    "std-juventus-stadium",
    "std-saitama-stadium-2002",
    "std-nissan-stadium-yokohama",
    "std-seoul-world-cup-stadium",
    "std-shanghai-stadium",
    "std-workers-stadium",
    "std-king-abdullah-sports-city-stadium",
    "std-kingdom-arena",
    "std-prince-mohamed-bin-fahd-stadium",
    "std-jeju-world-cup-stadium",
    "std-daejeon-world-cup-stadium",
    "std-gwangju-world-cup-stadium",
    "std-ulsan-munsu-football-stadium",
    "std-incheon-football-stadium",
    "std-ajinomoto-stadium",
    "std-kashima-soccer-stadium",
    "std-huanglong-sports-center",
    "std-jinan-olympic-sports-center-stadium",
    "std-lang-park",
    "std-sydney-football-stadium-2022",
    "std-melbourne-rectangular-stadium",
    "std-western-sydney-stadium",
    "std-noevir-stadium-kobe",
    "std-toyota-stadium-japan",
    "std-dalian-suoyuwan-football-stadium",
    "std-longxing-football-stadium",
    "std-phoenix-hill-football-stadium",
    "std-tiexi-stadium",
}

ASIA_PACIFIC_LEAGUES = frozenset(
    {
        "J1 League",
        "K League 1",
        "A-League Men",
        "Chinese Super League",
        "Saudi Pro League",
        "TFPL",
    }
)

# Venues with little published material: one or two sourced sentences are enough.
ASIA_PACIFIC_SHORT_STORIES = frozenset(
    {
        "std-al-ettifaq-club-stadium",
        "std-al-hazem-club-stadium",
        "std-al-majma-ah-sports-city-stadium",
        "std-al-shabab-club-stadium",
        "std-king-khalid-sport-city-stadium",
        "std-prince-sultan-bin-abdulaziz-sports-city-stadium",
        "std-anyang-stadium",
        "std-bucheon-stadium",
        "std-gangneung-stadium",
        "std-gimcheon-stadium",
        "std-qingdao-west-coast-university-city-sports-center",
        "std-yuxi-plateau-sports-center-stadium",
    }
)


def football_zh_min(stadium_id: str) -> int:
    if stadium_id in FOOTBALL_FLAGSHIP:
        return 280
    if stadium_id.startswith("std-"):
        return 200
    return 65


def _football_history_only_detail(stadium: dict) -> bool:
    detail = stadium_detail(stadium)
    if not detail:
        return False
    sections = normalized_story_sections(detail)
    for key in ("architecture", "moments", "homeTeam", "visiting"):
        block = sections.get(key) or {}
        if (block.get("zh") or "").strip() or (block.get("en") or "").strip():
            return False
    hist = sections.get("history") or {}
    return bool((hist.get("zh") or "").strip())


def football_zh_min_dynamic(stadium: dict) -> int:
    sid = stadium.get("id") or ""
    if sid in FOOTBALL_FLAGSHIP:
        return 280
    league = stadium.get("league") or ""
    cap = stadium.get("capacity") or 0
    if sid in ASIA_PACIFIC_SHORT_STORIES:
        return 35
    if league == "TFPL" or (league in ASIA_PACIFIC_LEAGUES and cap and cap < 8000):
        return 35
    if _football_history_only_detail(stadium):
        return 35
    americas = {"MLS", "Liga MX", "Liga Profesional", "Série A"}
    if league in americas:
        return 120
    if sid.startswith("std-"):
        return 200
    return 65


def football_validate_kwargs(stadiums: list[dict] | None = None):
    by_id = {s["id"]: s for s in (stadiums or [])}

    def min_chars(sid: str) -> int:
        return football_zh_min_dynamic(by_id.get(sid) or {"id": sid})

    return {
        "sport_label": "football",
        "zh_min_chars": 65,
        "iconic_min_chars": 280,
        "section_similarity_threshold": 0.78,
        "repeated_sentence_min_venues": 4,
        "min_chars_for_id": min_chars,
        "only_with_detail": True,
        "football_loose_shape": True,
    }


def validate_football_stories(stadiums: list[dict]) -> None:
    kwargs = football_validate_kwargs(stadiums)
    validate_stadium_stories(
        stadiums,
        **{
            **kwargs,
            "repeated_sentence_min_venues": 4,
            "check_zh_boilerplate": True,
            "check_zh_field_duplicates": True,
        },
    )


def load_story_raw(stadium_id: str) -> dict:
    path = STORY_DIR / f"{stadium_id}.json"
    if not path.exists():
        raise SystemExit(f"missing story file {path}")
    raw = json.loads(path.read_text(encoding="utf-8"))
    if raw.get("stadiumId") and raw["stadiumId"] != stadium_id:
        raise SystemExit(f"stadiumId mismatch in {path}")
    claims = raw.get("claims") or []
    if len(claims) < 4:
        raise SystemExit(f"need at least 4 verified claims in {path}")
    sections = raw.get("sections")
    if not sections:
        raise SystemExit(f"no sections in {path}")
    return raw


def load_story(stadium_id: str):
    raw = load_story_raw(stadium_id)
    nested = {
        "sources": raw.get("sources") or [],
        "sections": raw["sections"],
    }
    return flatten_story_sections(nested)


TOR_TO_CITY = {"託盧卡": "托盧卡", "託雷翁": "托雷翁"}


def _apply_tor_to(text: str) -> str:
    for old, new in TOR_TO_CITY.items():
        text = text.replace(old, new)
    return text


def _replace_qiuhui_in_zh(text: str) -> str:
    if not text:
        return text
    for old, new in (
        ("高爾夫球會", "高爾夫俱樂部"),
        ("足球會", "足球俱樂部"),
        ("排球會", "排球俱樂部"),
        ("職業球會", "職業俱樂部"),
        ("教區球會", "教區俱樂部"),
        ("當地球會", "當地俱樂部"),
        ("小球會", "小型俱樂部"),
        ("兩家球會", "兩家俱樂部"),
        ("兩球會", "兩家俱樂部"),
        ("球會", "俱樂部"),
    ):
        text = text.replace(old, new)
    return text


def _normalize_detail_zh_qiuhui(detail: dict) -> None:
    for key, val in list(detail.items()):
        if key.endswith("Zh") and isinstance(val, str):
            detail[key] = _replace_qiuhui_in_zh(_apply_tor_to(val))


def sync_name_zh_from_labels(stadiums: list[dict]) -> None:
    if not LABELS_PATH.exists():
        return
    labels = json.loads(LABELS_PATH.read_text(encoding="utf-8"))
    for stadium in stadiums:
        row = labels.get(stadium["id"]) or {}
        if row.get("name"):
            stadium["name"] = row["name"]
        if row.get("nameZh"):
            stadium["nameZh"] = row["nameZh"]
        if row.get("city"):
            stadium["city"] = row["city"]
        if row.get("cityZh"):
            stadium["cityZh"] = _apply_tor_to(row["cityZh"])


def _zh_has_cjk(text: str) -> bool:
    return bool(re.search(r"[\u4e00-\u9fff]", text or ""))


def intro_zh_from_detail(stadium: dict) -> str:
    detail = stadium.get("detail") or {}
    hist = (detail.get("historyZh") or "").strip()
    if not hist:
        return ""
    parts = re.split(r"(?<=[。！？])", hist)
    out = ""
    for part in parts:
        part = part.strip()
        if not part:
            continue
        out += part
        if len(out) >= 100 or out.count("。") >= 2:
            break
    return (out or hist[:140]).strip()


def sync_intro_zh_from_detail(stadiums: list[dict]) -> None:
    """Card 繁中摘要：有 sourced detail 時以 historyZh 開頭句取代英文 wiki 摘要。"""
    for stadium in stadiums:
        if not stadium.get("detail"):
            continue
        intro_zh = (stadium.get("introZh") or "").strip()
        intro_en = (stadium.get("introEn") or "").strip()
        if _zh_has_cjk(intro_zh) and intro_zh != intro_en:
            stadium["introZh"] = _replace_qiuhui_in_zh(_apply_tor_to(intro_zh))
            continue
        derived = intro_zh_from_detail(stadium)
        if derived:
            stadium["introZh"] = _replace_qiuhui_in_zh(_apply_tor_to(derived))


def load_name_zh_overrides() -> dict:
    if not NAME_ZH_OVERRIDES_PATH.exists():
        return {}
    return json.loads(NAME_ZH_OVERRIDES_PATH.read_text(encoding="utf-8"))


def apply_catalog_name_overrides(stadium: dict, overrides: dict) -> None:
    row = overrides.get(stadium["id"]) or {}
    if row.get("name"):
        stadium["name"] = row["name"]


def apply_fact_overrides(stadiums: list[dict]) -> None:
    """Correct card facts that the data build gets wrong; null means unknown."""
    overrides = json.loads(FACT_OVERRIDES_PATH.read_text(encoding="utf-8"))
    for stadium in stadiums:
        for field, value in (overrides.get(stadium["id"]) or {}).items():
            if value is None:
                stadium.pop(field, None)
                stadium[f"{field}Unknown"] = True
            else:
                stadium[field] = value
                stadium.pop(f"{field}Unknown", None)


def reconcile_intro_capacity(stadiums: list[dict]) -> None:
    """Align introEn capacity mentions with catalog capacity after story merges."""
    for stadium in stadiums:
        if not stadium.get("detail"):
            continue
        cap = stadium.get("capacity")
        if not cap or stadium.get("capacityUnknown"):
            continue
        tol = max(150, int(cap * 0.008))
        intro = stadium.get("introEn") or ""
        new_intro = intro
        for n in intro_capacity_numbers(intro):
            if abs(n - cap) <= tol:
                continue
            for old in (f"{n:,}", str(n)):
                if old in new_intro:
                    new_intro = new_intro.replace(old, f"{cap:,}", 1)
                    break
        if new_intro != intro:
            stadium["introEn"] = new_intro


def apply_story_name_zh(stadium: dict, raw: dict) -> None:
    nz = (raw.get("nameZh") or "").strip()
    if nz:
        stadium["nameZh"] = nz
    if "nameZhAliases" in raw:
        aliases = raw.get("nameZhAliases") or []
        if aliases:
            stadium["nameZhAliases"] = aliases
        else:
            stadium.pop("nameZhAliases", None)


def parse_leagues(argv: list[str]) -> set[str] | None:
    if "--leagues" not in argv:
        return None
    i = argv.index("--leagues")
    if i + 1 >= len(argv):
        raise SystemExit("usage: --leagues EPL,LaLiga,...")
    return {x.strip() for x in argv[i + 1].split(",") if x.strip()}


def main():
    league_filter = parse_leagues(sys.argv)
    if "--validate-only" in sys.argv:
        payload = json.loads(OUT.read_text(encoding="utf-8"))
        stadiums = payload.get("stadiums") or []
        sync_name_zh_from_labels(stadiums)
        apply_fact_overrides(stadiums)
        sync_intro_zh_from_detail(stadiums)
        for stadium in stadiums:
            if stadium.get("detail"):
                _normalize_detail_zh_qiuhui(stadium["detail"])
        assert_football_stadium_name_zh_catalog(stadiums)
        validate_football_stories(stadiums)
        n = sum(1 for s in payload["stadiums"] if s.get("detail"))
        print("validate-only ok", "with detail", n, "of", len(payload["stadiums"]))
        return

    payload = json.loads(OUT.read_text(encoding="utf-8"))
    sync_name_zh_from_labels(payload["stadiums"])
    name_overrides = load_name_zh_overrides()
    for stadium in payload["stadiums"]:
        apply_catalog_name_overrides(stadium, name_overrides)
    apply_fact_overrides(payload["stadiums"])
    merged = 0
    for stadium in payload["stadiums"]:
        if league_filter and stadium.get("league") not in league_filter:
            continue
        path = STORY_DIR / f"{stadium['id']}.json"
        if not path.exists():
            continue
        stadium.pop("fullStory", None)
        raw = load_story_raw(stadium["id"])
        stadium["detail"] = load_story(stadium["id"])
        _normalize_detail_zh_qiuhui(stadium["detail"])
        apply_story_name_zh(stadium, raw)
        merged += 1
    sync_name_zh_from_labels(payload["stadiums"])
    sync_intro_zh_from_detail(payload["stadiums"])
    reconcile_intro_capacity(payload["stadiums"])
    assert_football_stadium_name_zh_catalog(payload["stadiums"])
    validate_football_stories(payload["stadiums"])
    OUT.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print("merged", merged, "football stadiums with detail")


if __name__ == "__main__":
    main()