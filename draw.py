"""Draw the 5 December 2026 world-news front page (1024x1024 PNG).

Newspaper style: masthead, one lead story with a drawn illustration,
six supporting stories in a two-column grid, and a footer news ticker.
All text was checked against live news reports of 4-5 December 2026.
Run: python3 draw.py  ->  writes entry.png next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 36  # margin
PAPER = (248, 244, 234)
INK = (20, 20, 20)
RED = (163, 22, 33)
BLUE = (31, 78, 121)
SKY = (168, 200, 224)
SEA = (30, 77, 110)
GREY = (110, 110, 105)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SERIF_IT = os.path.join(FONT_DIR, "DejaVuSerif-Italic.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS_IT = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    """Greedy word wrap; returns list of lines fitting max_w pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, f, max_w, leading, color=INK):
    """Draw wrapped paragraph; return y after last line."""
    for line in wrap(d, text, f, max_w):
        d.text((x, y), line, font=f, fill=color)
        y += leading
    return y


def rule(d, x0, x1, y, w=2, color=INK):
    d.line([(x0, y), (x1, y)], fill=color, width=w)


def draw_jet_panel(d, x0, y0, x1, y1):
    """Stylised F-16 over the strait, with a drone boat below."""
    d.rectangle([x0, y0, x1, y1], outline=INK, width=2)
    horizon = y0 + int((y1 - y0) * 0.58)
    d.rectangle([x0 + 2, y0 + 2, x1 - 2, horizon], fill=SKY)
    d.rectangle([x0 + 2, horizon, x1 - 2, y1 - 2], fill=SEA)
    # sun
    sx, sy, sr = x0 + 52, y0 + 46, 26
    d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(240, 214, 130),
              outline=(214, 164, 65), width=2)
    # jet silhouette (side view, nose to the right)
    jx, jy = x0 + 40, y0 + 118
    body = [(jx, jy + 8), (jx + 58, jy), (jx + 196, jy - 2),
            (jx + 268, jy + 7), (jx + 196, jy + 16), (jx + 58, jy + 18)]
    d.polygon(body, fill=(43, 43, 43))
    d.polygon([(jx + 14, jy + 2), (jx + 34, jy - 34), (jx + 58, jy)],
              fill=(43, 43, 43))  # tail fin
    d.polygon([(jx + 118, jy + 16), (jx + 158, jy + 50),
               (jx + 188, jy + 16)], fill=(74, 74, 74))  # swept wing
    d.ellipse([jx + 200, jy - 2, jx + 234, jy + 9], fill=(120, 160, 190))
    # motion lines behind the jet
    for i, yy in enumerate((jy - 12, jy + 26, jy + 40)):
        d.line([(jx - 4, yy), (jx + 52 - i * 12, yy)], fill=(90, 120, 140),
               width=3)
    # drone boat on the water
    bx, by = x0 + 108, horizon + 52
    d.polygon([(bx, by), (bx + 132, by), (bx + 116, by + 18),
               (bx + 14, by + 18)], fill=(32, 32, 32))
    d.line([(bx + 66, by), (bx + 66, by - 28)], fill=(32, 32, 32), width=4)
    d.ellipse([bx + 60, by - 36, bx + 72, by - 24], fill=RED)
    # waves, right side only so they never touch the label
    for wx in (x0 + 228, x0 + 296):
        d.arc([wx, horizon + 92, wx + 54, horizon + 112], 180, 360,
              fill=(220, 235, 245), width=3)
    d.text((x0 + 8, y1 - 26), "STRAIT OF HORMUZ",
           font=font(SANS_B, 15), fill=(225, 238, 248))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    title_f = font(SERIF, 66)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=title_f)
    d.text(((W - tw) / 2, 30), title, font=title_f, fill=INK)
    d.text((M, 108), "SATURDAY, 5 DECEMBER 2026",
           font=font(SANS_B, 23), fill=INK)
    tag = "ONE DAY  ·  ONE PICTURE"
    d.text((W - M - d.textlength(tag, font=font(SANS_B, 20)), 112), tag,
           font=font(SANS_B, 20), fill=RED)
    rule(d, M, W - M, 142, 3)
    rule(d, M, W - M, 148, 1)

    # ---- lead story ----
    lx, lw = M, 566
    y = 164
    d.text((lx, y), "MIDDLE EAST  —  WAR WITH IRAN",
           font=font(SANS_B, 21), fill=RED)
    y = 196
    head_f = font(SERIF, 60)
    d.text((lx, y), "F-16 DOWN", font=head_f, fill=INK)
    d.text((lx, y + 64), "NEAR HORMUZ", font=head_f, fill=INK)
    y = 336
    y = para(d, lx, y,
             "A US Air Force jet goes down near the Strait of Hormuz on "
             "Friday. The pilot ejects and is picked up by an uncrewed "
             "drone boat — the second such rescue in the Iran war. The "
             "cause is under investigation; early signs point to a "
             "shootdown.",
             font(SANS, 21), lw, 28)
    y += 8
    d.text((lx, y), "Trump: the pilot is “in great shape”.",
           font=font(SANS_IT, 20), fill=(70, 70, 70))

    # illustration, right of the lead text
    px0, py0, px1, py1 = 622, 164, W - M, 452
    draw_jet_panel(d, px0, py0, px1, py1)
    d.text((px0, py1 + 8), "Drawn illustration: an F-16 over the strait.",
           font=font(SANS_IT, 15), fill=GREY)

    rule(d, M, W - M, 506, 2)

    # ---- supporting stories, 2 columns x 3 rows ----
    stories = [
        ("UNITED STATES", "Bolton jailed for six months",
         "Ex-Trump adviser sentenced over classified diary notes; "
         "$2.25m fine and pension lost."),
        ("INDONESIA", "Papua unrest kills at least 62",
         "Police count 62 dead, 69 hurt and 11,000 displaced after "
         "independence-anniversary riots."),
        ("UKRAINE", "Kyiv homes hit again",
         "Russian missiles strike houses on Friday evening; two killed, "
         "12 hurt, two boys among them."),
        ("PAKISTAN", "Gunmen seize hostages at mine",
         "Militants attack Barrick's Reko Diq camp in Balochistan; "
         "hostages include foreign nationals."),
        ("EUROPE", "Lagarde offered Davos top job",
         "World Economic Forum board votes unanimously; Lagarde plans to "
         "accept, pending ECB clearance."),
        ("TECHNOLOGY", "Nvidia chief grilled in Senate",
         "Huang says he quit over an affair and was reinstated; pressed "
         "on chips reaching China."),
    ]
    col_w = 464
    col_x = [M, M + 488]
    row_y = [522, 650, 778]
    for i, (kick, head, deck) in enumerate(stories):
        x = col_x[i % 2]
        y = row_y[i // 2]
        d.text((x, y), kick, font=font(SANS_B, 17), fill=RED)
        y = para(d, x, y + 24, head, font(SANS_B, 24), col_w, 29)
        para(d, x, y + 2, deck, font(SANS, 18), col_w, 23, color=(50, 50, 50))
        if i % 2 == 0:
            d.line([(x + col_w + 12, row_y[i // 2] + 4),
                    (x + col_w + 12, row_y[i // 2] + 112)],
                   fill=(200, 194, 178), width=1)

    # ---- footer ticker ----
    ty0, ty1 = 906, 980
    d.rectangle([M, ty0, W - M, ty1], fill=INK)
    ticker = ("ALSO:  China tunnel fire kills 26  •  Hong Kong convicts three "
              "in the Abby Choi murder  •  Blast at Russia's Sarov arms centre "
              "kills five  •  Britain and France call a Russian "
              "“Burnham–Macron transcript” a fake  •  India lifts its key rate "
              "to 6%  •  Iran says it is ready for dialogue with the US")
    para(d, M + 14, ty0 + 8, ticker, font(SANS, 17), W - 2 * M - 28, 22,
         color=(245, 245, 245))

    d.text((M, 988),
           "All events of 4–5 December 2026, as reported  ·  Drawn from live "
           "news reports — no photographs",
           font=font(SANS, 14), fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
