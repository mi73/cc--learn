# CCDV-P（ccdv-p.json）の REVIEW.md の見直し結果

確かめた日: 2026-12-04。対象は `REVIEW.md` の「## CCDV-P（ccdv-p.json）」の行。直したのは `_parts/ccdv-p/d<N>.json` だけで、直した問題はすべて `checked: "2026-12-04"`・`status: "reviewed"` にし、確かめた公式の URL を `src` に足した。

**正解の添字（`a`）は、どの問題も変えていない。**

注: REVIEW.md の番号と今の id がずれている行がある。「d1-011」の ZDR の問題は今の `ccdv-p-d1-012`（d1-011 はシャドーで切り替える問題で、ZDR とは関係ない）。同じ論点の `ccdv-p-d2-036`（別名）もあわせて直した。

| 行 | 確かめたこと（URL） | 変えたこと | 正解の添字の変更 | まだ確かめられていないこと |
|---|---|---|---|---|
| d1-011（今の d1-012） | Managed Agents は ZDR の対象外（セルフホストを除く）、message threads はメモリ上に持ち最後に使ってから1時間以内に消す: https://platform.claude.com/docs/en/manage-claude/api-and-data-retention ／ Agent SDK の記録は既定でローカルのディスク、SessionStore で自社のストレージへ: https://code.claude.com/docs/en/agent-sdk/session-storage | 問題文の要件を「ZDR の契約」から「記録を自社のストレージにだけ置く社内の規程」に変え、正解が Agent SDK の ZDR の扱いに依らないようにした。解説に「Agent SDK の構成が ZDR の対象かは公式に明記がない」と書いた | なし | Agent SDK を使う構成が Legacy ZDR の対象になるか（公式に記載なし。Claude Code を API キーで使う場合は対象と明記） |
| d1-003 | サブエージェントのスレッドはアーカイブまで残り追加の指示を送れる、実行（workflow run）のスレッドには送れず実行の終わりまでにアーカイブされる: https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration 、https://platform.claude.com/docs/en/managed-agents/workflow-runs | 解説を公式の書き方に合わせた（追加の指示を送るのはメインのエージェント、アーカイブはサーバーが行う） | なし | なし |
| d1-019 | 共有の参考資料は read_only、各セッションの read_write のストアと分ける／変更ごとに不変の memory version、redact で消し込み、復元の専用のエンドポイントはなく版の内容を書き戻す、版は 30日保持: https://platform.claude.com/docs/en/managed-agents/memory | 解説の「復元」を「前の版の内容を書き戻す」に直し、30日の保持を足した | なし | なし |
| d2-019 | 4.6 以降のモデル ID は日付が無くても固定のスナップショットで別名ではない、4.5 以前の別名は最新の日付付きスナップショットを指す: https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions | 正解の選択肢の「日付付きの版で固定」を「別名でなく固定のモデル ID で指定」に変えた（4.6 以降は日付の無い ID が固定のため）。問題文の別名を「4.6 より前の世代のモデルの別名」と明示 | なし | 段階的に広げる出し方（機能フラグ・ゲートウェイ）は一般知識と明記済み |
| （関連）d2-036 | 同上 ＋ 退役後のリクエストは失敗する: https://platform.claude.com/docs/en/about-claude/model-deprecations | 誤答の解説の「日付の無い別名にすると版が変わる」を、別名は同じマイナー版の最新スナップショットを指すだけで後継へは切り替わらない、4.6 以降の ID は固定、に直した | なし | なし |
| d2-007 | グローバルは全リージョンに振り分け、リージョンのエンドポイントはデータの所在のためで 10% 割増、EU の推論プロファイルあり、bedrock-mantle に Message Batches と `fallbacks` は無い: https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock | 解説で、グローバルでは地域が固定されない理由と EU の推論プロファイルを公式の書き方で書いた | なし | なし |
| d3（d3-005） | MCP コネクタでは API が `tools/call` の `params._meta` に `traceparent` を入れる: https://platform.claude.com/docs/en/manage-claude/opentelemetry/api | 「HTTP ヘッダーには付かない」と断定していた解説を、「公式が書いている渡し方は `params._meta` で、ヘッダーに付くとは書かれていない」に変えた | なし | MCP コネクタが HTTP ヘッダーにも `traceparent` を付けるか（公式に記載なし） |
| d3（d3-010） | 漏れたキーは Usage and Cost Analytics API を `api_key_id` で集計、スパンのない依頼も数える、通常4時間以内に反映、スパンはベストエフォート: https://platform.claude.com/docs/en/manage-claude/opentelemetry ／ API のスパンは既定で別のトレース、sampled が off なら出ない: https://platform.claude.com/docs/en/manage-claude/opentelemetry/api | 解説で「API 側のスパンが出ることはあっても属性が付かず内訳に入らない」と書き、スパンが出ないと断定しないようにした | なし | 第三者が漏れたキーで送った依頼の API スパンが、組織の送信先に必ず出るか |
| d4-007 | 月の支出の上限に達すると 429 `rate_limit_error`・`retry-after` なし・`error_code: enforced_spend_limit_reached`、再試行は SDK の自動の再試行も含めて失敗: https://platform.claude.com/docs/en/api/rate-limits 、https://platform.claude.com/docs/en/api/errors ／ バッチは最大 24 時間: https://platform.claude.com/docs/en/build-with-claude/batch-processing | Batches の誤答の解説を「公式に別枠とする記載がなく同じ上限で止まると考えられる（返り方は未確認）、しかも最大 24 時間かかる」に変え、推論だと分かるようにした | なし | Batches の作成や処理が支出の上限でどう止まるか（公式に記載なし） |
| d4-008 | 公式の根拠なし（一般知識） | 解説の注記を「一般知識: 一般的なインシデント管理の考え方」と明記。正解は数値に依らない | なし | — |
| d5（d5-004） | `cited_text` を返す、引用は渡した文書への有効な位置を必ず指す: https://platform.claude.com/docs/en/build-with-claude/citations | 解説に「位置を返し、渡した文書を必ず指す」を足した | なし | なし |
| d5（d5-010） | 全トークン 50% 引き、多くは1時間以内、24時間で期限切れ、大規模な評価が使いどころ: https://platform.claude.com/docs/en/build-with-claude/batch-processing | 「遅くとも 24 時間以内に終わる」を「24 時間を過ぎると期限切れ」に直した | なし | なし |
| d6-003 | キャッシュとバッチの割引は重なる、バッチの中のキャッシュはベストエフォート、共通の文脈には1時間のキャッシュを検討: https://platform.claude.com/docs/en/build-with-claude/batch-processing ／ fast mode は Batch API と併用不可・割増料金: https://platform.claude.com/docs/en/build-with-claude/fast-mode | 24 時間の書き方とベストエフォートの注記を直した | なし | なし |
| d6-009 | `max_tokens: 0` の事前のウォームアップ、書き込み料金、thinking・effort をそろえる、5分と1時間でレイテンシは同じ: https://platform.claude.com/docs/en/build-with-claude/prompt-caching ／ バッチの中では `max_tokens: 0` 不可: https://platform.claude.com/docs/en/build-with-claude/batch-processing ／ fast mode は TTFT でなく OTPS: https://platform.claude.com/docs/en/build-with-claude/fast-mode | fast mode の説明を「TTFT は変わらない」から「OTPS を上げるもので TTFT の改善は主眼でない」に直した | なし | なし |
| d7-008 | 想定外の一歩は届く範囲を設定で限る、鍵の権限は発行元で絞る: https://platform.claude.com/docs/en/managed-agents/secure-deployment-risks 、https://platform.claude.com/docs/en/managed-agents/secure-deployment ／ マウントの GitHub トークンは最小権限の fine-grained トークン: https://platform.claude.com/docs/en/managed-agents/github | 解説に公式の fine-grained トークンの記載を足し、ワークフローの権限・ブランチの保護は一般知識と明記 | なし | GitHub 側の権限・ブランチの保護の細部（一般知識） |
| d7-010 | `subject_prefix` の完全一致・前方一致、全条件が通った JWT だけ受理: https://platform.claude.com/docs/en/manage-claude/workload-identity-federation ／ GitHub Actions の `sub` の形、1つのリポジトリと保護されたブランチに絞る勧め: https://platform.claude.com/docs/en/manage-claude/wif-providers/github-actions | 解説に公式の GitHub Actions のページの `sub` の形と勧めを足した（JWT のクレームは公式で確認できた） | なし | なし |
| d7-012 | vault の資格情報のアーカイブは実行中のセッションから秘密を消すが、取得済みのトークンは残りセッションも動く、`user.interrupt`、発行元でローテーション、budget は上限までの行動を制限しない: https://platform.claude.com/docs/en/managed-agents/secure-deployment | 取得済みのトークンの失効は CRM ごとに違う一般知識と明記、budget の説明を公式の書き方に直した | なし | 架空の CRM でのトークンの失効の仕方（一般知識） |
| d8（d8-003） | レート制限は組織の単位、急な増加にはランプの制限: https://platform.claude.com/docs/en/api/rate-limits ／ `claude_code.api_error` は内部の再試行を使い切った後に出る: https://code.claude.com/docs/en/monitoring-usage ／ `bypassPermissions`: https://code.claude.com/docs/en/permissions | 起動の集中と取り合いの因果を「一般知識による推定」と明記、`api_error` の出方を足した | なし | 起動の集中がレート制限の取り合いを生む因果（一般知識） |
| d8（d8-005） | 指摘がなくても誤りがない・安全とは限らない（公式の注意書き）: https://code.claude.com/docs/en/code-review | 公式の注意書きとして書き、高リスクの領域の選び方と抜き取りの設計は一般知識と明記 | なし | 監督の設計そのもの（一般知識） |

## 確かめた結果

- `python3 -I question-bank/merge.py` → ccdv-p.json 200問
- `python3 -I references/question_bank_check.py question-bank/ccdv-p.json --list` → 判定: OK、形・アンカー・重複の指摘 0 件（択一で正解が最長 19%）
