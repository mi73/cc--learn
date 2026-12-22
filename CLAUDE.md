# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## このリポジトリの目的

ユーザーが Claude Certified（Anthropic の Claude 資格）を取るための学習用の作業場。コードのプロジェクトではなく、調べた内容をもとに学習ドキュメントや練習コンテンツを作る場所。ビルド・リント・テストのコマンドはない。

**このフォルダ（`~/Repository/cc--learn`）が作業用のフォルダで、git で管理し GitHub（`mi73/cc--learn`）に push する**（2026-12-21 に `~/ccSandbox/claude-certified` から移した。旧フォルダは更新しない）。コミットと push は利用者に頼まれたときだけ行う。`docs/` と `exports/` は生成物なので、`build_exports.py` で作り直したものをそのままコミットする。

会話・ドキュメントは日本語で書く。

## 対象の試験

**CCAO-F**（Associate – Foundations）、**CCAR-F**（Architect – Foundations）、**CCAR-P**（Architect – Professional）、**CCDV-F**（Developer – Foundations）、**CCDV-P**（Developer – Professional、2026-11 新設）の5つ全部。

- CCDV-P はガイド v1.0（2026年11月）の1版だけ。`site/ccdv-p/` に置き、版の帯や NEW ラベルは付けない（全部が新しいため）。ノートでは「CCDV-F からの発展」を明示している

- **CCAO-F・CCDV-F・CCAR-P は 2026-12-07 に改訂版の試験に切り替わった**（改訂版ガイドは 2026-11-18 に公開、`references/exam-guides/README.md` 参照）。CCAR-F は対象外。**サイトは改訂版（現行）に統一した**（2026-12-07、ユーザーの指示）
  - 改定前（〜12/6）の版のノート（`site/<試験>/` の 2026-12 以外）は消さずに残すが、**アーカイブ扱い**。入口は `site/archive-2026-12.html` だけにまとめ、ホーム・比較ページ・現行の版のページからは直接リンクしない（現行のページ上部の `.version-bar.new` にある「改定前の版（アーカイブ）」の小さなリンクと、新旧比較 `revision-2026-12.html` からアーカイブへのリンクは可）。改定前の版のページは原則として更新しない（ページ上部の `.version-bar.old` には CSS で「アーカイブ」の印が出る）
  - 現行の版のノートは `site/<試験>/2026-12/`、改定前の版は `site/<試験>/`（アーカイブ）
  - 新試験版のページでは、改訂版で新しく範囲に入った知識に `<span class="tag-new">NEW</span>`、別の分野から移った内容に `<span class="tag-moved">移動</span>`、扱いが大きくなった内容に `<span class="tag-up">重み増</span>` を付ける（クラスは `site/assets/style.css` の末尾）。各ページの最上部に `.version-bar`（`old` / `new`）を置き、反対の版へのリンクを付ける
- 分野・配点・受験料などの事実は、試験ガイドのテキスト版と、現行の版の概要ページ（`site/<試験>/2026-12/index.html`。CCAR-F・CCDV-P は `site/<試験>/index.html`）にある。ここには重複して書かない。

## ファイル構成

- `references/exam-guides/`: 公式の試験ガイド（日本語版・英語版の PDF）、認定資格利用規約、試験ポリシー。**一番の参考資料**。v1.0（2026年7月）、現行 v1.1（2026年11月、〜12/6）、改訂版 v1.1（2026-12-07〜）、新試験 CCDV-P、CCAR-F の v1.2（2026年12月、2026-12-22 に取得。出題形式から複数選択の記述が消え、3.1・3.6・5.1 に知識とスキルを追加）がある。どの版をいつ使うかは同じフォルダの `README.md`
- `references/quiz_length_check.py`: 確認問題の選択肢の長さの偏りを数えるスクリプト
- `references/external_check.py` と `references/external-check/`（2026-12-22 から）: 外の目での照合。問題集の分野の割合・選ぶ数・コードの数・長さを、試験ガイドの配点・公式サンプルの語数・dojo・受験体験の値と並べるスクリプトと、照合の報告（`YYYY-MM-DD.html`）。試験ガイドの改訂が出たときか3か月ごとに、報告の「次の照合のやり方」の手順で行う。受験記からは形式と感想だけを書き写す
  - **参照するときは `references/exam-guides/text/*.txt`（テキスト版）を読む**。Read ツールでは PDF を開けないため。数値や表を引用するときは、PDF の表記と食い違っていないか注意する

- `question-bank/`: サイトに入れる前の練習問題（試験別の JSON）。形と確かめ方は同じフォルダの `README.md`。`python3 -I references/question_bank_check.py <JSON>` で形・重複・問題文の基準・長さの偏りをまとめて確かめる
- `site/`: **人が読む学習コンテンツ（HTML）**。入口は `site/index.html`（5試験のカード、改定のお知らせ、全分野の一覧）
  - `site/compare.html`: 5資格の比較（基本情報、位置づけ、テーマごとの重み、おすすめの受験順）
  - `site/glossary.html`: 用語集（ツールチップ `.term` を付けた業界の用語と公式の略語の一覧、分類・絞り込み・出てくるページへのリンク）。データはページ内の `const G`。新しい用語に `.term` を付けたら、ここにも足す。各用語の「出てくるページ」は `python3 -I references/sync_glossary.py` で全ページの `.term` から作り直す（`--check` で、ずれと G にない用語だけを表示）。G にない用語は先に項目を足してから実行する
  - `site/revision-2026-12.html`: 2026-12-07 改定の新旧徹底比較（分野・配点・スキルの対応表、増えた範囲・消えた範囲、採点対象外の問題、出題形式の違いの実例、学習への影響）
  - `exports/`: 共有用の出力。**site/ を直したら `python3 -I references/build_exports.py` で作り直す**（手で直さない。1回で下の3種類（サイト全体の版は `docs/` に出る）を作り、リンク切れ・id の重複・外部 CSS の残りも確かめる）
    - `exports/revision-2026-12_standalone.html`: 上の比較ページを CSS 込みの1ファイルにした単独版（サイドナビの代わりにページ内の目次、サイト内リンクは文字だけ、末尾に出典）。単独版だけの前置き・目次の階層・出典の文はスクリプトの定数にある
    - `exports/ccdv-p-cheatsheet_standalone.html`: CCDV-P のチートシートの単独版（style.css を埋め込み、サイト内リンクは文字だけ、項目末尾の「ノート」リンクは削除）
    - `docs/`（2026-12-15 から）: `site/` の中身を直下に置いた共有・公開用の版（`docs/index.html` が入口）。各 HTML に style.css を埋め込み、ページから参照している試験ガイドだけを `docs/references/exam-guides/` に同梱し、そこへのリンクも書き換えてある。**毎回まるごと作り直す生成物なので、手で直したりファイルを置いたりしない**。同じ中身の zip は `exports/claude-certified-site-inline.zip`
  - `site/<試験>/2026-12/`: 改定後（12/7〜）の新試験版。`index.html`（試験の概要）、`domain<N>/`（分野ノートと quiz）、`cheatsheet.html`。構成は改定前の版と同じ。5試験とも `study-plan.html`（CCAR-F・CCDV-P は `site/<試験>/study-plan.html`。学び方と学習計画: 資料の使い分け、問題集の診断への案内、日数と弱い分野から計画を出す部品（localStorage）、1分野の回し方、復習のリズム、分野ごとの小さな実習、本番前の1週間。実習は試験ごとに違い、CCAO-F は Claude のアプリだけで試せるもの。2026-12-22 に作成。各試験の概要ページの目次と冒頭からリンク）がある
  - `site/<試験コード小文字>/index.html`: 試験の概要（受験の条件、分野と配点、公式が推奨する準備、受けると良い Claude Academy のコース（`#courses` の表。https://academy.claude.com/ja/courses のコースを分野に結び付けたこのサイトの提案と、公式の推奨の印）、分野ごとに読むべき公式ドキュメント）
  - `site/<試験コード小文字>/domain<N>/`: 分野ごとのページ。`index.html`（目次・要点）、スキルごとのページ、確認問題のページ、という構成（例: `site/ccdv-f/domain2/`、`site/ccdv-f/domain5/`）
  - `mock-exam.html`: 本番形式の模擬試験（60問・120分、タイマー・見直し・採点・解き直し・localStorage 保存）。今この形なのは CCAR-F（`site/ccar-f/`）だけ（CCDV-P は 2026-12-14 に共通シナリオ型の `mock-exam-story.html` に替え、元の60問のページは `question-bank/_retired/ccdv-p-mock-exam.html` に保管）。**新試験版の CCAO-F・CCDV-F・CCAR-P にはこの形の模擬試験を置かない**（本番の形式と違うため。CCDV-F は 2026-12-11 にユーザーの指示で外し、CCAO-F・CCAR-P は試験ガイドの出題形式の記述が CCDV-F と同じなので同じ日に合わせた。元のページは `question-bank/_retired/<試験>-2026-12-mock-exam.html` に保管）。エンジンは共通のコピーで、試験ごとに変えるのは `DOMAINS`・`SKILLS`・`Q`・`STORE`・`TOTAL_SEC` と上部の表記だけ。CCAR-F は本番に合わせて6シナリオから4つを抽選する（90問から60問）。CCAR-F は 2026-12-22 に、ガイド v1.2 の出題形式（「シナリオに基づく多肢選択式」で、選ぶ数の記述がない）に合わせて、模擬試験と問題集の複数選択（模擬試験6問・問題集25問）を全部1つ選ぶ形に直した（2つの正解を1つの選択肢にまとめるか、片方を外した）。2026-12-23 に、模擬試験の5問（分野ごとの問題数は同じ）を v1.2 で増えた範囲（3.1・3.6・5.1）の問題に入れ替えた（元の5問は `question-bank/_retired/ccar-f-mock-exam-replaced-2026-12-23.json`）。2026-12-14 に、CCAR-F の模擬試験と問題集は6（問題集は12。2026-12-17 に30シナリオ・500問に拡充、2026-12-22 に設定ファイルや JSON を読む問題の4シナリオ（S31〜S34）を足して34シナリオ・520問にし、同じ日にガイド v1.2 の追加分（3.1・3.6・5.1）の S35〜S37 を足して37シナリオ・535問にした。S13 以降はシナリオの `type` で模擬試験の6種類のどれかを持つ）シナリオの構成と問題数を保ったまま、前提を「あなたは <英語の架空の社名> の…」の500〜600字にし、問題文・選択肢・解説の長さを第三者の対策サイトに寄せた（`story_format_check.py ccar-f`）。改定前の版（`site/<試験>/mock-exam.html`）は本番どおりの問題数（CCAO-F 60・CCAR-P 63・CCDV-F 53）で、旧形式の短めの問題文
  - `site/<試験>/2026-12/mock-exam-story.html`（CCAO-F・CCDV-F・CCAR-P）と `site/ccdv-p/mock-exam-story.html`（CCDV-P、2026-12-14 から。ガイドの「択一式と複数選択式」に合わせ、一部は2つ選ぶ）: 唯一の模擬試験で、共通シナリオ型（12シナリオ×5〜6問＝70問・120分、シナリオの前提は500〜600字で「あなたは <英語の架空の社名> の…」で始める、CCDV-P 以外は全問1つ選ぶ、広い画面は左にシナリオ・右に問題、シナリオごとの時間）。CCDV-F の受験者の体験（共通のストーリーに5〜6問）にもとづく形で、公式の形式ではないとページに明記している（CCAO-F・CCAR-P は「ガイドの記述が CCDV-F と同じなので同じ形と見なした」と明記）。問題は `const SCN`・`const Q`（各問に `c`＝シナリオ番号）に直接書く。問題集のページの枠と「本番形式」の模擬試験の問題は、このページから取る。この3試験と CCDV-P の問題集も全問が共通シナリオ型（CCDV-F 90シナリオ・500問（2026-12-15 に42シナリオ・234問から拡充）、CCAO-F 90シナリオ・500問（2026-12-16 に36シナリオ・200問から拡充）、CCAR-P 88シナリオ・500問（2026-12-16 に36シナリオ・208問から拡充）、`question-bank/_parts/<試験>-2026-12/s*.json`。CCDV-P 93シナリオ・520問（2026-12-16 に35シナリオ・200問から500問に拡充、2026-12-22 に設定ファイルや JSON を読む問題の S90〜S93 を追加）、`question-bank/_parts/ccdv-p/s*.json`）で、問題集の「本番形式」は問題集と模擬試験のシナリオから、合計が約70問で分野の問題数が配点に近い組み合わせを毎回引く（`build_question_banks.py` の `IS_STORY`）。2026-12-11 に、利用者が「本番に近い」と感じた第三者の対策サイトの問題を数えて、前提・問題文・選択肢・解説の長さと英語の社名に合わせた（目安は `references/question-style/style-guide.html` の `#story-format`、調査は `research_dojo_v1.1.md`）。作ったら `python3 -I references/story_format_check.py <試験> <ページ・JSON・フォルダ>` で確かめる（2026-12-14〜15 の利用者の指示「目安の長さに寄せてください」で、5試験とも前提・解説（CCAR-F は問題文も）の中央値の下限も見る。全部の選択肢の頭やお尻に同じ句を付けて長さをかせぐ形も指摘する）。CCDV-F には Python SDK のコードを読む問題（`<pre><code>`）が模擬試験に3問・問題集に21問ある（実際の試験で2〜3問出たという受験者の体験による）。CCAR-F と CCDV-P の問題集には、設定ファイル（settings.json・.mcp.json・フック・SKILL.md など）や JSON（claude -p の出力、ツールの定義と結果、API のエラーとヘッダー、usage、バッチの結果）を `<pre><code>` で読む問題が各20問ある（2026-12-22、外の情報との照合の報告の提案3）
  - `question-bank.html`: 問題集（2026-12-22 から、出題の設定に「診断」（各分野2問、`#diag`）と、出す問題の「復習の時期が来た問題」がある。同じ日に、設定の上の「今日の復習」（まちがえた問題を先に最大20問）と、本番形式で答えた問題集の問題を記録に入れる仕組みを足した。復習の間隔は、まちがえた問題は1日後、続けて正解するたびに3・7・14・30日後（記録の `b` が続けて正解した回数））（各500問、CCAR-F は535問、CCDV-P は520問（CCAR-F は2026-12-17、ほかは2026-12-15〜16 に200問前後から拡充）、分野・スキル・CCAR-F はシナリオで絞り込み、1問ずつ答え合わせ、記録は localStorage）。画面は「問題を解く」（出題の設定・本番形式の開始・これまでの記録）と「使い方と説明」（使い方・本番形式のしくみ・目安スコアの注意・出典）のタブに分けている（2026-12-11、ユーザーの指示）。1問ずつ解くときも、共通シナリオの問題は広い画面で左にシナリオ・右に問題の2カラムにする（2026-12-14、ユーザーの指示）。模擬試験と問題集では、解答中は左の目次を隠す（`body.answering`、CSS は `site/assets/style.css` の末尾。2026-12-14、ユーザーの指示）。新試験版の3試験は `site/<試験>/2026-12/`、CCAR-F・CCDV-P は `site/<試験>/`（CCDV-P の枠は `mock-exam-story.html` から取る）。**手で直さない**: 元データは `question-bank/*.json`（形と確かめ方は `question-bank/README.md`）で、`python3 -I references/build_question_banks.py` が模擬試験のページの枠と DOMAINS・SKILLS を使ってページを作る。JSON を直したら、このスクリプト → `build_exports.py` の順に実行する
  - `site/assets/style.css`: 全ページ共通の土台（色・文字・レイアウト・カード・囲み・表などの汎用部品）だけを置く

新しい学習コンテンツ（まとめノート、練習問題など）を作るときは、どの試験のどの分野（できればスキル／タスクステートメント）に当たるかを分かるようにする。

## HTML コンテンツの作り方

- **人が読むものは HTML で作り、ページごとに直接書く。** Markdown から変換するスクリプトは使わない。内容に合わせて、図・カード・フローチャート・クリックで試せる部品などを自由に作り込むため（ユーザーの指示）
- 共通の CSS は土台だけにし、ページ固有の図や部品はそのページの `<style>` と `<script>` に書く。外部の CDN やライブラリは使わない（ローカルで開いて動くようにする）
- 各ページに共通で入れるもの: 上部のバー（パンくず）、左の目次（同じ分野のページ＋ページ内の見出し）、試験ガイドの定義の囲み、出典（`.src`）、前後のページ送り
- 業界の慣用語（ポストモーテム、ランブック、SLO、p95、冪等、テナントなど、試験ガイドや公式ドキュメントで定義されない運用・SRE・統計・セキュリティの用語）は、各ページで最初に出る箇所を `<span class="term" tabindex="0" data-tip="説明">用語</span>` で囲み、ツールチップで説明する（CSS は `site/assets/style.css` の末尾）。確認問題・模擬試験では選択肢には付けず、問題文と解説にだけ付ける。`<a>`・`<code>`・見出しの中には付けない。チートシートの項目（`<label>` の中）に付けるときは、用語のタップでチェックが切り替わらないよう、ページ末尾に `label .term` のクリックを `preventDefault` するスクリプトを置く
- 囲みの使い分け: `.callout.exam`（試験で問われる判断）、`.callout.trap`（よくある落とし穴）、`.callout.warn`（注意）、`.callout.tip`（コツ）
- 確認問題のページ: 選択肢を選んで「答え合わせ」すると、正誤・解説・ノートへのリンクが出る。全問答えると、スキルごとの結果が出る。**選択肢の順番は表示のたびにランダムに入れ替える**（正解の位置が偏らないように）。そのため、解説文で「A は〜」のように選択肢の記号を書かない
- 確認問題では**正解の選択肢が長さで目立たないようにする**。誤答も正解と同じくらい具体的でもっともらしく書く（以前、択一式の87%で正解が一番長い状態になっていた）。作ったら `python3 -I references/quiz_length_check.py <フォルダ>` で、択一で「正解が単独で最長」が 35% 以下かを確かめる
- **問題文の書き方は `references/question-style/style-guide.html` に従う**（公式サンプル・dojo・英日の第三者の練習問題を調べて作った基準。調査メモは同じフォルダの `research_en.md`・`research_ja.md`）。要点: です・ます調、状況→症状・証拠→制約の 4〜7 文（改定前の版・CCAR-F は短め）、設問文は段落を分けた1文で比べる軸を名指しする（「最も適切」だけにしない、「最初に」「2つ選んでください。」にそろえる）、誤答3つは別々の型で強い語を誤答にだけ付けない、解説は「決め手」と「ほかの案」。作ったら `python3 -I references/question_style_check.py <フォルダ>` でも確かめる
- 確認問題ページのファイル名は分野によって `quiz.html` と番号付き（`05-quiz.html` など）が混在している。リンクするときは実際のファイル名を確かめる
- ページ内で同じ `id` を2か所に付けない（見出しと図の部品に同じ id を付けると、`getElementById` が見出しを拾って部品が動かなくなる。実際に起きた）。部品側は `<名前>-demo` などにする
- 確認は、`.claude/launch.json` の `site`（リポジトリのルートを `python3 -m http.server 8765` で配信。ページは `/site/...`）でプレビューし、表示・クリックで動く部品・ページ内リンクを確かめる

## 情報源の優先順位

1. **公式の試験ガイド**（`references/exam-guides/*.pdf`）: 出題範囲の正解。CCAR-F のガイドだけは、タスクステートメント・演習・出題範囲外の一覧まで載っていて特に詳しい
2. **公式ドキュメント**: 技術的な内容が正しいかの基準
   - API / Platform: https://platform.claude.com/docs/en/ （ページ一覧: https://platform.claude.com/llms.txt ）
   - Claude Code / Agent SDK: https://code.claude.com/docs/en/ （ページ一覧: https://code.claude.com/docs/llms.txt ）
   - ヘルプセンター（主に CCAO-F 向け）: https://support.claude.com/ （`sitemap.xml` で記事を探せる）
   - Claude Academy（公開の e ラーニング、日本語あり）: https://academy.claude.com/ja/courses （旧 https://anthropic.skilljar.com/ ）、MCP: https://modelcontextprotocol.io/
3. **非公式の対策サイト** https://claude-shiken-dojo.pages.dev/ : 個人が作ったサイトで、Anthropic の監修はない。問題演習の参考にとどめる

Claude API・SDK の細かい仕様（モデル ID、パラメータ、ツール使用、キャッシュなど）は、記憶で書かずに `claude-api` スキルや公式ドキュメントで確かめてから書く。

## 試験ガイド v1.0（2026年7月）の後に変わった主な点

試験は v1.0 の時点の知識で作られている可能性があるので、ページでは「ガイドの用語・前提」と「現行の仕様」を併記している。新しいページを書くときも同じようにする。主な例:
- API: `temperature`/`top_p`/`top_k` の削除（API バージョン `2026-10-21`）、prefill は 4.6 以降で 400、最新モデルで `tool_choice` の `any`/`tool` が 400、extended thinking の `budget_tokens` はレガシー
- Claude Code / Agent SDK: Task ツール → Agent ツールに改名、カスタムコマンドが Skills に統合、`allowed-tools`/`allowedTools` は「制限」ではなく「事前承認」、サブエージェントの入れ子が可能に
- MCP: 2026-07-28 版の仕様でステートレス化（`initialize` とセッションの廃止）
- Usage Policy: 2026-11-12 に新しい版が発効。2026-12-08 にも改定（全員への禁止事項に「暗号の攻撃の開発」を追加しただけで、ほかの文は同じ）

## 取得するときの注意

- **Partner Academy**（`anthropic-partners.skilljar.com`）の認定資格ページは、WebFetch では 403 になるが、`curl -A "Mozilla/5.0"` なら取得できる。試験ガイドの PDF は、ページ内の `everpath-course-content.s3-accelerate.amazonaws.com` へのリンクから、ログインなしでダウンロードできる。
- PDF のテキストは、Read ツールでは読めない（poppler が入っていない）。scratchpad に `pip install --target` で pypdf を入れて取り出す。日本語は文字の間に空白が入るので、詰めてから読む。
- 非公式の対策サイトは SPA なので WebFetch では中身が取れない。試験の定義は `/assets/app.<hash>.js` の中の `{code:"CCDV-F",...}` に入っている。

## コンテンツを作るときの方針

- 試験の内容は機密保持契約の対象になっている。練習問題は必ずオリジナルで作る。試験ガイドのサンプル問題や対策サイトの問題も、そのまま写さない。
- それぞれの主張に出典（試験ガイドの章、または公式ドキュメントの URL）を付ける。各ファイルに確認した日付を書く。
- 公式で確かめられていない情報（第三者の情報、自分で作ったコースの対応づけなど）は、そうだと分かるように書く。
- リンクを追加したら、開けるかどうか（HTTP 200 か）を curl で確かめる。
