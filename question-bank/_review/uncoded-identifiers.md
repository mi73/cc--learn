# code で囲まれていない設定名・識別子（問題集）

2026-12-04 に、`question-bank/_parts/` の問題文・選択肢・解説で `<code>` の外にあった設定名・識別子を `<code>` で囲んだ（ccar-f 58・ccar-p 新試験 20・ccdv-f 新試験 154、計 232 か所。あわせて ccar-f s04 の `dbt build --select state:modified+` をコマンド全体で囲み、ccdv-f d2-023 の `.csv` も囲んだ）。

- 対象にした形: snake_case・camelCase・環境変数・`--` のフラグ・スラッシュコマンド・`["..."]`・設定ファイル名（`.json`・`.yml`・`.md` など）
- 囲んでいないもの: iOS・macOS・eKYC（製品名・一般語）、CLAUDE.md（ほかの問題でも地の文で書いている）、CCAO-F の `.xlsx`（CCAO-F の問題は技術用語を code にしない書き方で、`<code>` を1つも使っていない）
- 拾えないもの: `user`・`project` のような1語の値、ハイフンのないツール名。新しく問題を書くときに気をつける
