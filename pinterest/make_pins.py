"""Make 1000x1500 Pinterest pin images from pins.json into pinterest/images/."""
import json
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "images")
FONTS = "C:/Windows/Fonts/"
W, H = 1000, 1500

THEMES = {
    # board: (top colour, bottom colour, accent, label for the bottom bar)
    "img": ((14, 116, 144), (8, 47, 73), (253, 224, 71)),
    "fl": ((30, 41, 99), (11, 15, 38), (96, 165, 250)),
}


def font(name, size):
    return ImageFont.truetype(FONTS + name, size)


def wrap(draw, text, fnt, width):
    words, lines, line = text.split(), [], ""
    for w in words:
        test = (line + " " + w).strip()
        if draw.textlength(test, font=fnt) <= width:
            line = test
        else:
            lines.append(line)
            line = w
    lines.append(line)
    return lines


def gradient(top, bottom):
    img = Image.new("RGB", (W, H), top)
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / (H - 1)
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        d.line([(0, y), (W, y)], fill=c)
    return img


def make(pin):
    top, bottom, accent = THEMES[pin["board"]]
    img = gradient(top, bottom)
    d = ImageDraw.Draw(img)

    # decorative circles
    for (cx, cy, r, a) in [(880, 160, 220, 28), (120, 1250, 260, 22), (900, 1100, 120, 18)]:
        over = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(over).ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255, a))
        img = Image.alpha_composite(img.convert("RGBA"), over).convert("RGB")
        d = ImageDraw.Draw(img)

    # tag pill
    tag_f = font("segoeuib.ttf", 34)
    tw = d.textlength(pin["tag"], font=tag_f)
    d.rounded_rectangle([80, 150, 80 + tw + 60, 222], radius=36, fill=accent)
    d.text((110, 158), pin["tag"], font=tag_f, fill=(15, 23, 42))

    # headline: shrink until it fits in 6 lines
    size = 104
    while True:
        head_f = font("seguibl.ttf", size)
        lines = wrap(d, pin["head"], head_f, W - 160)
        if len(lines) <= 5 or size <= 70:
            break
        size -= 6
    y = 300
    for ln in lines:
        d.text((80, y), ln, font=head_f, fill="white")
        y += int(size * 1.18)

    # accent bar + subline
    y += 30
    d.rectangle([80, y, 200, y + 12], fill=accent)
    y += 50
    sub_f = font("segoeui.ttf", 48)
    for ln in wrap(d, pin["sub"], sub_f, W - 160):
        d.text((80, y), ln, font=sub_f, fill=(226, 232, 240))
        y += 64

    # bottom call to action + domain
    cta_f = font("segoeuib.ttf", 44)
    cta = "Read the free guide  \u2192"
    d.rounded_rectangle([80, H - 330, 80 + d.textlength(cta, font=cta_f) + 80, H - 230], radius=50, fill="white")
    d.text((120, H - 315), cta, font=cta_f, fill=bottom)
    dom_f = font("segoeui.ttf", 34)
    d.text((80, H - 140), pin["domain"], font=dom_f, fill=(203, 213, 225))

    path = os.path.join(OUT, pin["id"] + ".png")
    img.save(path, optimize=True)
    return path


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    pins = json.load(open(os.path.join(HERE, "pins.json"), encoding="utf-8"))
    for p in pins:
        assert len(p["title"]) <= 100, p["id"]
        assert len(p["desc"]) <= 500, p["id"]
        make(p)
    print(len(pins), "pins written to", OUT)
