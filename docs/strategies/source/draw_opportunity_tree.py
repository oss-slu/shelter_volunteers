"""Reproduce the strategy's static opportunity tree (SVG and PNG)."""

from pathlib import Path
from html import escape

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
W, H = 1500, 930
NAVY = "#183B4A"
TEAL = "#176F73"
MUTED = "#526974"
PALE = "#ECF6F4"
LINE = "#A7BFBE"
FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
canvas = Image.new("RGB", (W, H), "white")
draw = ImageDraw.Draw(canvas)
svg = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
    f'viewBox="0 0 {W} {H}">',
    '<title>ShelterVolunteers Opportunity Solution Tree reconstructed from repository evidence</title>',
    '<rect width="1500" height="930" fill="white"/>',
]


def text(x, y, value, size=31, color=NAVY, bold=False, anchor="mm"):
    font = ImageFont.truetype(BOLD_PATH if bold else FONT_PATH, size)
    draw.text((x, y), value, fill=color, font=font, anchor=anchor)
    width = draw.textlength(value, font=font)
    assert x - width / 2 >= 10 and x + width / 2 <= W - 10, value
    svg.append(
        f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" '
        f'font-size="{size}" font-weight="{"bold" if bold else "normal"}" '
        f'fill="{color}" text-anchor="middle" dominant-baseline="central">'
        f'{escape(value)}</text>'
    )


def box(x, y, width, height, fill="white", outline=LINE, radius=15):
    draw.rounded_rectangle(
        (x, y, x + width, y + height), radius, fill=fill, outline=outline, width=2
    )
    svg.append(
        f'<rect x="{x}" y="{y}" width="{width}" height="{height}" '
        f'rx="{radius}" fill="{fill}" stroke="{outline}" stroke-width="2"/>'
    )


def line(points, color=LINE, width=3):
    draw.line(points, fill=color, width=width)
    svg.append(
        '<polyline points="'
        + " ".join(f"{x},{y}" for x, y in points)
        + f'" fill="none" stroke="{color}" stroke-width="{width}"/>'
    )


text(750, 39, "Opportunity Solution Tree • reconstructed from repository evidence", 33, bold=True)
box(125, 93, 1250, 114, TEAL, TEAL, 17)
text(750, 149, "Dependable shelter staffing with less coordination effort", 35, "white", True)

centers = [270, 750, 1230]
line([(750, 207), (750, 242)])
line([(270, 242), (1230, 242)])
for center in centers:
    line([(center, 242), (center, 278)])
    line([(center, 420), (center, 454)])
    line([(center, 690), (center, 724)])

opportunities = [
    ["Find shifts", "that need help", "README / use cases"],
    ["Commit, cancel", "and refill reliably", "README / use cases"],
    ["Trust schedules", "and reminders", "README / use cases"],
]

solutions = [
    [
        ("EXISTING • discovery", ["Urgency view + calendar"]),
        ("PROPOSED • usability", ["Streamlined phone flow"]),
    ],
    [
        ("EXISTING • signup rules", ["Overlap / capacity / FIFO"]),
        ("PROPOSED • consistency", ["Atomic reservations"]),
    ],
    [
        ("EXISTING • coordination", ["Personal calendar + rosters"]),
        ("PROPOSED • trust", ["Reliable reminders +", "scoped APIs"]),
    ],
]
tests = [
    ["Observe 5 volunteer tasks"],
    ["Race last 2 signups;", "cancel + promote"],
    ["Two-shelter access;", "failed email"],
]

for idx, center in enumerate(centers):
    x = center - 225
    box(x, 278, 450, 142, PALE, LINE)
    text(center, 315, opportunities[idx][0], 32, bold=True)
    text(center, 354, opportunities[idx][1], 32, bold=True)
    text(center, 395, opportunities[idx][2], 25, MUTED)

    box(x, 454, 450, 236)
    for n, (label, lines) in enumerate(solutions[idx]):
        top = 480 if n == 0 else 594
        text(center, top, label, 23, TEAL, True)
        for row, value in enumerate(lines):
            text(center, top + 34 + row * 35, value, 29)
    line([(x + 20, 571), (x + 430, 571)], "#DCE7E7", 2)

    box(x, 724, 450, 112, "#F4F6F8", "#D5DFE4")
    text(center, 745, "PROPOSED VALIDATION", 22, MUTED, True)
    for row, value in enumerate(tests[idx]):
        y = 790 if len(tests[idx]) == 1 else 780 + row * 34
        text(center, y, value, 26)

text(750, 872, "Proposed reconstruction • opportunities inferred from README and use cases", 25, MUTED)
text(750, 910, "Assumption tests unrun • no outcomes measured", 25, MUTED)
svg.append("</svg>")
(ROOT / "opportunity_tree.svg").write_text("\n".join(svg), encoding="utf-8")
canvas.save(ROOT / "opportunity_tree.png")
