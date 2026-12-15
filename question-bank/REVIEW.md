# 見直しが要る点（2026-12-03 の生成分）

作った各エージェントが「公式で確かめきれなかった」と報告した点です。サイトに入れる前に、ここを優先して人が確かめてください。確かめたら、該当の問題の `status` を `reviewed` にします。

## CCDV-F 新試験版（ccdv-f-2026-12.json）

| 問題 | 確かめること |
|---|---|
| d1-004 | 正解「Agent SDK を自社のコンテナで動かす」が ZDR の規程に合うか（根拠はノートの「ホスト型の Managed Agents は ZDR の対象外」だけ） |
| d1-008 | 解説の「サンドボックスの設定で Bash の書き込みも制限できる」の設定の詳細 |
| d1-019 | 単発の `query()` は error の結果のあと例外を上げる。問題はアプリが result を読む前提で、例外には触れていない |
| d2 | `.csv` を `text/csv` のまま `document` に渡したときの 400 の文面、`-p` で事前承認のない編集が拒否される挙動、SDK のタイムアウト明示で 10 分の事前チェックが外れるか。cfg の `.claude/rules/` の問題は `web/CLAUDE.md` を置く方法でも要件を満たせる（選択肢には入れていない） |
| d3-003 | 誤答「`/compact` の要約の指示」が今後の自動コンパクションで残らないことは公式に明文がない |
| d3-004 | `--include-partial-messages` なしのときの届き方はフラグの説明からの推論 |
| d4-010 | 解説の `temperature`（API 2026-10-21 で削除、0 でも完全には決定的でない）は CLAUDE.md とノートが根拠 |
| d4-012 | 切り分けの手順はノートの「一般知識」 |
| d5-012 | 「ツール定義の並び替えでキャッシュ全体が無効」は公式の2つの記述から導いた結論。per-message effort の記述は対応モデルに限る |
| d5-002 | 正解の context editing は beta で、ノートの分野5には出てこない（分野6の扱い） |
| d6-012 | strict なツールが 20 個を超えたときの 400 の文面 |
| d6-007 | 閉じタグのエスケープはノートでは一般知識。公式は JSON エンコードを勧めていると併記済み |
| d7-005 | allow ルール `Bash(aws s3 ls *)` が引数なしの `aws s3 ls` に一致するか（問題はこれに頼らない書き方） |
| d8-002・001・010 | `destructiveHint` はメタデータ、ツールの説明が system の指示より効く、`web_fetch` は社内ネットワークに届かない、はノートか推論が根拠 |

## CCDV-P（ccdv-p.json）

| 問題 | 確かめること |
|---|---|
| d1-011 | 正解の「Agent SDK を自分の環境で動かし記録も自分で持つ」が ZDR の対象になるかは公式で未確認 |
| d1-003・019 | スレッドに追加の指示を送れない、メモリストアの版での復元と redact はノート（2026-11-18）が根拠 |
| d2-019・007 | モデルの別名の更新の仕方、グローバルのエンドポイントで推論の地域を EU に固定できない、はノートからの推論 |
| d3 | 漏れたキーの依頼に API 側のスパンが出るか、MCP コネクタが HTTP ヘッダーにも `traceparent` を付けるか |
| d4-007・008 | Batches に切り替えても支出の上限からは逃れられない（推論）、顧客向けの告知の中身（一般知識） |
| d5 | Batch の 50% 引き・Citations の `cited_text` などはノートだけが根拠（公式は直接開いていない） |
| d6-003・009 | キャッシュとバッチの割引が重なる、`max_tokens: 0` のウォームアップはバッチに使えない、はノートだけが根拠 |
| d7-008・010・012 | GitHub Actions の JWT のクレーム、Workflows 権限、架空の CRM のトークン失効は一般知識 |
| d8 | 起動の集中でレート制限を取り合う因果、監督の設計は一般知識 |

## ノートの側で気づいたこと

- `site/ccdv-p/domain6/` の「Default Workspace には支出上限を設定できない」は、今の公式の workspaces のページ（一部のプラットフォームを除いて設定できる）と食い違っているように見える

## CCAO-F 新試験版（ccao-f-2026-12.json、2026-12-03 追加）

| 問題 | 確かめること |
|---|---|
| d1-009 | 新しい版の Projects（ベータ、順次公開中）では project が1つの会話になる。問題は従来の「Project の中で会話を分ける」前提 |
| d1-012 | 「1つの依頼で複数の観点を扱わせると偏る」はノートの型からの一般論 |
| d2-019・021 | コード実行が全プランで使えること、設定の名前「Create and edit files」、Team でオーナーが Skill を組織に配れること（ノート 2026-11-18 だけが根拠） |
| d2-002・014 | 誤答の消え方が少し弱いかもしれない（作ったエージェントの自己評価） |
| d3-013 | 「Use account memory」をオフにすると Project の記憶が外で使われないことまで保証されるか |
| d3-017 | 共有の Project で、メンバーどうしのメモリ・過去チャットの検索がどう効くか（選択肢はこれに依存しない形） |
| d3-002 | チャットに添付した画像のグラフを読めること（記事では未確認） |
| d4-014 | Project の指示と個人の設定がぶつかったときどちらが勝つか（解説ではどちらとも書いていない） |
| d4-012 | 「強化してから再設計」の順は旧 v1.0 の目標 4.4 からのノートの整理で、v1.1 には明記なし |
| d5-003・002・005 | 共有 Project でメモリが利用者ごとに分かれるか、新しい版の Project は共有できない（問題は従来の Project の前提） |
| d6-013・010・019 | Team でも Include sensitive topics in memory をオンにできるか、コード実行のネットワーク接続の Team の既定（記事の中で食い違い）、Diligence の3つの面（コース本文は未確認） |

## CCAR-P 新試験版（ccar-p-2026-12.json、2026-12-03 追加）

| 問題 | 確かめること |
|---|---|
| d1 | Bedrock の JP 推論プロファイルに割増があるか（正解は東京のリージョナルエンドポイント 10% 割増で書いた）。費用・完了率の数値は作例 |
| d2-002・015 | Opus 5.5 は Sonnet 5.5 より遅い（公式の相対的なレイテンシだけが根拠）、effort を変えたときにキャッシュが外れる範囲（ノートの表） |
| d3 | 検索のフォールバックの構成（一般知識）、WIF のルールで使う CI のクレームの名前 |
| d4-016・014・017・019 | 並列のツール呼び出しでの短縮、`max_tokens` に思考も含む、キャッシュ診断の読み方と1時間キャッシュの単価、4.6 より前の別名、はノートが根拠 |
| d5-017〜019・016・007・012 | バイアスの切り分けと PII の墨消しは一般知識、`strictKnownMarketplaces` と読み取り専用コマンドの細かい挙動は未確認 |
| d6-002・003 | 各クラウドの EU リージョンでの提供状況、Opus 5.5 のサーバー側のフォールバックの有無 |
| d7-004・008・009 | 対話のセッションが auto で始まる現行の既定（v2.1.283 以降）、レビュー運用の考え方は一般知識 |

## ノートの側で気づいたこと（2026-12-03 追加）

- `site/ccao-f/2026-12/domain3/02-model-effort.html`: モデルや effort を役割ごとに無効にできるのは、現行のヘルプでは Enterprise だけ（ノートは「Team・Enterprise」）
- `site/ccao-f/2026-12/domain5/` の Gmail の項: 「添付ファイルはメタデータのみ」は、今のヘルプでは「Open email attachments（約12MBまで）」に変わっている
- `site/ccar-p/2026-12/domain1/06-surface.html`・`03-patterns.html`: 現行の Managed Agents overview では Amazon Bedrock（beta）に対応しているが、ノートの表は「×」のまま

## 2026-12-04 の追加（各 200問へ）で見つかったノートの古い可能性のある記述

- `site/ccdv-p/domain8/02-review.html`: 「Code Review は承認もブロックもしない」→ 現行は「単独では」。Claude Approvals のポリシーで Code Review の結果が承認に数えられる（https://code.claude.com/docs/en/code-review 、https://code.claude.com/docs/en/approvals）。ノートに Claude Approvals の記述がない
- `site/ccdv-p/domain4/02-incident.html` #mitigate: 429 をレート制限と支出の上限の2種類で扱っている。現行は3つ目の ramp limit（`ramp_limit_exceeded`、retry-after あり、Batches は対象外）がある（https://platform.claude.com/docs/en/api/rate-limits#ramp-limits）。domain6/01-cost-architecture.html も ramp limit に触れていない
- `site/ccdv-p/domain6/01-cost-architecture.html` §05: 1時間キャッシュの目安。公式は Opus 5.5・Sonnet 5.5・Fable 5.x では 20ターンに1〜2回なら5分のキャッシュを温め続けるほうが安い場合があると補足（optimizing-for-cost-and-intelligence#pick-the-cache-duration）
- `site/ccdv-p/domain7/02-threats.html`「07 安全な MCP 構成」の SSRF の行: 「サーバーが取得する URL を検証」となっているが、公式は悪意ある MCP サーバーが OAuth の探索で返す URL を MCP の**クライアント**が取得する攻撃として書き、クライアント側で HTTPS 必須・プライベート宛先の拒否・リダイレクト先の検証・外向きのプロキシを勧めている（https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices）
- `site/ccao-f/2026-12/domain3/01-capabilities.html` #research: リサーチは Opus 5.5 で動き、必要なら Opus 4.8 に切り替わる。Team・Enterprise で管理者が両方を外すとリサーチは動かない（https://support.claude.com/en/articles/11088861）。#eight: Artifacts には Create and edit files がオンである必要（https://support.claude.com/en/articles/17153992）
- `site/ccao-f/2026-12/domain3/03-context-memory.html` #incognito: 新しい画面ではシークレットチャットでファイル作成とコード実行ができない（https://support.claude.com/en/articles/12260368）。#context: コネクタが10個以上なら Tool access を On demand にする勧め（https://support.claude.com/en/articles/11176164）
- `site/ccdv-f/2026-12/domain7/03-keys.html` #env: 「Default Workspace には spend limit を設定できない」→ 公式は Claude Models on Google Cloud（Anthropic managed）と Claude Platform on AWS では使えない、とだけ書く（ほかでは設定できる前提）。CCDV-P domain6 の同じ記述と同じ件（https://platform.claude.com/docs/en/manage-claude/workspaces）
- `site/ccdv-p/domain3/`（抜け）: `skill.name` などは既定で伏せられ `OTEL_LOG_TOOL_DETAILS=1` で実名になる（01-telemetry #tokens・02-monitoring）、ramp limit（02-monitoring #anomaly）、`subagent_completed` の `total_tokens` は最後の1回の依頼の分だけ（03-trace-analysis #agents）（https://code.claude.com/docs/en/monitoring-usage）
- `site/ccdv-p/domain2/02-throughput.html` 05: 「既定のワークスペースには支出の上限を付けられない」（上の件と同じ）、「組織あたり既定で100まで」→ 公式は Maximum 1,000 workspaces（https://platform.claude.com/docs/en/manage-claude/workspaces）。01-reliability.html の表に `enforced_spend_limit_reached` がない（https://platform.claude.com/docs/en/api/rate-limits）
- `site/ccao-f/2026-12/domain4/03-repeatable.html` #parts: 「定期タスクはパソコンが閉じていても実行される」→ 作業フォルダを指定すると「Require this computer」がオンになり、パソコンが起きていて Desktop が開いている間しか動かない（https://support.claude.com/en/articles/13854387）
- `site/ccdv-f/2026-12/domain2/02-boundary.html` #cross の Managed Agents の行「ZDR の対象外」: セルフホスト（サーバーとデータベースを自分で動かす形）は Legacy ZDR の下で例外（https://platform.claude.com/docs/en/managed-agents/self-hosted-data-and-access）。04-resilience.html に `ramp_limit_exceeded` と、500 に `x-should-retry: false` が付いたら再試行しない点がない
- `site/ccao-f/2026-12/domain5/02-connectors-knowledge.html` #how: 「Team / Enterprise では各メンバーが自分で認証して初めて使える」に、組織で一度許可すればメンバーが自動で使える auto-connect の補足が要る（https://support.claude.com/en/articles/11176164）。#gws の Gmail の添付は前回の記録のとおり
- `site/ccar-p/2026-12/domain7/01-packaging.html` #limits: 「制限するなら availableModels」に、Default の選択肢まで従わせる `enforceAvailableModels`（v2.1.175 以降）と `deniedModels` の補足が要る（https://code.claude.com/docs/en/model-config）。02-config.html #subagents: `isolation: worktree` は親の HEAD ではなく既定のブランチから分かれる点がない（https://code.claude.com/docs/en/sub-agents）
- `site/ccar-p/2026-12/domain2/05-cache-packaging.html`「02 ブレークポイントの置き方」: 「並列のツール呼び出しが多いなら手前に2つ目を置く」→ 公式は、続けて並ぶ tool_use／tool_result のブロックはまとめて1か所と数えるので、並列の呼び出しだけでは範囲から外れない（https://platform.claude.com/docs/en/build-with-claude/prompt-caching）
- `site/ccao-f/2026-12/domain6/01-appropriateness.html`「04 高リスク分野」: 現行の Usage Policy の「Favorable Decisions」の例外（対象者に全面的に有利な判断は事前の人の確認が要らない）が載っていない（https://www.anthropic.com/legal/aup）
- `site/ccao-f/2026-12/domain6/02-data-protection.html`「05」: 新しい画面ではシークレットチャットでファイル作成・コード実行ができない、組織のメモリをオフにしても既存の記憶は消えずオフの間は見ることも消すこともできない、が載っていない（https://support.claude.com/en/articles/12260368 、11817273）
- **サイトの問題にも影響の可能性**: Managed Agents は現行で Amazon Bedrock（ベータ）に対応（https://platform.claude.com/docs/en/managed-agents/overview 、amazon-bedrock）。ノート ccar-p/2026-12/domain1/06-surface.html（#two・#features）と 03-patterns.html は「×」のまま。同じ前提の既存の問題（site/ccar-p/2026-12/mock-exam.html の分野1 の surf など）の見直しが要るかもしれない
- `site/ccar-f/domain3/03-plan-iterate.html` の Explore の節: 自作のサブエージェントで CLAUDE.md を読み込まない `omitClaudeMd` フロントマター（v2.1.271 以降）が載っていない（https://code.claude.com/docs/en/sub-agents）
- **サイトの問題**: `site/ccar-p/2026-12/domain1/quiz.html` の問題（選択肢「Amazon Bedrock を使う。…Managed Agents は使えず…」が正解）は、Managed Agents が Bedrock（ベータ）に対応した今は前提が崩れている可能性がある。サイトを直すときに確かめる

## CCAR-F（ccar-f.json、2026-12-04 追加）で見つかったノートの古い可能性のある記述と注意

- `site/ccar-f/domain1/02-multi-agent.html`: 「サブエージェント同士の線はない」の図に、現行の SDK の SendMessage（名前の付いたエージェントにメッセージを送る）の注記が要るかもしれない（ガイドの前提はコーディネーター経由）
- `site/ccar-f/domain3/03-plan-iterate.html` の Explore の節: `omitClaudeMd` フロントマター（v2.1.271 以降）が載っていない（https://code.claude.com/docs/en/sub-agents）
- `site/ccar-f/domain3/04-cicd.html` #claudemd: CI でも CLAUDE.md が読まれる前提。`--bare` では読まれないので `--append-system-prompt-file` などで渡す点、公式が `--bare` を将来 `-p` の既定にすると書いている点がない（https://code.claude.com/docs/en/headless）。ccar-f-s08-011 はこの点に依存（解説で併記済み）
- `site/ccar-f/domain3/04-cicd.html`: `--bare` を付けない `-p` では、信頼していないフォルダでもプロジェクトの `.claude/settings.json` のフックが動き `.mcp.json` のサーバーにつながる、という注意がない（外部の PR を動かす CI で重要。https://code.claude.com/docs/en/headless 、permissions）
- `site/ccar-f/domain4/03-batch-review.html`「03 ツール呼び出しとバッチ」: サーバーツール（MCP コネクタを含む）はバッチの中でもサーバー側のループで動き `pause_turn` で続けられる点がない（https://platform.claude.com/docs/en/build-with-claude/batch-processing「Server tools and the agentic loop」）。ガイドの「バッチはマルチターンのツール呼び出しに対応しない」は、アプリ側で実行するツールに限る話として読む
- 問題の側の注意: v1.0 の後に変わった仕様に触れる問題（ccar-f-s07-006・011・012、s08-011、s04-008・010 など）は、解説でガイドの前提と現行の仕様を併記している。サイトに入れる前に併記の書き方を確かめる

## 2026-12-04: 上のノートの古い記述は直した

- 「ノートの側で…」の各節の項目は、公式の本文で確かめたうえで、すべて site/ のノートに反映した（改定前の版と CCAR-F は「ガイドの前提／現行」の併記）。チートシートの同じ記述と、同じ事実に依存していた問題の本文・解説もそろえた（正解の添字は変えていない）
- Managed Agents の Bedrock 対応に依存していた `site/ccar-p/2026-12/domain1/quiz.html` の1問目は、規程に「ベータ版の機能は本番に使わない」を足し、現行の仕様でも正解が1つに決まるようにした
- 2026-12-04 追記: CCAO-F の Drive の「読むのは文字だけ」（#gws）は、現行のヘルプ（Sheets・Slides・PDF・画像・Office も読め、処理されないのは文書に埋め込まれた画像）に合わせて直した（改定前の版は併記）。リサーチの管理者のモデル制御は、モデルの管理の記事の「Enterprise」を基本にし、リサーチの記事だけが「Team と Enterprise」と書いていることを併記した

- 2026-12-04 確認: 上の「ノートの側で…」「古い可能性のある記述」の全項目（27か所）が site/ のノートに反映されていることを、該当ページの文言で確かめた。表の「確かめること」（問題ごとの確認事項）は、ノートの修正とは別に残っている

## 2026-12-04: 問題ごとの「確かめること」を見直した

上の各表の行（CCDV-F・CCDV-P・CCAO-F・CCAR-P）と、CCAR-F の「v1.0 の後に変わった仕様に触れる問題」を、公式ドキュメント・ヘルプセンター・Usage Policy で確かめて直した。行ごとの記録（確かめた URL・直した内容・残った未確認の点）は `_review/<試験>.md` にある。

| 問題集 | 見直した問題 | 正解の添字を変えた問題 | 主な修正 |
|---|---|---|---|
| CCDV-F 新試験版 | 19 | 0 | d6-007 の正解の選択肢の文を公式の推奨（JSON の文字列にエンコード）に差し替え、d5-012・d1-004・d1-019 の前提を明記、弱い誤答 3問 |
| CCDV-P | 19 | 0 | d2-019・d2-036 の「別名」の誤りを直した（4.6 以降の日付なし ID は固定）、d1-012（旧 d1-011）の ZDR を社内規程に置き換え |
| CCAO-F 新試験版 | 17 | 0 | 新しい Projects と従来の Projects を問題文で明示、弱い誤答 2問、プランの違いを明示 |
| CCAR-P 新試験版 | 23 | 0 | d4-017 のキャッシュ診断の読み方（`cache_miss_reason: null` は「まだ比較が終わっていない」）と単価を直した |
| CCAR-F | 36 | 0 | s04-016 の誤答が現行（バッチの中のサーバーツール）で正しくなりうるのを直し、ガイドの前提と現行の仕様を併記 |

- 見直した問題は `status: reviewed`、`checked: 2026-12-04`。残りは `draft` のまま（作成時の自動チェックとノートとの照合は通っている）
- 公式に書かれておらず確かめられなかった点は、正解がその点で決まらない書き方にしたうえで、`_review/<試験>.md` の「まだ確かめられない」欄に残した
- サイトのノート・模擬試験・確認問題に同じ誤り（別名、`cache_miss_reason: null`）がないことも確かめた

## 2026-12-04: 残りの draft（886問）をすべて見直した

5つの問題集の全 1,000問が `status: reviewed`（`checked: 2026-12-04`）になった。各問について、誤答ごとに「正解と言えないか」を検討し、問題文・選択肢・解説の事実を公式ドキュメント・ヘルプセンター・Usage Policy・試験ガイドで確かめた。記録は `_review/drafts-<試験>-<範囲>.md`。

| 問題集 | 見直した draft | 文面を直した問題 | 正解の添字を変えた問題 | 主な修正 |
|---|---|---|---|---|
| CCAO-F 新試験版 | 183 | 22 | 0 | コード実行が既定でオンの前提、従来の Project の明示、Usage Policy の「同意した分析」の例外 |
| CCAR-F | 164 | 9（＋解説 12） | 0 | s01-011 のスコープ、S02 のシナリオと問題の食い違い、`isError` の形 |
| CCAR-P 新試験版 | 177 | 22 | 0 | self-hosted の Managed Agents で誤答が正解になりうる点、存在しない設定キー、日付つき ID |
| CCDV-F 新試験版 | 181 | 25 | 0 | Sonnet 5.5 の thinking の `display`、支出上限の 429 の見分け方、キャッシュ読み取りの単価 |
| CCDV-P | 181 | 8（＋一般知識の明記 13） | 0 | Managed Agents の Bedrock 対応、Vault の URL は変更できない、`cache_miss_reason: null` の読み方 |

- 公式に書かれておらず確かめきれなかった点は、正解がその点で決まらない書き方にするか、解説に「一般知識」と明記した
- 見直しで見つかった CCDV-P のノートの古い記述（「Bedrock では Managed Agents が使えない」: domain1/03-architecture・domain2/01-reliability・チートシート）も、公式（managed-agents/amazon-bedrock）に合わせて直した
