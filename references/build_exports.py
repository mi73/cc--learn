"""exports/ と docs/ の共有用ファイルを site/ から作り直す。

使い方（リポジトリのルートで）:
    python3 -I references/build_exports.py

作るもの:
  1. docs/（site/ の中身を直下に置いた CSS 埋め込み版。毎回作り直す）と exports/claude-certified-site-inline.zip
     site/ の全 HTML に style.css を埋め込んだコピー。ページからリンクしている
     サイトの外のファイル（試験ガイドなど）だけを同じ相対位置に同梱する。
  2. exports/ccdv-p-cheatsheet_standalone.html
     CCDV-P チートシートの単独版（サイト内リンクは文字だけ、「ノート」リンクは削除）。
  3. exports/revision-2026-12_standalone.html
     新旧比較ページの単独版（サイドナビの代わりにページ内の目次、記事としての前置きと出典）。

最後に、3種類の出力について、ページ内リンクの切れ・id の重複・外部 CSS の残りを確かめる。
site/ 以下は読むだけで、変更しない。
"""

import datetime
import html
import os
import re
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
EXPORTS = ROOT / "exports"
DOCS = ROOT / "docs"
CSS = (SITE / "assets" / "style.css").read_text(encoding="utf-8")

LINK_CSS = re.compile(r'<link rel="stylesheet" href="(?:\.\./)*assets/style\.css">')
A_TAG = re.compile(r'<a\b([^>]*)>(.*?)</a>', re.S)
HREF = re.compile(r'\bhref="([^"]*)"')
CLASS = re.compile(r'\bclass="([^"]*)"')


def read(p):
    return p.read_text(encoding="utf-8")


def write(p, text):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


def inline_css(page, header, extra=""):
    """共通 CSS の <link> を <style> に置き換える。"""
    block = "<style>\n" + header + "\n" + CSS + extra + "</style>"
    out, n = LINK_CSS.subn(lambda m: block, page)
    if n != 1:
        raise SystemExit(f"style.css の <link> が {n} 個あります（1個のはず）")
    return out


def is_site_link(href):
    """サイト内（ほかのファイル）へのリンクか。ページ内アンカーと外部 URL は除く。"""
    return not re.match(r"(#|[a-z][a-z0-9+.-]*:|//)", href)


def links_to_xref(page):
    """サイト内リンクを <span class="xref"> にする。末尾・先頭の矢印は落とす。"""
    def repl(m):
        attrs, text = m.group(1), m.group(2)
        h = HREF.search(attrs)
        if not h or not is_site_link(h.group(1)):
            return m.group(0)
        c = CLASS.search(attrs)
        cls = "xref" + (" " + c.group(1) if c else "")
        text = re.sub(r"\s*→\s*$", "", re.sub(r"^\s*←\s*", "", text))
        return f'<span class="{cls}">{text}</span>'
    return A_TAG.sub(repl, page)


def replace_once(page, old, new, what):
    if page.count(old) != 1:
        raise SystemExit(f"{what}: 置き換え元が {page.count(old)} か所あります（1か所のはず）")
    return page.replace(old, new)


def sub_once(pattern, repl, page, what, flags=re.S):
    out, n = re.subn(pattern, repl, page, flags=flags)
    if n != 1:
        raise SystemExit(f"{what}: 一致が {n} か所あります（1か所のはず）")
    return out


# ---------------------------------------------------------------- 1. site-inline

INLINE_HEADER = "/* ==== 共通の土台（site/assets/style.css を埋め込み） ==== */"

README = """Claude Certified 学習ノート（CSS 埋め込み版）

開き方: index.html をブラウザで開いてください（サーバーは不要です）。
- 各 HTML に共通の CSS を埋め込んであるので、外部の CSS ファイルはありません。
- references/exam-guides/ には、ページからリンクしている公式の試験ガイド（PDF・テキスト版）だけを入れてあります。
- 公式ドキュメントなどへのリンクはインターネット上のページです。
- チートシートのチェック状態は、開いたブラウザに保存されます。

作成日: {date}
"""


def build_site_inline():
    """site/ の中身を docs/ の直下に、CSS を埋め込んで置く（docs/ は毎回作り直す生成物）。
    サイトの外を指すリンク（../references/exam-guides/... など）は、docs/ の中に同梱したファイルを指すように書き換える。"""
    out = DOCS
    if out.exists():
        shutil.rmtree(out)
    outside = set()
    ref = re.compile(r'\b(href|src)="([^"#?]+)([^"]*)"')
    for src in sorted(SITE.rglob("*")):
        if src.is_dir() or src.name == ".DS_Store" or src == SITE / "assets" / "style.css":
            continue
        dst = out / src.relative_to(SITE)
        if src.suffix == ".html":
            page = inline_css(read(src), INLINE_HEADER)

            def repl(m):
                attr, target, rest = m.groups()
                if not is_site_link(target):
                    return m.group(0)
                tp = (src.parent / html.unescape(target)).resolve()
                if SITE in tp.parents or not tp.is_file():
                    return m.group(0)
                outside.add(tp)
                new = Path(os.path.relpath(out / tp.relative_to(ROOT), dst.parent)).as_posix()
                return f'{attr}="{new}{rest}"'
            write(dst, ref.sub(repl, page))
        else:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
    for target in sorted(outside):
        dst = out / target.relative_to(ROOT)
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(target, dst)
    write(out / "README.txt", README.format(date=datetime.date.today().isoformat()))

    zpath = EXPORTS / "claude-certified-site-inline.zip"
    zpath.unlink(missing_ok=True)
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(out.rglob("*")):
            if p.name == ".DS_Store":
                continue
            z.write(p, Path("claude-certified-site") / p.relative_to(out))
    n_html = sum(1 for _ in out.rglob("*.html"))
    print(f"docs: HTML {n_html} ページ、サイトの外のファイル {len(outside)} 個、{zpath.name}")
    return out


# ---------------------------------------------------------------- 2. CCDV-P チートシート

CHEATSHEET_NOTE = """  <div class="callout tip standalone-note"><span class="label">この単独版について</span>
    <p>CSS と JavaScript をすべてこの1ファイルに含めた共有用の版です。ネットにつながっていなくても、ファイルを開くだけで動きます。チェックの状態は開いたブラウザに保存されます（サイト版とは別々に保存されます）。学習ノート・確認問題・CCDV-F チートシートへのリンクはサイト版だけで使えるため、この版では文字だけにしてあります。</p></div>
"""


def build_cheatsheet():
    src = SITE / "ccdv-p" / "cheatsheet.html"
    page = inline_css(read(src), INLINE_HEADER,
                      "\n.xref { color: inherit; }\n.standalone-note { font-size: 13px; }\n")

    # ブランドとパンくずは文字だけ
    page = sub_once(r'<a class="brand" href="[^"]*">(.*?)</a>', r'<span class="brand">\1</span>', page, "brand")

    def crumbs(m):
        parts = [re.sub(r"<[^>]+>", "", p).strip() for p in m.group(1).split(" / ")]
        return '<nav class="crumbs">' + " / ".join(parts[1:]) + "（単独版）</nav>"
    page = sub_once(r'<nav class="crumbs">(.*?)</nav>', crumbs, page, "crumbs")

    # サイドナビはページ内の目次だけ
    def sidenav(m):
        body = m.group(1)
        exam = re.search(r"<h4>(.*?)</h4>", body).group(1)
        title = re.sub(r"[（(].*", "", re.search(r'<a class="active"[^>]*>(.*?)</a>', body).group(1))
        title = re.sub(r"^[^\w]+", "", title).strip()
        toc = re.search(r'\n  <div class="toc">.*?\n  </div>', body, re.S).group(0)
        return f'<aside class="sidenav">\n  <h4>{exam} {title}</h4>{toc}\n</aside>'
    page = sub_once(r'<aside class="sidenav">(.*?)\n</aside>', sidenav, page, "sidenav")

    # ページ送りの削除
    page = sub_once(r'\n\n  <nav class="pager">.*?</nav>', "", page, "pager")
    # 項目末尾の「ノート」リンクの削除
    page = re.sub(r' <a class="nl" href="[^"]*">ノート</a>', "", page)
    # JS 内の確認問題リンク（文字列の中の <a>）は A_TAG でまとめて xref になる
    page = links_to_xref(page)
    # 冒頭の囲み
    page = sub_once(r'^(  <p class="lead">.*?</p>\n)', lambda m: m.group(1) + CHEATSHEET_NOTE, page, "lead",
                    flags=re.M)

    dst = EXPORTS / "ccdv-p-cheatsheet_standalone.html"
    write(dst, page)
    print(f"cheatsheet: {dst.relative_to(ROOT)}")
    return dst


# ---------------------------------------------------------------- 3. 新旧比較ページ

REVISION_HEADER = "/* ===== 共通スタイル（学習サイトの style.css を直書き） ===== */"
REVISION_TITLE = "<title>Claude 認定試験 新旧比較（2026-12-07 改定）</title>"
REVISION_DESC = ('<meta name="description" content="Claude Certified の CCAO-F・CCDV-F・CCAR-P が 2026-12-07 に改定。'
                 '旧版と改訂版の試験ガイドを突き合わせ、分野・配点・スキルの対応、増えた範囲と消えた範囲、'
                 '学習への影響を整理した記事。">')
REVISION_STYLE = """
<style>
/* ===== 単独の記事として読むための調整 ===== */
main.article { max-width: 1000px; margin: 0 auto; padding: 40px 28px 96px; }
main.article .content { max-width: none; }
.art-toc { background: var(--surface); border: 1px solid var(--line); border-radius: 14px; padding: 14px 18px; margin: 22px 0 8px; }
.art-toc b { font-size: 13px; letter-spacing: .1em; color: var(--ink-3); }
.art-toc-links { display: flex; flex-wrap: wrap; gap: 6px 14px; margin-top: 6px; font-size: 14px; }
.art-toc-links a { text-decoration: none; }
.art-toc-links a.sub { font-size: 13px; color: var(--ink-2); }
.art-toc-links a.sub::before { content: "└ "; color: var(--ink-3); }
.art-source { font-size: 13px; color: var(--ink-3); border-top: 1px solid var(--line); margin-top: 48px; padding-top: 14px; }
.xref { color: inherit; }
.to-top { position: fixed; right: 18px; bottom: 18px; background: var(--surface); border: 1px solid var(--line); border-radius: 99px; padding: 8px 14px; font-size: 13px; text-decoration: none; box-shadow: var(--shadow); }
@media print { .to-top, .art-toc { display: none; } main.article { padding: 0; } }
@media (max-width: 640px) { main.article { padding: 24px 16px 72px; } }
</style>
"""
REVISION_DISCLAIMER = ('  <p class="muted">この記事は、Anthropic Partner Academy で公開されている公式の試験ガイド'
                       '（日本語版・英語版）を読み比べてまとめた非公式の整理です。旧目標と新スキルの対応づけは筆者の判断で、'
                       '公式の対応表ではありません。</p>\n')
REVISION_SOURCE = """  <div class="art-source">
    <p><b>出典（公式）</b>: <a href="https://anthropic-partners.skilljar.com/page/partner-certifications">Anthropic Partner Academy の認定資格ページ</a>（各試験の試験ガイド PDF）／ <a href="https://www.pearsonvue.com/us/en/anthropic.html">Pearson VUE の Anthropic ページ</a>（改定の告知）</p>
    <p>作成: {date} ／ 本文中の「サイトのノート」などの表記は、筆者の学習サイト内のページを指します（この単独版にはリンクを含めていません）。</p>
  </div>
"""
# サイドナビでは同じ階層だが、単独版の目次では一段下げる見出し
REVISION_TOC_SUB = {"unscored"}


def revision_toc(sidenav):
    """サイドナビのページ内リンクから単独版の目次（nav.art-toc）を作る。
    最初の .toc の項目と、.toc の外の項目は上の階層。試験の直後の .toc の項目は下の階層。"""
    lines = []
    after_top = in_toc = sub_group = False
    for m in re.finditer(r'(<div class="toc">)|(</div>)|<a( class="active")? href="([^"]*)">(.*?)</a>', sidenav):
        if m.group(1):
            in_toc, sub_group = True, after_top
            continue
        if m.group(2):
            in_toc = False
            continue
        href, text = m.group(4), m.group(5)
        if not href.startswith("#"):
            continue
        level = "sub" if (in_toc and sub_group) or href[1:] in REVISION_TOC_SUB else "top"
        if not in_toc:
            after_top = True
        lines.append(f'      <a href="{href}" class="{level}">{text}</a>')
    return ('  <nav class="art-toc" aria-label="目次">\n    <b>目次</b>\n    <div class="art-toc-links">\n'
            + "\n".join(lines) + "\n    </div>\n  </nav>\n")


def build_revision():
    src = SITE / "revision-2026-12.html"
    page = inline_css(read(src), REVISION_HEADER, "\n")
    page = sub_once(r"^<title>.*?</title>$", lambda m: REVISION_TITLE + "\n" + REVISION_DESC, page, "title",
                    flags=re.M)
    page = replace_once(page, "</head>", REVISION_STYLE + "</head>", "head")

    # ヘッダーとサイドナビを外し、記事のレイアウトにする
    m = re.search(r'<body>\n<header class="topbar">.*?</header>\n<div class="layout">\n'
                  r'<aside class="sidenav">(.*?)</aside>\n<main><div class="content">\n', page, re.S)
    if not m:
        raise SystemExit("revision: ヘッダーとサイドナビが見つかりません")
    toc = revision_toc(m.group(1))
    page = page[:m.start()] + '<body id="top">\n<main class="article"><div class="content">\n\n' + page[m.end():]

    # 前置きと目次
    page = sub_once(r'^(  <p class="lead">.*?</p>\n)', lambda m: m.group(1) + REVISION_DISCLAIMER, page, "lead",
                    flags=re.M)
    page = sub_once(r'(  <p class="muted">確認日: .*?</p>\n)', lambda m: m.group(1) + toc, page, "確認日")

    # 新旧のノートへのボタン（.links）は、サイト内リンクだけなら丸ごと削除
    def links_block(m):
        hrefs = HREF.findall(m.group(0))
        return "" if hrefs and all(is_site_link(h) for h in hrefs) else m.group(0)
    page = re.sub(r'\n *<div class="links">.*?\n *</div>', links_block, page, flags=re.S)

    page = links_to_xref(page)
    page = re.sub(r"(</div></p>|</div>)\n\n\n", r"\1\n\n", page)  # 連続した空行は1行に

    # ページ送りを出典に置き換え、末尾に「目次へ」
    page = sub_once(r'\n\n  <nav class="pager">.*?</nav>\n</div></main>\n</div>\n',
                    "\n" + REVISION_SOURCE.format(date=revision_date(page))
                    + '</div></main>\n<a class="to-top" href="#top">↑ 目次へ</a>\n', page, "pager")

    dst = EXPORTS / "revision-2026-12_standalone.html"
    write(dst, page)
    print(f"revision: {dst.relative_to(ROOT)}")
    return dst


def revision_date(page):
    """ページの「確認日」を作成日として使う。"""
    m = re.search(r"確認日: (\d{4}-\d{2}-\d{2})", page)
    return m.group(1) if m else datetime.date.today().isoformat()


# ---------------------------------------------------------------- 確認

def check(paths):
    problems = []
    for p in paths:
        page = re.sub(r"<script\b.*?</script>", "", read(p), flags=re.S)  # JS が組み立てるリンクは対象外
        rel = p.relative_to(ROOT)
        if "<link rel=\"stylesheet\"" in page:
            problems.append(f"{rel}: 外部 CSS の <link> が残っています")
        ids = re.findall(r'\bid="([^"]+)"', page)
        dup = sorted({i for i in ids if ids.count(i) > 1})
        if dup:
            problems.append(f"{rel}: id の重複 {dup}")
        for href in re.findall(r'\bhref="#([^"]+)"', page):
            if href not in ids:
                problems.append(f"{rel}: ページ内リンク #{href} の行き先がありません")
        # 同梱版では、サイト内リンクの行き先のファイルが存在するか（#id も確かめる）
        for href in re.findall(r'\bhref="([^"#]+)(?:#([^"]*))?"', page):
            target, frag = href
            if not is_site_link(target):
                continue
            if DOCS not in p.parents:
                problems.append(f"{rel}: 単独版にサイト内リンク {target} が残っています")
                continue
            tp = (p.parent / html.unescape(target)).resolve()
            if not tp.is_file():
                problems.append(f"{rel}: リンク先 {target} がありません")
            elif frag and tp.suffix == ".html" and f'id="{frag}"' not in read(tp):
                problems.append(f"{rel}: リンク先 {target}#{frag} の id がありません")
    return problems


def main():
    out = build_site_inline()
    cheat = build_cheatsheet()
    rev = build_revision()
    problems = check([*sorted(out.rglob("*.html")), cheat, rev])
    if problems:
        print(f"\n確認で {len(problems)} 件の問題:")
        for x in problems:
            print("  " + x)
        sys.exit(1)
    print("確認: ページ内リンクの切れ・id の重複・外部 CSS の残りはありません")


if __name__ == "__main__":
    main()
