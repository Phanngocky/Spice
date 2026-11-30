#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import glob, re

for f in sorted(glob.glob('02 - Student Workbook/lab-0[0-9]*.md')):
    with open(f, 'r', encoding='utf-8') as fp:
        t = fp.read()
    orig = t
    # X1: Normalize .include and prose paths to C5_models.txt in working dir
    t = t.replace('"04 - Models_and_Libraries/C5_models.txt"', '"C5_models.txt"')
    if 'lab-00-' not in f:
        t = t.replace('`04 - Models_and_Libraries/C5_models.txt`', '`C5_models.txt` (sao chép vào thư mục làm việc từ gói bài Lab 0)')
    # X2: Remove file:///d:/tam/VLSI_Spice/... and D:\lab_vlsi\
    t = re.sub(r'\[([^\]]+)\]\(file:///d:/tam/VLSI_Spice/02%20-%20Student%20Workbook/images/([^\)]+)\)', r'[\1](images/\2)', t)
    t = re.sub(r'\[([^\]]+)\]\(file:///d:/tam/VLSI_Spice/04%20-%20Models_and_Libraries/C5_models\.txt\)', r'`C5_models.txt`', t)
    t = t.replace('D:\\lab_vlsi\\', '')
    t = t.replace('MATCH 100%', 'MATCH')
    t = t.replace('chính xác 100%', 'chính xác')
    if t != orig:
        with open(f, 'wb') as fp:
            fp.write(t.replace('\r\n', '\n').encode('utf-8'))
        print('Normalized:', f)
