# -*- coding: utf-8 -*-
"""在多个镜像上找 ForgeGradle 6.x。"""
import re
import ssl
import time
import urllib.request

CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE

URLS = [
    'https://maven.fastmirror.net/repositories/minecraft/net/minecraftforge/forgegradle/maven-metadata.xml',
    'https://maven.fastmirror.net/repositories/maven/net/minecraftforge/forgegradle/maven-metadata.xml',
    'https://maven.fastmirror.net/repositories/minecraft/net/minecraftforge/forge/1.20.1-47.4.3/forge-1.20.1-47.4.3.pom',
    'https://mirrors.cloud.tencent.com/nexus/repository/maven-public/net/minecraftforge/forgegradle/maven-metadata.xml',
    'https://maven.aliyun.com/repository/public/net/minecraftforge/forgegradle/maven-metadata.xml',
    'https://repo.huaweicloud.com/repository/maven/net/minecraftforge/forgegradle/maven-metadata.xml',
]


def probe(u, timeout=25):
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


out = []
for u in URLS:
    status, data = probe(u)
    out.append('%s  <-  %s' % (status, u))
    if data and b'<version>' in data:
        vs = [v.decode() for v in re.findall(rb'<version>([^<]+)</version>', data)]
        six = [v for v in vs if v.startswith('6.')]
        out.append('    versions=%d  six_count=%d  six=%s'
                   % (len(vs), len(six), ', '.join(six[:10]) if six else 'NONE'))
        out.append('    last=%s' % (', '.join(vs[-4:]) if vs else 'NONE'))

print('\n'.join(out))