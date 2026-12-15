#!/usr/bin/env python3
"""依据 Gallery/ 下的图标订阅 JSON 生成各列表的预览拼图。

- QureColor.json        -> Gallery/QureColor_Preview.png
- QureColor-Svg.json    -> Gallery/QureColor-Svg_Preview.png
- QureRegionFlags.json  -> Gallery/QureRegionFlags_Preview.png

PNG 图标用 Pillow 直接缩放；SVG 图标通过 Playwright 启动 Chromium/Edge/Chrome
栅格化，再与 PNG 共用同一套卡片布局绘制。
"""

import base64
import io
import json
import math
import os
import re

from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
REPO_RAW = 'https://raw.githubusercontent.com/LM-Firefly/Qure/main/'
LOGO_PATH = os.path.join(ROOT, 'Gallery', 'Qure_Logo.png')

W = 1520
MARGIN_X = 30
GAP_X = 12
LABEL_TOP_GAP = 5
LABEL_LINE = 18
ROW_GAP = 9
LOGO_W = 760
LOGO_Y = 44
SUBTITLE_H = 28

BG = '#F4F6FA'
CARD_BG = '#FFFFFF'
CARD_BORDER = '#E3E9F2'
DARK_CARD_BG = '#1F2937'
LABEL_COLOR = '#55657D'
SUBTITLE_COLOR = '#6B7C93'

TARGETS = [
    {
        'json': 'Gallery/QureColor.json',
        'out': 'Gallery/QureColor_Preview.png',
        'subtitle': None,
        'kind': 'png',
        'cols': 10,
        'card_h': 100,
        'box_w': 86,
        'box_h': 86,
    },
    {
        'json': 'Gallery/QureColor-Svg.json',
        'out': 'Gallery/QureColor-Svg_Preview.png',
        'subtitle': None,
        'kind': 'svg',
        'cols': 10,
        'card_h': 100,
        'box_w': 86,
        'box_h': 86,
        'svg_max_side': 288,
        'default_ratio': 1.0,
    },
    {
        'json': 'Gallery/QureRegionFlags.json',
        'out': 'Gallery/QureRegionFlags_Preview.png',
        'subtitle': None,
        'kind': 'svg',
        'cols': 8,
        'card_h': 108,
        'box_w': 152,
        'box_h': 88,
        'svg_max_side': 456,
        'default_ratio': 1.5,
    },
]

LABEL_FONTS = [
    'C:/Windows/Fonts/segoeui.ttf',
    '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
    '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf',
    '/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf',
    '/Library/Fonts/Arial.ttf',
    '/System/Library/Fonts/Supplemental/Arial.ttf',
]
SUBTITLE_FONTS = [
    'C:/Windows/Fonts/msyh.ttc',
    'C:/Windows/Fonts/msyh.ttf',
    'C:/Windows/Fonts/simhei.ttf',
    '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',
    '/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc',
    '/usr/share/fonts/noto-cjk/NotoSansCJK-Regular.ttc',
    '/usr/share/fonts/google-noto-cjk/NotoSansCJK-Regular.ttc',
    '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',
    '/usr/share/fonts/opentype/noto/NotoSansSC-Regular.otf',
    '/System/Library/Fonts/PingFang.ttc',
]

SVG_TAG_RE = re.compile(r'<svg\b[^>]*>', re.S | re.I)
XML_DECL_RE = re.compile(r'^\s*<\?xml[^>]*\?>', re.I)
FOREIGN_SELF_CLOSING_RE = re.compile(r'<foreignObject\b[^>]*/>', re.I | re.S)
FOREIGN_BLOCK_RE = re.compile(r'<foreignObject\b.*?</foreignObject\s*>', re.I | re.S)

RENDER_JS = r"""
async (items) => {
  const out = [];
  for (const it of items) {
    const url = URL.createObjectURL(new Blob([it.svg], { type: 'image/svg+xml;charset=utf-8' }));
    try {
      const img = new Image();
      await new Promise((resolve, reject) => {
        img.onload = resolve;
        img.onerror = () => reject(new Error('failed to load SVG'));
        img.src = url;
      });
      const canvas = document.createElement('canvas');
      canvas.width = it.w;
      canvas.height = it.h;
      const ctx = canvas.getContext('2d');
      ctx.drawImage(img, 0, 0, it.w, it.h);
      out.push({ name: it.name, png: canvas.toDataURL('image/png').slice('data:image/png;base64,'.length) });
    } catch (e) {
      out.push({ name: it.name, error: String(e) });
    } finally {
      URL.revokeObjectURL(url);
    }
  }
  return out;
}
"""


def find_font(candidates, what):
    for path in candidates:
        if os.path.exists(path):
            return path
    raise SystemExit(f'No {what} font found; tried: {", ".join(candidates)}')


def load_font(path, size):
    return ImageFont.truetype(path, size)


def needs_dark_card(im):
    # 仅透明背景的浅色图标用深色卡片；白底旗帜等不透明浅色图像保持白卡
    rgba = im.load()
    w, h = im.size
    opaque = []
    transparent = 0
    total = 0
    step = 4
    for y in range(0, h, step):
        for x in range(0, w, step):
            r, g, b, a = rgba[x, y]
            total += 1
            if a > 128:
                opaque.append(0.299 * r + 0.587 * g + 0.114 * b)
            else:
                transparent += 1
    if not opaque or transparent / total < 0.05:
        return False
    avg = sum(opaque) / len(opaque)
    bright = sum(1 for v in opaque if v > 235) / len(opaque)
    return avg > 200 and bright > 0.6


def fit_icon(im, box_w, box_h):
    bbox = im.getbbox()
    if bbox:
        im = im.crop(bbox)
    w, h = im.size
    scale = min(box_w / w, box_h / h)
    nw = max(1, round(w * scale))
    nh = max(1, round(h * scale))
    return im.resize((nw, nh), Image.Resampling.LANCZOS)


def fit_label(draw, text, fonts, max_w):
    for size in (13, 12, 11, 10, 9):
        font = fonts[size]
        if draw.textlength(text, font=font) <= max_w:
            return text, font
    font = fonts[9]
    while len(text) > 1 and draw.textlength(text + '…', font=font) > max_w:
        text = text[:-1]
    return text + '…', font


def read_svg_text(path):
    with open(path, 'rb') as fh:
        raw = fh.read()
    try:
        text = raw.decode('utf-8')
    except UnicodeDecodeError:
        text = raw.decode('latin-1')
    text = text.lstrip('\ufeff')
    text = XML_DECL_RE.sub('', text, count=1)
    # Adobe Illustrator 的 <switch><foreignObject><i:pgfRef/></foreignObject><g>...</g></switch>
    # 会让 canvas 被标记为 tainted；foreignObject 内只是私有元数据，移除后 <g> 回退正常绘制。
    text = FOREIGN_SELF_CLOSING_RE.sub('', text)
    text = FOREIGN_BLOCK_RE.sub('', text)
    return text


def svg_aspect_ratio(text, default):
    match = SVG_TAG_RE.search(text)
    if not match:
        return default
    header = match.group(0)

    def attr(name):
        m = re.search(r'\b' + name + r'\s*=\s*(?:"([^"]*)"|\'([^\']*)\')', header, re.I)
        return (m.group(1) or m.group(2)) if m else None

    def number(value):
        if value is None:
            return None
        m = re.match(r'^\s*([0-9]*\.?[0-9]+)\s*(?:px)?\s*$', value, re.I)
        return float(m.group(1)) if m else None

    width = number(attr('width'))
    height = number(attr('height'))
    if width and height:
        return width / height
    view_box = attr('viewBox')
    if view_box:
        parts = re.split(r'[\s,]+', view_box.strip())
        if len(parts) == 4:
            try:
                return abs(float(parts[2]) / float(parts[3]))
            except (ValueError, ZeroDivisionError):
                pass
    return default


def open_render_page(pw):
    errors = []
    browser = None
    for options in ({}, {'channel': 'msedge'}, {'channel': 'chrome'}):
        try:
            browser = pw.chromium.launch(**options)
            break
        except Exception as exc:
            errors.append(f'{options or {"channel": "chromium"}}: {exc}')
    if browser is None:
        raise SystemExit('Unable to launch a Chromium-based browser:\n' + '\n'.join(errors))
    page = browser.new_page()
    page.set_content('<!doctype html><html><body></body></html>')
    return browser, page


def iter_gallery_images(target, entries, page):
    if target['kind'] == 'png':
        for name, path in entries:
            with Image.open(path) as im:
                yield name, im.convert('RGBA')
        return

    max_side = target['svg_max_side']
    default_ratio = target['default_ratio']
    chunk_size = 60
    for start in range(0, len(entries), chunk_size):
        chunk = entries[start:start + chunk_size]
        items = []
        for name, path in chunk:
            text = read_svg_text(path)
            ratio = svg_aspect_ratio(text, default_ratio)
            if ratio >= 1:
                width, height = max_side, max(1, round(max_side / ratio))
            else:
                width, height = max(1, round(max_side * ratio)), max_side
            items.append({'name': name, 'svg': text, 'w': width, 'h': height})

        results = page.evaluate(RENDER_JS, items)
        if len(results) != len(chunk):
            raise RuntimeError(f'Renderer returned {len(results)} results for {len(chunk)} inputs')
        for (name, path), result in zip(chunk, results):
            if 'error' in result or 'png' not in result:
                raise RuntimeError(f'Failed to rasterize {path}: {result.get("error", "no image data")}')
            im = Image.open(io.BytesIO(base64.b64decode(result['png']))).convert('RGBA')
            yield name, im


def generate_preview(target, subtitle_font_path, label_font_path, page):
    json_path = os.path.join(ROOT, target['json'].replace('/', os.sep))
    with open(json_path, encoding='utf-8') as fh:
        data = json.load(fh)

    entries = []
    for icon in data.get('icons', []):
        name = icon.get('name', '')
        url = icon.get('url', '')
        if not url.startswith(REPO_RAW):
            raise SystemExit(f'{target["json"]}: unexpected icon URL for {name}: {url}')
        path = os.path.join(ROOT, url[len(REPO_RAW):].replace('/', os.sep))
        if not os.path.isfile(path):
            raise SystemExit(f'{target["json"]}: missing icon file for {name}: {path}')
        entries.append((name, path))

    cols = target['cols']
    card_h = target['card_h']
    box_w = target['box_w']
    box_h = target['box_h']
    cell_w = (W - 2 * MARGIN_X - (cols - 1) * GAP_X) / cols
    row_pitch = card_h + LABEL_TOP_GAP + LABEL_LINE + ROW_GAP
    rows = math.ceil(len(entries) / cols)

    logo = Image.open(LOGO_PATH).convert('RGBA')
    logo_h = round(logo.height * LOGO_W / logo.width)
    logo = logo.resize((LOGO_W, logo_h), Image.Resampling.LANCZOS)
    subtitle_y = LOGO_Y + logo_h + 14
    grid_top = subtitle_y + SUBTITLE_H + 30

    height = grid_top + max(rows - 1, 0) * row_pitch + card_h + LABEL_TOP_GAP + LABEL_LINE + 30
    canvas = Image.new('RGB', (W, height), BG)
    draw = ImageDraw.Draw(canvas)

    canvas.paste(logo, ((W - LOGO_W) // 2, LOGO_Y), logo)
    title = target['subtitle'] or os.path.basename(target['json'])
    subtitle_font = load_font(subtitle_font_path, 20)
    subtitle = f'{title} · {len(entries)} 个图标'
    draw.text((W // 2, subtitle_y), subtitle, font=subtitle_font, fill=SUBTITLE_COLOR, anchor='ma')

    fonts = {s: load_font(label_font_path, s) for s in (9, 10, 11, 12, 13)}

    for idx, (name, im) in enumerate(iter_gallery_images(target, entries, page)):
        r, c = divmod(idx, cols)
        cx = MARGIN_X + c * (cell_w + GAP_X)
        cy = grid_top + r * row_pitch
        x0, y0 = round(cx), cy
        x1, y1 = round(cx + cell_w), cy + card_h
        center_x = (x0 + x1) // 2

        dark_card = needs_dark_card(im)
        draw.rounded_rectangle(
            (x0, y0, x1, y1),
            radius=16,
            fill=DARK_CARD_BG if dark_card else CARD_BG,
            outline=None if dark_card else CARD_BORDER,
            width=1,
        )

        icon = fit_icon(im, box_w, box_h)
        ix = center_x - icon.width // 2
        iy = y0 + (card_h - icon.height) // 2
        canvas.paste(icon, (ix, iy), icon)

        label, font = fit_label(draw, name, fonts, cell_w - 4)
        draw.text((center_x, y1 + LABEL_TOP_GAP), label, font=font, fill=LABEL_COLOR, anchor='ma')

    out_rel = target['out']
    out_path = os.path.join(ROOT, out_rel.replace('/', os.sep))
    canvas.save(out_path, optimize=True)
    print(f'{out_rel}: {W}x{height}, {len(entries)} icons, {os.path.getsize(out_path)} bytes')


def main():
    label_font_path = find_font(LABEL_FONTS, 'label')
    subtitle_font_path = find_font(SUBTITLE_FONTS, 'subtitle')
    with sync_playwright() as pw:
        browser, page = open_render_page(pw)
        try:
            for target in TARGETS:
                generate_preview(target, subtitle_font_path, label_font_path, page)
        finally:
            browser.close()


if __name__ == '__main__':
    main()
