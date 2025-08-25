#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
000.md を自動生成するスクリプト。
数字三桁の Markdown ファイル (001.md, 002.md, ...) を走査し、
各ファイルの一行目の見出しを取得して 000.md を作成します。
"""

import os
import re
from pathlib import Path

def main():
    # 作業ディレクトリをスクリプトと同じ場所に設定
    root = Path(__file__).resolve().parent

    # 数字三桁の .md ファイルを収集 (000.md は除外)
    pattern = re.compile(r'^[0-9]{3}\.md$')
    md_files = sorted([f for f in root.iterdir() if pattern.match(f.name) and f.name != '000.md'])

    lines = ['# ページ一覧\n\n']
    for md in md_files:
        with md.open('r', encoding='utf-8') as fh:
            # 一行目を読み込む
            first_line = fh.readline().strip()
        # 見出しの先頭の '#' を取り除く
        heading = first_line.lstrip('#').strip()
        lines.append(f'- [{heading}]({md.name})\n')

    # 000.md に書き出し
    output = root / '000.md'
    with output.open('w', encoding='utf-8') as out_f:
        out_f.writelines(lines)

if __name__ == '__main__':
    main()
