"""確認問題・模擬試験の問題文が、references/question-style/style-guide.html の基準にどれだけ沿っているかを数える。

使い方:
  python3 -I references/question_style_check.py site/ccdv-f/2026-12          # フォルダ以下の *quiz*.html と mock-exam*.html
  python3 -I references/question_style_check.py site/ccdv-f/2026-12 --list   # 基準から外れた問題を1問ずつ表示

数えるもの（基準の詳しい理由はスタイルガイド）:
  - 問題文の字数・文の数（新形式の目安: 4〜7文、180〜320字）
  - 文体（です・ます）。である調の文末「〜か。」「〜せよ。」「選べ。」を数える
  - 設問文（最後の文）の型: 判断の軸を名指ししているか（「最も適切」だけの問いの割合）
  - 症状・証拠の手がかり（数値、「」での引用、コード名、「〜ていました」「〜ことが分かりました」）
  - 明示の制約（「〜せずに」「〜を変えずに」「〜できません」「〜必要があります」「ただし」）
  - 設問文の「まず」（「最初に」にそろえる）、複数選択の言い方（「2つ選んでください。」にそろえる）
  - 選択肢の文末のそろい方（句点の有無が1問の中で混ざっていないか）
  - 極端な語（必ず・すべて・だけ・常に・決して）が誤答にだけ付いていないか
  - 解説が2文以下か（ほかの選択肢がなぜ外れるかまで書けていない可能性が高い）
これは目安を数えるもので、合否の判定はしない。数値は問題を直すときの優先順位づけに使う。
"""
import re, sys, glob, os, collections

ROOT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else 'site'
LIST = '--list' in sys.argv

def unq(t):
    return re.sub(r"\\'", "'", t)

def parse(s):
    i = s.find('const Q = [')
    if i < 0:
        return []
    body = s[i:]; body = body[:body.find('\n];')]
    out = []
    for it in re.split(r"\n\s*\{\s*(?=s:\s*')", body)[1:]:
        q = re.search(r"\bq:\s*'((?:[^'\\]|\\.)*)'", it)
        om = re.search(r"\bo:\s*\[(.*?)\],\s*\n?\s*a:\s*\[([\d,\s]+)\]", it, re.S)
        e = re.search(r"\be:\s*'((?:[^'\\]|\\.)*)'", it)
        if not (q and om):
            continue
        opts = [unq(x) for x in re.findall(r"'((?:[^'\\]|\\.)*)'", om.group(1))]
        ans = [int(x) for x in om.group(2).split(',') if x.strip()]
        out.append(dict(q=unq(q.group(1)), o=opts, a=ans, e=unq(e.group(1)) if e else '',
                        multi=bool(re.search(r'multi:\s*true', it))))
    return out

TAG = lambda t: re.sub(r'<[^>]+>', '', t)
SENT = lambda t: [x for x in re.split(r'(?<=[。？?])', TAG(t)) if x.strip()]
GENERIC = re.compile(r'(最も適切な(もの|の)?(は|を)どれ|最も適切なものを|どれですか。?$)')
AXIS = re.compile(r'(直接的|最初に|最も効果的|最も確実|最も可能性が高い|原因|変えずに|せずに|維持したまま|最小|最も少ない|最も大きく|満たす|要件|リスクを|コストを|適切でない|誤っている|当てはまらない|次に)')
EVIDENCE = re.compile(r'(\d|「|`|<code>|ていました|ていて|ことが分かり|わかりました|分かりました|トレース|ログ|ダッシュボード|件|％|%)')
CONSTRAINT = re.compile(r'(せずに|変えずに|変えられません|できません|使えません|必要があります|ただし|維持したまま|範囲で|以内|までに|求められて|決まっています|禁止)')
DEARU = re.compile(r'(どれか。|選べ。|せよ。|であるか。|すべきか。)\s*$')
EXTREME = re.compile(r'(必ず|すべて|全て|常に|決して|一切|だけにし|のみにし|絶対)')
OPTION_LETTER = re.compile(r'(選択肢\s*[A-EＡ-Ｅ](?![A-Za-z])|(?<![A-Za-z0-9/])[A-EＡ-Ｅ](?![A-Za-z0-9/\-])\s*(は|が|も|を|の案))')

files = sorted(set(glob.glob(os.path.join(ROOT, '**', '*quiz*.html'), recursive=True)
                   + glob.glob(os.path.join(ROOT, '**', 'mock-exam*.html'), recursive=True)))
tot = collections.Counter(); n_all = 0
for f in files:
    items = parse(open(f, encoding='utf-8').read())
    if not items:
        continue
    c = collections.Counter(); flagged = collections.defaultdict(list)
    lens = []; sents = []
    for k, it in enumerate(items, 1):
        q = it['q']; ss = SENT(q); last = ss[-1] if ss else q
        lens.append(len(TAG(q))); sents.append(len(ss))
        if DEARU.search(last): c['である調'] += 1; flagged['である調'].append(k)
        if GENERIC.search(last) and not AXIS.search(last): c['軸なし'] += 1; flagged['設問文が「最も適切」だけ'].append(k)
        if not EVIDENCE.search(TAG(q)): c['証拠なし'] += 1; flagged['症状・証拠の手がかりなし'].append(k)
        if CONSTRAINT.search(TAG(q)): c['制約あり'] += 1
        if 'まず' in last: c['まず'] += 1; flagged['設問文の「まず」'].append(k)
        if it['multi'] or len(it['a']) > 1:
            c['複数'] += 1
            if not re.search(r'2つ選んでください', TAG(q)): c['複数の言い方'] += 1; flagged['複数選択の言い方が不統一'].append(k)
        ends = {x.rstrip().endswith('。') for x in it['o']}
        if len(ends) > 1: c['句点の混在'] += 1; flagged['選択肢の句点が混在'].append(k)
        wrong = [x for i, x in enumerate(it['o']) if i not in it['a']]
        right = [x for i, x in enumerate(it['o']) if i in it['a']]
        if any(EXTREME.search(x) for x in wrong) and not any(EXTREME.search(x) for x in right):
            c['極端な語'] += 1; flagged['極端な語が誤答にだけ'].append(k)
        e = TAG(it['e'])
        if e and len(SENT(e)) <= 2:
            c['解説が正解だけ'] += 1; flagged['解説が2文以下（ほかの選択肢に触れていない可能性）'].append(k)
        if OPTION_LETTER.search(e): c['記号'] += 1; flagged['解説に選択肢の記号'].append(k)
    n = len(items); n_all += n; tot.update(c)
    lens.sort(); med = lens[n // 2]
    pct = lambda x: f"{c[x] * 100 // n}%"
    print(f"{f}: {n}問 / 問題文 中央値{med}字・平均{sum(sents)/n:.1f}文 / 設問が「最も適切」だけ {pct('軸なし')} / "
          f"証拠なし {pct('証拠なし')} / 明示の制約あり {pct('制約あり')} / である調 {c['である調']} / まず {c['まず']} / "
          f"複数の言い方 {c['複数の言い方']}/{c['複数']} / 句点混在 {c['句点の混在']} / 極端な語が誤答だけ {c['極端な語']} / "
          f"解説が2文以下 {pct('解説が正解だけ')} / 解説に記号 {c['記号']}")
    if LIST:
        for name, ks in flagged.items():
            print(f"    - {name}: {ks}")
if n_all:
    p = lambda x: f"{tot[x] * 100 // n_all}%"
    print(f"合計 {n_all}問: 設問が「最も適切」だけ {p('軸なし')} / 証拠なし {p('証拠なし')} / 明示の制約あり {p('制約あり')} / "
          f"である調 {tot['である調']} / まず {tot['まず']} / 複数の言い方の不統一 {tot['複数の言い方']}/{tot['複数']} / "
          f"句点混在 {tot['句点の混在']} / 極端な語が誤答だけ {tot['極端な語']} / 解説が2文以下 {p('解説が正解だけ')} / 解説に記号 {tot['記号']}")
