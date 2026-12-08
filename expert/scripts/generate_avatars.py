#!/usr/bin/env python3
"""Generate zero-cost, dependency-light avatars for the CollabQA expert team.

Creates unified 512x512 PNG avatars (green-emerald palette, matching the
10-ProjectQuality category) with a role code and short name. No network, no
AI credits. Requires Pillow (pip install pillow).

Usage:
    python generate_avatars.py            # writes into ../avatars
    python generate_avatars.py --out DIR  # custom output directory
"""
import argparse
import os

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    raise SystemExit("Pillow is required: pip install pillow")

SIZE = 512
# 10-ProjectQuality -> green-emerald family
BG_TOP = (16, 92, 74)
BG_BOTTOM = (6, 56, 46)
ACCENT = (126, 230, 184)
TEXT = (240, 255, 248)

# (filename, role code, display name en, display name zh)
AVATARS = [
    ("team", "CQA", "CollabQA", "协作验收团"),
    ("collabqa-team-team-lead", "CO", "Qi", "齐贯通"),
    ("qa-test-engineer", "QA", "Yan", "严过关"),
    ("fe-frontend-engineer", "FE", "Yan", "颜可见"),
    ("be-backend-engineer", "BE", "Lu", "陆承端"),
    ("dba-data-admin", "DBA", "Cha", "查明信"),
    ("sa-server-architect", "SA", "Gu", "顾运维"),
    ("pm-product-manager", "PM", "Xu", "许清楚"),
    ("ac-acceptance-engineer", "AC", "Bi", "毕定音"),
    ("ui-ux-engineer", "UI", "Fang", "方悦目"),
]


def load_font(size, bold=False, cjk=False):
    # For CJK text, prefer a font that actually contains Chinese glyphs;
    # Segoe UI renders them as tofu boxes.
    if cjk:
        candidates = [
            "C:/Windows/Fonts/msyhbd.ttc" if bold else "C:/Windows/Fonts/msyh.ttc",
            "C:/Windows/Fonts/simhei.ttf",
            "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc" if bold
            else "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
        ]
    else:
        candidates = [
            "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf",
            "C:/Windows/Fonts/msyhbd.ttc" if bold else "C:/Windows/Fonts/msyh.ttc",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
            else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        ]
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    return ImageFont.load_default()


def vertical_gradient():
    img = Image.new("RGB", (SIZE, SIZE))
    draw = ImageDraw.Draw(img)
    for y in range(SIZE):
        t = y / (SIZE - 1)
        r = int(BG_TOP[0] * (1 - t) + BG_BOTTOM[0] * t)
        g = int(BG_TOP[1] * (1 - t) + BG_BOTTOM[1] * t)
        b = int(BG_TOP[2] * (1 - t) + BG_BOTTOM[2] * t)
        draw.line([(0, y), (SIZE, y)], fill=(r, g, b))
    return img, draw


def centered(draw, text, font, cy):
    box = draw.textbbox((0, 0), text, font=font)
    w = box[2] - box[0]
    h = box[3] - box[1]
    draw.text(((SIZE - w) / 2, cy - h / 2 - box[1]), text, font=font, fill=TEXT)


def make_avatar(filename, code, name_en, name_zh, out_dir):
    img, draw = vertical_gradient()
    # accent ring
    margin = 26
    draw.rounded_rectangle(
        [margin, margin, SIZE - margin, SIZE - margin],
        radius=48, outline=ACCENT, width=4,
    )
    font_code = load_font(150, bold=True)
    label = name_zh if any("\u4e00" <= c <= "\u9fff" for c in name_zh) else name_en
    font_name = load_font(38, bold=True, cjk=(label == name_zh))
    centered(draw, code, font_code, SIZE * 0.44)
    centered(draw, label, font_name, SIZE * 0.72)
    path = os.path.join(out_dir, filename + ".png")
    img.save(path, "PNG", optimize=True)
    return path, os.path.getsize(path)


def main():
    ap = argparse.ArgumentParser()
    default_out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "avatars")
    ap.add_argument("--out", default=default_out)
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    for filename, code, name_en, name_zh in AVATARS:
        path, size = make_avatar(filename, code, name_en, name_zh, args.out)
        print(f"OK {os.path.basename(path)} ({size} bytes)")
    print(f"Generated {len(AVATARS)} avatars in {args.out}")


if __name__ == "__main__":
    main()
