"""Tells Bing, Yandex, Seznam and other IndexNow engines which pages changed. Sends only pages with new content.
Run after GitHub Pages has published a change: python _src/indexnow.py   (add --dry to only list the pages)
A page that is not live yet is skipped and stays on the list for the next run.
The key file 455d51a266738de31276645f39afb55e.txt sits at the site root and proves the site is ours."""
import json, pathlib, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(SRC))
from pagehash import page_hash

KEY = '455d51a266738de31276645f39afb55e'
SENT = SRC / 'indexnow_sent.json'
changed = json.loads((SRC / 'changed.json').read_text(encoding='utf-8'))
sent = json.loads(SENT.read_text(encoding='utf-8')) if SENT.exists() else {}
todo = [u for u, c in changed.items() if sent.get(u) != c['hash']]


def live(u):
    try:
        req = urllib.request.Request(f'{u}?t={int(time.time())}', headers={'User-Agent': 'Mozilla/5.0'})
        return page_hash(urllib.request.urlopen(req, timeout=20).read().decode('utf-8')) == changed[u]['hash']
    except Exception:
        return False


with ThreadPoolExecutor(12) as pool:
    ok = [u for u, l in zip(todo, pool.map(live, todo)) if l]
print(len(changed), 'pages,', len(todo), 'changed since the last run,', len(ok), 'of them live')
if '--dry' in sys.argv or not ok:
    print('nothing sent')
else:
    body = json.dumps({'host': 'edgelings.com', 'key': KEY, 'keyLocation': f'https://edgelings.com/{KEY}.txt', 'urlList': ok}).encode()
    req = urllib.request.Request('https://api.indexnow.org/indexnow', data=body, headers={'Content-Type': 'application/json; charset=utf-8'})
    with urllib.request.urlopen(req, timeout=20) as r:
        print('IndexNow answered', r.status, 'for', len(ok), 'pages')
        if r.status in (200, 202):
            sent.update({u: changed[u]['hash'] for u in ok})
            SENT.write_text(json.dumps(sent, indent=1), encoding='utf-8', newline='\n')
