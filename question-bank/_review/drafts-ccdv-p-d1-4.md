# CCDV-P 分野1〜4 の下書きの問題の見直し結果

確かめた日: 2026-12-04。対象は `question-bank/_parts/ccdv-p/d1.json`〜`d4.json` の `"status": "draft"` の問題。直したのはこの4つのファイルだけ。

## 件数

| ファイル | 下書き | 見直した（reviewed） | 本文を直した | 正解の添字（`a`）を変えた |
|---|---|---|---|---|
| d1.json | 31 | 31 | 1 | 0 |
| d2.json | 37 | 37 | 6 | 0 |
| d3.json | 22 | 22 | 4 | 0 |
| d4.json | 18 | 18 | 2 | 0 |
| 計 | 108 | 108 | 13 | 0 |

- 108問すべてを `status: "reviewed"`・`checked: "2026-12-04"` にした。確かめた公式のページで `src` に無かったものは足した（d1-005・014・018・021・032、d2-003・014・027・039、d3-001・006・018・021、d4-002・006・011）
- **正解の添字はどの問題も変えていない。** 誤答を正解として推せる問題（正解が2つに読める問題）は見つからなかった
- `src` の URL 64件はすべて HTTP 200、ローカルの参照先もすべて実在
- 方針: SRE・統計・インシデント管理の考え方で決まる問題は、解説で「一般知識」と明記した。答えが公式に無い数値に依る問題は無かった

## 直した問題・確かめきれなかった点

| 問題 | 確かめたこと（URL） | 変えたこと | 正解の添字の変更 | まだ確かめられていないこと |
|---|---|---|---|---|
| d1-014 | Managed Agents は Amazon Bedrock でもベータで使える（AWS が運用、クライアントと設定は別）。bedrock-mantle では Message Batches・MCP コネクター・Files API・サーバー側のツールが使えない: https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock 、https://platform.claude.com/docs/en/managed-agents/amazon-bedrock | 解説の「Bedrock では Managed Agents が使えない」は**誤り**（現行は使える）だったので直した。正解の選択肢を「使えないなら Agent SDK などで組み直す」から「機能ごとに確かめ、使えない部分の組み方を見直す」に変えた（使えないのは Batches 側） | なし | なし |
| d2-005 | サーバー側のフォールバックは安全の分類器による拒否だけが対象で、レート制限・過負荷・サーバーエラーはそのまま返る: https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback | 誤答の解説にこの根拠を足した | なし | なし |
| d2-006 | Haiku 5.5 にはサーバー側のフォールバックもフォールバックの返金も無く、SDK のミドルウェアか手動の再試行を使う: 同上 | 「一覧を指定する形は Haiku 5.5 では 400 になる」は公式に記載が無いので削り、「解決にならない（返り方は公式に記載なし）」にした | なし | Haiku 5.5 に `fallbacks` を付けたときの返り方（無視か 400 か） |
| d2-014 | 認証情報は URL で照合（スキーム・ホストの大小、既定のポート、末尾のスラッシュは正規化、パス違いは不一致）、一致しなければ認証なしで接続: https://platform.claude.com/docs/en/managed-agents/mcp-connector ／ `mcp_server_url` は変えられないキーで、変えるにはアーカイブして作り直す: https://platform.claude.com/docs/en/managed-agents/vaults | 正解の選択肢を「`mcp_server_url` を直す」から「新しい URL で登録し直し、前の認証情報をアーカイブする」に変えた（キーは変更できないため）。`src` の関係の薄い multiagent-orchestration を外した | なし | なし |
| d2-016 | 2026-07-28 版でストリームの再開（Last-Event-ID）が廃止、切れた要求は新しい要求として出し直す: https://modelcontextprotocol.io/specification/2026-07-28/changelog | 冪等キーの設計は一般知識と明記 | なし | — |
| d2-030 | バッチの結果は作成から 29 日でダウンロードできなくなる: https://platform.claude.com/docs/en/build-with-claude/batch-processing | 「保存期間を指定する設定は無い」と断定していた解説を「延ばす設定は公式に書かれていない」に弱めた | なし | 保存期間を延ばす設定が本当に無いか（公式に記載なし。正解はこれに依らない） |
| d2-038 | 公式の根拠なし | 取り込みの監視は一般知識と明記 | なし | — |
| d3-004 | `reasoning_extraction` は推論を本文に書き出させる依頼で起き、adaptive thinking を勧める。推論の要約は `display: "summarized"`: https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback ／ thinking はスパンで reasoning として残るが Managed Agents のスパンには中身が無い: https://platform.claude.com/docs/en/api/opentelemetry/spans | 解説に `display: summarized` と、Managed Agents のスパンには残らない注記を足した | なし | なし |
| d3-008・012・013 | 公式の根拠なし（SRE・分析の考え方） | 一般知識と明記 | なし | — |
| d4-017・020 | 公式の根拠なし（トリアージ・ポストモーテム） | 一般知識と明記 | なし | — |

## 本文を変えずに reviewed にした主な確認（抜粋）

- Managed Agents: 全エージェントがサンドボックスとファイルシステムを共有／子スレッドは同時に 25 まで（idle もアーカイブまで数える）／リストしたエージェントの版は親の作成・更新時に固定／委任は1段だけ／アドバイザーは既定で無効・相談はアドバイザーのモデルの料金／`budget` は作成時だけ（後から付けると 400）・上限で各スレッドが一時停止／`tools`・`mcp_servers` の更新は配列ごとの置き換えで idle のときだけ／待機のイベントが呼び出しのイベントより先に届き、先に答えると 400 になりうる／`search_result` はツールの結果としてだけ受け付ける
- Agent SDK: `continue` は今のディレクトリの最新のセッション、利用者ごとなら `resume`／`error_max_turns` などは上限を上げて `resume`／fork は履歴だけ分けファイルは分けない／チェックポイントは Write・Edit・NotebookEdit だけ（`sed -i` は対象外）、ストリームの後は空のプロンプトで resume して `rewind_files()`／console エクスポーターは使わない、`CLAUDE_CODE_OTEL_DIAG_STDERR=1`／トレースには `CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1`
- API: 支出の上限は `retry-after` の無い 429・`enforced_spend_limit_reached`、自分で設定した上限は 400 `invalid_request_error`／ramp limit は `ramp_limit_exceeded`・`retry-after` あり・Batches は対象外／OTPM は実際の生成量で数え `max_tokens` は関係しない／キャッシュの読み取りは ITPM に数えない／ワークスペースの上限の合計が組織を超えても組織の上限が優先／Priority Tier は新規に購入できない／Bedrock の既定のクォータ（入力毎分 200 万、承認なしで 500 万まで）／message threads は約 5 分で期限切れ・アプリが正本を持つ／Citations と構造化出力の併用は 400／`model_context_window_exceeded` は切れた応答として扱う／拒否の `explanation` はパースしない、`category: null` は正常な値／`fallbacks` はツールの実行の中の呼び出しに引き継がれない、sticky routing は約 1 時間
- 観測: `user.id` にメールを含むと API が捨てる／スパンの配信は at least once で trace ID と span ID で重複を除く／Full content は既定で 1 スパン 0.75 MB、超えると `anthropic.content.truncated`、system プロンプトと古いメッセージから削る／スレッドは `gen_ai.conversation.id`、セッションは `anthropic.session.id` でまとめる／`claude_code.token.usage` の `input` はキャッシュを含まない／`api_error` は再試行をあきらめた後に1回、回復か停止かは `session.id` と後の `api_request` で見分ける／`subagent_completed` の `total_tokens` は最後の1回の依頼だけ／`OTEL_LOG_TOOL_DETAILS=1` でカウンターの名前の伏せ字が外れる（v2.1.273 以降）／`previous_message_not_found` は変化の証拠ではない、`messages_changed` は履歴を追記だけにする
- MCP 2026-07-28: セッションと `initialize` の廃止、サーバーが発行するハンドル、ストリームの再開の廃止、`Mcp-Method`・`Mcp-Name` ヘッダーの必須化、`server/discover`

## 確かめた結果

- `python3 -I question-bank/merge.py` → ccdv-p.json 200問
- `python3 -I references/question_bank_check.py question-bank/ccdv-p.json --list` → 判定: OK、形・アンカー・重複の指摘 0 件（択一で正解が最長 19%）
