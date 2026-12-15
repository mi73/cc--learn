# CCDV-P 分野5〜8 の下書きの見直し（2026-12-04）

対象: `question-bank/_parts/ccdv-p/d5.json`・`d6.json`・`d7.json`・`d8.json` の `status: "draft"` の全問。見直した問題は `status: "reviewed"`、`checked: "2026-12-04"` にした。

## 数

| 分野 | 見直した数 | 本文を直した | 正解（`a`）を変えた | 一般知識と明記した |
|---|---|---|---|---|
| 5 評価の仕組み（ゴールデンセット・judge・オンライン） | 22 | 0 | 0 | 2 |
| 6 大規模でのコストとレイテンシ | 14 | 1 | 0 | 0 |
| 7 実行時のガードレールとセキュリティ | 19 | 1 | 0 | 4 |
| 8 エージェントの群の運用 | 18 | 0 | 0 | 0 |
| 合計 | 73 | 2 | 0 | 6 |

- 正解を変えた問題はない。すべての問題で、各誤答を正解と仮定して検討し、正解が1つに決まることを確かめた
- 出典の追加だけの問題（6-004・6-010・6-014・6-016・7-011）は下の表に入れていない

## 直した問題・確かめきれなかった点

| ID | 何をしたか | 理由・根拠 |
|---|---|---|
| ccdv-p-d6-012 | 問題文の証拠と解説の決め手を書き直した | 下書きは「`cache_miss_reason` が null なのに読み取りがほぼ 0」としていたが、公式では `{"cache_miss_reason": null}` は「比較がまだ終わっていない（判断できない）」という意味。期限切れを示すのは診断の結果全体が `null` で読み取りが少ないとき。また、10〜40 分の間が空くと指紋の保存期間を過ぎて `previous_message_not_found` になりうる。そのため証拠を「ログを比べると前置きはバイト単位で同じ」に替え、診断の読み方は解説で補った（cache-diagnostics の Response format と Reading diagnostics alongside usage） |
| ccdv-p-d7-021 | 正解の選択肢に「承認者の記録と合わせて」を足した。誤答の1つ（Compliance API の Activity Feed）を「Console のセッションビューアーで月に一度確かめる」に替え、解説を書き直した | イベントに入る `evaluated_permission` は確かめられたが、承認した人の ID がイベントに入るかは確かめられなかったので、アプリの記録と合わせる形にした。Activity Feed に Managed Agents のツールの呼び出しの判断が入るかは公式で確かめられず、誤答として言い切れないため差し替えた。新しい誤答は「7日で削除したセッションは開けない」で外れる（secure-deployment-monitoring） |
| ccdv-p-d5-001 | 解説の末尾に一般知識の注記を足した | 評価の「汚染」と重複の検査は、公式の記事・ドキュメントで該当の記述を確かめられなかった |
| ccdv-p-d5-019 | 同上 | 位置バイアスと、順番を入れ替えて2回採点する対策は、Anthropic の評価の記事に書かれていない |
| ccdv-p-d7-003 | 同上 | しきい値と偽陽性・偽陰性の関係、止めすぎが回避策を生む点は一般知識 |
| ccdv-p-d7-009 | 同上（公式で裏づけられる部分も明記） | Markdown の画像の URL による流出と描画側の対策は公式の Claude のドキュメントにない。読める範囲を絞る点は secure-deployment-risks の「エージェントは読めるデータを自分の返答に入れられる」で裏づけ |
| ccdv-p-d7-014 | 同上 | PII のリダクションを置く地点は一般知識（出典の mitigate-jailbreaks には該当の記述がない） |
| ccdv-p-d7-015 | 同上 | fail closed／fail open の使い分けは一般知識（出典の refusals-and-fallback には該当の記述がない） |

## 公式で確かめた主な事実（変更なし）

- 料金: Sonnet 5.5 の入力 $2、Haiku 5.5 の入力 $0.10（10 万トークン超は全トークンが高い単価で、キャッシュの読み書きも長さに数える）、Opus 5.5 の fast mode は標準の2倍（$8／$40）で出力の速度が最大 2.5 倍、TTFT は速くならない
- キャッシュ: `tools_changed` の意味、`output_config` の違いで `unavailable`、5 分と 1 時間でレイテンシは同じ、毎ターンの前に5分超の間があり1時間超が少なければ 1 時間（Sonnet 5.5）、`max_tokens: 0` は structured outputs で拒否、ITPM にキャッシュの読み取りは数えない
- effort: Sonnet 5.5 の既定は `high`、Opus 5.5 は `medium`、`xhigh` あり、旧モデルの設定を持ち込まずスイープ、途中の変更はキャッシュを外す、per-message effort（ベータ、effort だけの system メッセージ）。`display: "omitted"` は Claude 5 以降で既定、TTFT が早まり費用は同じ
- 費用の測定: advisor の相談の率が落ちたら effort を戻す（定義は約 1,000 トークン）、`low` で流して失敗を `high` でやり直す（約 97%・$0.17 対 95.3%・$0.29）、経過時間を見せると時間 47%・費用 60% 減・点数 4.1 下がる
- ワークスペースの支出上限で止まる、Spend Limits API は Claude Enterprise のメンバー単位、Analytics API の反映は通常 4 時間以内・最大 24 時間、キャッシュはワークスペースごと
- WIF: `jti` の使い切り・`jti_reused`・`check_jti` の無効化は最後の手段・寿命は `token_lifetime_seconds`（60〜86,400）と JWT の残り寿命の2倍の短いほう
- Managed Agents: カスタムツールに権限ポリシーは効かない、MCP ツールセットの既定は `always_ask`・読むだけのツールは `configs` で `auto`、`auto` は人のチェックポイントではない、全部許可するクライアントは `always_allow` と同じ、`web_search` の `allowed_domains` はクエリを限らない、マウントしたリポジトリの `.claude/skills` は確認なしで読まれる、Claude API のキーを vault に入れない、信頼の度合いの違う vault は別のワークスペース、履歴は削除まで残り削除前にイベント API でコピー
- Claude Code: サンドボックスはシェルのコマンドだけ（Read は権限ルール）、`allowedMcpServers` 単独は弱い許可リスト、`managed-mcp.json` は排他でサーバー管理の設定では届けられない、`OTEL_LOG_TOOL_DETAILS` の範囲、`--bare` でフックと `.mcp.json` を読まない、`/goal` は権限モードを変えない、クラウドの scheduled tasks の 72 時間スキップと停止・コネクタは既定ですべて含む・GitHub トリガーはイベントごとに新しいセッション、`REVIEW.md` はベースか既定のブランチから読む、「not repeated」のときはスレッドを解決して push、チェックランは neutral、エージェントチームは 3〜5 人・15 タスクなら 3 人・1人 5〜6 タスク、`.worktreeinclude`、`enabledPlugins: false`・`disableSideloadFlags`・`allowedProviders: ["customEndpoint"]`（v2.1.285 以降）・`forceRemoteSettingsRefresh`
- 外部: MCP のセキュリティのベストプラクティスの SSRF（HTTPS、プライベート・リンクローカルの拒否、リダイレクト先の検証）、OWASP Top 10 for LLM 2025 の項目名、統計の記事（クラスタ化した標準誤差は素朴な計算の3倍を超えることがある、ペアの差）、評価の記事（`Unknown` の逃げ道、観点ごとに分けた judge、能力の評価の「卒業」、経路より成果、トランスクリプトを読む、pass^k）
- κ、必要なサンプル数（70%→71%、5%・80% で1群約 33,000）、パーセンタイルは平均できない、などの統計は一般知識として扱った

## 使った出典（2026-12-04 に取得）

- platform.claude.com: about-claude/pricing、about-claude/models/optimizing-for-cost-and-intelligence、build-with-claude/{prompt-caching, cache-diagnostics, effort, effort-per-message, fast-mode, thinking, refusals-and-fallback, prompt-engineering/claude-prompting-best-practices}、api/rate-limits、manage-claude/{workspaces, spend-limits-api, usage-cost-analytics-api, workload-identity-federation, wif-reference, compliance-api, compliance-activity-feed}、managed-agents/{secure-deployment, secure-deployment-risks, secure-deployment-monitoring, permission-policies, events-and-streaming}、test-and-evaluate/{develop-tests, strengthen-guardrails/reduce-latency, strengthen-guardrails/mitigate-jailbreaks}
- code.claude.com: agent-teams、worktrees、code-review、code-review-customize、code-review-pull-requests、goal、routines、headless、plugins/org、managed-settings、managed-mcp、server-managed-settings、settings-reference、llm-gateway、sandboxing、permissions、monitoring-usage
- https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices
- https://www.anthropic.com/research/demystifying-evals-for-ai-agents 、https://www.anthropic.com/research/statistical-approach-to-model-evals
- https://genai.owasp.org/llm-top-10/
