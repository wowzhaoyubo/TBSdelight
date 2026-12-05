# -*- coding: utf-8 -*-
"""把 18 张 16x16 贴图放大拼成一张预览图，方便肉眼检查。"""
import os
import struct
import zlib

S = 16
SCALE = 8
COLS = 6
ROWS = 3
BG_A = (232, 232, 232, 255)
BG_B = (206, 206, 206, 255)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEX = os.path.join(ROOT, 'src', 'main', 'resources', 'assets', 'tbsdelight', 'textures', 'item')
OUT = os.path.join(ROOT, 'tools', 'textures_preview.png')

ORDER = [
    'circuit_flesh', 'circuit_pork', 'false_villager_meat', 'null_residue', 'void_eye', 'broken_heart',
    'hetzer_bone', 'circuit_stew', 'null_soup', 'eye_soup', 'bone_broth', 'watched_stew',
    'broken_steak', 'false_villager_sandwich', 'void_jelly', 'glitch_cookie', 'nulled_tea', 'circuit_bread_slice',
]


def read_png(path):
    d = open(path, 'rb').read()
    assert d[:8] == b'\x89PNG\r\n\x1a\n', 'bad signature ' + path
    pos = 8
    idat = b''
    w = h = None
    while pos < len(d):
        ln = struct.unpack('>I', d[pos:pos + 4])[0]
        tag = d[pos + 4:pos + 8]
        data = d[pos + 8:pos + 8 + ln]
        if tag == b'IHDR':
            w, h, bd, ct = struct.unpack('>IIBB', data[:10])
            assert bd == 8 and ct == 6, ('unexpected bitdepth/colortype', bd, ct)
        elif tag == b'IDAT':
            idat += data
        pos += 12 + ln
    raw = zlib.decompress(idat)
    stride = w * 4 + 1
    rows = []
    for y in range(h):
        row = raw[y * stride:(y + 1) * stride]
        assert row[0] == 0, 'non-zero filter'
        rows.append([tuple(row[1 + i * 4:1 + i * 4 + 4]) for i in range(w)])
    return w, h, rows


def write_png(path, w, h, rows):
    raw = bytearray()
    for y in range(h):
        raw.append(0)
        for x in range(w):
            raw += bytes(rows[y][x])

    def chunk(tag, data):
        return (struct.pack('>I', len(data)) + tag + data
                + struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff))

    png = b'\x89PNG\r\n\x1a\n'
    png += chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 6, 0, 0, 0))
    png += chunk(b'IDAT', zlib.compress(bytes(raw), 9))
    png += chunk(b'IEND', b'')
    open(path, 'wb').write(png)


W = COLS * S * SCALE
H = ROWS * S * SCALE
canvas = [[BG_A for _ in range(W)] for _ in range(H)]

# 棋盘背景
for y in range(H):
    for x in range(W):
        if ((x // 8) + (y // 8)) % 2 == 1:
            canvas[y][x] = BG_B

problems = []
for idx, name in enumerate(ORDER):
    p = os.path.join(TEX, name + '.png')
    w, h, rows = read_png(p)
    if (w, h) != (S, S):
        problems.append('%s size %dx%d' % (name, w, h))
        continue
    cx = (idx % COLS) * S * SCALE
    cy = (idx // COLS) * S * SCALE
    opaque = 0
    for y in range(S):
        for x in range(S):
            r, g, b, a = rows[y][x]
            if a > 0:
                opaque += 1
                for dy in range(SCALE):
                    for dx in range(SCALE):
                        canvas[cy + y * SCALE + dy][cx + x * SCALE + dx] = (r, g, b, 255)
    if opaque == 0:
        problems.append(name + ' is fully transparent')

write_png(OUT, W, H, canvas)
print('preview:', OUT, W, 'x', H, 'bytes:', os.path.getsize(OUT))
print('problems:', problems if problems else 'none')