"""Structural preflight for path-only SVG. No drawing or file changes."""
import argparse
import re
import sys
from pathlib import Path
import xml.etree.ElementTree as ET


def tag(e):
    return e.tag.rsplit('}', 1)[-1]


def audit(path):
    root = ET.parse(path).getroot()
    issues, ids, paths = [], set(), []
    box = root.get('viewBox', '')
    if tag(root) != 'svg' or not box:
        issues.append('缺少 SVG 根节点或 viewBox')
    groups = 0

    def walk(e, parents):
        nonlocal groups
        name = e.get('id', '')
        kind = tag(e)
        chain = parents + (e.get('transform', ''),)
        if name:
            if name in ids:
                issues.append('重复 ID ' + name)
            ids.add(name)
        if kind == 'g':
            groups += 1
        if kind in ('image', 'text', 'use', 'foreignObject', 'script', 'feImage',
                    'rect', 'line', 'polygon', 'polyline', 'ellipse', 'circle'):
            issues.append('需检查或转路径 ' + kind + ' ' + name)
        if kind == 'path':
            d = e.get('d', '').strip()
            paths.append((chain, d))
            label = name or str(len(paths))
            if not re.fullmatch(r'[Mm][^MmZz]+[Zz]', d):
                issues.append('未闭合或多轮廓 ' + label)
            if re.search(r'nan|inf', d, re.I):
                issues.append('非有限值 ' + label)
        for child in e:
            walk(child, chain)
    walk(root, ())
    if not groups or not paths:
        issues.append('缺分组或路径')
    print(f'{path.name}  {groups} 组  {len(paths)} 路径  {len(issues)} 项待查')
    for item in issues[:12]:
        print('  ', item)
    return (box, paths), bool(issues)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('inputs', nargs='+', type=Path)
    cli.add_argument('--pair', action='store_true')
    args = cli.parse_args()
    files = [f for p in args.inputs for f in (sorted(p.rglob('*.svg')) if p.is_dir() else [p])]
    if not files or (args.pair and len(files) != 2):
        cli.error('找不到 SVG 或配对文件数不是 2')
    results, failed = [], False
    for f in files:
        try:
            state, bad = audit(f)
        except (OSError, ET.ParseError) as exc:
            print(f, exc)
            return 1
        results.append(state)
        failed |= bad
    if args.pair and results[0] != results[1]:
        print('两版视框、路径数据、顺序或变换不同，请渲染对照')
        failed = True
    return int(failed)


if __name__ == '__main__':
    sys.exit(main())
