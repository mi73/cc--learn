# question-bank（サイトに入れる前の練習問題）

改定後の試験の練習問題を、HTML に入れる前に試験別の JSON に貯めておく場所です。2026-12-03 に作り始めました。

## ファイル

| ファイル | 中身 |
|---|---|
| `ccdv-f-2026-12.json` | CCDV-F 新試験版（2026-12-07〜、ガイド v1.1 改訂版）の問題。2026-12-11 から**全問が共通シナリオ型**（`scenarios` に90シナリオ・500問。2026-12-15 に42シナリオ・234問から拡充、各問の `c`、全問1つ選ぶ）。受験者の体験（共通のシナリオに5〜6問）に合わせた形。2026-12-11 に前提を500〜600字・英語の社名にし、長さを第三者の対策サイトに合わせた（`references/story_format_check.py` で確かめる。合わせる前の部品は `_retired/<試験>-2026-12-parts-before-dojo-format/`、CCAO-F・CCAR-P も同じ）。コードを読む問題が9問ある。組み直す前の分野ごとのファイルは `_retired/ccdv-f-2026-12-parts-before-scenarios/` |
| `ccdv-p.json` | CCDV-P（ガイド v1.0、2026-11）の問題。2026-12-14 から**全問が共通シナリオ型**（35シナリオ、複数選択 30問はそのまま）。前提・選択肢・解説の長さを第三者の対策サイトの CCDV-P に寄せた。id は組み直す前のまま（`ccdv-p-d<分野>-<連番>`、記録を引き継ぐため）。組み直す前のファイルは `_retired/ccdv-p-parts-before-scenarios/`、元の60問の模擬試験は `_retired/ccdv-p-mock-exam.html` |
| `ccao-f-2026-12.json` | CCAO-F 新試験版（2026-12-07〜、ガイド v1.1 改訂版）の問題。2026-12-11 から**全問が共通シナリオ型**（36シナリオ、全問1つ選ぶ）。CCDV-F とガイドの出題形式の記述が同じなので合わせた。組み直す前のファイルは `_retired/ccao-f-2026-12-parts-before-scenarios/` |
| `ccar-p-2026-12.json` | CCAR-P 新試験版（2026-12-07〜、ガイド v1.1 改訂版）の問題。2026-12-11 から**全問が共通シナリオ型**（36シナリオ、全問1つ選ぶ）。CCDV-F とガイドの出題形式の記述が同じなので合わせた。組み直す前のファイルは `_retired/ccar-p-2026-12-parts-before-scenarios/` |
| `ccar-f.json` | CCAR-F（ガイド v1.0／v1.1-2026-11）の問題。シナリオ形式で、`scenarios` に共通の文脈（12シナリオ）、各問の `c` がシナリオを指す。`s` はタスクステートメント（1.1〜5.6）。2026-12-14 に、構成と問題数はそのまま、社名を英語の架空の名前にし、長さを第三者の対策サイトに寄せた |
| `_parts/<試験>/d<N>.json`・`_parts/<試験>/s<NN>.json` | 分野ごと（いまは全試験がシナリオごと）の作業用のファイル。`merge.py` で上の試験別のファイルにまとめる |
| `merge.py` | `_parts/` をまとめて試験別のファイルを作り直すスクリプト |
| `REVIEW.md` | 作ったときに公式で確かめきれなかった点の一覧（サイトに入れる前に見直す） |

## 1問の形

サイトの模擬試験の `const Q` と同じキー（`s`・`q`・`o`・`a`・`multi`・`e`・`l`）に、管理用のキーを足しています。

| キー | 意味 |
|---|---|
| `id` | `<試験>-d<分野>-<連番>`（例 `ccdv-f-2026-12-d3-004`） |
| `exam`・`version` | 試験コードと版（CCDV-F・CCAO-F・CCAR-P の新試験版は `"2026-12"`、CCDV-P は `""`） |
| `d`・`s` | 分野の番号と、模擬試験の `SKILLS` のキー |
| `multi` | 複数選択なら `true`（選択肢 5つ・正解 2つ） |
| `q`・`o`・`a`・`e` | 問題文・選択肢・正解の添字（0 始まり）・解説。HTML は `<code>` と `<strong>` だけ |
| `l` | そのスキルのノートの見出しの id（`#...`） |
| `src`・`checked` | 根拠にしたノート・公式ドキュメントと、確かめた日 |
| `status` | `draft`（作っただけ）→ `reviewed`（人が見た）→ `published`（サイトに入れた） |

## 確かめ方

```bash
python3 -I references/question_bank_check.py question-bank/ccdv-f-2026-12.json --list
```

形（選択肢の数・正解の添字・id の重複）、スキルとノートのアンカー、既存の問題との本文の重なり、問題文の基準（`question_style_check.py`）、選択肢の長さの偏り（`quiz_length_check.py`）をまとめて確かめます。

## 方針

- 問題はすべてオリジナル（CLAUDE.md の「コンテンツを作るときの方針」）。書き方は `references/question-style/style-guide.html` に従う
- サイトに入れるときは、模擬試験の追加の回や分野の確認問題に振り分け、`status` を `published` にする

## サイトへの載せ方（2026-12-04〜）

`python3 -I references/build_question_banks.py` で、5つの JSON をそれぞれの試験の `question-bank.html`（問題集のページ）に埋め込みます。`status` にかかわらず全問を載せます。JSON を直したら、このスクリプトのあとに `python3 -I references/build_exports.py` を実行します。
