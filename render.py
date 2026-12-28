"""Render Kova social images from JSON specs.

Each file in specs/ holds one image or a list of images:
  {"name": "wk51-story-mon", "kind": "story" | "post" | "poll",
   "theme": "teal" | "ivory", "eyebrow": "optional small label",
   "title": "Big headline", "body": "Paragraph", "bullets": ["optional", "list"],
   "footer": "optional small line at the bottom"}
Output: img/<name>.png (story/poll 1080x1920, post 1080x1350).
Only missing images are rendered unless --all is passed.
Also runs every cast_*.py (stick-character scenes drawn with castkit.py)
and every reel_*.py (animated Reels, MP4).
"""
import glob, io, json, os, runpy, sys
import cairosvg
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
TEAL, ORANGE, INK, IVORY, MUTE, PALE = '#0E5E56', '#F08A3C', '#13201D', '#F6F2EA', '#4E5B57', '#CFE0DB'
BOLD = os.path.join(HERE, 'brand', 'bric700.ttf')
REG = os.path.join(HERE, 'brand', 'bric400.ttf')


def font(size, bold=False):
    return ImageFont.truetype(BOLD if bold else REG, size)


def wordmark(white, height):
    svg = open(os.path.join(HERE, 'brand', 'kova-wordmark.svg'), encoding='utf-8').read()
    if white:
        svg = svg.replace('#13201D', '#FFFFFF')
    png = cairosvg.svg2png(bytestring=svg.encode(), output_height=height)
    return Image.open(io.BytesIO(png)).convert('RGBA')


def wrap(draw, text, f, width):
    lines = []
    for para in text.split('\n'):
        line = ''
        for word in para.split(' '):
            test = (line + ' ' + word).strip()
            if draw.textlength(test, font=f) <= width:
                line = test
            else:
                lines.append(line)
                line = word
        lines.append(line)
    return lines


def block(draw, x, y, text, f, fill, width, lh):
    for line in wrap(draw, text, f, width):
        draw.text((x, y), line, font=f, fill=fill)
        y += lh
    return y


def render(spec):
    kind = spec.get('kind', 'story')
    dark = spec.get('theme', 'teal') == 'teal'
    W, H = (1080, 1350) if kind == 'post' else (1080, 1920)
    fg = '#FFFFFF' if dark else INK
    soft = PALE if dark else MUTE
    im = Image.new('RGBA', (W, H), TEAL if dark else IVORY)
    if kind == 'post':
        im.alpha_composite(wordmark(dark, 96), (84, 80))
        top, title_size, body_size, text_w = 300, 100, 50, 888
    else:
        im.alpha_composite(wordmark(dark, 120), (72, 230))
        top, title_size, body_size, text_w = 560, 108, 58, 888
    d = ImageDraw.Draw(im)
    y = top
    if spec.get('eyebrow'):
        y = block(d, 96, y, spec['eyebrow'], font(44, True), ORANGE if dark else '#B5531A', text_w, 56) + 16
    if spec.get('title'):
        y = block(d, 96, y, spec['title'], font(title_size, True), fg, text_w, int(title_size * 1.12)) + 40
    if spec.get('body'):
        y = block(d, 96, y, spec['body'], font(body_size), fg, 880, int(body_size * 1.4)) + 24
    for item in spec.get('bullets', []):
        d.ellipse((96, y + 20, 120, y + 44), fill=ORANGE)
        y = block(d, 150, y, item, font(body_size - 4), fg, 830, int(body_size * 1.3)) + 24
    # poll images leave the space under the title empty for Instagram's poll sticker
    if spec.get('footer'):
        fy = 1220 if kind == 'post' else 1560
        block(d, 96, fy, spec['footer'], font(32 if kind == 'post' else 34), soft, 888, 44)
    return im.convert('RGB')


def main():
    force = '--all' in sys.argv
    os.makedirs(os.path.join(HERE, 'img'), exist_ok=True)
    made = 0
    for path in sorted(glob.glob(os.path.join(HERE, 'specs', '*.json'))):
        data = json.load(open(path, encoding='utf-8'))
        for spec in data if isinstance(data, list) else [data]:
            out = os.path.join(HERE, 'img', spec['name'] + '.png')
            if force or not os.path.exists(out):
                render(spec).save(out, optimize=True)
                made += 1
                print('rendered', out)
    print(made, 'image(s) rendered')
    # illustrated stick-cast images: each cast_*.py draws its own images into img/ (only missing ones;
    # use a new image name for any change, since existing images are never redrawn)
    sys.path.insert(0, HERE)
    for path in sorted(glob.glob(os.path.join(HERE, 'cast_*.py'))):
        runpy.run_path(path)
    # Reels: each reel_*.py builds silent MP4s into img/ (skips files that already exist)
    for path in sorted(glob.glob(os.path.join(HERE, 'reel_*.py'))):
        runpy.run_path(path)


if __name__ == '__main__':
    main()
