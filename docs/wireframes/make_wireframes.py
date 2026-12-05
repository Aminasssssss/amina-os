"""Low-fidelity wireframes (desktop and mobile) for the portfolio page, drawn as SVG boxes.
Run: python3 docs/wireframes/make_wireframes.py  ->  desktop.svg, mobile.svg"""
import pathlib
OUT = pathlib.Path(__file__).parent

def box(x, y, w, h, label="", fill="#fff", dash=False, size=14):
    d = ' stroke-dasharray="6 4"' if dash else ""
    t = f'<text x="{x + w / 2}" y="{y + h / 2 + 5}" text-anchor="middle" font-size="{size}">{label}</text>' if label else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="#333" stroke-width="1.5"{d}/>{t}'

def x_img(x, y, w, h):
    return box(x, y, w, h, fill="#eee") + f'<path d="M{x} {y}L{x + w} {y + h}M{x + w} {y}L{x} {y + h}" stroke="#999"/>'

def svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="Arial">{body}</svg>'

def desktop():
    W = 900; b = []; y = 10
    b.append(box(10, y, W - 20, 300, fill="#f7f7f7")); b.append(box(250, y + 10, 400, 30, "nav pill: sections + CV")); b.append(box(680, y + 10, 160, 30, "ҚАЗ | РУС | ENG | KOR"))
    for i, (xx, yy) in enumerate([(420, 60), (560, 70), (700, 60), (520, 150), (680, 170)]):
        b.append(x_img(xx, y + yy, 100, 110))
    b.append(box(30, y + 170, 330, 70, "H1: I always build what I want", size=16)); b.append(box(30, y + 250, 330, 34, "buttons: projects · hire · recruiter view"))
    y += 320
    rows = [("01 lore: then/now slider | camcorder", 170, 2), ("posters wall (3 columns)", 110, 3), ("diary flipbook: two-page spread, turns", 190, 1),
            ("02 study: KBTU pass | lyceum pass", 120, 2), ("planner: now enrolled (4) · completed · learning portfolio", 130, 1),
            ("03 camera roll: film strip moves with scroll", 140, 1), ("04 work: media player + playlist", 180, 1), ("member cards (3)", 80, 3),
            ("05 on stage: photo + pitch timer", 150, 1), ("setlist | pizza pitch photo", 130, 2), ("olympiad tickets (4)", 90, 4),
            ("06 soul camp: text + chips | photo strip", 150, 2), ("Hixwood demo video | 9 steps", 150, 2), ("pipeline (7 steps)", 50, 7),
            ("funnel | insight", 120, 2), ("07 projects: masthead + 3D tile poster", 160, 1), ("filter tabs", 34, 1), ("12 folders (3 per row)", 220, 3),
            ("08 stack: receipt | paint window", 160, 2), ("09 sims: photo + action pills | needs", 150, 2), ("10 plans: departures board | boarding pass", 150, 2),
            ("11 contact: mailbox | links", 140, 2), ("form: name · email · topic / message / submit", 150, 1), ("footer: CV · privacy", 34, 1)]
    for label, h, cols in rows:
        cw = (W - 40 - (cols - 1) * 10) / cols
        for c in range(cols):
            b.append(box(20 + c * (cw + 10), y, cw, h, label if c == 0 else "", dash=cols > 1 and c > 0))
        y += h + 12
    return svg(W, y + 10, "".join(b))

def mobile():
    W = 300; b = []; y = 10
    b.append(box(10, y, 280, 420, fill="#f7f7f7")); b.append(box(18, y + 8, 180, 28, "nav (scrolls)", size=12)); b.append(box(204, y + 8, 78, 28, "ҚАЗ РУС ENG KOR", size=10))
    for xx, yy in [(25, 50), (110, 60), (200, 50), (60, 150), (170, 160)]:
        b.append(x_img(xx, y + yy, 70, 80))
    b.append(box(20, y + 270, 260, 70, "H1 (2-3 lines)")); b.append(box(20, y + 350, 260, 60, "buttons wrap"))
    y += 440
    for label, h in [("lore: slider", 220), ("camcorder", 200), ("posters stacked", 300), ("diary flipbook: one page, swipe", 300), ("study passes stacked", 260),
                     ("planner 1 column", 300), ("film strip", 220), ("media player", 300), ("member cards stacked", 220), ("on stage", 260),
                     ("tickets 1 column", 260), ("soul camp", 420), ("projects: tiles poster", 150), ("folders 1 column", 320), ("receipt", 260),
                     ("paint", 220), ("sims + pills under photo", 300), ("plans: board scrolls sideways", 220), ("boarding pass", 160),
                     ("contact links", 180), ("form 1 column", 300), ("footer", 40)]:
        b.append(box(20, y, 260, h, label, size=13)); y += h + 10
    return svg(W, y + 10, "".join(b))

(OUT / "desktop.svg").write_text(desktop())
(OUT / "mobile.svg").write_text(mobile())
print("ok")
