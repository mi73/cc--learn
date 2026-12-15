# CCAR-F 問題バンク: v1.0 の後に変わった仕様に触れる問題の確認

確認日 2026-12-04。対象は `question-bank/_parts/ccar-f/s*.json`。正解・解説・選択肢の文に CLAUDE.md の「v1.0 の後に変わった点」の語（Task/Agent ツール、allowedTools・allowed-tools、tool_choice、コマンドとスキルの統合、`--bare`、extended thinking、SendMessage、バッチのツール呼び出し、PostToolUse の結果の置き換え、Glob/Grep の既定、MCP のツール検索・スコープ、`structured_output` など）を含む問題を grep で拾い、公式の現行ドキュメント（2026-12-04 に取得）と試験ガイド v1.0（`references/exam-guides/text/CCAR-F_exam-guide_en.txt`）の両方で正解が成り立つかを確かめた。prefill・temperature・MCP のステートレス化に触れる問題はなかった。

確認した36問は `status: "reviewed"`、`checked: "2026-12-04"` にし、確かめた URL を `src` に足した。**正解の添字（`a`）を変えた問題はない。**

| 問題 | 関係する仕様 | 確かめたこと（URL） | 変えたこと | 正解の変更 | 未確認 |
|---|---|---|---|---|---|
| ccar-f-s01-003 | Task → Agent ツール | サブエージェントに渡るのは Agent ツールのプロンプトだけ（agent-sdk/subagents#what-subagents-inherit）。ガイド 1.3 は Task ツール | src のみ（解説はすでに併記） | なし | — |
| ccar-f-s04-002 | Task → Agent ツール | 同上 | src のみ | なし | — |
| ccar-f-s07-002 | Task → Agent ツール | 同上 | src のみ | なし | — |
| ccar-f-s08-004 | Task → Agent ツール | 同上 | なし（併記済み） | なし | — |
| ccar-f-s09-001 | Task → Agent ツール | 同上 | src のみ | なし | — |
| ccar-f-s10-001 | Task → Agent ツール | 同上 | なし（併記済み） | なし | — |
| ccar-f-s12-003 | Task → Agent ツール | 同上 | なし（併記済み） | なし | — |
| ccar-f-s05-004 | Task → Agent ツール、サブエージェントのフォーク | 非フォークは親の会話を持たない／フォークは会話をコピー（agent-sdk/subagents#forked-subagents）。ガイドのフォークはセッションの分岐 | 解説に「試験ガイドの用語では Task ツール」と、フォークの意味の違いを併記 | なし | — |
| ccar-f-s05-010 | SendMessage（ハブアンドスポーク） | SendMessage で名前の付いたエージェントに送れる（agent-sdk/subagents、tools-reference） | 併記に「どちらの前提でも往復は残る」を追加 | なし | — |
| ccar-f-s06-003 | SendMessage（ハブアンドスポーク） | 同上 | 直接の経路の誤答の理由に SendMessage とガイドの前提を併記 | なし | — |
| ccar-f-s07-006 | tool_choice の any・tool | Opus 5.5・Sonnet 5.5 などで any/tool は 400、手動の extended thinking とも併用不可（define-tools#forcing-tool-use）。ガイド 2.3・4.3 は強制できる前提 | 「現行の一部のモデルでエラー」をガイドと現行の併記に書き直し | なし（誤答の理由は「改版と関係ない質問まで履歴から始まる」でどちらでも成り立つ） | — |
| ccar-f-s07-011 | allowed-tools＝事前承認 | 「does not restrict which tools are available」（skills#pre-approve-tools-for-a-skill）。ガイド 3.2 は restrict | 併記を「ガイドでは絞る設定、現行では事前承認、どちらでも選ばれやすさは変わらない」に整理 | なし | — |
| ccar-f-s07-012 | コマンドのスキルへの統合、allowed-tools、disable-model-invocation | コマンドはスキルに統合、コマンドも Claude が呼べる、disable-model-invocation で手動のみ（skills#frontmatter-reference） | allowed-tools の併記と、統合後はコマンドも自動で呼ばれうる点を追加 | なし | ガイドに disable-model-invocation の記載はない（現行の項目。ほかの選択肢では要件を満たせないので正解は1つに決まる） |
| ccar-f-s04-010 | 同名スキルの優先順位 | 個人＞プロジェクト（skills#resolve-skills-that-share-a-name）。ガイド 3.2 は「個人の版は別の名前で」 | ガイド側の根拠と、優先順位は現行ドキュメントの記述である旨を追加 | なし | — |
| ccar-f-s04-016 | バッチのツール呼び出し（サーバーツールは現行で可） | サーバーツール（MCP コネクタ含む）はバッチ内でも動く（batch-processing#server-tools-and-the-agentic-loop）。ガイド 4.5 は不可 | 誤答の選択肢を「アプリ側の dwh のツール」と明示し、PR ごとの扱いも含む案に書き直し（現行では MCP コネクタなら動きうるため、どちらの前提でも誤りにした）。解説を併記 | なし | — |
| ccar-f-s09-014 | 同上 | 同上 | 問題文に「アプリ側で実行する」を足し、解説に現行のサーバーツールの扱いを併記 | なし | — |
| ccar-f-s12-012 | 同上 | 同上（問題文にアプリ側と明記済み、解説も併記済み） | src のみ | なし | — |
| ccar-f-s02-011 | MCP ツール検索（現行の既定） | 検索はツールの説明の先頭と照合（mcp#tool-search-for-mcp-server-authors） | ツール検索でも説明の拡充が効く旨を併記 | なし | — |
| ccar-f-s08-010 | 同上 | 同上 | 「サーバーの説明」をツールの説明とサーバーの instructions に分けて書き直し、ガイドに記載がない旨を併記 | なし | — |
| ccar-f-s09-003 | allowedTools＝事前承認、--disallowedTools | --allowedTools は事前承認、制限は --tools、--disallowedTools で MCP ツールを外せる（cli-reference） | 設問文を「最小権限の考え方で…確実に防ぐ変更」に（軸の名指し）。解説の併記を整理 | なし | — |
| ccar-f-s08-011 | --bare | --bare は CLAUDE.md などを読まない、--append-system-prompt-file で渡す、将来 -p の既定（headless#start-faster-with-bare-mode） | 将来 -p の既定になる点を追加（併記は済み） | なし | — |
| ccar-f-s08-013 | --bare、CLAUDE.local.md | --bare なしの -p は CLAUDE.md を読む（headless）、CLAUDE.local.md（memory） | 「--bare なしで」を明記し、ガイドの前提と --bare 時の渡し方を併記 | なし | — |
| ccar-f-s04-008 | CLAUDE.local.md（ガイドの3階層にない） | ./CLAUDE.local.md は個人・このプロジェクト限定（memory） | なし（併記済み） | なし | — |
| ccar-f-s07-003 | PostToolUse の updatedToolOutput | 組み込み・MCP の両方の結果を置き換えられる、旧 updatedMCPToolOutput は MCP のみ（agent-sdk/hooks） | なし（併記済み） | なし | — |
| ccar-f-s12-005 | 同上 | 同上 | なし（併記済み） | なし | — |
| ccar-f-s03-005 | Glob/Grep の既定からの除外 | macOS・Linux・WSL で既定の組み込みツールに Glob・Grep がない（tools-reference#glob-tool-behavior、v2.1.268 以降） | src のみ（併記済み） | なし | — |
| ccar-f-s04-006 | 同上 | 同上 | なし（併記済み） | なし | — |
| ccar-f-s07-008 | MCP のローカルスコープ、環境変数の展開 | 既定のローカルスコープは ~/.claude.json、未設定の ${VAR} は警告して文字のまま（mcp#mcp-installation-scopes、#environment-variable-expansion-in-mcp-json） | src のみ | なし | — |
| ccar-f-s12-006 | MCP 2026-07-28 版の isError | 入力の検証エラーは isError: true のツール結果、-32602 はプロトコルエラー（modelcontextprotocol.io/specification/2026-07-28/server/tools） | なし | なし | — |
| ccar-f-s08-012 | structured_output の欠落、--max-budget-usd | 断った回などは structured_output がない（headless#get-structured-output）、--max-turns・--max-budget-usd は print モードのみ（cli-reference） | ガイドの「--json-schema で強制」と現行の注意、--max-budget-usd がガイドにない旨を併記 | なし | — |
| ccar-f-s09-011 | structured_output の欠落 | 同上 | ガイドと現行を併記 | なし | — |
| ccar-f-s10-010 | structured_output の欠落 | 同上 | ガイドと現行を併記 | なし | — |
| ccar-f-s10-011 | --max-budget-usd | cli-reference | ガイドにないフラグであり、--max-turns だけでも上限になる旨を追加 | なし | — |
| ccar-f-s10-015 | extended thinking（レガシー） | budget_tokens の手動 extended thinking はレガシー、4.7 以降は 400（build-with-claude/extended-thinking） | 誤答の理由は変わらない旨を併記 | なし | — |
| ccar-f-s11-005 | 同上 | 同上 | 同上 | なし | — |
| ccar-f-s12-013 | 同上 | 同上 | 同上 | なし | — |

## 対象外にしたもの

- ccar-f-s03-008・s09-006（`context: fork`）、s04-011（スキルと CLAUDE.md の使い分け）: ガイドの記述と現行の仕様が食い違わず、正解・解説に影響しない（現行ではフォークしたスキルが既定でバックグラウンドで動くが、問の判断には関係しない）
- ccar-f-s01-001・s07-001（ResultMessage の subtype）: ガイドの stop_reason の考え方と同じ判断で、変わった仕様ではない

## 確かめ方

- 現行ドキュメントは `https://code.claude.com/docs/en/<page>.md`・`https://platform.claude.com/docs/en/<page>.md` を curl で取得して該当箇所を読んだ。参照したページはすべて HTTP 200
- `python3 -I question-bank/merge.py` → `python3 -I references/question_bank_check.py question-bank/ccar-f.json --list`: 判定 OK、指摘 0 件（正解が単独で最長 20%）
