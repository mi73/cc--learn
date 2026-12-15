# CCDV-F 新試験版 分野1〜4 の下書きの見直し（2026-12-04）

対象: `question-bank/_parts/ccdv-f-2026-12/d1.json`〜`d4.json` の `status: "draft"` の問題。

## 件数

| ファイル | 見直した問題 | 文面を直した問題 | 正解（`a`）を変えた問題 |
|---|---|---|---|
| d1.json（エージェント・ワークフロー） | 31 | 1 | 0 |
| d2.json（アプリへの組み込み） | 36 | 6 | 0 |
| d3.json（Claude Code） | 14 | 1 | 0 |
| d4.json（評価・テスト・デバッグ） | 18 | 1 | 0 |
| 計 | 99 | 9 | 0 |

- 99問すべてを `status: "reviewed"`・`checked: "2026-12-04"` にした
- 正解の誤りや、正解が2つに読める問題はなかった。どの誤答も、問題文の事実か制約のどれかで外れる
- 確かめられなかった主張はない。確かめきれなかった細部（下の表）は、答えに関わらない形に書き直した
- 直した後の `question_bank_check.py`: 判定 OK、指摘 0 件（択一で正解が単独で最長は 22%）

## 直した問題

| id | 直したこと | 根拠の URL |
|---|---|---|
| ccdv-f-2026-12-d1-027 | default モードでは読み取り専用の Bash コマンドが確認なしで動くため、要件を「変更を伴う Bash のコマンド」に絞り、解説に注記を足した | https://code.claude.com/docs/en/agent-sdk/permissions |
| ccdv-f-2026-12-d2-004 | Sonnet 5.5 は thinking の `display` が既定で `omitted`（欄が空で、入れた文字は無視される）なので、伏せ字で 400 になる前提が成り立たなかった。問題文に `display: "summarized"` を足し、解説に omitted の例外を書いた | https://platform.claude.com/docs/en/build-with-claude/thinking ・ https://platform.claude.com/docs/en/models/sonnet-5-5/migration-guide |
| ccdv-f-2026-12-d2-009 | 「指示によく従うモデルほど注入にも従いやすい」は公式で確かめられないので、構造が変わらないという理由に替えた | https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks |
| ccdv-f-2026-12-d2-014 | 「managed の CLAUDE.md は CI のランナーに届かない」は言い切れないので削り、範囲が広すぎるという理由だけにした | https://code.claude.com/docs/en/memory |
| ccdv-f-2026-12-d2-019 | 支出の上限の 429 を見分ける根拠を、`retry-after` の有無ではなく公式に書かれた `error.details.error_code` にした | https://platform.claude.com/docs/en/api/errors |
| ccdv-f-2026-12-d2-021 | 「Claude 4.7 以降、または API バージョン 2026-10-21 以降」「既定値以外で」は確かめきれないので、Sonnet 5.5 の移行ガイドの記述（`temperature`・`top_p`・`top_k` を外す）に合わせた。Opus 5.5 でも 400 になるという主張も外した | https://platform.claude.com/docs/en/models/sonnet-5-5/migration-guide |
| ccdv-f-2026-12-d2-027 | thinking の設定の切り替えでキャッシュが無効になる理由を補い、Opus 5.5 では `disabled` そのものが 400 になることを足した | https://platform.claude.com/docs/en/build-with-claude/prompt-caching ・ https://platform.claude.com/docs/en/build-with-claude/thinking |
| ccdv-f-2026-12-d3-001 | `--teleport` を「一方向の操作」と言い切っていたのを、公式の説明（クラウドのセッションを手元で再開する）に合わせた | https://code.claude.com/docs/en/cli-reference ・ https://code.claude.com/docs/en/remote-control |
| ccdv-f-2026-12-d4-006 | 尺度を広げる誤答の理由（「出力が具体的でなくなる」）に出典がないので、基準のあいまいさと推測の問題が残るという理由に替えた | https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents |

ほかに、d1-014・d1-016・d1-029 の `src` に、解説の根拠にした公式ページ（memory、handling-stop-reasons）を足した。

## 確かめた主な仕様（問題を変えずに済んだもの）

- Agent SDK: `continue_conversation` は同じディレクトリの直近のセッション、複数利用者は `resume`（sessions）／SessionStore とハイブリッドの形（hosting）／PostToolUse の `updatedToolOutput` は組み込みと MCP の両方、`async` の出力は書き換えられない（agent-sdk/hooks）／`tools` を省くと全部を引き継ぐ、`Agent(fork)` の deny、`CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`、`max_budget_usd` と `error_max_budget_usd`（agent-sdk/subagents）／`readOnlyHint` で並列実行（agent-loop）／`output_format` と `structured_output`（structured-outputs）／`bypassPermissions` では `canUseTool` が呼ばれない、`dontAsk` は拒否（agent-sdk/permissions）／`setting_sources` を省くと user・project・local、複数テナントは `setting_sources=[]` と `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`（claude-code-features）
- Claude Code: Stop フックの `stop_hook_active` と8回の上限（ツールの呼び出しで数え直し）（hooks）／deny→ask→allow の順と配列の結合、設定の優先順位（permissions・settings）／`@` の取り込みはコードスパンで無効、200行の目安、プロジェクトの CLAUDE.md は compaction の後に読み直し（memory）／`user-invocable: false`・`skillOverrides` の `"off"`・同名スキルは組織＞個人＞プロジェクト・`context: fork`（skills）／`--bare` と `.mcp.json`（headless）／`isn't installed here`（plugins/loading・discover-plugins）／plan モード、`/rewind` の Restore code、`/branch`（permission-modes・checkpointing・sessions）
- API: キャッシュのキーの並び（Go・Swift）、バッチで1時間の TTL、バッチで `max_tokens: 0` 不可（prompt-caching・batch-processing）／`pause_turn`（handling-stop-reasons）／many-image の 3,000 px（vision）／`allowed_domains` と `blocked_domains` は併用不可（web-search-tool）／日付付き ID とエイリアス（model-ids-and-versions）／`enforced_spend_limit_reached`・`ramp_limit_exceeded`・`request_id`（errors・rate-limits）／refusal と `fallbacks`（ベータ、バッチ不可）（refusals-and-fallback）／per-message effort（effort-per-message、ベータ）／4.6 以降のストリームの再開は user メッセージで（streaming）
- 評価: 片側だけの評価・経路でなく成果の採点・試行ごとのきれいな環境・0% pass@100 は壊れたタスクの合図・"Unknown" の逃げ道・観点ごとの判定者（demystifying-evals-for-ai-agents）
