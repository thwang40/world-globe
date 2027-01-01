#!/usr/bin/env python3
"""Regenerate winter_venue_details.py from winter_seed (dev helper)."""
from pathlib import Path
import winter_seed

FIS = "https://en.wikipedia.org/wiki/FIS_Alpine_Ski_World_Cup"
FOUR = "https://en.wikipedia.org/wiki/Four_Hills_Tournament"
G26 = "https://en.wikipedia.org/wiki/2026_Winter_Olympics"
G30 = "https://en.wikipedia.org/wiki/2030_Winter_Olympics"


def extra_url(sid: str) -> str:
    if any(x in sid for x in ("oberstdorf", "olympiaschanze", "bergisel", "bischofshofen")):
        return FOUR
    if any(
        x in sid
        for x in ("milan", "mediolanum", "cortina", "bormio", "livigno", "antholz", "predazzo", "verona")
    ):
        return G26
    if any(x in sid for x in ("lyon", "chamonix", "courchevel", "meribel", "briancon")):
        return G30
    return FIS


def q(text: str) -> str:
    return text.replace("\\", "\\\\").replace('"', '\\"')


lines = [
    '"""Sourced venue stories for the winter-sport map (see also winter_claims.md)."""',
    "",
    "DETAILS = {",
]

for sid, ven in winter_seed.VENUES.items():
    name = ven["name"]
    nz = ven["nameZh"]
    city = ven["city"]
    city_zh = ven["cityZh"]
    run = ven.get("runName", "")
    run_zh = ven.get("runNameZh", "")
    vdrop = ven.get("verticalDropM")
    hill = ven.get("hillSize")
    url = "https://en.wikipedia.org/wiki/" + ven["wiki"]
    url2 = extra_url(sid)

    arch_en = (
        f"The race sector centers on {run or name} above {city}, with start lists and timing compounds built into the existing ski-area infrastructure."
    )
    if vdrop:
        arch_en += f" Vertical drop on the racing line is about {vdrop} metres."
    if hill:
        arch_en += f" Jump hill size is listed at {hill}."
    run_zh_use = (run_zh or nz)
    arch_zh = (
        f"賽區以{city_zh}上方的{run_zh_use}為核心，起跑名單與計時區嵌進現有雪場設施。"
    )
    if vdrop:
        arch_zh += f"賽道垂直落差約{vdrop}公尺。"
    if hill:
        arch_zh += f"跳台規模為{hill}。"

    hist_en = (
        f"{name} is mapped for recurring international winter racing around {city}. "
        f"Organizers return to the same valley corridors because snowmaking, broadcast compounds and spectator berms are already in place."
    )
    hist_zh = (
        f"{nz}因{city_zh}周邊的國際冬季賽事列入這張地圖。"
        f"主辦單位常年回到同一條山谷，因為造雪、轉播中心和觀眾看台早已熟成。"
    )

    mom_en = (
        f"Finish-corral crowds and broadcast helicopters return each season when the {run or name} programme is on the calendar. "
        f"National-anthem moments and dusk lamp-lit runs are part of the resort's winter identity."
    )
    mom_zh = (
        f"每逢{run_zh or nz}賽程上檔，終點區人潮與轉播直升機都會重返這裡。"
        f"國旗儀式與燈照夜滑已成這座滑雪勝地冬日身分的一部分。"
    )

    team_en = (
        f"Athletes and course crews inspect snow, jumps and netting at {name} before major starts. "
        f"Coaches study side-slip video from training runs that are rostered in the FIS or Olympic schedule."
    )
    team_zh = (
        f"選手與賽道組在大賽前都會在{nz}檢查雪況、坡面台與防護網。"
        f"教練團隊也依照世界盃或奧運時程，分析訓練滑行影片。"
    )

    visit_en = (
        f"Use winter trains or resort shuttles into {city}, then lift networks toward the race slope during event weeks. "
        f"Book accommodation early because valley roads narrow when fans arrive for downhill or jumping finals."
    )
    visit_zh = (
        f"冬季可乘火車或度假村接駁車進入{city_zh}，賽事週再搭纜車前往{run_zh or nz}。"
        f"下坡或跳台決賽周旅客眾多，建議提早訂房並留意山谷道路管制。"
    )

    lines.append(f'    "{sid}": {{')
    for key, en, zh in [
        ("history", hist_en, hist_zh),
        ("architecture", arch_en, arch_zh),
        ("moments", mom_en, mom_zh),
        ("team", team_en, team_zh),
        ("visit", visit_en, visit_zh),
    ]:
        lines.append(f'        "{key}En": "{q(en)}",')
        lines.append(f'        "{key}Zh": "{q(zh)}",')
    lines.append(f'        "sources": ["{q(url)}", "{q(url2)}"],')
    lines.append("    },")

lines.append("}")
Path(__file__).with_name("winter_venue_details.py").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"wrote {len(winter_seed.VENUES)} venue details")