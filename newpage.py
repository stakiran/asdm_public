#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
newpage.py

新しいページ（NNN.md）を連番で作成し、テンプレートを埋め込むスクリプト。
"""
import os
import re
import sys

def main():
    # ディレクトリ内の 3 桁番号の Markdown ファイルを検索
    pattern = re.compile(r'^(\d{3})\.md$')
    nums = []
    for fname in os.listdir('.'):
        m = pattern.match(fname)
        if m:
            nums.append(int(m.group(1)))

    max_num = max(nums) if nums else 0
    next_num = max_num + 1
    if next_num > 999:
        print("Error: ページ番号が999を超えました。", file=sys.stderr)
        sys.exit(1)

    new_name = f"{next_num:03}.md"
    template = """# ★：★

## サマリー

## ====

## 背景とアプローチ
- ★
    - 👉️★

## アプローチ詳細

## 議論
- Q: ★
    - Ans: ★
"""

    with open(new_name, 'w', encoding='utf-8') as f:
        f.write(template)

    print(new_name)

if __name__ == '__main__':
    main()
