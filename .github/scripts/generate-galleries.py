#!/usr/bin/env python3
"""从 IconSet/ 目录重新生成 Gallery/ 下的图标订阅 JSON。

- 完整图库（QureColor.json、QureColor-Svg.json、QureRegionFlags.json）
  按目录扫描重建。
- 分类图库（其余 QureColor-*.json）保留人工整理的子集，过滤掉图标文件
  已不存在的条目，并统一重写 URL。
"""

import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
REPO_RAW = 'https://raw.githubusercontent.com/LM-Firefly/Qure/main/'

FULL_GALLERIES = [
    ('QureColor.json', 'Qure Color', 'IconSet/Color/png', '.png'),
    ('QureColor-Svg.json', 'Qure Color (SVG)', 'IconSet/Color/svg', '.svg'),
    ('QureRegionFlags.json', 'Qure Region Flags', 'IconSet/region-flags', '.svg'),
]


def write_json(fname, name, icons):
    path = os.path.join(ROOT, 'Gallery', fname)
    with open(path, 'w', encoding='utf-8', newline='\n') as fh:
        json.dump({'name': name, 'icons': icons}, fh, ensure_ascii=False, indent=2)
        fh.write('\n')


def list_icons(rel_dir, ext):
    src = os.path.join(ROOT, rel_dir.replace('/', os.sep))
    names = sorted(
        f for f in os.listdir(src)
        if f.endswith(ext) and os.path.isfile(os.path.join(src, f))
    )
    url_base = REPO_RAW + rel_dir + '/'
    return [{'name': n, 'url': url_base + n} for n in names]


def existing_name(fname, default):
    path = os.path.join(ROOT, 'Gallery', fname)
    if os.path.exists(path):
        try:
            with open(path, encoding='utf-8') as fh:
                return json.load(fh).get('name') or default
        except (OSError, ValueError):
            pass
    return default


def main():
    full_names = {f for f, _, _, _ in FULL_GALLERIES}
    png_names = {i['name'] for i in list_icons('IconSet/Color/png', '.png')}

    for fname, default_name, rel_dir, ext in FULL_GALLERIES:
        icons = list_icons(rel_dir, ext)
        write_json(fname, existing_name(fname, default_name), icons)
        print(f'{fname}: {len(icons)} icons <- {rel_dir}')

    gallery_dir = os.path.join(ROOT, 'Gallery')
    for fname in sorted(os.listdir(gallery_dir)):
        if fname in full_names or not fname.startswith('QureColor-') or not fname.endswith('.json'):
            continue
        path = os.path.join(gallery_dir, fname)
        with open(path, encoding='utf-8') as fh:
            data = json.load(fh)
        old = data.get('icons', [])
        kept = [
            {'name': n, 'url': REPO_RAW + 'IconSet/Color/png/' + n}
            for n in (i.get('name', '') for i in old) if n in png_names
        ]
        write_json(fname, data.get('name', ''), kept)
        print(f'{fname}: kept {len(kept)}/{len(old)} entries')


if __name__ == '__main__':
    main()
