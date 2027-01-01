#!/usr/bin/env python3
"""Build scripts/football-catalog.json from Wikipedia season pages + TFPL manual tables."""
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEAGUES_PATH = ROOT / "scripts/football-leagues.json"
ZH_OVERRIDES = json.loads(
    (ROOT / "scripts/football-team-zh-overrides.json").read_text(encoding="utf-8")
)
WIKI_ALIASES = json.loads(
    (ROOT / "scripts/football-wiki-aliases.json").read_text(encoding="utf-8")
)
MLS_CONF_PATH = ROOT / "scripts/football-mls-conferences.json"
OUT = ROOT / "scripts/football-catalog.json"
STADIUM_WIKI_BY_ID = ROOT / "scripts/football-stadium-wiki-by-id.json"
UA = "WorldGlobeLearn/1.0 (educational football stadium dataset)"

sys.path.insert(0, str(ROOT / "scripts"))
from football_team_zh import team_name_zh  # noqa: E402


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(8):
        try:
            with urllib.request.urlopen(req, timeout=90) as resp:
                return json.loads(resp.read())
        except Exception:
            time.sleep(1.2 * (attempt + 1))
    raise RuntimeError(f"fetch failed: {url[:100]}")


def wiki_wikitext(title):
    data = fetch(
        "https://en.wikipedia.org/w/api.php?"
        + urllib.parse.urlencode(
            {"action": "parse", "page": title, "prop": "wikitext", "format": "json"}
        )
    )
    if "error" in data:
        raise KeyError(title, data["error"].get("info"))
    return data["parse"]["wikitext"]["*"]


def normalize_season_label(s):
    if not s:
        return ""
    return s.strip().replace("-", "–")


def season_from_wiki_title(title):
    t = normalize_season_label(title)
    m = re.match(r"^(\d{4}–\d{2}|\d{4})\b", t)
    return m.group(1) if m else ""


def season_from_wikitext(wt):
    for pat in (
        r"\|\s*season\s*=\s*\[\[([^\]|]+)",
        r"\|\s*season\s*=\s*([^\n|}\]]+)",
    ):
        m = re.search(pat, wt, re.I)
        if m:
            raw = m.group(1).strip()
            raw = re.sub(r"\{\{[^}]+\}\}", "", raw).strip()
            m2 = re.match(r"(\d{4}–\d{2}|\d{4})", normalize_season_label(raw))
            if m2:
                return m2.group(1)
    return ""


def assert_page_season(lid, expected_season, wiki_title, wt):
    expected = normalize_season_label(expected_season)
    title_norm = normalize_season_label(wiki_title)
    parsed = normalize_season_label(season_from_wikitext(wt) or season_from_wiki_title(wiki_title))
    if not parsed:
        if expected and expected in title_norm:
            return
        raise RuntimeError(f"{lid}: could not parse season from {wiki_title}")
    if parsed != expected:
        raise RuntimeError(
            f"{lid}: Wikipedia page season {parsed!r} != label {expected!r} ({wiki_title})"
        )


def slug(s, max_len=64):
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s.strip().lower()).strip("-")
    return s[:max_len] or "x"


def normalize_stadium_wiki(title):
    return WIKI_ALIASES.get(title, title)


VENUE_TITLE_HINTS = (
    "stadium",
    "park",
    "arena",
    "field",
    "ground",
    "stade",
    "estádio",
    "estadio",
    "stadion",
)


def looks_like_venue_title(title):
    t = (title or "").lower()
    return any(h in t for h in VENUE_TITLE_HINTS)


def is_probable_football_club(team_w, team_n):
    tw = (team_w or "").strip()
    tn = (team_n or tw).strip()
    if tw.startswith(("Estadio ", "Estadi ", "El Gigante de ")):
        return False
    if "camp nou" in tw.lower() or tw in (
        "Estadi Johan Cruyff",
        "BC Place",
        "BMO Field",
        "BMO Stadium",
    ):
        return False
    if re.match(r"^Stade ", tw):
        return True
    low = f"{tw} {tn}".lower()
    if re.match(r"^(club|clube)\s", low):
        return True
    club_markers = (
        " f.c.",
        " fc",
        " cf",
        " sc",
        " afc",
        " united",
        " city",
        " club",
        " atlético",
        " atletico",
        " calcio",
        " sport",
        " athletic",
        " wanderers",
        " rovers",
        " hotspur",
        " albion",
        " deportivo",
        " chivas",
        " galaxy",
        " dynamo",
        " timbers",
        " sounders",
        " whitecaps",
        " antlers",
        " verdy",
        " grampus",
        " sanga",
        " marinos",
    )
    if any(m in low for m in club_markers):
        return True
    if looks_like_venue_title(tw) and not tw.endswith(" FC"):
        return False
    if tw.endswith(" Stadium") or tn.endswith(" Stadium"):
        return False
    return True


def filter_by_team_order(wt, rows):
    """Drop footnote venues when the season page lists participating clubs via team_order."""
    m = re.search(r"\|team_order\s*=\s*([^|\n]+)", wt)
    if not m:
        return rows
    codes = [c.strip() for c in m.group(1).split(",") if c.strip()]
    allowed = set()
    for code in codes:
        mm = re.search(rf"\|name_{re.escape(code)}=\[\[([^\]|]+)", wt)
        if mm:
            allowed.add(mm.group(1).strip())
    if len(allowed) < 12:
        return rows
    filtered = [r for r in rows if r["team_wiki"] in allowed]
    return filtered if len(filtered) == len(allowed) else rows


def dedupe_club_rows(rows):
    """One row per team_wiki; keep the venue with the largest listed capacity."""
    best = {}
    for row in rows:
        tw = row["team_wiki"]
        if not is_probable_football_club(tw, row.get("team_name")):
            continue
        cap = row.get("capacity") or 0
        prev = best.get(tw)
        if prev is None or cap > (prev.get("capacity") or 0):
            best[tw] = row
    return list(best.values())


def clean_wiki_cell(raw):
    sys.path.insert(0, str(ROOT / "scripts"))
    from sports_wiki_common import clean_location_cell

    t = clean_location_cell(raw)
    t = re.sub(r"<hr\s*/?>", " / ", t, flags=re.I)
    if " / " in t:
        t = t.split(" / ")[0].strip()
    return t


def wiki_link_title(cell):
    if not cell:
        return None, None
    raw = cell.strip()
    m_link = re.search(r"\[\[([^|\]]+)(?:\|([^\]]+))?\]\]", raw)
    if m_link:
        return m_link.group(1).strip(), (m_link.group(2) or m_link.group(1)).strip()
    cell = clean_wiki_cell(cell)
    if not cell:
        return None, None
    parts = cell.split(" / ")
    cell = parts[0].strip()
    m = re.match(r"\[\[([^|\]]+)(?:\|([^\]]+))?\]\]", cell)
    if m:
        return m.group(1).strip(), (m.group(2) or m.group(1)).strip()
    m = re.search(r"\[\[([^|\]]+)(?:\|([^\]]+))?\]\]", cell)
    if m:
        return m.group(1).strip(), (m.group(2) or m.group(1)).strip()
    return None, None


def parse_capacity(cell):
    cell = clean_wiki_cell(cell)
    m = re.search(r"([\d,]{2,6})", cell.replace("–", "-"))
    if m:
        return int(m.group(1).replace(",", ""))
    return None


def parse_matrix_stadium_table(wt):
    """K League style: header row of clubs, then stadium + capacity rows per block."""
    si = wt.find("=== Stadiums")
    if si < 0:
        return []
    chunk = wt[si:]
    i1 = chunk.find('{| class="wikitable')
    i2 = chunk.find('{|class="wikitable')
    if i1 < 0 and i2 < 0:
        return []
    i = min(x for x in (i1, i2) if x >= 0)
    block_lines = []
    for line in chunk[i:].split("\n"):
        block_lines.append(line)
        if line.strip() == "|}":
            break
    block = "\n".join(block_lines)
    rows = []
    teams = []
    pending = []
    for line in block.split("\n"):
        line = line.strip()
        if line.startswith("!") and "[[" in line:
            teams = []
            for part in line.split("!")[1:]:
                tw, tn = wiki_link_title(part)
                if tw:
                    teams.append((tw, tn))
            pending = []
            continue
        if line.startswith("|") and "Capacity:" not in line and "[[" in line:
            pending = []
            for part in line.split("|")[1:]:
                sw, sn = wiki_link_title(part)
                if sw and not sw.startswith("File:"):
                    pending.append((sw, sn))
            venue_ok = pending and any(
                h in pending[0][0].lower()
                for h in ("stadium", "field", "arena", "park", "ground")
            )
            if teams and pending and len(teams) == len(pending) and venue_ok:
                for (tw, tn), (sw, sn) in zip(teams, pending):
                    rows.append(
                        {
                            "team_wiki": tw,
                            "team_name": tn or tw,
                            "location": "",
                            "stadium_wiki": sw,
                            "stadium_name": sn or sw,
                            "capacity": None,
                        }
                    )
            continue
        if "Capacity:" in line:
            caps = []
            for part in line.split("|")[1:]:
                caps.append(parse_capacity(part))
            if rows and caps:
                start = len(rows) - len(caps)
                for j, cap in enumerate(caps):
                    if cap and start + j < len(rows):
                        rows[start + j]["capacity"] = cap
    return rows


def _collect_team_stadium_rows(wt):
    """Scan all wikitables; return list of row dicts from the best stadium table."""
    candidates = []
    idx = 0
    while True:
        i1 = wt.find('{| class="wikitable', idx)
        i2 = wt.find('{|class="wikitable', idx)
        if i1 < 0 and i2 < 0:
            break
        i = min(x for x in (i1, i2) if x >= 0)
        block_lines = []
        for line in wt[i:].split("\n"):
            block_lines.append(line)
            if line.strip() == "|}":
                break
        if not block_lines:
            break
        block = "\n".join(block_lines)
        idx = i + len(block)
        header_line = block[:800].lower()
        has_team = "team" in header_line or "club" in header_line
        has_venue = any(
            k in header_line for k in ("stadium", "venue", "ground", "arena")
        )
        if not has_team or not has_venue:
            continue
        if any(
            x in header_line
            for x in (
                "manager",
                "goals",
                "points",
                "player",
                "relegated",
                "qualification",
                "chairman",
                "kit maker",
            )
        ):
            continue
        if "position" in header_line and "points" in header_line:
            continue
        rows = []
        cells_row = []
        carry_stadium = None
        carry_capacity = None
        carry_loc = None

        def append_club_row(team_w, team_n, stadium_w, stadium_n, cap, location):
            if not team_w or not stadium_w:
                return
            if not is_probable_football_club(team_w, team_n):
                return
            stadium_w = normalize_stadium_wiki(stadium_w)
            if stadium_w.lower() in {
                "grass",
                "natural",
                "artificial",
                "artificial turf",
                "hybrid",
                "hybrid grass",
            }:
                return
            rows.append(
                {
                    "team_wiki": team_w,
                    "team_name": team_n or team_w,
                    "location": location or carry_loc or "",
                    "stadium_wiki": stadium_w,
                    "stadium_name": stadium_n or stadium_w,
                    "capacity": cap,
                }
            )

        def flush_cells():
            nonlocal carry_stadium, carry_capacity, carry_loc
            if len(cells_row) == 4:
                tw0, tn0 = wiki_link_title(cells_row[0])
                sw, sn = wiki_link_title(cells_row[1])
                tw2, _ = wiki_link_title(cells_row[2])
                tw2_l = (tw2 or "").lower()
                if (
                    tw0
                    and sw
                    and looks_like_venue_title(sw)
                    and tw2_l
                    in {
                        "grass",
                        "natural",
                        "artificial",
                        "artificial turf",
                        "hybrid",
                        "hybrid grass",
                    }
                ):
                    cap = parse_capacity(cells_row[3])
                    append_club_row(tw0, tn0, sw, sn, cap, carry_loc)
                    cells_row.clear()
                    return
            if len(cells_row) < 3:
                if len(cells_row) == 1 and carry_stadium:
                    team_w, team_n = wiki_link_title(cells_row[0])
                    stadium_w, stadium_n = carry_stadium
                    append_club_row(
                        team_w, team_n, stadium_w, stadium_n, carry_capacity, carry_loc
                    )
                elif len(cells_row) == 2:
                    team_w, team_n = wiki_link_title(cells_row[0])
                    stadium_w, stadium_n = wiki_link_title(cells_row[1])
                    if team_w and stadium_w and looks_like_venue_title(stadium_w):
                        append_club_row(
                            team_w, team_n, stadium_w, stadium_n, None, carry_loc
                        )
                elif len(cells_row) == 3:
                    team_w, team_n = wiki_link_title(cells_row[0])
                    stadium_w, stadium_n = wiki_link_title(cells_row[1])
                    cap = parse_capacity(cells_row[2])
                    if team_w and stadium_w and looks_like_venue_title(stadium_w):
                        append_club_row(
                            team_w, team_n, stadium_w, stadium_n, cap, carry_loc
                        )
                cells_row.clear()
                return
            off = 1 if cells_row and re.match(r"^\d+$", cells_row[0]) else 0
            team_w, team_n = wiki_link_title(cells_row[off])
            if not team_w:
                return
            cells = cells_row[off:]
            venue_hints = ("stadium", "park", "arena", "field", "ground", "stade")

            def looks_like_venue(title):
                t = (title or "").lower()
                return any(h in t for h in venue_hints)

            tw2, tn2 = wiki_link_title(cells[2]) if len(cells) > 2 else (None, None)
            tw3, tn3 = wiki_link_title(cells[3]) if len(cells) > 3 else (None, None)
            if len(cells) >= 6 and looks_like_venue(tw2 or tn2):
                loc_cell = cells[1]
                stadium_cell = cells[2]
                cap_cell = cells[3]
            elif len(cells) >= 6 and looks_like_venue(tw3 or tn3):
                loc_cell = cells[1]
                stadium_cell = cells[3]
                cap_cell = cells[5]
            elif len(cells) == 5 and looks_like_venue(
                wiki_link_title(cells[3])[0] or ""
            ):
                loc_cell = cells[1]
                stadium_cell = cells[3]
                cap_cell = cells[4]
            elif len(cells) == 4:
                tw1, t1 = wiki_link_title(cells[1])
                tw2, t2 = wiki_link_title(cells[2])
                tw2_l = (tw2 or t2 or "").lower()
                surf = tw2_l in {
                    "grass",
                    "natural",
                    "artificial",
                    "artificial turf",
                    "hybrid",
                    "hybrid grass",
                }
                if looks_like_venue(tw1 or t1) and surf:
                    loc_cell = carry_loc or ""
                    stadium_cell = cells[1]
                    cap_cell = cells[3]
                elif looks_like_venue(tw1 or t1) and not looks_like_venue(tw2 or t2):
                    loc_cell = carry_loc or ""
                    stadium_cell = cells[1]
                    cap_cell = cells[3]
                elif looks_like_venue(tw1 or t1):
                    loc_cell = ""
                    stadium_cell = cells[1]
                    cap_cell = cells[2]
                else:
                    loc_cell = cells[1]
                    stadium_cell = cells[2]
                    cap_cell = cells[3]
            elif len(cells) >= 4:
                tw2, _ = wiki_link_title(cells[2])
                tw1, t1 = wiki_link_title(cells[1])
                if looks_like_venue(tw2) or looks_like_venue(t1):
                    if looks_like_venue(t1) and not looks_like_venue(tw2):
                        loc_cell = ""
                        stadium_cell = cells[1]
                        cap_cell = cells[2]
                    else:
                        loc_cell = cells[1]
                        stadium_cell = cells[2]
                        cap_cell = cells[3]
                else:
                    loc_cell = cells[1]
                    stadium_cell = cells[2]
                    cap_cell = cells[3]
            else:
                loc_cell = ""
                stadium_cell = cells[1]
                cap_cell = cells[2]
            stadium_w, stadium_n = wiki_link_title(stadium_cell)
            cap = parse_capacity(cap_cell)
            if not stadium_w and carry_stadium:
                stadium_w, stadium_n = carry_stadium
                if cap is None:
                    cap = carry_capacity
            if not stadium_w:
                return
            if not is_probable_football_club(team_w, team_n):
                return
            location = clean_wiki_cell(loc_cell)
            location = re.sub(r"\[\[([^|\]]+)(?:\|[^\]]+)?\]\]", r"\1", location)
            carry_loc = location
            stadium_w = normalize_stadium_wiki(stadium_w)
            if stadium_w.lower() in {
                "grass",
                "natural",
                "artificial",
                "artificial turf",
                "hybrid",
                "hybrid grass",
            }:
                return
            carry_stadium = (stadium_w, stadium_n)
            carry_capacity = cap
            append_club_row(team_w, team_n, stadium_w, stadium_n, cap, location)

        for line in block.split("\n"):
            line = line.strip()
            if line.startswith("|") and "||" in line and not line.startswith("|}"):
                inner = line.lstrip("|").strip()
                parts = [p.strip() for p in inner.split("||") if p.strip()]
                if len(parts) >= 3:
                    flush_cells()
                    cells_row = parts
                    flush_cells()
                    cells_row = []
                    continue
            if line.startswith("|}"):
                flush_cells()
                break
            if line.startswith("!"):
                if "scope=row" in line and "[[" in line:
                    m_row = re.search(r"scope=row\|(.+)$", line)
                    if m_row:
                        line = "|" + m_row.group(1).strip()
                    else:
                        continue
                else:
                    continue
            if line == "|-":
                flush_cells()
                cells_row = []
                continue
            if line.startswith("|") and not line.startswith("|}"):
                if "||" in line[1:]:
                    parts = [c.strip() for c in line[1:].split("||") if c.strip()]
                    if len(parts) >= 3:
                        flush_cells()
                        cells_row = parts
                        flush_cells()
                        cells_row = []
                        continue
                cell = line[1:].strip()
                if cell and cell != "-":
                    cells_row.append(cell)
        flush_cells()
        if rows:
            candidates.append(dedupe_club_rows(rows))
    if not candidates:
        return []
    return max(candidates, key=len)


def parse_team_stadium_table(wt):
    """Return list of dicts: team_wiki, team_name, location, stadium_wiki, stadium_name, capacity."""
    for marker in (
        "=== Stadiums and locations ===",
        "===Stadiums and locations===",
        "=== Stadiums  ===",
        "=== Stadiums ===",
        "===Stadiums===",
        "== Stadiums ==",
    ):
        si = wt.find(marker)
        if si >= 0:
            part = _collect_team_stadium_rows(wt[si:])
            if part and len(part) >= 8:
                return part
    return _collect_team_stadium_rows(wt)


def mls_conferences():
    return json.loads(MLS_CONF_PATH.read_text(encoding="utf-8"))


def short_zh_title(zh_title):
    if not zh_title:
        return ""
    t = zh_title.strip()
    for suf in (
        "足球俱樂部",
        "足球俱乐部",
        "體育會",
        "体育会",
        "足球會",
        "足球队",
        "足球隊",
        "俱乐部",
        "俱樂部",
    ):
        if t.endswith(suf):
            t = t[: -len(suf)].strip()
    t = re.sub(r"\s*F\.C\.\s*$", "", t, flags=re.I)
    t = re.sub(r"\s*FC\s*$", "", t, flags=re.I)
    return t.strip() or zh_title


def merge_duplicate_stadiums(stadium_defs, stadium_teams, teams):
    """Merge stadium entries that share one venue (e.g. San Siro / Meazza)."""
    canonical = {
        "std-stadio-giuseppe-meazza": "std-san-siro",
        "std-majmaah-sports-city-stadium": "std-al-majma-ah-sports-city-stadium",
    }
    for old_sid, new_sid in canonical.items():
        if old_sid not in stadium_defs or new_sid not in stadium_defs:
            continue
        for tid in stadium_teams.pop(old_sid, []):
            stadium_teams.setdefault(new_sid, [])
            if tid not in stadium_teams[new_sid]:
                stadium_teams[new_sid].append(tid)
        for t in teams:
            if t.get("stadiumId") == old_sid:
                t["stadiumId"] = new_sid
        del stadium_defs[old_sid]
        if len(stadium_teams.get(new_sid, [])) > 1:
            stadium_defs[new_sid]["sharedVenue"] = True


def fetch_zh_titles(en_titles):
    zh = {}
    titles = list(dict.fromkeys(en_titles))
    for i in range(0, len(titles), 40):
        batch = titles[i : i + 40]
        data = fetch(
            "https://en.wikipedia.org/w/api.php?"
            + urllib.parse.urlencode(
                {
                    "action": "query",
                    "titles": "|".join(batch),
                    "prop": "langlinks",
                    "lllang": "zh",
                    "lllimit": "max",
                    "format": "json",
                }
            )
        )
        for page in data.get("query", {}).get("pages", {}).values():
            en = page.get("title")
            for ll in page.get("langlinks", []):
                if ll.get("lang") == "zh":
                    zh[en] = short_zh_title(ll.get("*", ""))
        time.sleep(0.15)
    return zh


def parse_tfpl(wt_main):
    """Teams + stadiums tables on Taiwan Football Premier League."""
    teams_tbl = parse_team_stadium_table(wt_main.replace("Stadiums", "X"))
    # Teams table has no stadium column — parse teams block manually
    team_rows = []
    i = wt_main.find("Teams (2026")
    if i < 0:
        i = wt_main.find("Teams (2025")
    if i >= 0:
        block = wt_main[i : i + 6000]
        for line in block.split("\n"):
            if not line.strip().startswith("|") or "[[" not in line:
                continue
            cells = [c.strip() for c in line.split("|")[1:]]
            if not cells:
                continue
            tw, tn = wiki_link_title(cells[0])
            if not tw or tw == "Team":
                continue
            zh = cells[1] if len(cells) > 1 else ""
            zh = clean_wiki_cell(zh)
            base = cells[2] if len(cells) > 2 else ""
            base = re.sub(r"\[\[([^|\]]+)(?:\|[^\]]+)?\]\]", r"\1", clean_wiki_cell(base))
            team_rows.append({"team_wiki": tw, "team_name": tn, "name_zh": zh, "location": base})

    stadium_rows = []
    si = wt_main.find("==Stadiums==")
    if si >= 0:
        block = wt_main[si : si + 12000]
        end = block.find("===Former stadiums===")
        if end > 0:
            block = block[:end]
        in_row = False
        for line in block.split("\n"):
            line = line.strip()
            if line.startswith("{|"):
                in_row = True
                continue
            if line.startswith("|}"):
                break
            if not in_row or not line.startswith("|") or line.startswith("!"):
                continue
            cells = [c.strip() for c in line.split("|")[1:]]
            if len(cells) < 3:
                continue
            sw, sn = wiki_link_title(cells[0])
            if not sw or sw == "Stadium":
                continue
            zh_name = clean_wiki_cell(cells[1])
            loc = re.sub(
                r"\[\[([^|\]]+)(?:\|[^\]]+)?\]\]",
                r"\1",
                clean_wiki_cell(cells[2]),
            )
            cap = parse_capacity(cells[3]) if len(cells) > 3 else None
            stadium_rows.append(
                {
                    "stadium_wiki": sw,
                    "stadium_name": sn or sw,
                    "name_zh": zh_name,
                    "location": loc,
                    "capacity": cap,
                }
            )

    # 2025-26 season page for team->venue mapping
    try:
        wt_season = wiki_wikitext("2025–26 Taiwan Football Premier League")
    except KeyError:
        wt_season = ""
    venue_map = {}
    if wt_season:
        for row in parse_team_stadium_table(wt_season) or []:
            venue_map[row["team_wiki"]] = row

    note_en = (
        "Taiwan Football Premier League (TFPL) is a semi-professional men's league; "
        "clubs often share municipal or university grounds."
    )
    note_zh = (
        "台灣企業甲級足球聯賽（TFPL）為半職業男子聯賽；"
        "多數球隊共用縣市政府或校園足球場，並無專屬全天候主場。"
    )
    return team_rows, stadium_rows, venue_map, note_en, note_zh


def main():
    leagues_meta = json.loads(LEAGUES_PATH.read_text(encoding="utf-8"))
    teams = []
    stadium_defs = {}
    stadium_teams = {}
    league_seasons = {}
    mls_conf = mls_conferences()

    all_team_wiki = []

    for lg in leagues_meta:
        lid = lg["id"]
        league_seasons[lid] = lg["season"]
        if lg.get("manual") and lid == "TFPL":
            tfpl_rows = json.loads(
                (ROOT / "scripts/football-tfpl.json").read_text(encoding="utf-8")
            )
            note_en = (
                "Taiwan Football Premier League (TFPL) is a semi-professional men's league; "
                "clubs often share municipal or university grounds."
            )
            note_zh = (
                "台灣企業甲級足球聯賽（TFPL）為半職業男子聯賽；"
                "多數球隊共用縣市政府或校園足球場，並無專屬全天候主場。"
            )
            for tr in tfpl_rows:
                tw = tr["teamWiki"]
                sw = tr["stadiumWiki"]
                sid = f"std-{slug(sw)}"
                if sid not in stadium_defs:
                    stadium_defs[sid] = {
                        "id": sid,
                        "league": lid,
                        "wiki": sw,
                        "name": tr.get("stadiumName") or sw,
                        "nameZh": tr.get("stadiumNameZh") or tr.get("stadiumName") or sw,
                        "city": tr.get("city", ""),
                        "cityZh": tr.get("cityZh", tr.get("city", "")),
                        "country": "TW",
                        "opened": None,
                        "capacity": tr.get("capacity"),
                        "surface": "grass",
                        "roof": "open",
                        "sharedVenue": bool(tr.get("shared")),
                        "noteEn": note_en,
                        "noteZh": note_zh,
                    }
                tid = f"tfpl-{slug(tw)}"
                teams.append(
                    {
                        "id": tid,
                        "league": lid,
                        "season": lg["season"],
                        "name": tr["name"],
                        "nameZh": ZH_OVERRIDES.get(tw) or tr.get("nameZh") or tr["name"],
                        "teamWiki": tw,
                        "stadiumId": sid,
                        "country": "TW",
                        "semiPro": True,
                    }
                )
                stadium_teams.setdefault(sid, []).append(tid)
                all_team_wiki.append(tw)
            for sid in {f"std-{slug(tr['stadiumWiki'])}" for tr in tfpl_rows}:
                if len(stadium_teams.get(sid, [])) > 1:
                    stadium_defs[sid]["sharedVenue"] = True
            print("parse TFPL manual", len(tfpl_rows), "clubs")
            continue

        title = lg["wiki"]
        print("parse", lid, title)
        wt = wiki_wikitext(title)
        assert_page_season(lid, lg["season"], title, wt)
        manual_k = ROOT / "scripts/football-kleague1.json"
        if lg.get("matrixStadiums") and manual_k.exists():
            rows = []
            for tr in json.loads(manual_k.read_text(encoding="utf-8")):
                rows.append(
                    {
                        "team_wiki": tr["teamWiki"],
                        "team_name": tr["name"],
                        "location": "",
                        "stadium_wiki": tr["stadiumWiki"],
                        "stadium_name": tr["stadiumWiki"],
                        "capacity": tr.get("capacity"),
                    }
                )
        elif lg.get("matrixStadiums"):
            rows = parse_matrix_stadium_table(wt)
        else:
            rows = parse_team_stadium_table(wt)
            if not rows:
                si = wt.find("=== Stadiums")
                if si >= 0:
                    rows = parse_team_stadium_table(wt[si:])
        if not rows:
            raise RuntimeError(f"No team/stadium table for {lid} ({title})")
        rows = dedupe_club_rows(rows)
        if lid == "LaLiga":
            rows = filter_by_team_order(wt, rows)
            rows = [
                r
                for r in rows
                if r["team_wiki"] not in ("Leganés", "CD Leganés")
                and r.get("team_name") != "Leganés"
            ]
        elif lid in ("Série A", "Liga Profesional"):
            season_wikis = {
                m.group(1).strip()
                for m in re.finditer(r"\|name_\w+=\[\[([^\]|]+)", wt)
            }
            if len(season_wikis) >= 18:
                filtered = [r for r in rows if r["team_wiki"] in season_wikis]
                if len(filtered) >= len(season_wikis):
                    rows = filtered
        for row in rows:
            tw = row["team_wiki"]
            sw = normalize_stadium_wiki(row["stadium_wiki"])
            sid = f"std-{slug(sw)}"
            if sid not in stadium_defs:
                city = row["location"] or ""
                stadium_defs[sid] = {
                    "id": sid,
                    "league": lid,
                    "wiki": sw,
                    "name": row["stadium_name"],
                    "nameZh": row["stadium_name"],
                    "city": city,
                    "cityZh": city,
                    "country": lg["country"],
                    "opened": None,
                    "capacity": row.get("capacity"),
                    "surface": "grass",
                    "roof": "open",
                    "sharedVenue": False,
                }
            elif row.get("capacity") and not stadium_defs[sid].get("capacity"):
                stadium_defs[sid]["capacity"] = row["capacity"]
            prefix = slug(lid)
            tid = f"{prefix}-{slug(tw)}"
            rec = {
                "id": tid,
                "league": lid,
                "season": lg["season"],
                "name": row["team_name"],
                "nameZh": row["team_name"],
                "teamWiki": tw,
                "stadiumId": sid,
                "country": lg["country"],
            }
            if lid == "MLS":
                conf = mls_conf.get(tw)
                if conf:
                    rec["conference"] = conf
            teams.append(rec)
            stadium_teams.setdefault(sid, []).append(tid)
            all_team_wiki.append(tw)
        time.sleep(0.2)

    for sid, tids in stadium_teams.items():
        if len(tids) > 1:
            stadium_defs[sid]["sharedVenue"] = True

    if STADIUM_WIKI_BY_ID.exists():
        for sid, wiki_title in json.loads(
            STADIUM_WIKI_BY_ID.read_text(encoding="utf-8")
        ).items():
            if sid in stadium_defs:
                stadium_defs[sid]["wiki"] = wiki_title

    zh_map = fetch_zh_titles(all_team_wiki)
    for t in teams:
        tw = t.get("teamWiki")
        if not tw:
            continue
        if tw in ZH_OVERRIDES:
            t["nameZh"] = ZH_OVERRIDES[tw]
        elif zh_map.get(tw):
            t["nameZh"] = zh_map[tw]
        t["nameZh"] = team_name_zh(t["id"], t["name"], t.get("nameZh"), tw)
        t.pop("teamWiki", None)

    merge_duplicate_stadiums(stadium_defs, stadium_teams, teams)

    payload = {
        "leagueSeasons": league_seasons,
        "teams": teams,
        "stadiums": list(stadium_defs.values()),
        "stadiumTeams": stadium_teams,
    }
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(
        f"Wrote {OUT}: {len(teams)} teams, {len(stadium_defs)} stadiums, "
        f"{sum(1 for s in stadium_defs.values() if s.get('sharedVenue'))} shared venues"
    )


if __name__ == "__main__":
    main()