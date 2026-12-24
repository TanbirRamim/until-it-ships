"""Turn index.json into README tables, an SVG chart and the static site."""
from __future__ import annotations

import datetime as dt
import html
import json
import re
from pathlib import Path

BEGIN, END = "<!-- BEGIN INDEX -->", "<!-- END INDEX -->"

AGENT_COLORS = {  # validated categorical set, readable on light and dark
    "claude-code": "#d97757",
    "codex": "#3b82f6",
    "gemini-cli": "#16a34a",
    "opencode": "#a855f7",
    "copilot-cli": "#64748b",
}

T = {
    "en": {
        "agent_rows": "Most-wanted open issues",
        "col_votes": "👍",
        "col_problem": "Problem",
        "col_fixes": "Community fixes linked in the thread",
        "none": "_none yet_",
        "vendor": "_only the vendor can fix this_",
        "open_for": "open {age}",
        "more": "…and {n} more on [the site]({site}).",
        "shipped": "Shipped recently: you may not need the workaround any more",
        "shipped_intro": "Closed as completed in the last {days} days. Check the changelog, then remove the workaround.",
        "col_agent": "Agent",
        "col_closed": "Closed",
        "declined": "Declined upstream: the workaround is the only way",
        "declined_intro": "Closed as *not planned* in the last {days} days.",
        "nofix": "Wanted, with no fix yet",
        "nofix_intro": "The most-upvoted open issues where nobody has linked a tool. If you build one, post it in the issue: it shows up here the next day.",
        "stats": "Tracking **{issues}** open issues with **{votes:,}** 👍 across {agents} agents. **{fixed}** have at least one community fix; **{unfixed}** have none. Updated {date}.",
        "author": "posted by its author",
        "archived": "archived",
    },
    "zh": {
        "agent_rows": "呼声最高的未解决问题",
        "col_votes": "👍",
        "col_problem": "问题",
        "col_fixes": "讨论串里的社区修复",
        "none": "_暂无_",
        "vendor": "_只有官方能解决_",
        "open_for": "已开放 {age}",
        "more": "……另有 {n} 个，见[网站]({site})。",
        "shipped": "最近已上线：你可能不再需要这个变通方案",
        "shipped_intro": "过去 {days} 天内以“已完成”关闭。先看更新日志，再移除变通方案。",
        "col_agent": "工具",
        "col_closed": "关闭于",
        "declined": "官方不计划修复：变通方案是唯一办法",
        "declined_intro": "过去 {days} 天内以“不计划”关闭。",
        "nofix": "呼声很高，但还没有修复",
        "nofix_intro": "这些高票问题还没有人贴出工具。如果你做了一个，请贴在 issue 里，第二天就会出现在这里。",
        "stats": "正在跟踪 {agents} 个编程智能体的 **{issues}** 个未解决问题，共 **{votes:,}** 个 👍。其中 **{fixed}** 个至少有一个社区修复，**{unfixed}** 个还没有。更新于 {date}。",
        "author": "作者本人发布",
        "archived": "已归档",
    },
}

SITE_URL = "https://tanbirramim.github.io/until-it-ships/"


def _age(created: str, now: dt.datetime, lang: str) -> str:
    days = (now - dt.datetime.fromisoformat(created.replace("Z", "+00:00"))).days
    if lang == "zh":
        if days < 31:
            return f"{days} 天"
        if days < 365:
            return f"{days // 30} 个月"
        return f"{days / 365:.1f} 年"
    if days < 31:
        return f"{days} d"
    if days < 365:
        return f"{days // 30} mo"
    return f"{days / 365:.1f} yr"


def _md_escape(text: str) -> str:
    text = text.replace("|", "\\|").replace("\n", " ")
    text = re.sub(r"[<>]", "", text)
    return text.replace("[", "\\[").replace("]", "\\]")


def _short(text: str, n: int) -> str:
    text = " ".join(text.split())
    return text if len(text) <= n else text[: n - 1].rstrip() + "…"


def _fix_cell(fixes: list[dict], lang: str, limit: int = 3) -> str:
    shown = [f for f in fixes if not f.get("wide_promo")][:limit]
    if not shown:
        return T[lang]["none"]
    parts = []
    for f in shown:
        stars = "" if f["stars"] is None else f" ★{f['stars']:,}"
        flag = f" ({T[lang]['archived']})" if f["archived"] else ""
        parts.append(f"[{_md_escape(f['name'])}]({f['url']}){stars}{flag}")
    extra = len([f for f in fixes if not f.get("wide_promo")]) - len(shown)
    if extra > 0:
        parts.append(f"+{extra}")
    return " · ".join(parts)


def stats(index: dict) -> dict:
    issues = [i for a in index["agents"] for i in a["issues"]]
    fixed = sum(1 for i in issues if any(not f.get("wide_promo") for f in i["fixes"]))
    return {
        "issues": len(issues),
        "votes": sum(i["upvotes"] for i in issues),
        "agents": len(index["agents"]),
        "fixed": fixed,
        "unfixed": len(issues) - fixed,
    }


def render_markdown(index: dict, lang: str = "en", per_agent: int = 15) -> str:
    t = T[lang]
    now = dt.datetime.fromisoformat(index["generated_at"].replace("Z", "+00:00"))
    s = stats(index)
    out = [t["stats"].format(date=now.date().isoformat(), **s), ""]

    for a in index["agents"]:
        if not a["issues"]:
            continue
        out += [f"### {a['name']}: {t['agent_rows']}", ""]
        out += [f"| {t['col_votes']} | {t['col_problem']} | {t['col_fixes']} |", "|---:|---|---|"]
        for i in a["issues"][:per_agent]:
            title = _md_escape(_short(i["title"], 90))
            age = t["open_for"].format(age=_age(i["created_at"], now, lang))
            cell = t["vendor"] if i.get("vendor_only") and not i["fixes"] else _fix_cell(i["fixes"], lang)
            out.append(f"| {i['upvotes']:,} | [{title}]({i['url']}) <sub>{age}</sub> | {cell} |")
        rest = len(a["issues"]) - per_agent
        if rest > 0:
            out += ["", t["more"].format(n=rest, site=SITE_URL)]
        out.append("")

    shipped = sorted(((a, i) for a in index["agents"] for i in a["shipped"]), key=lambda x: -x[1]["upvotes"])[:12]
    if shipped:
        out += [f"### {t['shipped']}", "", t["shipped_intro"].format(days=index.get("shipped_window_days", 45)), ""]
        out += [f"| {t['col_votes']} | {t['col_agent']} | {t['col_problem']} | {t['col_closed']} |", "|---:|---|---|---|"]
        for a, i in shipped:
            out.append(f"| {i['upvotes']:,} | {a['name']} | [{_md_escape(_short(i['title'], 90))}]({i['url']}) | {i['closed_at'][:10]} |")
        out.append("")

    declined = sorted(((a, i) for a in index["agents"] for i in a["declined"]), key=lambda x: -x[1]["upvotes"])[:10]
    if declined:
        out += [f"### {t['declined']}", "", t["declined_intro"].format(days=index.get("declined_window_days", 120)), ""]
        out += [f"| {t['col_votes']} | {t['col_agent']} | {t['col_problem']} | {t['col_fixes']} |", "|---:|---|---|---|"]
        for a, i in declined:
            out.append(f"| {i['upvotes']:,} | {a['name']} | [{_md_escape(_short(i['title'], 80))}]({i['url']}) | {_fix_cell(i['fixes'], lang, 2)} |")
        out.append("")

    nofix = sorted(((a, i) for a in index["agents"] for i in a["issues"]
                    if not i.get("vendor_only") and not any(not f.get("wide_promo") for f in i["fixes"])), key=lambda x: -x[1]["upvotes"])[:10]
    if nofix:
        out += [f"### {t['nofix']}", "", t["nofix_intro"], ""]
        out += [f"| {t['col_votes']} | {t['col_agent']} | {t['col_problem']} |", "|---:|---|---|"]
        for a, i in nofix:
            out.append(f"| {i['upvotes']:,} | {a['name']} | [{_md_escape(_short(i['title'], 100))}]({i['url']}) |")
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def splice(readme: str, block: str) -> str:
    if BEGIN not in readme or END not in readme:
        raise ValueError("README is missing the index markers")
    head, rest = readme.split(BEGIN, 1)
    _, tail = rest.split(END, 1)
    return f"{head}{BEGIN}\n{block}{END}{tail}"


def render_svg(index: dict, per_agent: int = 2) -> str:
    items = [(a, i) for a in index["agents"] for i in a["issues"][:per_agent]]
    if not items:
        return '<svg xmlns="http://www.w3.org/2000/svg" width="10" height="10"/>'
    w, row_h, top, left = 880, 44, 64, 24
    bar_x, bar_w = 580, 210
    h = top + row_h * len(items) + 40
    peak = max(i["upvotes"] for _, i in items)
    s = stats(index)
    gen = index["generated_at"][:10]
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
        f'aria-label="The most-upvoted open issues across AI coding agents, with how many community fixes each has">',
        "<style>",
        ".bg{fill:#fbfaf8}.ink{fill:#1d1d1b}.mute{fill:#6b6a66}.track{fill:#ecebe7}.rule{stroke:#e3e1dc}",
        "text{font-family:ui-sans-serif,-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif}",
        ".t{font-size:13.5px}.s{font-size:12px}.h{font-size:17px;font-weight:650}.n{font-size:13px;font-variant-numeric:tabular-nums;font-weight:600}",
        "@media (prefers-color-scheme: dark){.bg{fill:#16171a}.ink{fill:#ecebe7}.mute{fill:#9a9993}.track{fill:#26272b}.rule{stroke:#2c2d31}}",
        "</style>",
        f'<rect class="bg" x="0" y="0" width="{w}" height="{h}" rx="14"/>',
        f'<text class="ink h" x="{left}" y="34">Most-wanted, still open: top {per_agent} per agent</text>',
        f'<text class="mute s" x="{left}" y="52">{s["issues"]} open issues · {s["votes"]:,} upvotes · {s["fixed"]} with a community fix · updated {gen}</text>',
    ]
    for n, (a, i) in enumerate(items):
        y = top + n * row_h
        color = AGENT_COLORS.get(a["id"], "#64748b")
        nfix = len([f for f in i["fixes"] if not f.get("wide_promo")])
        title = html.escape(_short(i["title"], 56))
        bw = max(4, round(bar_w * i["upvotes"] / peak))
        fix_txt = ("only the vendor can fix this" if i.get("vendor_only") else "no fix yet") if nfix == 0 else f"{nfix} fix{'es' if nfix > 1 else ''}"
        out += [
            f'<line class="rule" x1="{left}" x2="{w - left}" y1="{y}" y2="{y}" stroke-width="1"/>',
            f'<rect x="{left}" y="{y + 13}" width="8" height="8" rx="2" fill="{color}"/>',
            f'<text class="mute s" x="{left + 14}" y="{y + 21}">{html.escape(a["name"])}</text>',
            f'<text class="ink t" x="{left + 100}" y="{y + 22}">{title}</text>',
            f'<rect class="track" x="{bar_x}" y="{y + 12}" width="{bar_w}" height="10" rx="5"/>',
            f'<rect x="{bar_x}" y="{y + 12}" width="{bw}" height="10" rx="5" fill="{color}"/>',
            f'<text class="ink n" x="{bar_x + bar_w + 12}" y="{y + 21}">{i["upvotes"]:,}</text>',
            f'<text class="mute s" x="{left + 100}" y="{y + 37}">{fix_txt}</text>',
        ]
    out.append(f'<text class="mute s" x="{left}" y="{h - 14}">github.com/TanbirRamim/until-it-ships</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


def compact_index(index: dict) -> dict:
    """The fields the site and the agent skill need, nothing else."""
    def fix(f):
        return {k: f[k] for k in ("key", "url", "name", "description", "stars", "pushed_at",
                                  "archived", "by_author", "comment_url", "wide_promo", "curated")}

    def issue(i, with_fixes=True):
        d = {k: i[k] for k in ("number", "title", "url", "upvotes", "comments", "created_at", "labels")}
        if i.get("closed_at"):
            d["closed_at"] = i["closed_at"]
        if with_fixes:
            d["fixes"] = [fix(f) for f in i.get("fixes", [])]
        if i.get("note"):
            d["note"] = i["note"]
        if i.get("vendor_only"):
            d["vendor_only"] = True
        return d

    return {
        "generated_at": index["generated_at"],
        "agents": [{
            "id": a["id"], "name": a["name"], "repo": a["repo"],
            "issues": [issue(i) for i in a["issues"]],
            "shipped": [issue(i, False) for i in a["shipped"]],
            "declined": [issue(i) for i in a["declined"]],
        } for a in index["agents"]],
    }


def render_site(template: str, index: dict) -> str:
    data = json.dumps(compact_index(index), ensure_ascii=False, separators=(",", ":"))
    data = data.replace("</", "<\\/")
    return template.replace("/*__DATA__*/null", data)


def render_feed(index: dict) -> str:
    """Atom feed of issues closed as completed: subscribe to know when to drop a workaround."""
    items = sorted(((a, i) for a in index["agents"] for i in a["shipped"]),
                   key=lambda x: x[1].get("closed_at") or "", reverse=True)
    esc = html.escape
    out = [
        '<?xml version="1.0" encoding="utf-8"?>',
        '<feed xmlns="http://www.w3.org/2005/Atom">',
        "<title>until-it-ships: shipped</title>",
        "<subtitle>Upvoted issues in AI coding agents that were just closed as completed</subtitle>",
        f'<link href="{SITE_URL}"/>',
        f'<link rel="self" href="{SITE_URL}shipped.xml"/>',
        f"<id>{SITE_URL}shipped.xml</id>",
        f"<updated>{index['generated_at']}</updated>",
    ]
    for a, i in items:
        out += [
            "<entry>",
            f"<title>{esc(a['name'])}: {esc(i['title'])}</title>",
            f'<link href="{esc(i["url"])}"/>',
            f"<id>{esc(i['url'])}</id>",
            f"<updated>{i.get('closed_at') or index['generated_at']}</updated>",
            f"<summary>Closed as completed with {i['upvotes']} upvotes. Update {esc(a['name'])} and remove any workaround you installed for it.</summary>",
            "</entry>",
        ]
    out.append("</feed>")
    return "\n".join(out) + "\n"


def write_all(root: Path, index: dict) -> None:
    (root / "assets").mkdir(exist_ok=True)
    (root / "assets" / "top.svg").write_text(render_svg(index))
    for name, lang in (("README.md", "en"), ("README.zh-CN.md", "zh")):
        p = root / name
        p.write_text(splice(p.read_text(), render_markdown(index, lang)))
    tpl = (root / "site" / "index.template.html").read_text()
    (root / "docs").mkdir(exist_ok=True)
    (root / "docs" / "index.html").write_text(render_site(tpl, index))
    (root / "docs" / "shipped.xml").write_text(render_feed(index))
    (root / "data" / "lookup.json").write_text(
        json.dumps(compact_index(index), ensure_ascii=False, indent=1) + "\n")
