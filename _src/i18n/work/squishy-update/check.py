import json,sys,re
E=json.load(open('/home/claude/sq/en_new.json'))
for p in sys.argv[1:]:
    T=json.load(open(p)); e=[]
    if list(T)!=list(E): e.append('keys or order differ')
    cjk=any(x in p for x in ('/ja/','/ko/','/zh-')) or p.split('/')[0] in ('ja','ko','zh-Hans','zh-Hant')
    for k,s in T.items():
        if re.search('[\u2013\u2014;\uff1b!\uff01]',s): e.append(k+': dash, semicolon or exclamation mark')
        if s!=s.strip(): e.append(k+': spaces')
        n=60 if k.endswith('_title') else 160 if k.endswith('_desc') else 0
        if cjk: n=n//2+(2 if n==60 else 0)
        if n and len(s)>n*1.08: e.append(f'{k}: {len(s)} characters, limit {n}')
        for w in ('Edgelings','iPhone','iPad','Android'):
            if w in E[k] and w not in s: e.append(f'{k}: {w} missing')
    if not T['meta_index_title'].startswith('Edgelings'): e.append('title must start with Edgelings')
    for k in ('meta_play_desc',):
        if '15' not in T[k] or '6' not in T[k]: e.append(k+': 15 or 6 missing')
    if '6' not in T['play_more_p'] or not re.search('3[., \u00a0\u202f]?000',T['play_more_p']): e.append('play_more_p: numbers')
    if '3' not in T['play_about_p'] or '2' not in T['play_about_p']: e.append('play_about_p: numbers')
    print(p,'ok' if not e else e)
