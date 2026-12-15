# CCAR-P 新試験版 d1〜d3 の draft の見直し

確認日: 2026-12-04。対象は `_parts/ccar-p-2026-12/d1.json`・`d2.json`・`d3.json` のうち `status: draft` だった問題（d1 33問、d2 24問、d3 39問）。直したのはこの3つのファイルだけ。対象の問題はすべて `status: reviewed`、`checked: 2026-12-04` にした。

## 数

| 項目 | 数 |
|---|---|
| 見直した問題 | 96 |
| 本文（問題文・選択肢・解説）を直した問題 | 10 |
| `src` だけ足した問題 | 6（d1-018・019・031・032・033、d3-008） |
| 正解の番号（`a`）を変えた問題 | **0** |
| 公式で確かめられず残った点 | 0（確かめられなかった1か所は文を削った。d3-039） |

- 各問の正解が1つに決まるか（誤答の側から擁護できないか）を読み、数値の計算（d1-018・025・031・033、d2-001・017、d3-009・033 など）も確かめた。正解が誤っていた問題はなかった
- 公式の記述は、下の「確かめた公式のページ」の本文（Markdown 版）で確かめた。モデル名・単価（Haiku 5.5 の 10 万トークン超の単価、出力が入力の5倍、1時間キャッシュの書き込み 2 倍、キャッシュの最小長 512）、ランプ制限、Batch の時間と別枠の上限、ITPM がキャッシュの読み取りを数えないこと、`max_tokens` が OTPM に入らないこと、Foundry の2つのホスト、Google managed で使えない機能、Managed Agents の ZDR・委任の深さ・同時 25 スレッド・共有の範囲・budget、fast mode、effort の既定、`display: "omitted"` の課金、`reasoning_extraction`、`tool_choice` の 400、strict tool use、PTC の ZDR 対象外、Tool Search の推奨、MCP 2026-07-28 版（セッション廃止・audience・クエリ文字列の禁止）、MCP connector（ツールだけ・HTTP 公開だけ・ZDR 対象外）、MCP tunnels（リサーチプレビュー・ZDR 対象外）、SDK の再試行の対象、OpenTelemetry の内容のモードと best effort、Usage and Cost Analytics API の `api_key_id`、search_result、サブエージェントの `tools` の省略、`allowedTools` と `bypassPermissions`／`disallowedTools`、Agent SDK のマルチテナントの隔離
- 問題文の会社名・件数・割合・金額・評価の数値は、すべて作例（架空の場面の数値）

## 直した問題・注意の残る問題

| 問題 | 直したこと・注意 | 根拠の URL |
|---|---|---|
| d1-008 | 解説に、公式の対処（まとまった処理は低い流量から始めて均等にならす）を一言足した | https://platform.claude.com/docs/en/api/rate-limits#ramp-limits |
| d1-021 | 正解の選択肢を少し短くし（正解だけ長い偏りを減らす）、解説に「Vertex AI（Google managed）」の公式の名前（Claude Models on Google Cloud (Google managed)、Agent Platform の一部）を足した | https://platform.claude.com/docs/en/build-with-claude/claude-models-on-google-cloud/google-managed 、https://code.claude.com/docs/en/agent-sdk/hosting |
| d1-035 | 誤答「Managed Agents に移す」は、現行の self-hosted の Managed Agents（記録を自社で持てる）を知っていると擁護できたので、選択肢を「Anthropic のクラウドで動く Managed Agents」に限定し、解説で self-hosted の形にも触れた | https://platform.claude.com/docs/en/managed-agents/overview |
| d2-001 | 評価の数値が何の値かを明示（「採用率と TTFT の p95」）。ストリーミングの誤答を消す根拠がはっきりする | https://platform.claude.com/docs/en/build-with-claude/fast-mode （OTPS と TTFT の区別） |
| d3-001 | 誤答の「設定の `allowedTools`」は Claude Code の設定のキーではないので、「起動時の `--allowedTools`」にし、解説に設定では `permissions.allow` と併記した | https://code.claude.com/docs/en/permissions |
| d3-017 | 解説に、MCP connector 自体も ZDR の対象外であることを足した（接続を公開しない条件に加え、ZDR の条件でも外れる） | https://platform.claude.com/docs/en/agents-and-tools/mcp-connector |
| d3-020 | 「Tool Search で 1 ターン分遅れる」を「ツールを検索して読み込む手順の分だけ遅れる」に直した（Tool Search はサーバー側のツールで、クライアントの往復のターンが増えるとは限らないため）。問題文・選択肢・解説をそろえた | https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool |
| d3-041 | 同じ理由で、解説の「毎回探す 1 ターン分」を「毎回探す手順」に直した | https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool |
| d3-025 | 正解の「キャッシュ」は、上限いっぱいで動くジョブでは効き方が読みにくかったので、問題文に「先に上限に届いているのは ITPM」を足し、解説に「同じ件数を早く終えられる」を足した | https://platform.claude.com/docs/en/api/rate-limits#cache-aware-itpm |
| d3-039 | 解説の「公式の SDK には MCP の型を Claude API の型に変換する補助がある」は、確かめたページに記述がなかったので削った（正解はこの点に頼らない） | https://platform.claude.com/docs/en/agents-and-tools/mcp-connector |
| d1-018・019・031・032・033 | 価値の柱（効率・変革・生産性・コスト・SLA）の根拠として、試験ガイドのテキスト版を `src` に足した | `references/exam-guides/text/CCAR-P_exam-guide_v1.1-2026-12-07_ja.txt` |
| d3-008 | 独立した呼び出しの並列化の根拠として、Building effective agents（Parallelization）を `src` に足した | https://www.anthropic.com/engineering/building-effective-agents |
| d1-015、d3-023（冪等性キー）、d3-042（サーキットブレーカー）、d3-006・030（委任トークン・アプリ側の絞り込み）、d3-010（`stop_reason` の記録と警報） | 本文はそのまま。設計の考え方は公式の規定ではなく一般知識（解説は公式の仕様に反することは書いていない） | 一般知識 |
| d2-003 | 本文はそのまま。「世代によってトークナイザーが違う」は括弧の補足で、正解はこの点に頼らない | https://platform.claude.com/docs/en/about-claude/models/overview |

## 確かめた公式のページ（2026-12-04 取得）

- Platform: about-claude/pricing、models/overview、models/choosing-a-model、models/optimizing-for-cost-and-intelligence、build-with-claude/prompt-caching、batch-processing、api/rate-limits、api/errors、api/migration-2026-10-21、claude-in-microsoft-foundry、claude-models-on-google-cloud/google-managed、managed-agents/overview・budgets・multiagent-orchestration・vaults、fast-mode、effort、thinking、thinking-steering-and-cost、refusals-and-fallback、structured-outputs、tool-use/strict-tool-use・programmatic-tool-calling・tool-search-tool・manage-tool-context・define-tools・memory-tool、agent-skills/overview、compaction、compaction-on-demand、context-editing、context-windows、prompt-engineering/claude-prompting-best-practices、mcp-connector、mcp-tunnels/overview、search-results、manage-claude/opentelemetry、usage-cost-analytics-api、strengthen-guardrails/reduce-latency、develop-tests、streaming（すべて https://platform.claude.com/docs/en/ の下）
- Claude Code: sub-agents、permissions、agent-sdk/hosting、agent-sdk/permissions、agent-sdk/secure-deployment（https://code.claude.com/docs/en/ の下）
- MCP: specification/2026-07-28/basic/authorization・changelog・basic/security_best_practices、docs/2026-07-28/learn/architecture、docs/getting-started/intro（https://modelcontextprotocol.io/ の下）
- Anthropic の記事: building-effective-agents、multi-agent-research-system、our-framework-for-developing-safe-and-trustworthy-agents、writing-tools-for-agents、contextual-retrieval、effective-context-engineering-for-ai-agents、code-execution-with-mcp、claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them（すべて HTTP 200）
