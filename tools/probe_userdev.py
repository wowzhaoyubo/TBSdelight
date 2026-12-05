# -*- coding: utf-8 -*-
"""测 Forge userdev 的可达性与下载速度。"""
import ssl
import time
import urllib.request

CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE

URLS = [
    'https://maven.minecraftforge.net/net/minecraftforge/forge/1.20.1-47.4.3/forge-1.20.1-47.4.3-userdev.jar',
    'https://maven.cleanroommc.com/net/minecraftforge/forge/1.20.1-47.4.3/forge-1.20.1-47.4.3-userdev.jar',
]


def speed_test(u, timeout=30, cap=3_000_000):
    t0 = time.time()
    try:
        req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
            total = r.headers.get('Content-Length')
            got = 0
            first = None
            while got < cap:
                chunk = r.read(65536)
                if not chunk:
                    break
                got += len(chunk)
                if first is None:
                    first = time.time() - t0
            el = time.time() - t0
            kbs = (got / 1024.0) / el if el > 0 else 0
            return 'OK %s total=%s got=%d firstbyte=%.1fs elapsed=%.1fs %.0fKB/s' % (
                r.status, total, got, first or -1, el, kbs)
    except Exception as e:
        return 'ERR %s %s %.1fs' % (type(e).__name__, getattr(e, 'code', ''), time.time() - t0)


for u in URLS:
    print('%s  <-  %s' % (speed_test(u), u))