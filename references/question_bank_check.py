"""question-bank/ の JSON の問題を確かめる。

使い方:
  python3 -I references/question_bank_check.py question-bank/ccdv-f-2026-12.json
  python3 -I references/question_bank_check.py question-bank/_parts/ccdv-f-2026-12/d3.json --list

確かめるもの:
  - 形: 必須のキー、id の重複、選択肢の数（択一 4・複数選択 5）、正解の添字、複数選択の正解は 2つ
  - スキルのキーが、その試験の模擬試験の SKILLS にあるか。l のアンカー（#id）が、そのスキルのノートのページにあるか
  - 既存の問題（site/ の確認問題・模擬試験）と本文が似すぎていないか（文字の 3-gram の重なり 0.5 以上を表示）
  - 一時的に模擬試験と同じ形の HTML を作り、references/question_style_check.py と quiz_length_check.py をかける
"""
import json, sys, os, re, glob, tempfile, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = [a for a in sys.argv[1:] if not a.startswith('--')]
LIST = '--list' in sys.argv
if not args:
    print(__doc__); sys.exit(1)

MOCK = {('CCDV-F', '2026-12'): 'site/ccdv-f/2026-12', ('CCDV-P', ''): 'site/ccdv-p',
        ('CCAO-F', '2026-12'): 'site/ccao-f/2026-12', ('CCAR-P', '2026-12'): 'site/ccar-p/2026-12',
        ('CCAR-F', ''): 'site/ccar-f'}
REQ = ['id', 'exam', 'version', 'd', 's', 'q', 'o', 'a', 'e', 'l']
TAG = lambda t: re.sub(r'<[^>]+>', '', t)

def skills(base):
    p = os.path.join(ROOT, base, 'mock-exam.html')
    if not os.path.exists(p): p = os.path.join(ROOT, base, 'mock-exam-story.html')  # CCDV-F 新試験は共通シナリオ型だけ
    s = open(p, encoding='utf-8').read()
    start = s.find('const SKILLS') if 'const SKILLS' in s else s.find('const TASKS')  # CCAR-F はタスクステートメント
    block = s[start:s.find('const Q = [')]
    return {m.group(1): (int(m.group(2)), m.group(3)) for m in
            re.finditer(r"'?([\w.]+)'?:\s*\{\s*d:\s*(\d+),.*?page:\s*'([^']+)'", block)}

def existing_stems(base):
    out = []
    files = glob.glob(os.path.join(ROOT, base, '**', '*quiz*.html'), recursive=True) + \
            glob.glob(os.path.join(ROOT, base, 'mock-exam*.html'))
    for f in files:
        for m in re.finditer(r"\bq:\s*'((?:[^'\\]|\\.)*)'", open(f, encoding='utf-8').read()):
            out.append((os.path.relpath(f, ROOT), TAG(m.group(1))))
    return out

def grams(t):
    # 決まり文句（「〜はどれですか。2つ選んでください。」など）は似ている判定から外す
    t = re.sub(r'\s', '', t)
    t = re.sub(r'(はどれですか。)?[2２]つ選んでください。$', '', t)
    t = re.sub(r'はどれですか。$', '', t)
    g = {t[i:i + 3] for i in range(len(t) - 2)}
    return g if len(g) >= 30 else set()  # 短すぎる本文は比べない

items = []
errs = []
for a in args:
    data = json.load(open(a, encoding='utf-8'))
    qs = data['questions'] if isinstance(data, dict) else data
    scn = {}
    if isinstance(data, dict):
        scn = dict(data.get('scenarios', {}))
        if 'scenario' in data: scn[data['scenario']['id']] = data['scenario']
    for it in qs:
        if 'c' in it and it['c'] not in scn and scn:
            errs.append(f"{it.get('id', '?')}: シナリオ {it['c']} がない")
    items += qs
ids = set()
by_exam = {}
for it in items:
    miss = [k for k in REQ if k not in it]
    if miss:
        errs.append(f"{it.get('id', '?')}: キーがない {miss}"); continue
    if it['id'] in ids: errs.append(f"{it['id']}: id が重複")
    ids.add(it['id'])
    multi = bool(it.get('multi'))
    n = 5 if multi else 4
    if len(it['o']) != n: errs.append(f"{it['id']}: 選択肢が {len(it['o'])} 個（{n} 個のはず）")
    if multi and len(it['a']) != 2: errs.append(f"{it['id']}: 複数選択の正解が 2つでない")
    if not multi and len(it['a']) != 1: errs.append(f"{it['id']}: 択一の正解が 1つでない")
    if any(not (0 <= x < len(it['o'])) for x in it['a']): errs.append(f"{it['id']}: 正解の添字が範囲外")
    by_exam.setdefault((it['exam'], it['version']), []).append(it)

for key, its in by_exam.items():
    base = MOCK.get(key)
    if not base:
        errs.append(f"{key}: 対応する試験のフォルダが分からない"); continue
    sk = skills(base)
    pages = {}
    for it in its:
        if it['s'] not in sk:
            errs.append(f"{it['id']}: スキル {it['s']} がない"); continue
        d, page = sk[it['s']]
        if d != it['d']: errs.append(f"{it['id']}: スキル {it['s']} は分野 {d}（d={it['d']}）")
        p = os.path.join(ROOT, base, page)
        if p not in pages: pages[p] = open(p, encoding='utf-8').read() if os.path.exists(p) else ''
        anchor = it['l'].lstrip('#')
        if anchor and f'id="{anchor}"' not in pages[p]:
            errs.append(f"{it['id']}: {page} に #{anchor} がない")
    ex = [(f, grams(t)) for f, t in existing_stems(base)]
    # コードを読む問題は、共通の書き方（client.messages.create など）が重なるので、<pre> の中は比べない
    mine = [(it['id'], grams(TAG(re.sub(r'<pre>.*?</pre>', '', it['q'], flags=re.S)))) for it in its]
    for iid, g in mine:
        for f, h in ex:
            if g and h and len(g & h) / min(len(g), len(h)) >= 0.5:
                errs.append(f"{iid}: 既存の問題と本文が似ている（{f}）"); break
    for i, (iid, g) in enumerate(mine):
        for jid, h in mine[i + 1:]:
            if g and h and len(g & h) / min(len(g), len(h)) >= 0.5:
                errs.append(f"{iid}: {jid} と本文が似ている")

    # 一時的な HTML で既存のチェックをかける
    with tempfile.TemporaryDirectory() as tmp:
        js = lambda t: "'" + t.replace('\\', '\\\\').replace("'", "\\'") + "'"
        rows = []
        for it in its:
            o = ', '.join(js(x) for x in it['o'])
            rows.append(f"  {{ s: '{it['s']}', {'multi: true, ' if it.get('multi') else ''}q: {js(it['q'])},\n"
                        f"    o: [{o}],\n    a: [{', '.join(map(str, it['a']))}], e: {js(it['e'])}, l: '{it['l']}' }},")
        html = '<script>\nconst Q = [\n' + '\n'.join(rows) + '\n];\n</script>\n'
        open(os.path.join(tmp, 'mock-exam-bank.html'), 'w', encoding='utf-8').write(html)
        print(f'== {key[0]} {key[1] or ""}（{len(its)}問）')
        for script in ('question_style_check.py', 'quiz_length_check.py'):
            cmd = ['python3', '-I', os.path.join(ROOT, 'references', script), tmp] + (['--list'] if LIST and script.startswith('question') else [])
            out = subprocess.run(cmd, capture_output=True, text=True).stdout
            print(out.replace(tmp + '/', '').strip())

print(f'形・アンカー・重複の指摘: {len(errs)} 件')
for e in errs: print('  - ' + e)
