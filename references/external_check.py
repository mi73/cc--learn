"""外の基準との照合（2026-12-22 作成）。

このサイトの問題集が、外の情報源とずれていないかを数で確かめる。年に数回（試験ガイドの改訂や、新しい受験記が出たとき）に実行し、
結果を references/external-check/ の報告に書き写す。

    python3 -I references/external_check.py

見るもの:
  1. 分野の問題数の割合と、試験ガイドの配点の差（3ポイント以上を指摘）
  2. 複数選択の問題の割合・コードを含む問題の数（ガイドの形式の記述・受験記と比べる）
  3. 前提・問題文・選択肢・解説の長さの中央値（下の EXTERNAL の値と並べる）
  4. 公式のサンプル問題（英語版ガイド）の問題文の語数（ガイドの版ごと。改訂で長さが変わったかを見る）

外の値（EXTERNAL）は、出典と確かめた日を付けて手で更新する。問題の中身は保存しない（数だけ）。
"""
import glob
import json
import re
import statistics as st
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BANKS = {
    'CCAO-F': 'ccao-f-2026-12', 'CCDV-F': 'ccdv-f-2026-12', 'CCAR-P': 'ccar-p-2026-12', 'CCDV-P': 'ccdv-p', 'CCAR-F': 'ccar-f',
}
# 試験ガイドの配点（%）。CCAO-F・CCDV-F・CCAR-P は改訂版 v1.1（2026-12-07）、CCDV-P は v1.0、CCAR-F は v1.0
WEIGHTS = {
    'CCAO-F': {1: 15, 2: 20, 3: 15, 4: 18, 5: 15, 6: 17},
    'CCDV-F': {1: 17, 2: 20, 3: 8, 4: 10, 5: 12, 6: 15, 7: 8, 8: 10},
    'CCAR-P': {1: 18, 2: 13, 3: 21, 4: 17, 5: 16, 6: 7, 7: 8},
    'CCDV-P': {1: 17, 2: 20, 3: 12, 4: 10, 5: 12, 6: 8, 7: 11, 8: 10},
    'CCAR-F': {1: 27, 2: 18, 3: 20, 4: 20, 5: 15},
}
# 外の基準（数だけ）。値は (中央値, 出典)。None は情報なし
EXTERNAL = {
    'dojo（第三者の対策サイト v1.1、2026-12-11 に数えた）': {
        'CCAO-F': dict(ctx=541, q=217, o=56, e=553), 'CCDV-F': dict(ctx=572, q=248, o=60, e=654),
        'CCAR-P': dict(ctx=554, q=281, o=65, e=642), 'CCDV-P': dict(ctx=581, q=212, o=72, e=572),
        'CCAR-F': dict(ctx=490, q=275, o=64, e=664),
    },
    'ユーザーの受験体験（CCDV-F、2026-12-11 ごろ）': {
        'CCDV-F': dict(ctx='200〜300', q=None, o=None, e=None),
    },
}
GUIDES_EN = {
    'CCAO-F': ['CCAO-F_exam-guide_en', 'CCAO-F_exam-guide_v1.1-2026-11_en', 'CCAO-F_exam-guide_v1.1-2026-12-07_en'],
    'CCDV-F': ['CCDV-F_exam-guide_en', 'CCDV-F_exam-guide_v1.1-2026-11_en', 'CCDV-F_exam-guide_v1.1-2026-12-07_en'],
    'CCAR-P': ['CCAR-P_exam-guide_en', 'CCAR-P_exam-guide_v1.1-2026-11_en', 'CCAR-P_exam-guide_v1.1-2026-12-07_en'],
    'CCDV-P': ['CCDV-P_exam-guide_v1.0-2026-11_en'],
    'CCAR-F': ['CCAR-F_exam-guide_en'],
}
TAG = re.compile(r'<[^>]+>')


def plain(s):
    return re.sub(r'\s', '', TAG.sub('', s or ''))


def med(xs):
    return round(st.median(xs)) if xs else '-'


def sample_stem_words(name):
    """英語版ガイドのサンプル問題の問題文（? まで）の語数。PDF から取り出したテキストなので目安"""
    p = ROOT / 'references/exam-guides/text' / f'{name}.txt'
    if not p.exists():
        return []
    t = p.read_text(encoding='utf-8')
    out = []
    for m in re.finditer(r'^(Sample|Question)\s*\d+\s*[·:.]', t, re.M):
        seg = t[m.start():m.start() + 3000].split('\n', 1)[1]
        q = seg.find('?')
        if q < 0:
            continue
        stem = seg[:q + 1]
        if len(stem.split()) >= 12:
            out.append(len(stem.split()))
    return out


def main():
    for exam, key in BANKS.items():
        d = json.loads((ROOT / 'question-bank' / f'{key}.json').read_text(encoding='utf-8'))
        qs, scn = d['questions'], d.get('scenarios', {})
        n = len(qs)
        print(f'\n## {exam}（問題集 {n}問・シナリオ {len(scn)}）')
        # 1. 分野の割合
        print('分野: ' + ' / '.join(
            f"{k} {100 * sum(1 for q in qs if int(q['d']) == k) / n:.0f}%（配点 {w}%）" for k, w in WEIGHTS[exam].items()))
        off = [k for k, w in WEIGHTS[exam].items() if abs(100 * sum(1 for q in qs if int(q['d']) == k) / n - w) >= 3]
        print('  配点と3ポイント以上ずれた分野: ' + (', '.join(map(str, off)) if off else 'なし'))
        # 2. 形式
        multi = sum(1 for q in qs if str(q.get('multi')).lower() == 'true')
        code = sum(1 for q in qs if '<pre>' in q['q'])
        print(f'複数選択 {multi}問（{100 * multi / n:.0f}%）・コードを含む問題 {code}問')
        # 3. 長さ
        mine = dict(ctx=med([len(plain(s.get('ctx'))) for s in scn.values()]), q=med([len(plain(q['q'])) for q in qs]),
                    o=med([len(plain(o)) for q in qs for o in q['o']]), e=med([len(plain(q['e'])) for q in qs]))
        print(f"長さの中央値（字）: 前提 {mine['ctx']}・問題文 {mine['q']}・選択肢 {mine['o']}・解説 {mine['e']}")
        for src, vals in EXTERNAL.items():
            v = vals.get(exam)
            if v:
                print(f"  外の基準 {src}: 前提 {v['ctx'] or '-'}・問題文 {v['q'] or '-'}・選択肢 {v['o'] or '-'}・解説 {v['e'] or '-'}")
        # 4. 公式のサンプル問題
        for g in GUIDES_EN[exam]:
            w = sample_stem_words(g)
            print(f"  公式サンプルの問題文（{g.replace(exam + '_exam-guide_', '').replace('_en', '') or 'v1.0'}）: {len(w)}問・中央値 {med(w)}語")


if __name__ == '__main__':
    main()
