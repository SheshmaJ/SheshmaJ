"""Generate a static, original green data-grid portrait banner from your photo."""
import argparse
from pathlib import Path
from PIL import Image, ImageOps

def generate(source, destination):
    im = ImageOps.fit(Image.open(source).convert("L"), (55, 55))
    cell, x0, y0 = 6, 493, 28
    canvas = ['<svg xmlns="http://www.w3.org/2000/svg" width="840" height="386" viewBox="0 0 840 386">',
              '<rect width="840" height="386" rx="18" fill="#081711"/>',
              '<rect x="12" y="12" width="816" height="362" rx="12" fill="none" stroke="#225a45"/>',
              '<g font-family="monospace">',
              '<text x="34" y="54" font-size="14" fill="#61d7a1">DATA SCIENCE / PORTFOLIO</text>',
              '<text x="34" y="119" font-size="34" font-weight="bold" fill="#e1f8ec">SHESHMA</text>',
              '<text x="34" y="160" font-size="34" font-weight="bold" fill="#e1f8ec">JAGANATHAN</text>',
              '<text x="34" y="204" font-size="16" fill="#a4c7b5">Machine Learning · Analytics · AI</text>',
              '<text x="34" y="250" font-size="14" fill="#59db94">243K+ locations scored</text>',
              '<text x="34" y="278" font-size="14" fill="#59db94">Public health · Energy · Business</text>',
              '<text x="34" y="330" font-size="12" fill="#9bbbaf">github.com/SheshmaJ</text>',
              '</g>']
    # Quantized palette creates a pixel-art look, without implying actual contributions.
    palette = ['#10291e', '#1a4630', '#236e44', '#329f60', '#59d78a', '#a1fac2']
    for y in range(im.height):
        for x in range(im.width):
            color = palette[min(len(palette)-1, im.getpixel((x,y))*len(palette)//256)]
            canvas.append(f'<rect x="{x0+x*cell}" y="{y0+y*cell}" width="5" height="5" rx="1" fill="{color}"/>')
    canvas.append('</svg>')
    Path(destination).write_text('\n'.join(canvas), encoding='utf-8')

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("photo", nargs="?", default="profile.png")
    parser.add_argument("-o", "--output", default="portrait.svg")
    args = parser.parse_args()
    generate(args.photo, args.output)
