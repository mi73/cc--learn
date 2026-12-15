"""用語集（site/glossary.html の const G）の「出てくるページ」を、サイトの各ページのツールチップ（.term）から作り直す。

使い方:  python3 -I references/sync_glossary.py          # 作り直して書き込む
         python3 -I references/sync_glossary.py --check  # 書き込まずに、ずれと未登録の用語だけを表示する

- ページの用語が G のどの項目に当たるかは、(1) 用語の文字が項目の見出し（w）と同じ（空白の有無は無視）、
  (2) ツールチップの説明の頭が「見出し:」「見出し（」で始まる、のどちらかで決める（例: ROUGE-L → ROUGE、RPC → JSON-RPC）
- どのページにもツールチップがない項目は、今の「出てくるページ」をそのまま残す（本文の囲みで説明している用語など）
- どの項目にも当たらない用語は「未登録」として表示する。G に項目を足してから、もう一度実行する
- 試験の表示名はパスから決める（<試験>/2026-12/ は新試験、<試験>/ は改定前、CCAR-F・CCDV-P はそのまま、それ以外は共通）
- G を直したら、続けて build_exports.py で exports/ を作り直す
"""
import glob, html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'site')
GL = os.path.join(SITE, 'glossary.html')
EXAMS = ['CCAO-F 改定前', 'CCAO-F 新試験', 'CCAR-F', 'CCAR-P 改定前', 'CCAR-P 新試験', 'CCDV-F 改定前', 'CCDV-F 新試験', 'CCDV-P', '共通']
TERM = re.compile(r'<span class="term"[^>]*?data-tip="([^"]*)"[^>]*>(.*?)</span>', re.S)
norm = lambda s: re.sub(r'\s+', '', s)


def exam_of(rel):
    parts = rel.split('/')
    code = parts[0].upper()
    if code in ('CCAR-F', 'CCDV-P'):
        return code
    if code in ('CCAO-F', 'CCAR-P', 'CCDV-F'):
        return code + (' 新試験' if len(parts) > 1 and parts[1] == '2026-12' else ' 改定前')
    return '共通'


def title_of(s):
    m = re.search(r'<title>(.*?)</title>', s, re.S)
    t = html.unescape(m.group(1).strip()) if m else ''
    return re.sub(r'\s*\|\s*Claude Certified 学習ノート$', '', t)


def main():
    check = '--check' in sys.argv
    src = open(GL, encoding='utf-8').read()
    m = re.search(r'^const G = (\[.*?\]);$', src, re.M)
    G = json.loads(m.group(1))
    by_word = {norm(g['w']): g for g in G}
    heads = sorted(G, key=lambda g: -len(g['w']))

    found = {id(g): {} for g in G}
    unknown = {}
    for f in sorted(glob.glob(os.path.join(SITE, '**', '*.html'), recursive=True)):
        rel = os.path.relpath(f, SITE).replace(os.sep, '/')
        if rel == 'glossary.html':
            continue
        s = open(f, encoding='utf-8').read()
        uses = TERM.findall(s)
        if not uses:
            continue
        page = [rel, title_of(s), exam_of(rel)]
        for tip, text in uses:
            word = re.sub(r'<[^>]+>', '', text).strip()
            tip = html.unescape(tip)
            g = by_word.get(norm(word))
            if g is None:
                g = next((h for h in heads if tip.startswith(h['w'] + ':') or tip.startswith(h['w'] + '（') or tip.startswith(h['w'] + ' ')), None)
            if g is None:
                unknown.setdefault(word, set()).add(rel)
                continue
            found[id(g)][rel] = page

    changed = 0
    for g in G:
        pages = found[id(g)]
        if not pages:
            continue
        new = sorted(pages.values(), key=lambda p: (EXAMS.index(p[2]), p[0]))
        if new != g['p']:
            changed += 1
            g['p'] = new

    print(f'用語 {len(G)} 語 ／ 出てくるページが変わった用語 {changed} 語')
    for g in G:
        if not found[id(g)]:
            print(f'  ツールチップのない用語（ページはそのまま）: {g["w"]}')
    for w, rels in sorted(unknown.items()):
        print(f'  未登録: {w}（{len(rels)} ページ。例: {sorted(rels)[0]}）')
    if check:
        sys.exit(1 if (changed or unknown) else 0)
    out = 'const G = ' + json.dumps(G, ensure_ascii=False, separators=(',', ': ')) + ';'
    src = src[:m.start()] + out + src[m.end():]
    open(GL, 'w', encoding='utf-8').write(src)
    print('site/glossary.html を書き直しました' + ('（未登録の用語があります）' if unknown else ''))


if __name__ == '__main__':
    main()
