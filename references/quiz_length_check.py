"""確認問題の「正解が一番長い選択肢になっている割合」を数える（学習サイトの品質チェック用）。
使い方: python3 -I references/quiz_length_check.py site/ccdv-f/2026-12   （フォルダ以下の *quiz*.html と模擬試験 mock-exam*.html を対象）
目標（択一式）: 正解が「長さで何番目か」の分布が偏らないこと。
  - 正解が一番長い割合は 15〜35%、どの順位（1〜4番目に長い）も 40% 以下
  - 複数選択でも、正解だけが長い（または短い）問題がないこと
"""
import re, glob, sys, os

def parse(s):
    i = s.find('const Q = [')
    if i < 0: return []
    body = s[i:]; body = body[:body.find('\n];')]
    out = []
    for it in re.split(r"\n\s*\{\s*(?=s:\s*')", body)[1:]:
        om = re.search(r"\bo:\s*\[(.*?)\],\s*\n?\s*a:\s*\[([\d,\s]+)\]", it, re.S)
        if not om: continue
        opts = re.findall(r"'((?:[^'\\]|\\.)*)'", om.group(1))
        a = [int(x) for x in om.group(2).split(',')]
        out.append((opts, a, re.search(r'multi:\s*true', it) is not None, it[:60].replace('\n', ' ')))
    return out

L = lambda t: len(re.sub(r'<[^>]+>', '', t))
root = sys.argv[1] if len(sys.argv) > 1 else 'site'
tot = [0, 0]; allranks = {}
files = glob.glob(os.path.join(root, '**/*quiz*.html'), recursive=True) + glob.glob(os.path.join(root, '**/mock-exam*.html'), recursive=True)
for f in sorted(set(files)):
    n = lg = 0; flagged = []; ranks = {}
    for k, (opts, a, multi, head) in enumerate(parse(open(f).read()), 1):
        lens = [L(o) for o in opts]
        if not multi and len(a) == 1:
            n += 1
            c = lens[a[0]]
            r = sorted(lens, reverse=True).index(c) + 1
            ranks[r] = ranks.get(r, 0) + 1; allranks[r] = allranks.get(r, 0) + 1
            if c == max(lens) and lens.count(c) == 1:
                lg += 1; flagged.append(k)
        else:
            others = [lens[i] for i in range(len(opts)) if i not in a]
            if others and min(lens[i] for i in a) > max(others):
                flagged.append(f'{k}(複数・正解だけ長い)')
            if others and max(lens[i] for i in a) < min(others):
                flagged.append(f'{k}(複数・正解だけ短い)')
    tot[0] += n; tot[1] += lg
    dist = ' '.join(f'{r}番目:{ranks.get(r,0)}' for r in range(1, 5))
    print(f'{f}: 択一 {n}問 / 正解が最長 {lg} ({(lg/n*100 if n else 0):.0f}%) / 長さの順位 {dist} / 最長の問題: {flagged}')
n = tot[0]
print(f'合計: 択一 {n}問 / 正解が最長 {tot[1]} ({(tot[1]/n*100 if n else 0):.0f}%)')
if n:
    print('正解の長さの順位の分布: ' + ' '.join(f'{r}番目に長い {allranks.get(r,0)/n*100:.0f}%' for r in range(1, 5)))
    bad = [r for r in range(1, 5) if allranks.get(r, 0) / n > 0.40]
    first = allranks.get(1, 0) / n
    print('判定: ' + ('OK' if not bad and 0.15 <= first <= 0.35 else f'要修正（40%を超える順位: {bad}、最長の割合 {first*100:.0f}%）'))
