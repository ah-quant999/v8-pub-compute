"""公开仓纯公开缓存戳计算器：仅扫 data/*.js 与 index.html，零私密、零凭据。"""
import os, re, hashlib, json, datetime
ROOT = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(ROOT, 'data')
b = {}
for fn in sorted(os.listdir(D)):
    if fn.endswith('.js'):
        b['data/' + fn] = hashlib.sha1(open(os.path.join(D, fn), 'rb').read()).hexdigest()[:10]
p = os.path.join(ROOT, 'index.html')
if os.path.exists(p):
    h = open(p, encoding='utf-8').read()
    h2 = re.sub(r'(data/[A-Za-z0-9_-]+\.js)(\?v=[a-f0-9]+)?',
                lambda m: m.group(1) + '?v=' + b[m.group(1)] if m.group(1) in b else m.group(0), h)
    if h2 != h:
        open(p, 'w', encoding='utf-8').write(h2)
        print('index.html ?v 已对齐', len(b), '个公开数据文件')
json.dump({'generated': datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec='seconds'),
           'count': len(b), 'busters': b},
          open(os.path.join(D, 'PUB_CACHE_BUSTERS.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('PUB_CACHE_BUSTERS', len(b))
