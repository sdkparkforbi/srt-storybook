# -*- coding: utf-8 -*-
"""썸네일(1200x630) 생성 — 동화 그림책 표지 스타일."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
img = Image.new("RGB", (W, H), "#FFF7EA")
d = ImageDraw.Draw(img)

# --- soft vertical-ish gradient background ---
top = (255, 233, 200); bot = (252, 224, 215)
for y in range(H):
    t = y / H
    r = int(top[0] + (bot[0]-top[0])*t)
    g = int(top[1] + (bot[1]-top[1])*t)
    b = int(top[2] + (bot[2]-top[2])*t)
    d.line([(0, y), (W, y)], fill=(r, g, b))

# rounded card
def rrect(box, rad, fill, outline=None, width=1):
    d.rounded_rectangle(box, radius=rad, fill=fill, outline=outline, width=width)

rrect([40, 40, W-40, H-40], 36, "#FFFDF8", outline="#EBD9BE", width=3)

# sun
d.ellipse([920, 80, 1060, 220], fill="#F2B441")
for ang in range(0, 360, 45):
    import math
    cx, cy = 990, 150
    x1 = cx + 78*math.cos(math.radians(ang)); y1 = cy + 78*math.sin(math.radians(ang))
    x2 = cx + 100*math.cos(math.radians(ang)); y2 = cy + 100*math.sin(math.radians(ang))
    d.line([(x1, y1), (x2, y2)], fill="#F2B441", width=8)

# fonts
def F(path, size):
    return ImageFont.truetype(path, size)
malgunbd = "C:/Windows/Fonts/malgunbd.ttf"
malgun = "C:/Windows/Fonts/malgun.ttf"

# --- bear with armor (left) ---
bx, by = 250, 360
# body + armor
d.rounded_rectangle([bx-70, by-10, bx+70, by+130], radius=34, fill="#A9866B")
d.rounded_rectangle([bx-70, by-10, bx+70, by+130], radius=34, outline="#7d8aa3", width=10)
d.line([bx-70, by+40, bx+70, by+40], fill="#7d8aa3", width=8)
d.line([bx-70, by+85, bx+70, by+85], fill="#7d8aa3", width=8)
d.rounded_rectangle([bx-32, by+5, bx+32, by+33], radius=6, fill="#9aa6bd")
d.text((bx, by+19), "RWA", font=F(malgunbd, 18), fill="#fff", anchor="mm")
# head
d.ellipse([bx-52, by-95, bx+52, by+9], fill="#A9866B")
d.ellipse([bx-58, by-104, bx-22, by-68], fill="#A9866B")
d.ellipse([bx+22, by-104, bx+58, by-68], fill="#A9866B")
d.ellipse([bx-50, by-96, bx-30, by-76], fill="#caa985")
d.ellipse([bx+30, by-96, bx+50, by-76], fill="#caa985")
d.ellipse([bx-24, by-52, bx-12, by-40], fill="#33384D")
d.ellipse([bx+12, by-52, bx+24, by-40], fill="#33384D")
d.ellipse([bx-10, by-36, bx+10, by-24], fill="#6b4f3a")
d.arc([bx-18, by-30, bx+18, by-8], start=10, end=170, fill="#5b4030", width=4)

# --- titles (right) ---
tx = 470
d.rounded_rectangle([tx, 95, tx+380, 150], radius=28, fill="#fff", outline="#E8775A", width=3)
d.text((tx+190, 122), "연구 드래프트 · 동화 그림책 에디션", font=F(malgunbd, 22), fill="#cf5a3e", anchor="mm")

d.text((tx, 185), "갑옷을 벗은", font=F(malgunbd, 78), fill="#33384D")
d.text((tx, 270), "곰돌이 은행", font=F(malgunbd, 78), fill="#E8775A")
d.text((tx, 372), "~ SRT 마법으로 마을을 구한 이야기 ~", font=F(malgunbd, 30), fill="#2E8B8B")

# academic line
d.text((tx, 440), "중요위험이전(SRT) 증권화의 국내 은행", font=F(malgun, 24), fill="#6B6F86")
d.text((tx, 474), "자본경감·대출확대 효과 연구설계", font=F(malgun, 24), fill="#6B6F86")
d.text((tx, 516), "방법론 · 예상결과 · 잠정결론  |  Working Draft v0.1", font=F(malgun, 20), fill="#9a8a72")

# little risk goblin near bear
gx, gy = 250, 175
d.ellipse([gx-30, gy-26, gx+30, gy+26], fill="#9B6A9E")
d.polygon([(gx-26, gy-12), (gx-44, gy-26), (gx-36, gy-6)], fill="#7d5380")
d.polygon([(gx+26, gy-12), (gx+44, gy-26), (gx+36, gy-6)], fill="#7d5380")
d.ellipse([gx-14, gy-8, gx-4, gy+2], fill="#fff")
d.ellipse([gx+4, gy-8, gx+14, gy+2], fill="#fff")
d.ellipse([gx-11, gy-6, gx-7, gy-2], fill="#33384D")
d.ellipse([gx+7, gy-6, gx+11, gy-2], fill="#33384D")
d.text((gx, gy+44), "위험 도깨비", font=F(malgunbd, 16), fill="#6c4570", anchor="mm")

img.save("assets/thumbnail.png", "PNG")
print("saved assets/thumbnail.png", img.size)
