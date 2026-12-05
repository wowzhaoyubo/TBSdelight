# -*- coding: utf-8 -*-
"""
TBS 乐事 物品贴图生成器
输出 18 张 16x16 PNG 到 assets/tbsdelight/textures/item/
纯标准库实现（zlib + struct 手工编码 PNG），不依赖 Pillow。
"""
import os
import random
import struct
import zlib

S = 16
OUT = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    'src', 'main', 'resources', 'assets', 'tbsdelight', 'textures', 'item')


def C(r, g, b):
    return (r, g, b, 255)


TRANSPARENT = (0, 0, 0, 0)

CIRC_D = C(48, 78, 52)
CIRC = C(96, 138, 82)
CIRC_L = C(148, 196, 124)
CIRC_GLOW = C(150, 255, 200)

NULL_D = C(30, 26, 38)
NULL = C(58, 48, 74)
NULL_L = C(104, 82, 132)
NULL_GLOW = C(186, 132, 246)

VOID_D = C(22, 14, 34)
VOID = C(48, 32, 72)
VOID_L = C(112, 68, 178)
VOID_GLOW = C(196, 148, 255)

BONE_D = C(150, 142, 120)
BONE = C(226, 220, 198)
BONE_L = C(248, 246, 236)

MEAT_D = C(112, 92, 98)
MEAT = C(184, 164, 166)
MEAT_L = C(222, 208, 208)
FAT = C(238, 232, 214)

HEART_D = C(66, 10, 16)
HEART = C(148, 28, 38)
HEART_L = C(198, 62, 66)

BREAD_D = C(140, 96, 52)
BREAD = C(196, 148, 92)
BREAD_L = C(228, 190, 138)

BOWL_D = C(58, 38, 24)
BOWL = C(112, 78, 48)
BOWL_L = C(152, 110, 70)


def blank():
    return [[TRANSPARENT for _ in range(S)] for _ in range(S)]


def copy(im):
    return [row[:] for row in im]


def put(im, x, y, c):
    if 0 <= x < S and 0 <= y < S:
        im[y][x] = c


def get(im, x, y):
    if 0 <= x < S and 0 <= y < S:
        return im[y][x]
    return TRANSPARENT


def write_png(path, im):
    raw = bytearray()
    for y in range(S):
        raw.append(0)  # filter: none
        for x in range(S):
            r, g, b, a = im[y][x]
            raw += bytes((r, g, b, a))

    def chunk(tag, data):
        return (struct.pack('>I', len(data)) + tag + data
                + struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff))

    png = b'\x89PNG\r\n\x1a\n'
    png += chunk(b'IHDR', struct.pack('>IIBBBBB', S, S, 8, 6, 0, 0, 0))
    png += chunk(b'IDAT', zlib.compress(bytes(raw), 9))
    png += chunk(b'IEND', b'')
    with open(path, 'wb') as f:
        f.write(png)


def outline_dark(im, color):
    """给已有像素加一圈外描边（4 邻域），让轮廓从背景里跳出来。"""
    out = copy(im)
    for y in range(S):
        for x in range(S):
            if im[y][x][3] > 0:
                continue
            near = False
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < S and 0 <= ny < S and im[ny][nx][3] > 0:
                    near = True
                    break
            if near:
                out[y][x] = color
    return out


def fleshy(seed, base, dark, light, fat_color=None, fat_count=3, rx=5.0, ry=4.2):
    im = blank()
    rnd = random.Random(seed)
    cx, cy = 8.0, 8.4
    for y in range(S):
        for x in range(S):
            dx = (x - cx) / rx
            dy = (y - cy) / ry
            d = dx * dx + dy * dy
            if d > 1.0:
                continue
            n = rnd.random()
            if d > 0.72:
                c = dark
            elif n < 0.16:
                c = dark
            elif n < 0.30:
                c = light
            else:
                c = base
            put(im, x, y, c)
    if fat_color:
        placed = 0
        tries = 0
        while placed < fat_count and tries < 60:
            tries += 1
            x, y = rnd.randint(4, 11), rnd.randint(5, 11)
            if get(im, x, y)[3] > 0:
                put(im, x, y, fat_color)
                placed += 1
    return im


def bowl(soup, soup_dark, bits):
    im = blank()
    for y in range(8, 14):
        inset = (y - 8) // 2
        for x in range(3 + inset, 13 - inset):
            if y == 13:
                c = BOWL_D
            elif x == 3 + inset:
                c = BOWL_L
            elif x == 12 - inset:
                c = BOWL_D
            else:
                c = BOWL
            put(im, x, y, c)
    for y in range(6, 9):
        for x in range(3, 13):
            put(im, x, y, soup_dark if y == 8 else soup)
    put(im, 3, 6, BOWL_L)
    put(im, 12, 6, BOWL_D)
    for (bx, by, bc) in bits:
        put(im, bx, by, bc)
    return im


def plate(seed, base, dark, light):
    im = blank()
    rnd = random.Random(seed)
    for y in range(S):
        for x in range(S):
            dx = (x - 8.0) / 5.6
            dy = (y - 8.6) / 3.4
            d = dx * dx + dy * dy
            if d > 1.0:
                continue
            n = rnd.random()
            if d > 0.80:
                c = dark
            elif y < 7 and n < 0.4:
                c = light
            elif n < 0.14:
                c = light
            elif n < 0.26:
                c = dark
            else:
                c = base
            put(im, x, y, c)
    for _ in range(6):
        x, y = rnd.randint(4, 11), rnd.randint(6, 10)
        if get(im, x, y)[3] > 0:
            put(im, x, y, dark)
    return im


def chunk_pile(seed, base, dark, light, glow=None):
    im = blank()
    rnd = random.Random(seed)
    for y in range(S):
        for x in range(S):
            dx = (x - 8.0) / 5.4
            dy = (y - 9.6) / 4.0
            d = dx * dx + dy * dy
            if d > 1.0 or y < 5:
                continue
            n = rnd.random()
            if d > 0.74:
                c = dark
            elif n < 0.22:
                c = light
            elif n < 0.36:
                c = dark
            else:
                c = base
            put(im, x, y, c)
    if glow:
        for _ in range(4):
            x, y = rnd.randint(5, 10), rnd.randint(7, 11)
            if get(im, x, y)[3] > 0:
                put(im, x, y, glow)
    return im


# ---------- 18 个物品 ----------

def make_circuit_flesh():
    im = fleshy(11, CIRC, CIRC_D, CIRC_L, CIRC_GLOW, 3)
    for x, y in ((5, 6), (6, 7), (7, 7), (8, 8), (9, 9), (10, 10)):
        put(im, x, y, CIRC_D)
    put(im, 7, 7, CIRC_GLOW)
    return outline_dark(im, CIRC_D)


def make_circuit_pork():
    im = fleshy(23, C(198, 132, 132), C(138, 74, 78), C(232, 176, 172), FAT, 4, 5.2, 4.0)
    for x, y in ((4, 9), (5, 9), (6, 8), (7, 8), (8, 9), (9, 9), (10, 10)):
        put(im, x, y, CIRC_D)
    put(im, 6, 8, CIRC_GLOW)
    return outline_dark(im, C(112, 56, 60))


def make_false_villager_meat():
    im = fleshy(37, MEAT, MEAT_D, MEAT_L, FAT, 2, 4.8, 4.6)
    for x, y in ((7, 9), (8, 9), (7, 10), (8, 10)):
        put(im, x, y, C(146, 62, 62))
    return outline_dark(im, MEAT_D)


def make_null_residue():
    im = chunk_pile(53, NULL, NULL_D, NULL_L, NULL_GLOW)
    return outline_dark(im, NULL_D)


def make_void_eye():
    im = blank()
    for y in range(S):
        for x in range(S):
            dx = (x - 8.0) / 5.2
            dy = (y - 8.0) / 4.4
            d = dx * dx + dy * dy
            if d <= 1.0:
                put(im, x, y, VOID_L if d > 0.7 else VOID)
    for y in range(S):
        for x in range(S):
            dx = (x - 8.0) / 2.4
            dy = (y - 8.0) / 3.0
            if dx * dx + dy * dy <= 1.0:
                put(im, x, y, VOID_D)
    put(im, 7, 6, VOID_GLOW)
    put(im, 6, 7, VOID_GLOW)
    for x, y in ((3, 7), (4, 6), (12, 9), (11, 10)):
        put(im, x, y, C(150, 40, 60))
    return outline_dark(im, VOID_D)


def make_broken_heart():
    im = blank()
    rows = {
        3: (3, 13), 4: (2, 14), 5: (2, 14), 6: (2, 14), 7: (3, 13),
        8: (4, 12), 9: (5, 11), 10: (6, 10), 11: (7, 9), 12: (8, 8),
    }
    for y, (x0, x1) in rows.items():
        for x in range(x0, x1):
            put(im, x, y, HEART)
    for x in range(3, 13):
        put(im, x, 2, HEART)
    # 两瓣之间的凹陷
    for x in (3, 4, 11, 12):
        put(im, x, 2, TRANSPARENT)
    put(im, 7, 2, TRANSPARENT)
    put(im, 8, 2, TRANSPARENT)
    for x, y in ((4, 4), (5, 4), (4, 5)):
        put(im, x, y, HEART_L)
    for x, y in ((8, 3), (8, 4), (7, 5), (8, 6), (9, 7), (8, 8), (7, 9), (8, 10)):
        put(im, x, y, HEART_D)
    return outline_dark(im, HEART_D)


def make_hetzer_bone():
    im = blank()
    # 主干：粗 2px 的斜骨，从 (4,11) 到 (11,4)
    for i in range(4, 12):
        put(im, i, 15 - i, BONE)
        put(im, i + 1, 15 - i, BONE)
        put(im, i, 16 - i, BONE_D)
        put(im, i + 1, 16 - i, BONE_D)
    # 下端骨节（左下，球状鼓起）
    for x in range(2, 6):
        for y in range(10, 14):
            dx = (x - 3.6) / 1.7
            dy = (y - 11.6) / 1.7
            if dx * dx + dy * dy <= 1.0:
                put(im, x, y, BONE)
    put(im, 3, 11, BONE_L)
    # 上端骨节（右上）
    for x in range(10, 14):
        for y in range(1, 5):
            dx = (x - 12.2) / 1.7
            dy = (y - 2.4) / 1.7
            if dx * dx + dy * dy <= 1.0:
                put(im, x, y, BONE)
    put(im, 12, 3, BONE_L)
    # 骨裂
    for x, y in ((7, 8), (8, 7), (6, 9)):
        put(im, x, y, BONE_D)
    return outline_dark(im, BONE_D)


def make_circuit_stew():
    return bowl(C(72, 92, 60), C(46, 62, 40),
                [(5, 7, CIRC_GLOW), (8, 7, CIRC), (10, 7, CIRC_L), (7, 7, CIRC_D)])


def make_null_soup():
    return bowl(C(44, 38, 56), C(26, 22, 36),
                [(6, 7, NULL_GLOW), (9, 7, NULL_L), (11, 7, NULL_GLOW)])


def make_eye_soup():
    im = bowl(C(96, 72, 58), C(66, 46, 36), [])
    # 汤面上浮着两只眼睛：眼白 + 压上去的黑瞳
    for cx in (6, 10):
        put(im, cx - 1, 7, C(246, 244, 232))
        put(im, cx, 7, C(246, 244, 232))
        put(im, cx, 6, C(246, 244, 232))
        put(im, cx + 1, 7, C(214, 210, 196))
    for cx in (6, 10):
        put(im, cx, 7, C(20, 16, 20))
    return im


def make_bone_broth():
    return bowl(C(178, 168, 140), C(140, 130, 106),
                [(6, 7, BONE), (9, 7, BONE), (11, 7, BONE_D)])


def make_watched_stew():
    im = bowl(C(64, 40, 44), C(42, 24, 28),
              [(6, 7, C(214, 206, 190)), (9, 7, C(214, 206, 190))])
    for x in (6, 9):
        put(im, x, 6, C(250, 250, 250))
        put(im, x, 7, C(20, 16, 20))
    return im


def make_broken_steak():
    im = plate(97, C(128, 78, 52), C(74, 40, 26), C(172, 112, 76))
    for x, y in ((7, 7), (8, 7), (8, 8), (9, 8), (9, 9)):
        put(im, x, y, C(188, 60, 64))
    return outline_dark(im, C(74, 40, 26))


def make_false_villager_sandwich():
    im = blank()
    for y in range(11, 14):
        for x in range(2, 14):
            put(im, x, y, BREAD if y < 13 else BREAD_D)
    for y in range(9, 11):
        for x in range(3, 13):
            put(im, x, y, MEAT if y == 9 else MEAT_D)
    for x in range(3, 13):
        put(im, x, 8, C(96, 152, 76))
    put(im, 4, 7, C(96, 152, 76))
    put(im, 11, 7, C(96, 152, 76))
    for y in range(4, 7):
        for x in range(2, 14):
            put(im, x, y, BREAD_L if y == 4 else BREAD)
    for x in range(3, 13):
        put(im, x, 3, BREAD_L)
    for x, y in ((5, 4), (9, 4), (7, 5), (11, 5)):
        put(im, x, y, C(246, 240, 220))
    return outline_dark(im, BREAD_D)


def make_void_jelly():
    im = blank()
    rnd = random.Random(131)
    # 一块方形果冻，四角削掉一点
    for y in range(4, 13):
        for x in range(3, 13):
            if (x in (3, 12)) and (y in (4, 12)):
                continue
            if y < 6:
                c = VOID_L
            elif y > 10:
                c = VOID_D
            else:
                c = VOID
            put(im, x, y, c)
    # 内部气泡
    for _ in range(6):
        x, y = rnd.randint(5, 10), rnd.randint(6, 10)
        put(im, x, y, VOID_GLOW)
    # 顶部高光带
    for x in range(4, 12):
        put(im, x, 5, C(210, 180, 255))
    # 左侧反光
    for y in range(6, 10):
        put(im, 4, y, VOID_L)
    return outline_dark(im, VOID_D)


def make_glitch_cookie():
    im = blank()
    for y in range(S):
        for x in range(S):
            dx = (x - 8.0) / 5.4
            dy = (y - 8.2) / 5.0
            d = dx * dx + dy * dy
            if d <= 1.0:
                put(im, x, y, C(150, 104, 62) if d > 0.7 else C(196, 142, 86))
    for x, y, c in [(5, 6, CIRC_GLOW), (9, 5, NULL_GLOW), (7, 8, VOID_GLOW),
                    (11, 9, CIRC_GLOW), (6, 10, NULL_GLOW), (9, 11, VOID_GLOW)]:
        put(im, x, y, c)
        put(im, x + 1, y, c)
    return outline_dark(im, C(104, 66, 38))


def make_nulled_tea():
    im = blank()
    for y in range(8, 14):
        inset = 0 if y < 12 else 1
        for x in range(4 + inset, 12 - inset):
            put(im, x, y, C(206, 202, 194) if y < 12 else C(160, 156, 148))
    for x in range(4, 12):
        put(im, x, 7, NULL_D)
        put(im, x, 8, NULL)
    for x, y in ((12, 9), (13, 9), (13, 10), (12, 11)):
        put(im, x, y, C(206, 202, 194))
    for x, y in ((6, 5), (7, 4), (8, 5), (9, 4), (10, 5)):
        put(im, x, y, NULL_GLOW)
    return outline_dark(im, C(140, 136, 128))


def make_circuit_bread_slice():
    im = blank()
    for y in range(4, 14):
        for x in range(2, 14):
            put(im, x, y, BREAD)
    for x in range(3, 13):
        put(im, x, 3, BREAD_L)
    for x in range(2, 14):
        put(im, x, 13, BREAD_D)
    for y in range(3, 14):
        put(im, 2, y, BREAD_D)
        put(im, 13, y, BREAD_D)
    for x, y in ((5, 6), (6, 6), (7, 7), (8, 7), (9, 8), (10, 8)):
        put(im, x, y, CIRC_D)
    put(im, 7, 7, CIRC_GLOW)
    put(im, 10, 8, CIRC_GLOW)
    for x in (6, 7, 8):
        put(im, x, 10, CIRC_D)
    put(im, 8, 10, CIRC_GLOW)
    return outline_dark(im, BREAD_D)


ITEMS = {
    'circuit_flesh': make_circuit_flesh,
    'circuit_pork': make_circuit_pork,
    'false_villager_meat': make_false_villager_meat,
    'null_residue': make_null_residue,
    'void_eye': make_void_eye,
    'broken_heart': make_broken_heart,
    'hetzer_bone': make_hetzer_bone,
    'circuit_stew': make_circuit_stew,
    'null_soup': make_null_soup,
    'eye_soup': make_eye_soup,
    'bone_broth': make_bone_broth,
    'watched_stew': make_watched_stew,
    'broken_steak': make_broken_steak,
    'false_villager_sandwich': make_false_villager_sandwich,
    'void_jelly': make_void_jelly,
    'glitch_cookie': make_glitch_cookie,
    'nulled_tea': make_nulled_tea,
    'circuit_bread_slice': make_circuit_bread_slice,
}

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    lines = []
    for name, fn in ITEMS.items():
        im = fn()
        path = os.path.join(OUT, name + '.png')
        write_png(path, im)
        colors = len(set(p for row in im for p in row))
        opaque = sum(1 for row in im for p in row if p[3] > 0)
        lines.append('%-26s colors=%-3d opaque=%3d bytes=%d'
                     % (name, colors, opaque, os.path.getsize(path)))
    print('\n'.join(lines))
    print('total:', len(lines))