#!/usr/bin/env python3
"""Draw entry.png: a one-page newspaper front page summing up the world news of
Saturday 5 December 2026.

Every headline below was verified against live news sources on 5 Dec 2026
(WSJ, Al Jazeera, The Guardian, PBS, Japan Today, SCMP, FT) before this file
was written; see SOURCES.md for the source of each story. The picture is
rendered with Pillow only: no network, no downloaded assets, no invented
numbers. The output is a 1024x1024 PNG under the 1 MiB gate cap.

Run:  python3 generate.py   (writes entry.png next to this file)
"""

import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 34
CONTENT_W = W - 2 * MARGIN

PAPER = (247, 243, 234)
INK = (24, 24, 24)
MUTED = (96, 90, 80)
RED = (172, 32, 32)
PANEL = (255, 255, 255)
PANEL_LINE = (205, 198, 186)
CHART_RED = (178, 34, 34)
CHART_GRID = (222, 216, 205)

SERIF_BOLD = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrapped(draw, text, fnt, width):
    """Greedy word wrap measured with the real font; returns a list of lines."""
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        line = ""
        for word in words:
            trial = f"{line} {word}".strip()
            if draw.textlength(trial, font=fnt) <= width:
                line = trial
            else:
                if line:
                    lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines


def centered(draw, y, text, fnt, fill=INK):
    draw.text((W / 2, y), text, font=fnt, fill=fill, anchor="ma")


def rule(draw, y, weight=2, fill=INK, x0=None, x1=None):
    x0 = MARGIN if x0 is None else x0
    x1 = W - MARGIN if x1 is None else x1
    draw.line([(x0, y), (x1, y)], fill=fill, width=weight)


def double_rule(draw, y, fill=INK):
    rule(draw, y, weight=3, fill=fill)
    rule(draw, y + 6, weight=1, fill=fill)


def draw_globe(draw, cx, cy, r):
    """A small line-drawn globe: circle, meridians, equator."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK, width=2)
    draw.ellipse([cx - r * 0.45, cy - r, cx + r * 0.45, cy + r], outline=INK, width=1)
    draw.line([(cx - r, cy), (cx + r, cy)], fill=INK, width=1)
    draw.arc([cx - r, cy - r * 0.55, cx + r, cy + r * 0.55], 0, 360, fill=INK, width=1)


def draw_chart(draw, x0, y0, x1, y1):
    """A schematic declining line (no axis numbers: it illustrates the slide,
    it does not quote a price path)."""
    draw.rectangle([x0, y0, x1, y1], fill=PANEL, outline=PANEL_LINE, width=1)
    for gy in (y0 + 22, y0 + 44, y0 + 66):
        draw.line([(x0 + 6, gy), (x1 - 6, gy)], fill=CHART_GRID, width=1)
    pts = [
        (x0 + 10, y0 + 18), (x0 + 45, y0 + 24), (x0 + 80, y0 + 22),
        (x0 + 115, y0 + 38), (x0 + 150, y0 + 46), (x0 + 185, y0 + 70),
        (x0 + 205, y0 + 78),
    ]
    draw.line(pts, fill=CHART_RED, width=3, joint="curve")
    draw.ellipse([pts[-1][0] - 4, pts[-1][1] - 4, pts[-1][0] + 4, pts[-1][1] + 4],
                 fill=CHART_RED)
    draw.text((x0 + 8, y1 - 18), "BITCOIN, 5 DEC — DOWN",
              font=font(SANS_BOLD, 12), fill=MUTED)


def story(draw, x, y, width, kicker, headline, deck, head_size=34, deck_size=21):
    """One story block: red kicker, serif headline, sans deck. Returns the
    y-coordinate just below the block."""
    draw.text((x, y), kicker, font=font(SANS_BOLD, 19), fill=RED)
    y += 30
    for line in wrapped(draw, headline, font(SERIF_BOLD, head_size), width):
        draw.text((x, y), line, font=font(SERIF_BOLD, head_size), fill=INK)
        y += head_size + 6
    y += 2
    for line in wrapped(draw, deck, font(SANS, deck_size), width):
        draw.text((x, y), line, font=font(SANS, deck_size), fill=MUTED)
        y += deck_size + 7
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    y = 26

    # ---- Masthead -------------------------------------------------------
    double_rule(d, y)
    centered(d, 44, "THE WORLD IN ONE DAY", font(SERIF_BOLD, 64))
    centered(d, 126, "SATURDAY, 5 DECEMBER 2026",
             font(SANS_BOLD, 22))
    draw_globe(d, W // 2, 172, 15)
    double_rule(d, 196)

    # ---- Lead story: Bitcoin under $50,000 ------------------------------
    # The rows below flow from the y the previous block actually ends at,
    # so no rule ever crosses a line of text.
    chart_x0, chart_x1 = W - MARGIN - 220, W - MARGIN
    chart_y0, chart_y1 = 216, 306
    lead_w = chart_x0 - MARGIN - 28
    y = story(d, MARGIN, 212, lead_w,
              "MARKETS  •  LEAD STORY",
              "Bitcoin slips below $50,000",
              "The cryptocurrency falls under $50,000 as fear grips the "
              "market, with crypto fear gauges at a record low.",
              head_size=42, deck_size=22)
    draw_chart(d, chart_x0, chart_y0, chart_x1, chart_y1)

    # ---- Row 2 ----------------------------------------------------------
    y += 14
    rule(d, y)
    y += 16
    col_w = (CONTENT_W - 24) // 2
    col2_x = MARGIN + col_w + 24
    y2a = story(d, MARGIN, y, col_w,
                "MIDDLE EAST",
                "F-16 down near Hormuz",
                "A US fighter jet goes down near the Strait of Hormuz; "
                "the pilot is rescued, President Trump confirms.",
                head_size=32, deck_size=20)
    y2b = story(d, col2_x, y, col_w,
                "WASHINGTON",
                "Bolton gets six months",
                "Former Trump national security adviser John Bolton is "
                "sentenced to six months in prison for mishandling "
                "classified information.",
                head_size=32, deck_size=20)
    d.line([(col2_x - 12, y), (col2_x - 12, max(y2a, y2b) - 8)],
           fill=PANEL_LINE, width=1)
    y = max(y2a, y2b) + 14

    # ---- Row 3 ----------------------------------------------------------
    rule(d, y)
    y += 16
    y3a = story(d, MARGIN, y, col_w,
                "INDONESIA",
                "Papua unrest toll: 62",
                "The death toll from days of unrest across Indonesia's "
                "Papua region rises to 62, police say.",
                head_size=32, deck_size=20)
    y3b = story(d, col2_x, y, col_w,
                "RUSSIA",
                "Five killed at Sarov",
                "An explosion at Russia's main nuclear-weapons research "
                "centre kills five staff.",
                head_size=32, deck_size=20)
    d.line([(col2_x - 12, y), (col2_x - 12, max(y3a, y3b) - 8)],
           fill=PANEL_LINE, width=1)
    y = max(y3a, y3b) + 14

    # ---- Also today -----------------------------------------------------
    rule(d, y)
    y += 16
    d.text((MARGIN, y), "ALSO TODAY", font=font(SANS_BOLD, 20), fill=RED)
    y += 30
    also = (
        "King Charles III and tech leaders unveil principles on AI risks  •  "
        "TSMC pledges another $100bn for US chip plants as Trump says America "
        "leads the AI race  •  India's central bank lifts its key rate to 6%  •  "
        "Iran's president says Tehran is ready for dialogue with the US  •  "
        "Grenade attack wounds Lebanese soldiers amid Hezbollah protests"
    )
    for line in wrapped(d, also, font(SANS, 20), CONTENT_W):
        d.text((MARGIN, y), line, font=font(SANS, 20), fill=INK)
        y += 28
    y += 12

    # ---- Footer ---------------------------------------------------------
    double_rule(d, y)
    y += 14
    centered(d, y, "Sources: Wall Street Journal  •  Al Jazeera  •  The Guardian  •  "
                   "PBS  •  Japan Today  •  SCMP  •  FT",
             font(SANS, 16), fill=MUTED)
    centered(d, y + 22, "All stories first reported on 5 December 2026.",
             font(SANS, 16), fill=MUTED)

    img.save("entry.png", "PNG", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
