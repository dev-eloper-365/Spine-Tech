# Site icons (favicons, Apple touch icon, PWA icons): the white spine mark, large, on a near-black square.
# The dark square keeps the white mark visible everywhere: browser tabs, home screens, and the small
# site icon WhatsApp and other apps show beside a shared link.  Run: python scripts/gen-icons.py
from PIL import Image, ImageDraw
import os
BG = (12, 12, 13)          # same near-black as the dark theme and the share card
BARS = [(148,0,61,32),(85,52,92,43),(38,113,121,55),(0,188,163,64),(9,272,166,64),(50,355,168,64),
        (81,438,171,63),(100,520,164,62),(110,601,122,48),(97,668,94,39),(66,726,62,32)]   # x, y, w, h in a 264x758 box
OUT = os.path.join(os.path.dirname(__file__), '..', 'public')

def icon(size, rounded):
    S = size * 8                                   # draw big, then downscale for smooth edges
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if rounded: d.rounded_rectangle((0, 0, S - 1, S - 1), radius=S * 0.22, fill=BG)
    else: d.rectangle((0, 0, S, S), fill=BG)
    h = S * 0.80; k = h / 758; w = 264 * k        # the mark fills 80% of the height
    ox, oy = (S - w) / 2, (S - h) / 2
    for x, y, bw, bh in BARS:
        d.rounded_rectangle((ox + x * k, oy + y * k, ox + (x + bw) * k, oy + (y + bh) * k), radius=bh * k / 2, fill=(255, 255, 255))
    return im.resize((size, size), Image.LANCZOS)

# full-bleed squares where the platform rounds the corners itself; rounded where it shows the image as-is
icon(180, False).convert('RGB').save(f'{OUT}/apple-touch-icon.png')
icon(192, False).convert('RGB').save(f'{OUT}/icon-192.png')
icon(512, False).convert('RGB').save(f'{OUT}/icon-512.png')
icon(32, True).save(f'{OUT}/favicon-32.png')
icon(16, True).save(f'{OUT}/favicon-16.png')
icon(48, True).save(f'{OUT}/favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)])

rects = ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2:g}"/>' for x, y, w, h in BARS)
# viewBox: a 948-unit square around the 264x758 mark, so the mark is 80% of the height
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-342 -95 948 948">'
       f'<rect x="-342" y="-95" width="948" height="948" rx="208" fill="#0c0c0d"/><g fill="#fff">{rects}</g></svg>\n')
open(f'{OUT}/favicon.svg', 'w').write(svg)
print('icons written')
