"""question-bank/_parts/<試験>/d*.json をまとめて question-bank/<試験>.json を作り直す。

使い方: python3 -I question-bank/merge.py
"""
import json, glob, os

HERE = os.path.dirname(os.path.abspath(__file__))
for part_dir in sorted(glob.glob(os.path.join(HERE, '_parts', '*'))):
    name = os.path.basename(part_dir)
    qs, scenarios = [], {}
    for f in sorted(glob.glob(os.path.join(part_dir, 'd*.json')), key=lambda p: int(os.path.basename(p)[1:-5])):
        qs += json.load(open(f, encoding='utf-8'))['questions']
    # CCAR-F はシナリオごとのファイル（s01.json …）。シナリオの共通の文脈は1回だけ持つ
    for f in sorted(glob.glob(os.path.join(part_dir, 's*.json'))):
        part = json.load(open(f, encoding='utf-8'))
        scenarios[part['scenario']['id']] = part['scenario']
        qs += part['questions']
    if not qs:
        continue
    out = os.path.join(HERE, name + '.json')
    meta = {'exam': qs[0]['exam'], 'version': qs[0]['version'], 'count': len(qs),
            'by_domain': {str(d): sum(1 for q in qs if q['d'] == d) for d in sorted({q['d'] for q in qs})}}
    if scenarios:
        meta['by_scenario'] = {k: sum(1 for q in qs if q.get('c') == k) for k in scenarios}
    out_obj = {'meta': meta, 'scenarios': scenarios, 'questions': qs} if scenarios else {'meta': meta, 'questions': qs}
    json.dump(out_obj, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'{os.path.relpath(out, HERE)}: {len(qs)}問 {meta["by_domain"]}')
