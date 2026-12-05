# -*- coding: utf-8 -*-
"""确认 ForgeGradle 6.x 的真实坐标是否可达。"""
import ssl
import time
import urllib.request

CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE

V = '6.0.53'
URLS = [
    'https://maven.minecraftforge.net/net/minecraftforge/gradle/ForgeGradle/%s/ForgeGradle-%s.pom' % (V, V),
    'https://maven.minecraftforge.net/net/minecraftforge/gradle/ForgeGradle/maven-metadata.xml',
    'https://maven.cleanroommc.com/net/minecraftforge/gradle/ForgeGradle/%s/ForgeGradle-%s.pom' % (V, V),
    'https://plugins.gradle.org/m2/net/minecraftforge/gradle/ForgeGradle/%s/ForgeGradle-%s.pom' % (V, V),
    'https://plugins.gradle.org/m2/net/minecraftforge/gradle/net.minecraftforge.gradle.gradle.plugin/%s/net.minecraftforge.gradle.gradle.plugin-%s.pom' % (V, V),
]


def probe(u, timeout=60):
    t0 = time.time()
    try:
        req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
            data = r.read(300000)
            ms = int((time.time() - t0) * 1000)
            return 'OK %s %dms bytes=%d' % (r.status, ms, len(data)), data
    except Exception as e:
        ms = int((time.time() - t0) * 1000)
        return 'ERR %s %s %dms' % (type(e).__name__, getattr(e, 'code', ''), ms), b''


for u in URLS:
    status, data = probe(u)
    print('%s  <-  %s' % (status, u))
    if data and b'<dependency>' in data:
        body = data.decode('utf-8', 'replace')
        deps = [ln.strip() for ln in body.splitlines() if 'artifactId' in ln or 'version' in ln or 'groupId' in ln]
        print('    deps: ' + ' | '.join(deps[:14]))