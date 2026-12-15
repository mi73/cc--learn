# CCDV-F 新試験版 分野5〜8 の draft 問題の見直し

確認日: 2026-12-04。対象は `question-bank/_parts/ccdv-f-2026-12/` の d5・d6・d7・d8 で `status: draft` だった問題。全問を `status: reviewed`・`checked: 2026-12-04` にし、確かめた URL を `src` に足した。

## 件数

| 分野 | draft だった問題 | 解説を直した | 正解の添字 `a` の変更 |
|---|---|---|---|
| d5（モデル選択・最適化） | 22 | 2 | 0 |
| d6（プロンプト・コンテキスト） | 28 | 9 | 0 |
| d7（セキュリティ・安全） | 15 | 4 | 0 |
| d8（ツール・MCP） | 17 | 1 | 0 |
| 合計 | 82 | 16 | 0 |

- 正解の添字を変えた問題はない。各問の誤答を1つずつ当たり、別の選択肢が正解として成り立つ問題は見つからなかった（問題文・選択肢の文は変えていない）
- 問題文・選択肢の事実（モデルの仕様、価格、パラメータ、MCP の仕様）は下の資料で確かめた。食い違いは解説の中だけだった
- 確かめた主な資料: platform.claude.com の models overview・pricing・effort・thinking・task-budgets・context-windows・prompt-caching・batch-processing・Opus 5.5／Sonnet 5.5／Haiku 5.5 の移行ガイド・optimizing-for-cost-and-intelligence・choosing-a-model・model-deprecations・managed-agents/budgets・context-editing・compaction-on-demand・tool-search・programmatic-tool-calling・structured-outputs・strict-tool-use・citations・prompting best practices・mitigate-jailbreaks・reduce-prompt-leak・reduce-hallucinations・authentication・api-keys・workspaces・usage-cost-api・mcp-connector・server-tools・agent-skills overview、code.claude.com の best-practices・permissions・hooks・sandboxing・settings・secure-deployment・mcp・features-overview・skills・agent-sdk/mcp、modelcontextprotocol.io の 2026-07-28 版の prompts・resources・authorization・authorization-server-discovery・transports、Anthropic の Contextual Retrieval と Writing tools for agents の記事。`src` の URL 63 件はすべて HTTP 200

## 直した問題と、確かめられなかった点

| 問題 | 確かめたこと | 直したこと | 正解の添字 | 確かめられなかった点 |
|---|---|---|---|---|
| d5-004 | 「effort は返答の長さをほとんど変えない、長さはプロンプトで」は effort のページの Fable 5.2・Opus 5 の節にある。Sonnet 5.5 の節と Sonnet 5.5 のプロンプトのページにはこの一文がない | 解説を「公式は Fable 5.2 や Opus 5 について〜」に絞り、問題文の数値（420→400 語）を根拠に添えた | なし | Sonnet 5.5 で同じことを書いた公式の一文はない（問題は問題文の測定で決まる形） |
| d5-016 | 用語集の非決定性、ID は日付なしも固定のスナップショット（models overview）。コストのページは同じ設定の実行の差を run-to-run noise と呼んでいる | 「同じ設定の実行が数件ずつ違っていました」（出典で確かめられない）を run-to-run noise の言い方に置き換え | なし | なし |
| d6-009 | 失敗ケースを評価セットに足すのは develop-tests の考え方。CI で回す運用は公式の一文がない | 解説に「一般的な運用の手法」と明記 | なし | CI で評価を回すことを名指しした公式の記述はない（一般知識） |
| d6-010 | 長い文書を上、質問を最後（20k 超、最大 30%） | 誤答「質問を system に移す」の外れる理由を、system は messages より前に置かれるので質問が文書の前のまま、に書き直し | なし | なし |
| d6-015 | プレーンテキストも PDF も文ごとに分ける。PDF の引用はページ番号、カスタムコンテンツはブロック単位 | 誤答「PDF に変換」の理由を「PDF でも文ごとに分けるので発言にそろわない」に直した（以前の「ページ単位で粗くなる」は不正確） | なし | なし |
| d6-017 | 20 万トークン未満なら全部入れてよい（Contextual Retrieval の記事）。キャッシュの読み取りは 0.1 倍が基本で、Opus 5.5・Sonnet 5.5 は 0.05 倍、Fable 5.x は 0.025 倍 | 「0.1 倍ほど」を「0.1 倍以下（Opus 5.5・Sonnet 5.5 は 0.05 倍）」に | なし | なし |
| d6-018 | reduce-hallucinations は「最も進んだモデルでも起こりうる」「手法で減るが消えない」 | 誤答「上位のモデル」の理由を公式の言い方に合わせた | なし | 「引用のない答えを根拠なしとみなす判定」は解説どおりノートの設計例 |
| d6-021 | 例は 3〜5 個、`<example>`／`<examples>` で囲む、エッジケースを含める | 公式にない「エッジケースを延々と並べることはすすめていない」を削り、「1,500 字を超えた定義の文をさらに長くするだけ」に置き換え | なし | なし |
| d6-022 | prefill は 4.6 以降で 400。前置きを消す移行先は system での直接の指示で、XML タグ・structured outputs・ツール呼び出しも代わりの手として挙がっている | 解説に「公式は structured outputs も代わりの手に挙げているが、送信の処理を変えられないので外れる」を追記 | なし | なし |
| d6-023 | — | パラメータ化したクエリは SQL インジェクション対策の一般知識と明記 | なし | 公式の Claude のページに同じ例はない（一般知識） |
| d6-024 | Citations と structured outputs の併用は 400。ツールの呼び直しは回数を制限するよう handle-tool-calls が案内 | 再試行の上限に公式の案内を添え、出典を追加 | なし | 「失敗時の道（誤りを添えた再試行・既定値・人へ）」の三分類はノートの整理 |
| d7-007 | サンドボックスは子プロセスにも効き、既定でオフ。許可外のホストへの接続は権限のモードで決まり（手動・acceptEdits は確認、auto・dontAsk は拒否、bypass は通る）、`strictAllowlist` ならどのモードでも拒否 | 「そのまま外へ出られません」を、モードに応じて確認か拒否になる、`strictAllowlist` で常に拒否、に正確化 | なし | なし |
| d7-008 | 個人キーは本人が組織を離れると止まる。ワークスペースキーは legacy で新規は個人かサービスアカウントのキー。Admin API キーは Claude を呼び出せない。WIF はサービスアカウントとして短命のトークン | Admin API キーの理由を「Claude を呼び出せない」（公式の文言）に。出典に api-keys を追加 | なし | なし |
| d7-009 | Usage and Cost API（legacy、後継は Usage and Cost Analytics API）は API キーで絞り込める。List API Keys は `partial_key_hint`（一部を伏せたヒント）を返す。Disable は元に戻せる | List API Keys の返す内容を `partial_key_hint` で具体的に書き、出典を追加 | なし | なし |
| d7-010 | 公式はブラウザではなく自社のバックエンドから呼ぶよう案内 | 「プロキシの目的に利用者の認証と利用制限が含まれる」（公式に記述なし）を、公式の案内＋一般知識の守り方、に分けて書き直し | なし | バックエンドでの認証・レート制限を名指しした公式の記述はない（一般知識と明記） |
| d8-018 | MCP 2026-07-28 の認可: サーバーは RFC 9728 の Protected Resource Metadata が必須、401 の `WWW-Authenticate` の `resource_metadata` か well-known で見つける。403 は `insufficient_scope` | 403 の説明に MCP の仕様の根拠（`insufficient_scope`）を添えた | なし | なし |

上の表にない 66 問は、事実と正解を確かめたうえで文はそのまま（status・checked・src だけ更新）。src を足しただけの問題: d5-007・d5-010・d5-011・d5-017・d6-030・d7-015・d8-004。

## 確かめた主な事実（直さなかった問題の根拠）

- d5: Sonnet 5.5／Opus 5.5／Haiku 5.5 の thinking の受け付け表（`disabled`・`between_tools`・`budget_tokens`）、Opus 5.5 は `tool_choice` の `any`/`tool` を 400・既定の effort は `medium`、task budget は助言的で最小 20,000、`model_context_window_exceeded` の条件、Haiku 5.5 は 100,000 トークン超で単価が5倍（キャッシュの読み取りも長さに数える）、1時間 TTL は 2 回の読み取りで元が取れる、`input_tokens` は最後のブレークポイントより後ろだけ、80%／84% の目安、低い effort ＋失敗だけ high で約 40% 減、Fable 5.2 の 16,384 で 85% 打ち切り・64,000 で 2%、orchestrator で約3分の1安い、Managed Agents のセッション予算は定価で積算するハードな上限で Batches は Managed Agents で使えない、Console の Usage の CSV で API キーとモデルごとに確認
- d6: tool search（30〜50 個を超えると選択の精度が落ちる）、`clear_at_least` は消せる量が足りなければ削除しない、compaction の `instructions` は既定のプロンプトを置き換える、`tests.json`／progress のメモ／git、structured outputs の enum の大文字小文字は保証されない・`minimum`/`maxLength` は 400・スキーマを変えると文法のコンパイルとプロンプトキャッシュの無効化、Citations のカスタムコンテンツ・スキャン PDF は引用できない・オンとオフの混在不可、programmatic tool calling の `allowed_callers`、Contextual Retrieval の 49%／67%
- d7: ジェイルブレイクと間接型の区別、無害性スクリーン、繰り返す利用者への警告・スロットリング、自分の指示は `tool_result` に入れず後の user のターンで、Reduce prompt leak（指示の盛り込みすぎで品質が落ちる・後処理・不要な機密を入れない）、deny → ask → allow、`disableBypassPermissionsMode` はマネージド設定で、`onFailure: "block"` と exit 1 は非ブロッキング、ワークスペースごとの rate limit、プロキシで資格情報を注入するパターン
- d8: 結果の切り詰めとページ送り、名前空間の接頭辞、MCP のプロンプトは user-controlled・リソースは application-driven、stdio は環境から資格情報、`.mcp.json` の `${VAR}` 展開、local／project／user のスコープ、MCP connector は公開された HTTP のサーバーだけ・`authorization_token`、`pause_turn` は同じツールと `container` の ID を付けて続ける、strict tool use、Skill の `description` で使うかが決まる、API の Skill はネットワークなし、Agent SDK は OAuth の流れを行わず `headers` でトークンを渡す

## チェック

- `python3 -I question-bank/merge.py` → ccdv-f-2026-12.json 200問
- `python3 -I references/question_bank_check.py question-bank/ccdv-f-2026-12.json --list` → 判定: OK、形・アンカー・重複の指摘 0 件（択一で正解が最長 22%）
