from __future__ import annotations

import json
import re
from pathlib import Path
from html import escape


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "author-works" / "works-data.json"


def load_data() -> dict:
    return json.loads(DATA_PATH.read_text(encoding="utf-8"))


def ordered_works(data: dict) -> list[dict]:
    return sorted(data["works"], key=lambda item: (-item["year"], item["sort"]))


def link_or_text(text: str, href: str | None) -> str:
    safe_text = escape(text)
    if href:
        return f'<a href="{escape(href, quote=True)}">{safe_text}</a>'
    return safe_text


def research_page(item, lang):
    return "../" + item["slug"] + ("/index.html" if lang == "zh" else "/index_en.html")


def event_info(item, lang):
    if lang == "zh":
        return item["date"], item["venue"]
    return {
        "2026年12月9日": ("December 9, 2026", "2026 Self-Directed Learning Festival and AI-Enabled Teaching and Learning Conference, Tainan, Taiwan"),
        "2026年12月18日-19日": ("December 18–19, 2026", "2026 Annual Meeting of the Chinese Association of Psychological Testing, Taichung, Taiwan"),
    }[item["date"]]


def generate_detail(item, lang):
    zh = lang == "zh"
    def tr(a, b):
        return a if zh else b
    name = tr("index.html", "index_en.html")
    template = (next(ROOT.glob("13-*/")) / name).read_text(encoding="utf-8")
    style = re.search(r"<style>.*?</style>", template, re.S)[0]
    header = re.search(r"<header .*?</header>", template, re.S)[0]
    title = escape(tr(item["title"], item["translation"]))
    tags, question, method, discussion = map(escape, item["detail"][lang])
    summary = escape(item["summary"][lang])
    base = "https://andrewshih1210.github.io/my-blog/" + item["slug"] + "/"
    apa = tr("apa.html", "apa_en.html")
    kind = tr("海報發表", "Poster presentation") if item["kind"] == "poster" else tr("論文發表", "Paper presentation")
    date, venue = event_info(item, lang)
    topics = "".join(f"<li>{tag}</li>" for tag in re.split("、|, ", tags))
    html = f"""<!doctype html>
<html lang="{tr('zh-Hant','en')}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | {tr('施育廷','Yu-Ting Shih')}</title>
<meta name="description" content="{summary}">
<link rel="canonical" href="{base}{name}">
<link rel="alternate" hreflang="zh-Hant" href="{base}index.html">
<link rel="alternate" hreflang="en" href="{base}index_en.html">
{style}
<link rel="stylesheet" href="../assets/site-shell.css"><script defer src="../assets/site-shell.js"></script>
</head><body class="site-unified">{header}
<main><section class="hero"><div class="wrap hero-grid">
<article class="card"><p class="eyebrow">{tr('研究成果','Research')} · {kind}</p>
<h1>{title}</h1><p class="lead">{question}</p>
<div class="actions"><a class="button primary" href="../author-works/{name}">{tr('返回著作專區','All publications')}</a>
<a class="button" href="../author-works/{apa}">{tr('APA清單','APA list')}</a></div></article>
<article class="info-card"><h2>{tr('發表資訊','Presentation details')}</h2>
<p class="muted">{escape(item['authors'])}<br>{date}<br>{escape(venue)}</p>
<h3>{tr('關鍵主題','Key topics')}</h3><p class="muted">{tags}</p></article></div></section>
<section class="section"><div class="wrap grid-2"><article class="card"><h2>{tr('文章簡述','Overview')}</h2><p>{summary}</p></article>
<article class="card"><h2>{tr('研究重點','Research focus')}</h2><ul>{topics}</ul><p>{method}</p></article></div></section>
<section class="section"><div class="wrap card"><h2>{tr('內容摘述','Research summary')}</h2><p>{discussion}</p></div></section></main>
<footer class="wrap footer"><a href="../author-works/{name}">{tr('返回著作專區','All publications')}</a></footer></body></html>"""
    folder = ROOT / item["slug"]
    folder.mkdir(exist_ok=True)
    (folder / name).write_text(html, encoding="utf-8")


def citation(item: dict, lang: str) -> str:
    if item.get("titleOnly"):
        return f'<em lang="zh-Hant">{escape(item["title"])}</em>'
    label = {"journal": "", "paper": "【論文發表】", "poster": "【海報發表】"}[item["kind"]]
    title = escape(item["title"])
    if item.get("slug"):
        title = link_or_text(item["title"], research_page(item, lang))
    if lang == "en":
        label = {"journal": "", "paper": " [Paper presentation]", "poster": " [Poster presentation]"}[item["kind"]]
        title += " [" + escape(item["translation"]) + "]"
        date, venue = event_info(item, lang)
        return f'{escape(item["authors"])} ({date}). <em>{title}</em>{label}. {escape(venue)}.'
    return (f"{escape(item['authors'])}（{escape(item['date'])}）。"
            f"<em>{title}</em>{label}。{escape(item['venue'])}。")


def build_works_grid(data: dict, lang: str) -> str:
    button_text = "開啟成果頁" if lang == "zh" else "Open research page"
    parts: list[str] = []
    coauthors = []
    for item in ordered_works(data):
        if item.get("titleOnly"):
            parts.append(f'      <article class="work-card"><h3>{citation(item, lang)}</h3></article>')
            continue
        if "kind" in item:
            heading = {"journal": ("期刊論文", "Journal article"), "paper": ("論文發表", "Paper presentation"),
                       "poster": ("海報發表", "Poster presentation")}[item["kind"]][lang == "en"]
            target = parts if item["authors"].split("、")[0] == "施育廷" else coauthors
            summary = item.get("summary", {}).get(lang)
            detail = f'<p>{escape(summary)}</p>' if summary else ""
            title = item["title"] if lang == "zh" else item["translation"]
            date, venue = event_info(item, lang)
            target.append(f'      <article class="work-card"><h3>{item["year"]}｜{escape(title)}</h3>'
                          f'<p class="muted">{escape(item["authors"])} · {heading}<br>{date} · {escape(venue)}</p>{detail}'
                          f'<a class="button" href="{research_page(item, lang)}">{button_text}</a></article>')
            continue
        payload = item[lang]
        page = item["pageZh"] if lang == "zh" else item["pageEn"]
        pieces = [
            "      <article class=\"work-card\">",
            f"        <h3>{escape(payload['cardTitle'])}</h3>",
            f"        <p class=\"muted\">{escape(payload['meta'])}</p>",
            f"        <p>{escape(payload['summary'])}</p>",
        ]
        if page:
            pieces.append(
                f"        <a class=\"button\" href=\"{escape(page, quote=True)}\">{button_text}</a>"
            )
        pieces.append("      </article>")
        parts.append("\n".join(pieces))
    if coauthors:
        heading = "共同作者研討會發表" if lang == "zh" else "Co-authored conference presentations"
        parts.append(f'      <h2 style="grid-column:1/-1">{heading}</h2>')
        parts.extend(coauthors)
    return "\n".join(parts)


def build_apa_groups(data: dict, lang: str) -> str:
    notes = data["yearNotes"][lang]
    works_by_year: dict[int, list[dict]] = {}
    for item in ordered_works(data):
        works_by_year.setdefault(item["year"], []).append(item)

    patent = data["patent"]
    works_by_year.setdefault(patent["year"], [])

    year_order = sorted(works_by_year.keys(), reverse=True)
    chunks: list[str] = []
    for year in year_order:
        chunks.append("      <div class=\"year-block\">")
        chunks.append("        <div class=\"year-head\">")
        chunks.append(f"          <h3>{year}</h3>")
        chunks.append(f"          <span class=\"year-note\">{escape(notes[str(year)])}</span>")
        chunks.append("        </div>")
        chunks.append("        <ol>")

        if year == patent["year"]:
            if lang == "zh":
                patent_line = (
                    f"{escape('施育廷（2026）。')}"
                    f"{link_or_text(patent['zh']['title'], patent['url'])}"
                    f"{escape('。中華民國經濟部智慧財產局。')}"
                )
            else:
                patent_line = (
                    f"{escape('Shih, Y.-T. (2026). ')}"
                    f"{link_or_text(patent['en']['title'], patent['url'])}"
                    f"{escape('. Taiwan Intellectual Property Office, Ministry of Economic Affairs.')}"
                )
            chunks.append(f"          <li>{patent_line}</li>")

        for item in works_by_year[year]:
            if "kind" in item:
                chunks.append(f"          <li>{citation(item, lang)}</li>")
                continue
            payload = item[lang]
            page = item["pageZh"] if lang == "zh" else item["pageEn"]
            if lang == "zh":
                if re.search(r"[A-Za-z]", payload["apaAuthors"]):
                    line = (
                        f"{escape(payload['apaAuthors'])} ({escape(payload['apaDate'])}). "
                        f"{link_or_text(payload['title'], page)} {escape(payload['apaLabel'])}. "
                        f"{escape(payload['apaVenue'])}"
                    )
                else:
                    line = (
                        f"{escape(payload['apaAuthors'])}（{escape(payload['apaDate'])}）。"
                        f"{link_or_text(payload['title'], page)}"
                        f"{escape(payload['apaLabel'])}。{escape(payload['apaVenue'])}"
                    )
            else:
                line = (
                    f"{escape(payload['apaAuthors'])} ({escape(payload['apaDate'])}). "
                    f"{link_or_text(payload['title'], page)} {escape(payload['apaLabel'])}. "
                    f"{escape(payload['apaVenue'])}"
                )
            chunks.append(f"          <li>{line}</li>")

        chunks.append("        </ol>")
        chunks.append("      </div>")
    return "\n".join(chunks)


def replace_between_markers(text: str, start_marker: str, end_marker: str, replacement: str) -> str:
    start = text.index(start_marker) + len(start_marker)
    end = text.index(end_marker)
    return text[:start] + "\n" + replacement + "\n    " + text[end:]


def update_file(path: Path, start_marker: str, end_marker: str, replacement: str) -> None:
    text = path.read_text(encoding="utf-8")
    updated = replace_between_markers(text, start_marker, end_marker, replacement)
    path.write_text(updated, encoding="utf-8", newline="\n")


def main() -> None:
    data = load_data()
    for item in data["works"]:
        if item.get("slug"):
            for lang in ("zh", "en"):
                generate_detail(item, lang)
    update_file(
        ROOT / "author-works" / "index.html",
        "<!-- GENERATED_WORKS_GRID_ZH_START -->",
        "<!-- GENERATED_WORKS_GRID_ZH_END -->",
        build_works_grid(data, "zh"),
    )
    update_file(
        ROOT / "author-works" / "index_en.html",
        "<!-- GENERATED_WORKS_GRID_EN_START -->",
        "<!-- GENERATED_WORKS_GRID_EN_END -->",
        build_works_grid(data, "en"),
    )
    update_file(
        ROOT / "author-works" / "apa.html",
        "<!-- GENERATED_APA_ZH_START -->",
        "<!-- GENERATED_APA_ZH_END -->",
        build_apa_groups(data, "zh"),
    )
    update_file(
        ROOT / "author-works" / "apa_en.html",
        "<!-- GENERATED_APA_EN_START -->",
        "<!-- GENERATED_APA_EN_END -->",
        build_apa_groups(data, "en"),
    )


if __name__ == "__main__":
    main()
