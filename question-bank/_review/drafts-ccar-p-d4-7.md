# CCAR-P 新試験版（2026-12）分野4〜7 の下書きの見直し

見直した日: 2026-12-04
対象: `question-bank/_parts/ccar-p-2026-12/d4.json`・`d5.json`・`d6.json`・`d7.json` で `status: "draft"` だった問題

## 集計

| ファイル | 見直した問題 | 正解（`a`）の変更 | 本文・選択肢・解説の修正 | 公式で確かめきれず一般知識扱い |
|---|---|---|---|---|
| d4.json | 30 | 0 | 5 | 0 |
| d5.json | 26 | 0 | 3 | 3 |
| d6.json | 12 | 0 | 0 | 0 |
| d7.json | 13 | 0 | 4 | 1 |
| 合計 | 81 | 0 | 12 | 4 |

- 全 81 問を `status: "reviewed"`・`checked: "2026-12-04"` にした。正解の添字を変えた問題はない
- 仕様の主張は、下の公式ページを 1 回ずつ取得して照合した（取得日 2026-12-04）。食い違いは下の表の問題だけ
- `python3 -I question-bank/merge.py` のあと、`python3 -I references/question_bank_check.py question-bank/ccar-p-2026-12.json --list` は「判定: OK」「形・アンカー・重複の指摘: 0 件」

## 修正した問題・確かめきれなかった問題

| id | 何をしたか | 根拠の URL |
|---|---|---|
| ccar-p-2026-12-d4-004 | 設問文が「記録の使い方」を問うのに正解は評価の方法だったので、「形だけの承認が混ざる記録に頼らずに、採否を最も確実に判断できる評価の方法」に直した | https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents |
| ccar-p-2026-12-d4-008 | 「日付つきの ID で固定」を「バージョンが固定されたモデル ID で指定」に直した（4.6 世代以降の ID は日付なしで、それ自体が固定のスナップショット） | https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions |
| ccar-p-2026-12-d4-020 | 誤答「旧モデルの日付つきの ID に固定」を「旧モデルの ID に固定」に直した（同じ理由） | https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions |
| ccar-p-2026-12-d4-024 | 設問文「これらの条件を満たすもの」が何の条件か曖昧だったので、「本番の分布と費用・レイテンシの両方の要件を満たし」と軸を名指しした | https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents |
| ccar-p-2026-12-d4-028 | 解説の「結果は 24 時間以内に返る」を、公式の書き方（多くは 1 時間以内、遅くとも 24 時間以内に処理。料金は通常の 50%）に直した | https://platform.claude.com/docs/en/build-with-claude/batch-processing |
| ccar-p-2026-12-d5-001 | 「スクリーニングを両方の入口が通るバックエンドに置く」は公式の明記がないため、解説に一般的な設計の考え方だと書き足した（一般知識） | https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks |
| ccar-p-2026-12-d5-003 | 解説の「公式の『繰り返す違反者への対応』」を、公式の記述（ガードレールを繰り返しすり抜ける利用者への制限・スロットリング）に合わせて言い直した | https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks |
| ccar-p-2026-12-d5-005 | 「モデルの振る舞いはセキュリティの統制ではない」の出典ページを `src` に足した | https://platform.claude.com/docs/en/managed-agents/secure-deployment-risks |
| ccar-p-2026-12-d5-022 | environments のページは `networking` を省くと `unrestricted` に「なる」と書いているので「なりうる」を直し、`allowed_hosts` を空にできる根拠（Console は Limited・何も許可しない状態から始まる）を足した | https://platform.claude.com/docs/en/managed-agents/environments |
| ccar-p-2026-12-d5-026 | 残存リスクの順位付けの判断は試験ガイドの枠組み（4 つのカテゴリ・エクスポージャー）からの推論で、個別の公式ページはない。ガイドを `src` に足し、一般知識として扱う | references/exam-guides/text/CCAR-P_exam-guide_v1.1-2026-12-07_ja.txt |
| ccar-p-2026-12-d5-031 | データのバイアスとプロンプトの枠組みのバイアスの区別は試験ガイドの枠組みで、個別の公式ページはない。ガイドを `src` に足し、一般知識として扱う | references/exam-guides/text/CCAR-P_exam-guide_v1.1-2026-12-07_ja.txt |
| ccar-p-2026-12-d5-032 | 例を多様にする根拠として公式のプロンプトのベストプラクティスを `src` に足した | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices |
| ccar-p-2026-12-d7-001 | 解説の「公式はフックと MCP サーバーをプラグインの部品として加えるよう案内」は公式の記述と違った（公式の回避策は `.claude/agents/` へのコピーか `permissions.allow`）。プラグインの部品としてなら配れる、公式の回避策のコピーは方針に反する、という書き方に直した | https://code.claude.com/docs/en/sub-agents ・ https://code.claude.com/docs/en/plugins/components |
| ccar-p-2026-12-d7-002 | `managedSourcesBehavior: "merge"` が v2.1.242 以降であることを解説に足した | https://code.claude.com/docs/en/managed-settings |
| ccar-p-2026-12-d7-011 | 誤答「組織の API の設定で Opus を使えなくする」の解説を、公式の記述（Claude Console にはモデルの制限の設定がない）に合わせて直した | https://code.claude.com/docs/en/model-config |
| ccar-p-2026-12-d7-015 | 「管理者でない権限でも PR の作成と push ができる」はリポジトリの権限設計の一般知識（解説にもそう明記済み）。変更なし | https://code.claude.com/docs/en/code-review |
| ccar-p-2026-12-d7-016 | 誤答のキー名を `permissions.disableAutoMode` に直した。解説の「auto ではどのブランチへの push も確認なしで動く」は、公式ではデプロイ先を示す名前のブランチは分類器がその都度判断する、とあるので言い直した（正解は変わらない） | https://code.claude.com/docs/en/permission-modes |

## 照合した主な公式ページ

- Platform: migration-2026-10-21（`temperature` で 400）、cache-diagnostics（`model_changed`・`system_changed`）、prompt-caching、batch-processing、handling-stop-reasons（`pause_turn`・既定 10 回）、optimizing-for-cost-and-intelligence（low→失敗だけ high で約 40% 安い、`max_tokens` はモデルに見えない）、models/opus-5-5/migration-guide（`tool_choice` の `any`/`tool` は 400、`effort` の既定は `medium`）、model-deprecations（Usage の CSV、Bedrock は独自の退役スケジュール）、model-ids-and-versions、mitigate-jailbreaks、managed-agents の secure-deployment・secure-deployment-risks・environments・permission-policies・mcp-connector・memory、api-and-data-retention（HIPAA は組織単位で無効化不可、Covered Models とワークスペース単位の 30 日保持）、data-residency、rate-limits（ITPM はキャッシュ読みを数えない、`enforced_spend_limit_reached`）、service-tiers、errors、effort、reduce-hallucinations、reduce-latency、develop-tests
- Claude Code: sub-agents、plugins/components・org・overview・measure、managed-settings、server-managed-settings、agent-sdk/permissions、permission-modes、permissions、headless、cli-reference、github-actions、model-config、worktrees、code-review
- その他: Usage Policy（高リスク用途の要件）、Anthropic の記事 Demystifying evals for AI agents、試験ガイド v1.1（2026-12-07〜）のテキスト版
