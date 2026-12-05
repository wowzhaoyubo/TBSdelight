import re, os

p = os.path.join(os.environ['TEMP'], 'fg_meta.xml')
s = open(p, encoding='utf-8').read()
vs = re.findall(r'<version>([^<]+)</version>', s)
print('count', len(vs))
print('ALL:', ', '.join(vs))