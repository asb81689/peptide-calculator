#!/usr/bin/env python3
"""Generate crisp PWA icons for Peptide Mixing Helper."""
from pathlib import Path
from PIL import Image, ImageDraw

TEAL = (15, 122, 111, 255)  # #0f7a6f, site accent
WHITE = (255, 255, 255, 255)
SCALE = 8  # supersample, then lanczos down

OUT = Path(__file__).resolve().parent


def rounded_rect(draw, box, radius, fill=None, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def draw_vial_glyph(img, content_box):
    """Draw the site's vial glyph (solid cap + outlined body) into content_box (l, t, r, b)."""
    draw = ImageDraw.Draw(img)
    l, t, r, b = content_box
    w, h = r - l, b - t
    # The logo lives in a 24x24 viewBox. Cap: (10,2)-(14,5). Body: (8.2,5) 7.6x15.5, rx 2.2, stroke 1.6.
    # Fit that 7.6 x 18.5 artwork into the content box, centered.
    art_w, art_h = 7.6, 18.5
    scale = min(w / art_w, h / art_h)
    gx = l + (w - art_w * scale) / 2
    gy = t + (h - art_h * scale) / 2

    def sx(x):
        return gx + (x - 8.2) * scale

    def sy(y):
        return gy + (y - 2) * scale

    stroke = max(1, round(1.6 * scale))
    cap = [sx(10), sy(2), sx(14), sy(5.15)]
    cap_r = max(1, 0.6 * scale)
    body = [sx(8.2), sy(5), sx(8.2 + 7.6), sy(5 + 15.5)]
    body_r = max(1, 2.2 * scale)

    rounded_rect(draw, body, body_r, outline=WHITE, width=stroke)
    rounded_rect(draw, cap, cap_r, fill=WHITE)

    # A short needle / tip under the vial so it also reads as a syringe at a glance.
    cx = (body[0] + body[2]) / 2
    tip_top = body[3] - stroke * 0.2
    tip_h = 1.2 * scale
    tip_w = max(1, 0.45 * scale)
    draw.rectangle([cx - tip_w / 2, tip_top, cx + tip_w / 2, tip_top + tip_h], fill=WHITE)


def make_icon(size, rounded=True, pad_ratio=0.18):
    canvas = size * SCALE
    img = Image.new("RGBA", (canvas, canvas), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    if rounded:
        radius = int(canvas * 0.22)
        rounded_rect(draw, [0, 0, canvas - 1, canvas - 1], radius, fill=TEAL)
    else:
        draw.rectangle([0, 0, canvas, canvas], fill=TEAL)

    pad = int(canvas * pad_ratio)
    draw_vial_glyph(img, (pad, pad, canvas - pad, canvas - pad))
    return img.resize((size, size), Image.Resampling.LANCZOS)


def main():
    assets = {
        "icon-192.png": make_icon(192, rounded=True, pad_ratio=0.20),
        "icon-512.png": make_icon(512, rounded=True, pad_ratio=0.20),
        "icon-512-maskable.png": make_icon(512, rounded=False, pad_ratio=0.26),
        "apple-touch-icon.png": make_icon(180, rounded=False, pad_ratio=0.20),
    }
    for name, im in assets.items():
        path = OUT / name
        # Apple touch and maskable should be opaque.
        if name in ("icon-512-maskable.png", "apple-touch-icon.png"):
            bg = Image.new("RGB", im.size, TEAL[:3])
            bg.paste(im, mask=im.split()[-1])
            bg.save(path, "PNG", optimize=True)
        else:
            im.save(path, "PNG", optimize=True)
        print("wrote", path, im.size)


if __name__ == "__main__":
    main()
