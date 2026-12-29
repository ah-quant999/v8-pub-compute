"""公开仓纯公开缓存戳 + 风险温度计 JS 封装：零私密、零凭据。"""
import os, re, hashlib, json, datetime
ROOT = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(ROOT, 'data')
RAW = os.path.join(ROOT, 'raw_data')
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
# raw_data/risk_gauge.json → data/RISK_GAUGE.js（与私有站 window.RISK_GAUGE 同封装）
rg = os.path.join(RAW, 'risk_gauge.json')
if os.path.exists(rg):
    js = 'window.RISK_GAUGE = ' + open(rg, encoding='utf-8').read().strip() + ';\n'
    dst = os.path.join(D, 'RISK_GAUGE.js')
    if not os.path.exists(dst) or open(dst, encoding='utf-8').read() != js:
        open(dst, 'w', encoding='utf-8').write(js)
        b['data/RISK_GAUGE.js'] = hashlib.sha1(js.encode('utf-8')).hexdigest()[:10]
json.dump({'generated': datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec='seconds'),
           'count': len(b), 'busters': b},
          open(os.path.join(D, 'PUB_CACHE_BUSTERS.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('PUB_CACHE_BUSTERS', len(b))
