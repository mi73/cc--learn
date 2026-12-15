# CCAR-F s01〜s06 の draft の見直し（2026-12-04）

対象: `question-bank/_parts/ccar-f/s01.json`〜`s06.json` の `status: "draft"` の問題。

## 件数

| ファイル | シナリオ | 見直した draft | 変更あり |
|---|---|---|---|
| s01 | 保険金請求の受付エージェント | 16 | 3 |
| s02 | 市役所の問い合わせ窓口 | 16 | 2（シナリオ本文を含む） |
| s03 | ゲーム会社の3リポジトリ | 16 | 1 |
| s04 | dbt のデータ基盤 | 12 | 1 |
| s05 | 法律事務所の論点メモ | 15 | 1 |
| s06 | 製薬会社の文献調査 | 16 | 0 |
| 合計 | | 91 | 8 |

- 全 91 問を `status: "reviewed"`・`checked: "2026-12-04"` にし、確認に使った公式の URL を `src` に足した。
- 正解の添字（`a`）を変えた問題: **なし**。各問で誤答ごとに検討したが、正解が別にもう1つ成り立つ問題はなかった。
- 確認できず「一般知識」扱いにした主張: **なし**。

## 変更した問題

| id | 変更 | 根拠 |
|---|---|---|
| ccar-f-s01-004 | 正解の選択肢に「フックで」を足し、記録と拒否をフックで行うことを明示 | agent-sdk/hooks |
| ccar-f-s01-005 | 解説に、結果を置き換えるのは `updatedToolOutput`（MCP では従来の `updatedMCPToolOutput` も可）と明記 | agent-sdk/hooks、hooks（PostToolUse decision control） |
| ccar-f-s01-011 | 正解を「`--scope user`」から「ローカルかユーザーのスコープで `~/.claude.json` に」に変更。解説にガイドの用語（ユーザーレベル）と現行の仕様（実験用には既定のローカルのスコープを推奨）を併記 | mcp#mcp-installation-scopes |
| ccar-f-s02-005（とシナリオ S02） | シナリオ本文「予約には手続きの種類と日時だけを送ります」が、問題の `memo` 欄（なくせない）と食い違っていたので「手続きの種類・日時と職員向けのメモだけを送ります」に変更。同じファイルのほかの問題（s02-001・s02-011 など）とは矛盾しないことを確認 | — |
| ccar-f-s02-009 | `{"isError": true, "content": "ERR-4021"}` という MCP の結果の形と合わない表記を、「`isError: true` の結果に ERR-4021 というコードだけを入れて返し」に変更 | MCP 仕様 2026-07-28 server/tools |
| ccar-f-s03-008 | 解説の `context: fork` を「長い出力を分ける機能」から「会話の履歴を持たない別のサブエージェントで実行する設定」に修正 | skills（Run skills in a subagent） |
| ccar-f-s04-014 | 解説に「`claude -p` は `--bare` を付けない限り CLAUDE.md を読む」と条件を追記 | headless |
| ccar-f-s05-001 | 正解の選択肢を短くした（長さの偏りの軽減） | — |

## 公式で確かめた主な点

- `ResultMessage` の `subtype`（`success`・`error_max_turns`・`error_max_budget_usd`）と、`result` は `success` のときだけ入ること（agent-sdk/agent-loop）
- PreToolUse の `deny` の `permissionDecisionReason` は Claude に渡ること、PostToolUse は実行後に動き結果を `updatedToolOutput` で置き換えられること（hooks）
- `continue_conversation` はディレクトリで一番最近のセッションを開き、複数のセッションがあるときは `session_id` を `resume` に渡すこと、`fork_session`（agent-sdk/sessions）
- `claude --continue`・`-n`・`/rename`・`--resume <名前>`・`/branch`・`--fork-session`（sessions）
- 組み込みの Explore と Plan はどの階層の CLAUDE.md も読まずに始まり、届けたい規則は依頼文で言い直すこと（sub-agents）
- `CLAUDE.local.md`（.gitignore に入れる）、`@` での取り込みの相対パス、`paths` のないルールは起動時に読まれること、波かっこの展開、サブディレクトリの CLAUDE.md は必要になったときに読まれること（memory）
- MCP のスコープ（ローカル・プロジェクト・ユーザー）、`.mcp.json` の承認、`${VAR}` の展開（mcp）
- 入力の検証エラーは `isError: true` のツール実行エラーとして返すこと（MCP 仕様 2026-07-28）
- strict tool use は文法で制約したサンプリングでスキーマに合う入力を保証すること（strict-tool-use）。試験ガイドの付録の「構文エラーを排除するための strict モード」と一致
- Message Batches API の 50% の料金、`errored` の結果、`custom_id`（batch-processing）
- プランモードはソースを編集せずに調べて計画を立てること（permission-modes）、`/compact` に焦点を添えられること（context-window）

## ガイド v1.0 と現行の仕様の差に関わる点

- s01-011: ガイドは個人・実験用を「ユーザーレベル（`~/.claude.json`）」と書く。現行のドキュメントは既定のローカルのスコープ（同じく `~/.claude.json`、そのプロジェクトだけ）を勧める。選択肢を両方に当てはまる書き方にした。
- s01-005: PostToolUse で結果を置き換えるフィールドは、現行では `updatedToolOutput`（組み込みと MCP の両方）。従来の `updatedMCPToolOutput` は MCP のツールだけ。シナリオのツールは MCP なので、どちらでも答えは変わらない。
- 確認した範囲の draft には、Task ツール（現行は Agent ツール）、`temperature`、prefill、`tool_choice` に答えが依存する問題はなかった。
