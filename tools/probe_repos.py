# -*- coding: utf-8 -*-
"""快速探测各仓库上 ForgeGradle 6.x 的真实坐标，短超时、不重试。"""
import ssl
import time
import urllib.request

CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE

URLS = [
    'https://plugins.gradle.org/m2/net/minecraftforge/gradle/net.minecraftforge.gradle.gradle.plugin/maven-metadata.xml',
    'https://plugins.gradle.org/m2/net/minecraftforge/forgegradle/maven-metadata.xml',
    'https://plugins.gradle.org/m2/net/minecraftforge/ForgeGradle/maven-metadata.xml',
    'https://maven.minecraftforge.net/net/minecraftforge/ForgeGradle/6.0.36/ForgeGradle-6.0.36.pom',
    'https://maven.minecraftforge.net/net/minecraftforge/forgegradle/6.0.36/forgegradle-6.0.36.pom',
    'https://repo1.maven.org/maven2/net/minecraftforge/forgegradle/maven-metadata.xml',
]


def probe(u, timeout=20):
    t0 = time.time()
    try:
        req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
            data = r.read(200000)
            ms = int((time.time() - t0) * 1000)
            return 'OK %s %dms bytes=%d' % (r.status, ms, len(data)), data
    except Exception as e:
        ms = int((time.time() - t0) * 1000)
        return 'ERR %s %s %dms' % (type(e).__name__, getattr(e, 'code', ''), ms), b''


out = []
for u in URLS:
    status, data = probe(u)
    out.append('%s  <-  %s' % (status, u))
    if data and b'<version>' in data:
        import re
        vs = re.findall(rb'<version>([^<]+)</version>', data)
        vs = [v.decode() for v in vs]
        six = [v for v in vs if v.startswith('6.')]
        out.append('    versions=%d  six=%s' % (len(vs), ', '.join(six[:12]) if six else 'NONE'))
        out.append('    last=%s' % (', '.join(vs[-4:]) if vs else 'NONE'))

print('\n'.join(out))