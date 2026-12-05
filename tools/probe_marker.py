# -*- coding: utf-8 -*-
"""验证 ForgeGradle 插件 marker 是否存在；不存在就得用 buildscript classpath。"""
import ssl
import time
import urllib.request

CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE

V = '6.0.53'
REL = 'net/minecraftforge/gradle/net.minecraftforge.gradle.gradle.plugin/%s/net.minecraftforge.gradle.gradle.plugin-%s.pom' % (V, V)
JAR = 'net/minecraftforge/gradle/ForgeGradle/%s/ForgeGradle-%s.jar' % (V, V)

URLS = [
    'https://maven.minecraftforge.net/' + REL,
    'https://maven.cleanroommc.com/' + REL,
    'https://maven.minecraftforge.net/' + JAR,
    'https://maven.cleanroommc.com/' + JAR,
]


def probe(u, timeout=60):
    t0 = time.time()
    try:
        req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
            data = r.read(2_000_000)
            ms = int((time.time() - t0) * 1000)
            return 'OK %s %dms bytes=%d' % (r.status, ms, len(data))
    except Exception as e:
        ms = int((time.time() - t0) * 1000)
        return 'ERR %s %s %dms' % (type(e).__name__, getattr(e, 'code', ''), ms)


for u in URLS:
    print('%s  <-  %s' % (probe(u), u))