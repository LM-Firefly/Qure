#!/usr/bin/env python3
"""为 IconSet/region-flags 中缺少 viewBox 的 SVG 按 width/height 补全 viewBox。

noto-emoji 上游的部分旗帜只有 width/height。补上等值的
``viewBox="0 0 <width> <height>"`` 不改变坐标系与渲染结果，但让图标能随容器缩放。
已带 viewBox 的文件保持原样；重复运行无副作用。
"""

import glob
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TAG_RE = re.compile(r'<svg\b[^>]*>', re.S | re.I)
NUM_RE = re.compile(r'^\s*(\d+(?:\.\d+)?)(?:px)?\s*$')


def attr(header, name):
    match = re.search(
        r'\b' + name + r'\s*=\s*(?:"([^"]*)"|\'([^\']*)\')', header, re.I)
    if not match:
        return None
    return match.group(1) if match.group(1) is not None else match.group(2)


def main():
    pattern = os.path.join(ROOT, 'IconSet', 'region-flags', '*.svg')
    added = kept = skipped = 0
    for path in sorted(glob.glob(pattern)):
        data = open(path, 'rb').read()
        try:
            text = data.decode('utf-8')
        except UnicodeDecodeError:
            skipped += 1
            print('skip (not utf-8):', os.path.basename(path))
            continue
        match = TAG_RE.search(text)
        if not match:
            skipped += 1
            print('skip (no <svg> tag):', os.path.basename(path))
            continue
        header = match.group(0)
        if attr(header, 'viewBox'):
            kept += 1
            continue
        width = NUM_RE.match(attr(header, 'width') or '')
        height = NUM_RE.match(attr(header, 'height') or '')
        if not (width and height):
            skipped += 1
            print('skip (no numeric width/height):', os.path.basename(path))
            continue
        closing = '/>' if header.endswith('/>') else '>'
        body = header[:-len(closing)].rstrip()
        new_header = f'{body} viewBox="0 0 {width.group(1)} {height.group(1)}"{closing}'
        new_text = text[:match.start()] + new_header + text[match.end():]
        open(path, 'wb').write(new_text.encode('utf-8'))
        added += 1
    print(f'viewBox added: {added}, already present: {kept}, skipped: {skipped}')


if __name__ == '__main__':
    main()
