# gen/N.png → 透過正本 out/N.png ＋ 地色つき out/N-tile.png ＋ 180/32/16px ＋ og。形は触らない
# 白地で出た時は「外周から塗りつぶし」で背景だけ抜く（白目や顔の白は輪郭の内側なので残る）
import sys
from PIL import Image, ImageDraw, ImageFilter
def unbg(im):
    im = im.convert('RGBA')
    if im.getextrema()[3][0] < 250: return im  # 既に透過
    W, H = im.size; base = im.convert('RGB'); key = (255, 0, 255)
    for p in [(0, 0), (W-1, 0), (0, H-1), (W-1, H-1)] + [(x, y) for x in range(0, W, 64) for y in (0, H-1)] + [(x, y) for y in range(0, H, 64) for x in (0, W-1)]:
        if base.getpixel(p) != key and min(base.getpixel(p)) > 225: ImageDraw.floodfill(base, p, key, thresh=40)
    m = Image.new('L', (W, H)); m.putdata([0 if c == key else 255 for c in base.getdata()])
    m = m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8))  # 縁の白いにじみを1px削って柔らかく
    im.putalpha(m); return im
def square(im, pad=.08):
    im = im.crop(im.getchannel('A').point(lambda v: 255 if v > 24 else 0).getbbox())
    s = round(max(im.size) * (1 + 2 * pad)); c = Image.new('RGBA', (s, s)); c.alpha_composite(im, ((s - im.width) // 2, (s - im.height) // 2)); return c
def run(n):
    w = square(unbg(Image.open(f'gen/{n}.png'))).resize((1024, 1024), Image.LANCZOS); w.save(f'out/{n}.png')
    a = w.getchannel('A'); assert a.getpixel((0, 0)) == 0 and a.getpixel((1023, 1023)) == 0, f'{n}: 角が透過していない'
    t = Image.new('RGBA', (1024, 1024)); m = Image.new('L', (1024, 1024)); ImageDraw.Draw(m).rounded_rectangle((0, 0, 1023, 1023), 230, fill=255)
    t.paste(Image.new('RGBA', (1024, 1024), '#F7F5F3'), mask=m); t.alpha_composite(w.resize((860, 860), Image.LANCZOS), (82, 82)); t.save(f'out/{n}-tile.png')
    t.resize((180, 180), Image.LANCZOS).save(f'out/{n}-180.png'); t.resize((32, 32), Image.LANCZOS).save(f'out/{n}-32.png'); w.resize((16, 16), Image.LANCZOS).save(f'out/{n}-16.png')
    og = Image.new('RGB', (1200, 630), '#F7F5F3'); s = w.resize((520, 520), Image.LANCZOS); og.paste(s, (340, 55), s); og.save(f'out/{n}-og.jpg', quality=90)
    print(n, 'ok  透過率', round(sum(1 for v in a.getdata() if v == 0) / 1024**2 * 100), '%')
for n in sys.argv[1:]: run(n)
