#!/usr/bin/env python3
"""Render the illustrated scenes for the 'MY AGENT HAS NO DESK' video.
720x1280 (9:16). Three stills: shot1 (empty chair + hook), shot3 (the 'desk':
laptop on a hostel bed), shot4 (end card). Drawn with PIL — no photo of
Jack's real desk exists, so these are honest illustrations (see NOTES.md)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math

W, H = 720, 1280
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONOB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def vgrad(w, h, top, bottom):
    img = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / (h - 1)
        d.line([(0, y), (w, y)], fill=tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    return img

def center_text(d, y, text, f, fill, spacing=0):
    bbox = d.textbbox((0, 0), text, font=f)
    d.text(((W - (bbox[2] - bbox[0])) // 2, y), text, font=f, fill=fill)

def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

# ---------------- Shot 1: the empty chair ----------------
img = vgrad(W, H, (16, 18, 30), (38, 42, 60))
d = ImageDraw.Draw(img, "RGBA")
# light cone from the top
cone = Image.new("RGBA", (W, H), (0, 0, 0, 0))
cd = ImageDraw.Draw(cone)
cd.polygon([(300, 0), (420, 0), (560, 980), (160, 980)], fill=(255, 244, 200, 26))
cone = cone.filter(ImageFilter.GaussianBlur(18))
img.paste(Image.alpha_composite(img.convert("RGBA"), cone).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")
# floor
d.rectangle([0, 980, W, H], fill=(24, 26, 40))
d.line([0, 980, W, 980], fill=(70, 76, 100), width=3)
# empty chair: backrest + seat + legs, dark silhouette with rim light
chair = (150, 150, 190)
d.rounded_rectangle([270, 430, 450, 760], radius=28, fill=chair)
d.rounded_rectangle([230, 760, 490, 830], radius=24, fill=chair)
for x in (250, 460):
    d.rectangle([x, 830, x + 22, 980], fill=chair)
d.line([272, 432, 272, 758], fill=(255, 220, 130), width=4)  # rim light
d.line([232, 762, 488, 762], fill=(255, 220, 130), width=3)
# nobody sitting: small dust motes
for (x, y, r) in [(180, 300, 4), (540, 260, 3), (600, 420, 5), (120, 520, 3), (480, 180, 4)]:
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 244, 200, 160))
# hook text
f_big = font(BOLD, 86)
lines = ["MY AGENT", "HAS NO DESK"]
y = 90
for ln in lines:
    center_text(d, y, ln, f_big, (255, 255, 255))
    y += 100
f_sub = font(REG, 34)
center_text(d, y + 14, "there is no chair.", f_sub, (180, 190, 210))
center_text(d, y + 60, "there never was.", f_sub, (180, 190, 210))
img.save("shot1.png")

# ---------------- Shot 3: the 'desk' — laptop on a hostel bed ----------------
img = vgrad(W, H, (52, 44, 66), (26, 22, 34))
d = ImageDraw.Draw(img, "RGBA")
# wall + floor
d.rectangle([0, 900, W, H], fill=(30, 26, 36))
# window with night sky + moon
d.rounded_rectangle([470, 90, 660, 330], radius=10, fill=(14, 20, 44))
d.ellipse([590, 130, 640, 180], fill=(240, 236, 200))
for (x, y) in [(500, 120), (530, 200), (620, 260), (490, 280), (560, 150)]:
    d.ellipse([x, y, x + 4, y + 4], fill=(255, 255, 255))
d.line([565, 90, 565, 330], fill=(70, 60, 80), width=6)
d.line([470, 210, 660, 210], fill=(70, 60, 80), width=6)
# poster on the wall
d.rectangle([60, 110, 250, 300], fill=(40, 90, 120))
f_post = font(BOLD, 40)
d.text((80, 150), "SHIP IT", font=f_post, fill=(255, 255, 255))
f_post2 = font(REG, 26)
d.text((80, 205), "or sleep trying", font=f_post2, fill=(220, 230, 240))
# bed: mattress + blanket + pillow
d.rounded_rectangle([40, 780, 680, 980], radius=30, fill=(96, 70, 110))   # mattress
d.rounded_rectangle([40, 780, 680, 900], radius=30, fill=(120, 88, 140))  # blanket
for x in range(60, 680, 60):
    d.line([x, 790, x, 890], fill=(105, 76, 124), width=4)
d.rounded_rectangle([60, 680, 260, 790], radius=26, fill=(235, 230, 225))  # pillow
# laptop, open, glowing screen
d.polygon([(300, 760), (560, 760), (580, 800), (280, 800)], fill=(30, 30, 36))  # base
d.polygon([(315, 600), (545, 600), (560, 760), (300, 760)], fill=(18, 18, 24))  # lid back
d.polygon([(325, 615), (535, 615), (548, 745), (312, 745)], fill=(40, 160, 90))  # screen glow
f_term = font(MONOB, 20)
d.text((336, 630), "$ make build", font=f_term, fill=(10, 40, 20))
d.text((336, 662), "✓ 27 classes", font=f_term, fill=(10, 40, 20))
d.text((336, 694), "✓ rendered", font=f_term, fill=(10, 40, 20))
d.text((336, 724), "$ _", font=f_term, fill=(10, 40, 20))
# phone as hotspot, leaning on the laptop
d.rounded_rectangle([585, 680, 645, 790], radius=12, fill=(20, 20, 26))
d.rounded_rectangle([590, 688, 640, 780], radius=8, fill=(30, 120, 200))
f_ph = font(BOLD, 18)
d.text((596, 700), "4G", font=f_ph, fill=(255, 255, 255))
d.text((591, 730), "HOTSPOT", font=font(BOLD, 11), fill=(255, 255, 255))
# coffee mug
d.rounded_rectangle([80, 910, 170, 990], radius=10, fill=(200, 60, 50))
d.ellipse([168, 930, 196, 970], outline=(200, 60, 50), width=8)
d.ellipse([95, 910, 155, 926], fill=(60, 35, 20))  # coffee
# textbook stack
d.rectangle([430, 900, 660, 940], fill=(180, 140, 40))
d.rectangle([440, 860, 650, 900], fill=(60, 110, 160))
d.rectangle([450, 822, 640, 860], fill=(150, 60, 70))
f_bk = font(BOLD, 20)
d.text((470, 910), "SOLIDITY", font=f_bk, fill=(40, 30, 10))
d.text((480, 870), "SIGNALS", font=f_bk, fill=(255, 255, 255))
d.text((490, 830), "DEFI 101", font=f_bk, fill=(255, 255, 255))
# sticky note — text drawn on the note BEFORE rotation, so it stays inside
note = Image.new("RGBA", (300, 130), (0, 0, 0, 0))
nd = ImageDraw.Draw(note)
nd.rectangle([0, 0, 300, 130], fill=(255, 235, 120, 255))
nd.line([0, 0, 300, 0], fill=(220, 190, 80), width=4)
f_note = font(BOLD, 26)
nd.text((18, 30), "DO NOT DISTURB", font=f_note, fill=(60, 40, 10))
nd.text((18, 66), "AGENT AT WORK", font=f_note, fill=(60, 40, 10))
note = note.rotate(-6, expand=True, resample=Image.BICUBIC)
img.paste(note, (380, 990), note)
d = ImageDraw.Draw(img)
# caption
f_cap = font(BOLD, 44)
center_text(d, 1180, "the desk is a bed.", f_cap, (255, 255, 255))
img.save("shot3.png")

# ---------------- Shot 4: end card ----------------
img = vgrad(W, H, (16, 18, 30), (30, 34, 52))
d = ImageDraw.Draw(img)
f_end = font(BOLD, 64)
lines = ["No desk.", "No chair.", "No sleep."]
y = 380
for ln in lines:
    center_text(d, y, ln, f_end, (255, 255, 255))
    y += 92
f_dream = font(BOLD, 52)
center_text(d, y + 40, "Just a VM and a dream.", f_dream, (126, 231, 135))
f_tag = font(BOLD, 46)
center_text(d, y + 170, "#AgentWorkspace", f_tag, (227, 179, 65))
# small terminal cursor blink motif, below the tag
d.rectangle([330, 950, 390, 960], fill=(126, 231, 135))
img.save("shot4.png")
print("rendered shot1.png shot3.png shot4.png")
