"""Use author-supplied AI illustrations unchanged, with explicit context."""
from pathlib import Path
import shutil
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / 'assets/identity-gallery'
DEST.mkdir(exist_ok=True)
items = [
 ('施育廷：AI 教育研究與創作.png', 'education-research.png', '研究、教學與創作', 'Research, teaching and creation', '以圖像整理AI教育研究、工具整合與知識分享。圖內「博士生」為生成圖片原文，正式身分為教育資訊與測驗統計研究所博士候選人。', 'An illustrated introduction to AI education research, tool integration and knowledge sharing. The original Chinese image says doctoral student; the formal status is doctoral candidate in Educational Information and Measurement.'),
 ('施育廷的 AI 思考宇宙.png', 'thinking-universe.png', '從對話整理關注的主題', 'Themes explored through conversation', '人機協作、教育與問題解決的視覺聯想。字體大小為創作安排，不代表詞頻統計或專業能力評分。', 'A visual interpretation of human–AI collaboration, education and problem solving. Word sizes are artistic choices, not frequency statistics or proficiency ratings.'),
 ('從對話認識他.png', 'conversation-portrait.png', '從對話認識我', 'An introduction through conversation', 'AI根據對話生成的人物插畫與介紹，是創作性的自我表達，不是真人照片或第三方推薦。', 'An AI-generated illustrated portrait and introduction inspired by conversation: creative self-expression, not a photograph or independent endorsement.'),
 ('施育廷的 AI 跨域指揮中心.png', 'imagined-studio.png', '跨域指揮中心', 'An imagined interdisciplinary studio', '把研究、教學、影音與系統整合放進同一個想像房間。這是AI生成場景，並非實際工作室、設備清單或合作品牌展示。', 'Research, teaching, media and systems integration brought into one imagined room. This AI-generated scene is not an actual studio, equipment inventory or brand partnership display.'),
 ('想法實作所：書店與創客工坊.png', 'idea-workshop.png', '想法實作所', 'The idea workshop', '以書店與創客工坊想像「先理解，再動手」的學習空間，並非已營業店面或實體上課地點。', 'An imagined bookstore and maker space expressing learning before building. It is not an operating shop or an actual course venue.')
]
for source, filename, *_ in items:
    shutil.copy2(Path('C:/Users/sweet/Downloads') / source, DEST / filename)
for en in (False, True):
    def t(zh, english): return english if en else zh
    path = ROOT / ('index_en.html' if en else 'index.html')
    html = path.read_text(encoding='utf-8')
    old = 'Grounded in education.<span>Built for AI practice.</span>' if en else '從教育研究出發，<span>把AI帶進實作。</span>'
    new = 'Grounded in education.<span>Built for AI practice.</span><span class="hero-learning-tagline">Plain-language learning, from foundations to proficiency.</span>' if en else '從教育研究出發，<span>把AI帶進實作。</span><span class="hero-learning-tagline">白話入門至精熟</span>'
    if 'hero-learning-tagline' not in html:
        assert old in html
        html = html.replace(old, new, 1)
    figures = []
    for _, filename, zh, eng, desc, desc_en in items:
        with Image.open(DEST / filename) as img: w, h = img.size
        url = 'assets/identity-gallery/' + filename
        figures.append(f'<figure class="identity-art"><a href="{url}" aria-label="{t("開啟原圖：", "Open full image: ")}{t(zh,eng)}"><img src="{url}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{t(zh,eng)} — {t("AI生成插畫", "AI-generated illustration")}"></a><figcaption><h3>{t(zh,eng)}</h3><p>{t(desc,desc_en)}</p><a href="{url}">{t("查看完整圖片", "View full image")} →</a></figcaption></figure>')
    section = f'''<section class="block" id="identity-gallery"><div class="wrap"><div class="section-head"><h2>{t('用圖像認識我','Get to know me through images')}</h2><p>{t('這組圖片由作者提供，以對話與提示詞進行AI創作，呈現研究、教育與實作的想像。人物為插畫、場景為概念創作；正式經歷請參考研究與授課紀錄。','These author-supplied AI images draw on conversations and prompts to explore research, education and making. Portraits are illustrations and scenes are imagined; consult research and teaching records for documented experience.')}</p></div><div class="identity-gallery-grid">{''.join(figures)}</div><p class="note">{t('圖片保留原始中文；圖中文字屬生成創作，不作為學歷、成效或實際設施的佐證。','Images retain their original Chinese text. Generated image text is not evidence of qualifications, effectiveness or physical facilities.')}</p></div></section>'''
    if 'id="identity-gallery"' not in html:
        html = html.replace('<section class="block resource-band"', section + '\n<section class="block resource-band"', 1)
    path.write_text(html, encoding='utf-8')
