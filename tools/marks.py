"""Export transparent marks. Requires CairoSVG and Pillow. Run after exports.py."""
from io import BytesIO
import re

import cairosvg
from PIL import Image

from colours import ROOT, D, HEX


def gray(match):
    def linear(byte):
        x = byte / 255
        return x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4
    channels = bytes.fromhex(match[1])
    y = sum(linear(x)*w for x,w in zip(channels, (.2126,.7152,.0722)))
    s = 12.92*y if y <= .0031308 else 1.055*y**(1/2.4)-.055
    return '#' + f'{round(255*s):02X}'*3


def build():
    web = ROOT/'web'
    art = (web/'paperweight.svg').read_text(encoding='utf8')
    mono = re.sub(r'#([0-9A-F]{6})\b', gray, art)
    (web/'paperweight-mono.svg').write_text(mono, encoding='utf8')
    for suffix, source in [('', art), ('-mono', mono)]:
        target = ROOT/'tex'/('paperweight'+suffix+'.pdf')
        target.write_bytes(cairosvg.svg2pdf(bytestring=source.encode()))

    # ICO has no media query. Resolve the light version explicitly.
    icon = (web/'favicon.svg').read_text(encoding='utf8')
    icon = re.sub(r'<style>.*?</style>', '', icon, flags=re.S)
    for cls, role in [('p','body'),('c','scale')]:
        value = HEX[D['modes']['day']['favicon'][role]]
        icon = icon.replace(f'class="{cls}"', f'fill="{value}"')
    raw = cairosvg.svg2png(bytestring=icon.encode(), output_width=256, output_height=256)
    Image.open(BytesIO(raw)).save(web/'favicon.ico', sizes=[(n,n) for n in (16,32,64)])


if __name__ == '__main__':
    build()
