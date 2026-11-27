"""Draw the front page for Friday 27 November 2026.

A newspaper front page, 1024x1024, drawn from scratch with Pillow.
Every story on it was verified against news reports published on
26-27 November 2026 (the overnight / morning news cycle of the 27th).
Run:  python3 draw.py  ->  writes entry.png next to this file.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (246, 241, 229)
INK = (18, 18, 18)
RED = (168, 30, 38)
NAVY = (29, 63, 110)
TEAL = (13, 88, 79)
GREY = (96, 92, 84)
RULE = (178, 170, 148)
SKY = (52, 68, 92)
SAND = (214, 196, 150)

FONTS = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width; returns a list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(draw, x, y, max_w, text, fnt, fill=INK, pitch=None):
    """Draw wrapped text; return the y just below the last line."""
    if pitch is None:
        pitch = fnt.size + 6
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += pitch
    return y


def kicker(draw, x, y, text, color=RED):
    fnt = font(SANS_B, 15)
    draw.text((x, y), text, font=fnt, fill=color)
    return y + 22


def hline(draw, x0, x1, y, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def vline(draw, x, y0, y1, width=1, fill=RULE):
    draw.line([(x, y0), (x, y1)], fill=fill, width=width)


# ---------------------------------------------------------------- illustrations

def art_tents(draw, box):
    """Rain over a row of tents (Gaza)."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=SKY)
    draw.rectangle([x0, y0, x1, y0 + 26], fill=(38, 50, 70))
    for cx in (x0 + 60, x0 + 200, x0 + 330):
        draw.ellipse([cx - 70, y0 - 6, cx + 70, y0 + 30], fill=(66, 80, 104))
    for i in range(14):
        rx = x0 + 18 + i * 44
        ry = y0 + 34 + (i % 3) * 12
        draw.line([(rx, ry), (rx - 7, ry + 16)], fill=(200, 210, 225), width=2)
    ground = y1 - 34
    draw.rectangle([x0, ground, x1, y1], fill=(96, 84, 66))
    draw.ellipse([x0 + 30, ground - 4, x1 - 30, ground + 12], fill=(120, 108, 88))
    for i, tx in enumerate((x0 + 40, x0 + 190, x0 + 350, x0 + 500)):
        tw = 120 if i % 2 == 0 else 96
        th = 52 if i % 2 == 0 else 42
        draw.polygon(
            [(tx, ground), (tx + tw // 2, ground - th), (tx + tw, ground)],
            fill=(226, 214, 180), outline=INK, width=2,
        )
        draw.line([(tx + tw // 2, ground - th), (tx + tw // 2, ground)],
                  fill=INK, width=2)


def art_drone(draw, box):
    """A drone over desert (Kuwait)."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(232, 214, 170))
    draw.ellipse([x1 - 92, y0 + 10, x1 - 32, y0 + 70], fill=(238, 178, 80))
    draw.rectangle([x0, y1 - 40, x1, y1], fill=(198, 164, 110))
    draw.polygon([(x0, y1 - 40), (x0 + 120, y1 - 58), (x0 + 260, y1 - 40)],
                 fill=(172, 138, 88))
    cx, cy = (x0 + x1) // 2 - 40, y0 + 52
    draw.ellipse([cx - 34, cy - 12, cx + 34, cy + 12], fill=INK)
    draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(90, 90, 90))
    for sx in (-1, 1):
        for sy in (-1, 1):
            ax, ay = cx + sx * 58, cy + sy * 26
            draw.line([(cx + sx * 30, cy + sy * 8), (ax, ay)], fill=INK, width=4)
            draw.ellipse([ax - 26, ay - 4, ax + 26, ay + 4], fill=(60, 60, 60))
    draw.ellipse([cx - 60, y1 - 30, cx + 90, y1 - 14], fill=(160, 128, 80))


def art_flame(draw, box):
    """A fireball over a road (Cairo)."""
    x0, y0, x1, y1 = box
    h = y1 - y0
    draw.rectangle(box, fill=(34, 30, 34))
    base = y1 - 4
    draw.rectangle([x0, base, x1, y1], fill=(70, 66, 60))
    cx = (x0 + x1) // 2
    for (wf, hf, col) in ((0.48, 0.82, (214, 84, 20)), (0.34, 0.60, (240, 150, 30)),
                          (0.20, 0.40, (250, 214, 90))):
        w, fh = int((x1 - x0) * wf), int(h * hf)
        draw.polygon(
            [(cx - w // 2, base), (cx - w // 4, base - fh),
             (cx, base - fh - 8), (cx + w // 4, base - fh),
             (cx + w // 2, base)],
            fill=col)
    for sx in (x0 + 40, x1 - 40):
        cw, ch = 44, int(h * 0.30)
        draw.rectangle([sx - cw // 2, base - ch, sx + cw // 2, base],
                       fill=(120, 116, 110))
        draw.rectangle([sx - cw // 2 + 5, base - ch - 6, sx + cw // 2 - 5,
                        base - ch], fill=(150, 146, 138))


def art_tanker(draw, box):
    """A tanker listing in the sea (Ibiza)."""
    x0, y0, x1, y1 = box
    h = y1 - y0
    draw.rectangle(box, fill=(186, 214, 226))
    draw.ellipse([x0 + 18, y0 + 4, x0 + 78, y0 + 20], fill=(240, 244, 246))
    draw.ellipse([x0 + 150, y0 + 2, x0 + 230, y0 + 18], fill=(240, 244, 246))
    sea = y0 + int(h * 0.55)
    draw.rectangle([x0, sea, x1, y1], fill=(36, 84, 128))
    for i in range(5):
        wx = x0 + 10 + i * 64
        draw.arc([wx, sea + 4, wx + 56, sea + 22], 0, 180,
                 fill=(220, 235, 242), width=3)
    cx = (x0 + x1) // 2
    deck = sea - 4
    draw.polygon([(cx - 130, deck + 12), (cx - 118, deck - 14),
                  (cx + 118, deck - 24), (cx + 132, deck + 2)],
                 fill=(44, 44, 46))
    draw.rectangle([cx + 56, deck - 38, cx + 100, deck - 24],
                   fill=(200, 60, 40))
    draw.rectangle([cx - 96, deck - 34, cx - 52, deck - 14],
                   fill=(230, 226, 216))


def art_ship(draw, box):
    """A grain ship under a blast (Black Sea)."""
    x0, y0, x1, y1 = box
    h = y1 - y0
    draw.rectangle(box, fill=(40, 44, 60))
    for i in range(9):
        sx = x0 + 12 + i * 34
        sy = y0 + 4 + (i % 3) * 5
        draw.line([(sx, sy), (sx + 8, sy + 5)], fill=(200, 200, 200), width=2)
    import math
    cx, cy = x0 + int((x1 - x0) * 0.72), y0 + int(h * 0.22)
    r = max(10, int(h * 0.20))
    pts = []
    for k in range(12):
        ang = math.radians(k * 30)
        rr = r if k % 2 == 0 else r // 2
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=(240, 140, 30))
    draw.polygon([(cx - 7, cy - 5), (cx + 7, cy - 5), (cx, cy + 7)],
                 fill=(250, 210, 90))
    sea = y0 + int(h * 0.52)
    draw.rectangle([x0, sea, x1, y1], fill=(24, 40, 66))
    draw.polygon([(x0 + 30, sea + 10), (x0 + 44, sea - 8), (x1 - 30, sea - 8),
                  (x1 - 18, sea + 10)], fill=(20, 20, 22))
    for bx in range(x0 + 60, x1 - 60, 34):
        draw.rectangle([bx, sea - 26, bx + 28, sea - 8], fill=(176, 140, 60))


def art_atom(draw, box):
    """An atom emblem (North Korea)."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=NAVY)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    rx, ry = (x1 - x0) // 2 - 12, (y1 - y0) // 2 - 10
    for (w, h) in ((rx, ry // 3), (rx // 2, ry), (rx, ry)):
        draw.ellipse([cx - w, cy - h, cx + w, cy + h],
                     outline=(220, 225, 235), width=3)
    draw.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(240, 60, 50))
    for (dx, dy) in ((rx - 6, -ry // 3), (-rx + 4, ry // 2), (rx // 3, ry - 4)):
        draw.ellipse([cx + dx - 6, cy + dy - 6, cx + dx + 6, cy + dy + 6],
                     fill=(250, 214, 90))


def art_chess(draw, box):
    """A chessboard with two kings (World Championship)."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(238, 230, 214))
    s = (y1 - y0 - 8) // 8
    ox = x0 + ((x1 - x0) - s * 8) // 2
    oy = y0 + 4
    for r in range(8):
        for c in range(8):
            col = (250, 246, 236) if (r + c) % 2 == 0 else (52, 52, 58)
            draw.rectangle([ox + c * s, oy + r * s,
                            ox + (c + 1) * s, oy + (r + 1) * s], fill=col)
    for (cc, rr, col) in ((3, 0, (250, 246, 236)), (4, 7, (20, 20, 20))):
        px, py = ox + cc * s + s // 2, oy + rr * s + s // 2
        draw.ellipse([px - s // 3, py - s // 3, px + s // 3, py + s // 3],
                     fill=col, outline=RED, width=2)


def art_bag(draw, box):
    """A shopping bag with a tag (Black Friday)."""
    x0, y0, x1, y1 = box
    h = y1 - y0
    draw.rectangle(box, fill=(250, 214, 90))
    cx = (x0 + x1) // 2
    top = y0 + int(h * 0.38)
    draw.polygon([(cx - 52, y1 - 4), (cx - 46, top), (cx + 46, top),
                  (cx + 52, y1 - 4)], fill=RED)
    draw.arc([cx - 26, y0 + 4, cx + 26, top + 10], 180, 360, fill=INK, width=4)
    ty0, ty1 = y0 + int(h * 0.50), y0 + int(h * 0.86)
    draw.rectangle([cx + 18, ty0, cx + 62, ty1], fill=(255, 255, 255),
                   outline=INK, width=2)
    draw.text((cx + 28, ty0 + 3), "%", font=font(SANS_B, 16), fill=RED)


# ---------------------------------------------------------------- page

PANELS = [
    # (art, kicker, headline, deck) for the middle row
    (art_flame, "CAIRO", "Tanker fire kills 31 on Cairo ring road",
     "A fuel tanker crash ignites an inferno; 21 hurt. The driver is "
     "arrested."),
    (art_tanker, "IBIZA", "Diesel tanker sinks off Ibiza; one dead",
     "The Med Emre goes down with 7,000 tonnes of diesel aboard. Spain "
     "activates its pollution plan."),
    (art_ship, "BLACK SEA", "Russia hits two grain ships off Odesa",
     "Two foreign ships carrying 100,000 tonnes of grain are hit "
     "overnight; a Kyiv mall is struck, seven hurt."),
    # bottom row
    (art_atom, "NORTH KOREA", "Kim vows to build more nuclear weapons",
     "Pyongyang's leader tours uranium plants and calls tactical nuclear "
     "deployment \u201curgent\u201d."),
    (art_chess, "CHESS", "Gukesh\u2013Sindarov level at 1.5\u20131.5",
     "Game 3 ends in a 60-move draw in Geneva. Today is a rest day; "
     "Game 4 is on Saturday."),
    (art_bag, "BLACK FRIDAY", "The sales begin: stores open at 6 a.m.",
     "182.7 million Americans are expected to shop over the holiday "
     "weekend, retailers' group says."),
]


def draw_panel(draw, x, y, w, art_h, art, kicker_text, headline, deck,
               head_size=25):
    art(draw, (x, y, x + w, y + art_h))
    yy = y + art_h + 8
    yy = kicker(draw, x, yy, kicker_text)
    yy = block(draw, x, yy, w, headline, font(SERIF_B, head_size),
               pitch=head_size + 5)
    block(draw, x, yy + 2, w, deck, font(SANS, 15), pitch=19)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # ---- masthead
    hline(draw, 0, W, 0, width=10, fill=RED)
    draw.text((24, 16), "THE WORLD IN ONE PAGE",
              font=font(SERIF_B, 52), fill=INK)
    hline(draw, 24, 1000, 84, width=2)
    draw.text((24, 90), "FRIDAY, 27 NOVEMBER 2026",
              font=font(SANS_B, 16), fill=INK)
    right = "MORNING EDITION  \u00b7  THE DAY'S NEWS IN ONE IMAGE"
    draw.text((1000 - draw.textlength(right, font=font(SANS, 16)), 90),
              right, font=font(SANS, 16), fill=GREY)
    hline(draw, 24, 1000, 114, width=3)

    # ---- lead: Gaza (left) + Kuwait (right)
    y = 128
    yy = kicker(draw, 24, y, "GAZA \u2014 THE LEAD")
    yy = block(draw, 24, yy, 624, "Strikes kill 19 in Gaza as ceasefire frays",
               font(SERIF_B, 41), pitch=47)
    yy = block(draw, 24, yy + 6, 624,
               "Nineteen Palestinians were killed in 48 hours, Gaza's health "
               "ministry says, taking the toll since October 2023 to 74,772. "
               "Floods swamp tens of thousands of tents.",
               font(SANS, 17), pitch=22)
    art_tents(draw, (24, 352, 648, 462))
    draw.text((36, 428), "TENTS FLOODED ACROSS GAZA",
              font=font(SANS_B, 13), fill=(255, 255, 255))
    vline(draw, 664, 128, 462, width=2)
    yy = kicker(draw, 680, y, "KUWAIT")
    yy = block(draw, 680, yy, 320, "Drone strike kills two Italians in Kuwait",
               font(SERIF_B, 30), pitch=35)
    yy = block(draw, 680, yy + 4, 320,
               "Two Rheinmetall technicians die at an air-defence site. Italy "
               "and Kuwait blame Iran; Tehran denies any role.",
               font(SANS, 16), pitch=21)
    art_drone(draw, (680, 352, 1000, 462))

    # ---- middle + bottom rows of three panels
    hline(draw, 24, 1000, 478, width=2)
    for row, (y0, art_h) in enumerate(((492, 64), (716, 60))):
        trio = PANELS[row * 3:(row + 1) * 3]
        for i, (art, kick, head, deck) in enumerate(trio):
            x = 24 + i * 336
            draw_panel(draw, x, y0, 320, art_h, art, kick, head, deck)
            if i < 2:
                vline(draw, x + 328, y0, y0 + 200, width=1)
        if row == 0:
            hline(draw, 24, 1000, y0 + 210, width=2)

    # ---- ticker
    draw.rectangle([0, 942, W, H], fill=NAVY)
    tick = ("ALSO TODAY   \u00b7   Board of Peace: Israel's Gaza flood response "
            "\u201cinsufficient\u201d   \u00b7   Hamas: about 1,700 killed in "
            "ceasefire violations")
    size = 17
    while size > 12:
        fnt = font(SANS_B, size)
        if draw.textlength(tick, font=fnt) <= 1000:
            break
        size -= 1
    tw = draw.textlength(tick, font=fnt)
    draw.text(((W - tw) // 2, 962), tick, font=fnt, fill=(255, 255, 255))
    draw.text((24, 986), "Sources: Reuters, Al Jazeera, AP, Chess.com, KCNA via Reuters",
              font=font(SANS, 11), fill=(190, 198, 212))

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG")
    print("wrote", out)


if __name__ == "__main__":
    main()
