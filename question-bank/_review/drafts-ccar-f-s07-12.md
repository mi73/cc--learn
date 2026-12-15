# CCAR-F 問題バンク s07〜s12 の draft の見直し

確認日 2026-12-04。対象は `question-bank/_parts/ccar-f/s07.json`〜`s12.json` のうち `status: "draft"` だった問題。各問について、シナリオの `ctx` と問題文をあわせて読み、誤答ごとに「正解と言えないか」を検討した。技術的な主張は公式ドキュメント（code.claude.com・platform.claude.com・modelcontextprotocol.io の 2026-07-28 版仕様）を curl で1回ずつ取得して確かめ、試験ガイド v1.1-2026-11（日本語）のタスクステートメントと照らした。

## 件数

| 項目 | 件数 |
|---|---|
| 見直した draft | 73問（s07 11・s08 12・s09 13・s10 13・s11 16・s12 8） |
| `status: "reviewed"`・`checked: "2026-12-04"` にした問題 | 73問 |
| **正解（`a`）を変えた問題** | **0問** |
| 問題文（`q`）を変えた問題 | 1問 |
| 解説（`e`）を変えた問題 | 12問 |
| 選択肢（`o`）・シナリオ（`ctx`）を変えた問題 | 0問 |
| `src` に URL を足した問題 | 36問 |
| 公式で確かめきれず、一般知識・試験ガイドを根拠にした問題 | 10問（s07-004・s07-017・s08-016・s09-002・s10-002・s10-017・s11-013・s11-016・s11-017・s12-002） |

正解が2つに読める問題は見つからなかった。シナリオの制約（例: S07「リポジトリを書き換えてはいけない」、S09「15分以内」、S11「増員の予定なし」「院外への連絡は確認担当だけ」）で、どの誤答も外れることを確かめた。

## 変えた問題

| 問題 | 変えたところ | 理由・確かめたこと（URL） | 正解の変更 |
|---|---|---|---|
| ccar-f-s07-005 | 解説（ツールをまとめる誤答の理由） | 現行のドキュメントは「関連する操作を少ないツールにまとめる」ことを勧めている（define-tools#best-practices-for-tool-definitions）。「まとめると契約があいまい」ではなく「まとめても書式の説明がないので誤りは減らない」に直した | なし |
| ccar-f-s07-010 | 解説（併記を追加） | 現行の Claude Code は macOS・Linux・WSL で Glob・Grep を既定のツールから外し Bash の find・grep で探す。SDK のオプションで名前を挙げれば戻る（tools-reference#glob-tool-behavior）。考え方は同じと併記 | なし |
| ccar-f-s07-015 | 解説（例の数の併記） | ガイド 4.2 は2〜4個、現行の claude-prompting-best-practices は3〜5個 | なし |
| ccar-f-s08-009 | 解説（まとめる誤答の理由） | s07-005 と同じ理由。理由を「作り直しの手間」と「結果は必要な情報だけに絞る」（define-tools）にした | なし |
| ccar-f-s09-004 | 解説（併記を追加） | レビューは `claude -p` で動く。現行では `-p` のリソースの @ 参照は文字のまま（mcp#use-mcp-resources）だが、ListMcpResourcesTool・ReadMcpResourceTool で読める（tools-reference）。src の仕様を 2026-07-28 版の resources にも向けた | なし |
| ccar-f-s09-005 | 解説（併記を追加） | `CLAUDE.local.md` は現行の置き場所（memory、.gitignore に入れる個人用）で、ガイドの3階層にはない。ガイドの前提では `~/.claude/CLAUDE.md` が答えに当たる（正解の選択肢は両方を挙げている） | なし |
| ccar-f-s09-012 | 解説（併記を追加） | `-p` は `--bare` なしなら CLAUDE.md を読む。`--bare` は将来 `-p` の既定になる予定で、そのときは `--append-system-prompt-file` で渡す（headless#start-faster-with-bare-mode） | なし |
| ccar-f-s09-015 | 問題文の設問文 | 正解の1つ「ファイルごとのパスは並列のまま残す」は、それ単独ではずれを見つけない。設問を「待ち時間の要件を守りながら、このずれを見つける構成として組み合わせるもの」にして、15分の制約と2つの選択肢の役割が設問から読めるようにした | なし |
| ccar-f-s09-016 | 解説（確信度の誤答の理由） | ガイド 5.5 は検証セットで較正した確信度でのレビューの振り分けを認めている。「較正していない自己申告の確信度は当てにならない」に限定した | なし |
| ccar-f-s10-005 | 解説（併記を追加） | `--bare` 付きの `-p` はスキルを自動で読み込まない（headless） | なし |
| ccar-f-s10-006 | 解説（根拠を明記） | 「YAML が読めないときはフロントマターを無視し、paths のないルールとして読み込む。`claude --debug` でエラーが見える」は memory#rule-frontmatter-reference に明記されていた | なし |
| ccar-f-s11-008 | 解説（例の数の併記） | s07-015 と同じ | なし |
| ccar-f-s11-009 | 解説（strict の例外） | strict tool use は文法で制約したサンプリングでスキーマへの適合を保証するが、拒否（`refusal`）や `max_tokens` で切れた応答は合わないことがある（structured-outputs#invalid-outputs）。アプリ側の検証を残すと書いた | なし |

## 公式で確かめきれなかった点（一般知識・試験ガイドを根拠にした問題）

正解はいずれも試験ガイドのタスクステートメントの記述と一致しており、現行の仕様に依存しない判断なので、問題は変えずに `reviewed` にした。

| 問題 | 根拠 | 補足 |
|---|---|---|
| ccar-f-s07-004・s09-002・s12-002 | ガイド 1.6（固定のパイプラインと動的な分解の使い分け）、anthropic.com の building-effective-agents | platform・code のドキュメントには同じ趣旨の節がない（一般知識） |
| ccar-f-s10-002 | ガイド 1.4（構造化された引き継ぎ） | src はサイトのノートのみ |
| ccar-f-s10-017・s11-016・s11-017 | ガイド 5.6（出所の保持、食い違いの注記、時期の明示） | src はサイトのノートのみ |
| ccar-f-s08-016・s07-017 | ガイド 5.3・5.6、anthropic.com の multi-agent-research-system | 一般知識 |
| ccar-f-s11-013 | バッチの「最大24時間」 | 現行の仕様では、24時間以内に処理されなかったリクエストは `expired` になる（batch-processing）。問題の計算はガイドの「最大24時間の処理時間枠」の前提のまま |

## 確かめた主な仕様（現行のドキュメント、2026-12-04 取得）

- Agent SDK の `ResultMessage`: `subtype` で成否を判定し、`result` は `success` のときだけ。`error_max_turns` は最終の回答なし。`stop_reason` は最後のターンの停止理由で `max_tokens` もありうる（agent-sdk/agent-loop#handle-the-result）→ s07-001・s12-001
- フック: PreToolUse の `permissionDecision: "deny"`、PostToolUse の `updatedToolOutput`（組み込みと MCP の両方、旧 `updatedMCPToolOutput` は MCP のみ）、PostToolUseFailure（agent-sdk/hooks）→ s08-001・s08-003・s08-005・s11-002・s12-004
- AgentDefinition の `tools`: 省略するとサブエージェントが使えるツールをすべて受け継ぐ（agent-sdk/subagents#tool-restrictions）→ s11-004・s08-008
- MCP 2026-07-28 版: 入力の検証エラーは `isError: true` のツール実行エラー、プロトコルエラーはクライアントがモデルに渡さないこともある（server/tools#error-handling）→ s07-007・s08-005・s08-006
- パス別ルール: Read・Write・Edit で一致するファイルを扱うときに読み込む（memory#path-specific-rules）、`@path` の取り込み（memory#import-additional-files）→ s07-013・s09-008・s10-004・s12-007
- スキル: description で自動で使うかを決める、本文は呼ばれてから読み込む、`disable-model-invocation`（skills）→ s09-006・s09-007
- プランモードは計画の承認まで編集しない（permission-modes#analyze-before-you-edit-with-plan-mode）→ s08-014・s09-009・s10-007
- バッチ: 結果の順番は保証されず `custom_id` で照合、費用は50%（batch-processing）→ s09-013・s11-013
- strict tool use と JSON スキーマの制限（`minItems` は 0 か 1 のみ、`additionalProperties: false`）（strict-tool-use、structured-outputs#json-schema-limitations）→ s07-014・s09-016・s11-009・s12-008

v1.0 の後に変わった点のうち、tool_choice の any/tool、Task→Agent ツール、allowedTools の事前承認、コマンドのスキルへの統合、extended thinking、バッチのサーバーツールに触れる draft はなかった。

## 確かめ方

- `python3 -I question-bank/merge.py` → `python3 -I references/question_bank_check.py question-bank/ccar-f.json --list`: 判定 OK、形・アンカー・重複の指摘 0 件（択一で正解が単独で最長 20%）
- s07〜s12 の `src` にある URL はすべて curl で HTTP 200（`implement-tool-use` は `define-tools` へのリダイレクト）
