# -*- coding: utf-8 -*-
"""共通シナリオ型の問題が、形の目安（2026-12-11 に決めたもの）に合っているかを数える。

使い方:
  python3 -I references/story_format_check.py <試験> <対象> [--list]
    <試験>: ccao-f / ccdv-f / ccar-p / ccdv-p / ccar-f（目安の数値が試験ごとに少し違う）
    <対象>: 模擬試験のページ（mock-exam-story.html）、SCN と Q を書き出した JSON、
            または s*.json の入ったフォルダ（question-bank/_parts/<試験>-2026-12/ など）

目安（第三者の対策サイトの v1.1 の問題を数えた結果に合わせたもの。references/question-style/research_dojo_v1.1.md）:
  - シナリオの前提: 480〜620字（タグと空白を除く）、1段落、「あなたは <英語の社名> の…」で始める
  - 社名（co の先頭）: 英語（ラテン文字）の架空の社名
  - 問題文: 試験ごとの範囲（下の TARGET）。設問の1文は最後に置く
  - 選択肢: 1つ 40字以上、問題の中で最長 / 最短 が 1.35 以下、試験ごとの中央値の目安
  - 解説: 380字以上（「決め手は…」「ほかの案: …」の形）
  - 正解が単独で最長: 25% 以下
"""
import sys, os, re, json, glob, statistics as S, subprocess

TARGET = {  # 問題文の範囲, 選択肢の中央値の目安
    'ccao-f': ((170, 300), (54, 64)),
    'ccdv-f': ((190, 330), (58, 68)),
    'ccar-p': ((210, 360), (62, 72)),
    'ccdv-p': ((190, 340), (68, 78)),  # 2026-12-14 追加（dojo の CCDV-P: 前提 581字・問題文 212字・選択肢 72字・解説 572字）
    'ccar-f': ((200, 360), (61, 70)),  # 2026-12-14 追加（dojo の CCAR-F: 前提 490字・問題文 275字・選択肢 64字・解説 664字。ガイドの6シナリオの構成はそのまま）
}
# 中央値の下限（2026-12-14、利用者の「目安の長さに寄せてください」による。前提・問題文・解説。ない試験は見ない）
MEDMIN = {
    'ccdv-p': {'前提': 540, '解説': 530},
    'ccar-f': {'問題文': 260, '解説': 560},
    # 2026-12-14 追加（同じ指示を CCAO-F・CCDV-F・CCAR-P にも。dojo: 前提 541/572/554・解説 553/654/642）
    'ccao-f': {'前提': 525, '解説': 520},
    'ccdv-f': {'前提': 550, '解説': 600},
    'ccar-p': {'前提': 535, '解説': 590},
}

def plain(t):
    t = re.sub(r'<pre[^>]*>.*?</pre>', '', t, flags=re.S)  # コードの塊は数えない
    return re.sub(r'\s', '', re.sub(r'<[^>]+>', '', t))

def load(path):
    if os.path.isdir(path):
        scn, qs = {}, []
        for f in sorted(glob.glob(os.path.join(path, 's*.json'))):
            d = json.load(open(f, encoding='utf-8'))
            scn[d['scenario']['id']] = d['scenario']
            qs += d['questions']
        return scn, qs
    if path.endswith('.json'):
        d = json.load(open(path, encoding='utf-8'))
        return d['SCN'], d['Q']
    h = open(path, encoding='utf-8').read()
    a = h.index('const SCN = {'); b = h.index('\n};\n', a) + 4
    c = h.index('const Q = ['); d = h.index('\n];\n', c) + 4
    code = h[a:b].replace('const SCN', 'var SCN') + h[c:d].replace('const Q', 'var Q') + '\nprocess.stdout.write(JSON.stringify({SCN, Q}));'
    r = subprocess.run(['node', '-e', code], capture_output=True, text=True, check=True)
    d = json.loads(r.stdout)
    return d['SCN'], d['Q']

def main():
    ex, path = sys.argv[1], sys.argv[2]
    lst = '--list' in sys.argv
    (smin, smax), (omin, omax) = TARGET[ex]
    scn, qs = load(path)
    bad = []
    for k, s in scn.items():
        n = len(plain(s['ctx']))
        co = s['co']
        if not (480 <= n <= 620): bad.append(f'シナリオ {k}: 前提が {n}字（480〜620）')
        if not plain(s['ctx']).startswith('あなたは'): bad.append(f'シナリオ {k}: 前提が「あなたは」で始まらない')
        if not re.match(r'[A-Za-z]', co): bad.append(f'シナリオ {k}: 社名が英語でない（{co}）')
        name = re.match(r"[A-Za-z0-9&.,' -]+", co).group(0).strip() if re.match(r'[A-Za-z]', co) else ''
        if name and name not in s['ctx']: bad.append(f'シナリオ {k}: 前提に社名 {name} が出てこない')
    ol_all, ul = [], 0
    for i, q in enumerate(qs):
        tag = q.get('id') or f'#{i + 1}（シナリオ {q.get("c")}）'
        n = len(plain(q['q']))
        if not (smin <= n <= smax): bad.append(f'{tag}: 問題文が {n}字（{smin}〜{smax}）')
        ls = [len(plain(o)) for o in q['o']]
        ol_all += ls
        if min(ls) < 40: bad.append(f'{tag}: 40字未満の選択肢がある（{min(ls)}字）')
        if max(ls) / max(1, min(ls)) > 1.35: bad.append(f'{tag}: 選択肢の長さの差が大きい（{min(ls)}〜{max(ls)}字）')
        pos = [plain(o) for o in q['o']]
        pre = os.path.commonprefix(pos); suf = os.path.commonprefix([x[::-1] for x in pos])[::-1]
        # 「〜するため、」のような句をすべての頭（またはお尻）に付けて長さをかせぐ形だけを見る（数値や名前で始まるだけのものは見ない）
        if len(pre) >= 6 and '、' in pre: bad.append(f'{tag}: 選択肢がすべて同じ前置きで始まる（「{pre}」）。長さの水増しになる')
        if len(suf) >= 8 and '、' in suf: bad.append(f'{tag}: 選択肢がすべて同じ文で終わる（「{suf}」）。長さの水増しになる')
        a = q['a'][0]
        if ls[a] == max(ls) and ls.count(ls[a]) == 1: ul += 1
        e = len(plain(q['e']))
        if e < 380: bad.append(f'{tag}: 解説が {e}字（380字以上）')
        if 'ほかの案' not in q['e']: bad.append(f'{tag}: 解説に「ほかの案」がない')
    sl = [len(plain(s['ctx'])) for s in scn.values()]
    print(f'{path}: シナリオ {len(scn)}（前提 中央値 {S.median(sl)}字・{min(sl)}〜{max(sl)}） / 問題 {len(qs)}'
          f'（問題文 中央値 {S.median([len(plain(q["q"])) for q in qs])}字、選択肢 中央値 {S.median(ol_all)}字〔目安 {omin}〜{omax}〕、'
          f'解説 中央値 {S.median([len(plain(q["e"])) for q in qs])}字、正解が単独で最長 {round(ul / len(qs) * 100)}%）')
    med = S.median(ol_all)
    for k, v in MEDMIN.get(ex, {}).items():
        m = S.median(sl) if k == '前提' else S.median([len(plain(q['q' if k == '問題文' else 'e'])) for q in qs])
        if m < v: bad.append(f'全体: {k}の中央値 {m}字が目安の下限 {v}字より短い')
    if not (omin <= med <= omax): bad.append(f'全体: 選択肢の中央値 {med}字が目安 {omin}〜{omax} の外')
    if ul / len(qs) > 0.25: bad.append(f'全体: 正解が単独で最長 {round(ul / len(qs) * 100)}%（25% 以下）')
    print(f'指摘: {len(bad)} 件')
    if lst or len(bad) <= 30:
        for b in bad: print('  -', b)

if __name__ == '__main__':
    main()
