# code で囲まれていない設定名・識別子（確認問題・模擬試験、2026-12-04 に機械的に検出）

`site/` の確認問題（`*quiz*.html`）と模擬試験（`mock-exam.html`）の `const Q` の問題文・選択肢・解説と、CCAR-F の模擬試験の `SCN`（シナリオの文脈）から、`<code>` の外にある snake_case・camelCase・環境変数・`--` のフラグ・スラッシュコマンド・`["..."]`・設定ファイル名を正規表現で拾った一覧。iOS・macOS・eKYC・CLAUDE.md・gVisor・gRPC は除外。問題番号は `const Q` の並び順（1 から）。


**2026-12-04 の対応:** 新試験版（`2026-12`）・CCAR-F・CCDV-P の確認問題と模擬試験は、`const Q` の問題文・選択肢・解説で囲み済み（586 か所。検出の漏れだった `price.ts` などの分も含む）。途中で切れた囲み（`batch.sh.md`、`stop_details.category` などのドットでつながる名前、`--allowedTools`、`claude mcp add --scope user`、`claude --debug`）はまとめて囲み直した。**改定前の版（`site/ccar-p/`・`site/ccdv-f/` の 2026-12 でないもの）は、旧版のページを書き換えない方針のため手を付けていない**。下の表と一覧は対応前の検出結果で、改定前の版の分（CCAR-P 87 か所・CCDV-F 138 か所）が残っている。

| 対象 | 箇所 | 問題数 |
|---|---|---|
| ccao-f 模擬試験 | 0 | 0 / 60 |
| ccao-f 確認問題 | 0 | 0 / 74 |
| ccao-f/2026-12 模擬試験 | 0 | 0 / 60 |
| ccao-f/2026-12 確認問題 | 0 | 0 / 67 |
| ccar-f 模擬試験 | 102 | 36 / 90 |
| ccar-f 確認問題 | 34 | 16 / 63 |
| ccar-p 模擬試験 | 49 | 13 / 63 |
| ccar-p 確認問題 | 38 | 18 / 80 |
| ccar-p/2026-12 模擬試験 | 23 | 8 / 60 |
| ccar-p/2026-12 確認問題 | 65 | 19 / 85 |
| ccdv-f 模擬試験 | 48 | 21 / 53 |
| ccdv-f 確認問題 | 90 | 34 / 87 |
| ccdv-f/2026-12 模擬試験 | 82 | 27 / 60 |
| ccdv-f/2026-12 確認問題 | 70 | 32 / 85 |
| ccdv-p 模擬試験 | 82 | 26 / 60 |
| ccdv-p 確認問題 | 56 | 30 / 88 |
| 合計 | 739 | 280 |

## site/ccar-f/domain1/06-quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 1 | 解説 | `stop_reason` | …ません。続けるか終えるかは stop_reason で決めます。… |
| 2 | 解説 | `tool_result` | …de に届きません。応答と tool_result を履歴に積み上… |
| 2 | 解説 | `tool_use` | …ロンプトに書き足すと、どの tool_use への結果なのか… |
| 3 | 解説 | `stop_reason` | …作業量と結びついていません。stop_reason が "end_… |
| 3 | 解説 | `end_turn` | …top_reason が "end_turn" になったら終… |
| 5 | 解説 | `maxTurns` | …て並列化する利点を失います。maxTurns を小さくしても… |
| 8 | 解説 | `allowedTools` | …ルで生成され、試験ガイドは allowedTools に含めることを… |
| 8 | 解説 | `allowedTools` | …。なお現行の SDK では allowedTools は「許可なしで… |
| 8 | 解説 | `disallowedTools` | …」の意味で、ツールの制限は disallowedTools や Agent… |

## site/ccar-f/domain2/06-quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 3 | 選択肢1 | `billing_lookup` | …トに「『料金』とあれば必ず billing_lookup」のようなキーワ… |
| 4 | 選択肢4 | `isError` | …が止まらないよう、失敗時は isError を付けずに空の… |
| 4 | 解説 | `errorCategory` | …ness は、エラーの種類（errorCategory）のうちビジネス… |
| 8 | 選択肢4 | `extract_metadata` | …ロンプトで「できれば最初に extract_metadata を呼んでくださ… |
| 8 | 解説 | `extract_metadata` | …い設定なので、最初の1手の extract_metadata も呼べません。… |

## site/ccar-f/domain3/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 2 | 問題文 | `money-handling.md` | …rds/</code> に money-handling.md、api-err… |
| 2 | 問題文 | `api-errors.md` | …y-handling.md、api-errors.md、ui-comp… |
| 2 | 問題文 | `ui-components.md` | …api-errors.md、ui-components.md の3ファイルあ… |
| 2 | 選択肢2 | `money-handling.md` | ….md</code> から money-handling.md と api-e… |
| 2 | 選択肢2 | `api-errors.md` | …handling.md と api-errors.md だけを <co… |
| 2 | 選択肢4 | `money-handling.md` | …E.md</code> に money-handling.md と api-e… |
| 2 | 選択肢4 | `api-errors.md` | …handling.md と api-errors.md の内容を書き写… |
| 4 | 解説 | `/memory` | …/memory で読み込まれて… |
| 5 | 解説 | `/clear` | …回のコンテキストを使います。/clear は分析結果まで… |
| 11 | 解説 | `structured_output` | …指摘が JSON の結果の structured_output フィールドに入… |

## site/ccar-f/domain4/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 7 | 選択肢3 | `tool_choice` | …tool_choice を auto … |
| 7 | 解説 | `calculated_total` | …せん。明細から計算した合計（calculated_total）と文書に書かれ… |
| 7 | 解説 | `stated_total` | …al）と文書に書かれた合計（stated_total）を比べる検証と… |
| 7 | 解説 | `conflict_detected` | …手に選ばず矛盾を示すフラグ（conflict_detected）を立てて人に回… |
| 10 | 選択肢2 | `custom_id` | …custom_id で失敗した文書… |
| 10 | 解説 | `custom_id` | …では送る側が各リクエストに custom_id を付け、結果も… |
| 10 | 解説 | `custom_id` | …照合します。失敗した文書は custom_id で特定し、原因… |

## site/ccar-f/domain5/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 4 | 選択肢3 | `max_tokens` | …max_tokens を増やし、具体… |
| 4 | 解説 | `max_tokens` | …ルを貼ると劣化はさらに進み、max_tokens は出力の長さの… |
| 6 | 選択肢2 | `escalate_to_human` | …先に調査を試みず、すぐに escalate_to_human を呼ぶ。… |

## site/ccar-f/mock-exam.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 1 | 選択肢1 | `stop_reason` | …stop_reason を見て、"to… |
| 1 | 選択肢1 | `tool_use` | …p_reason を見て、"tool_use" なら結果を返… |
| 1 | 選択肢1 | `end_turn` | …" なら結果を返して続け、"end_turn" で終える。… |
| 1 | 選択肢4 | `tool_use` | …t ブロックを含む応答では tool_use を無視し、次の… |
| 1 | 解説 | `stop_reason` | …続けるか終えるかは stop_reason で決めます。t… |
| 1 | 解説 | `tool_use` | …_reason で決めます。tool_use の応答にも説明… |
| 2 | 選択肢3 | `change_booking` | …3つの用件を1回の change_booking の呼び出しにま… |
| 2 | 解説 | `change_booking` | …標に反します。3件を1回の change_booking に詰め込むと、… |
| 3 | 選択肢1 | `issue_refund` | …issue_refund の PostT… |
| 3 | 選択肢3 | `issue_refund` | …issue_refund をエージェント… |
| 3 | 選択肢4 | `handoff_to_staff` | …上限額を書き、超える場合は handoff_to_staff を使う例を3つ… |
| 4 | 問題文 | `session_id` | …てきました。アプリは前日の session_id を保存していま… |
| 4 | 選択肢1 | `session_id` | …保存した session_id で resum… |
| 4 | 選択肢2 | `fork_session` | …fork_session で前日のセッシ… |
| 4 | 選択肢4 | `continue_conversation` | …continue_conversation で直近のセッシ… |
| 4 | 解説 | `session_id` | …ま引き継がれます。保存した session_id で resum… |
| 4 | 解説 | `continue_conversation` | … で resume しても、continue_conversation で直近のセッシ… |
| 5 | 選択肢2 | `change_booking` | …2つを change_booking にまとめ、dr… |
| 5 | 選択肢2 | `dry_run` | …_booking にまとめ、dry_run の引数が tr… |
| 5 | 選択肢3 | `check_change_fee` | …check_change_fee を get_c… |
| 5 | 選択肢3 | `get_change_fee_without_modifying_booking` | …_change_fee を get_change_fee_without_modifying_booking という説明的な… |
| 5 | 選択肢4 | `change_booking` | …に「手数料を聞かれたときは change_booking を使わない」と… |
| 6 | 選択肢1 | `isError` | …isError を true … |
| 6 | 解説 | `isError` | …は区別して返します。失敗は isError で示し、一時的… |
| 7 | 選択肢3 | `tool_choice` | …tool_choice で毎ターン使う… |
| 7 | 解説 | `tool_choice` | …と書くのは仕組みとして弱く、tool_choice で毎ターン固定… |
| 7 | 解説 | `disallowed_tools` | …を外すのは tools や disallowed_tools で、allow… |
| 7 | 解説 | `allowed_tools` | …lowed_tools で、allowed_tools は「確認なしで… |
| 17 | 選択肢4 | `/format` | …/format というスキルを… |
| 19 | 選択肢1 | `--fork-session` | …分析を終えたセッションを --fork-session で分岐し、案ご… |
| 19 | 選択肢2 | `/compact` | …ッションで1つ目の案を試し、/compact で要約してから… |
| 19 | 選択肢4 | `--continue` | …--continue で同じセッショ… |
| 19 | 解説 | `--continue` | …分析の手間が二重になります。--continue は同じセッショ… |
| 20 | 選択肢1 | `TICKET_TOKEN` | …バーを書き、トークンは ${TICKET_TOKEN} の形で各自の… |
| 20 | 選択肢2 | `--scope user` | …laude mcp add --scope user で、自分の ~… |
| 22 | 選択肢1 | `/memory` | ….md に移してコミットし、/memory で読み込まれて… |
| 22 | 解説 | `/memory` | …いて Git で共有します。/memory は、いま読み込… |
| 28 | 問題文 | `/compact` | …式は変えない」という制約が、/compact の後で守られな… |
| 28 | 問題文 | `/compact` | …でも守らせる必要があります。/compact の後も、今後の… |
| 28 | 選択肢2 | `/compact` | …/compact を使うのをやめ… |
| 28 | 解説 | `/compact` | …ァイルを扱うまで戻りません。/compact をやめても、上… |
| 30 | 選択肢4 | `--continue` | …ファイルには何も書き出さず --continue だけで続ける。… |
| 30 | 選択肢5 | `/compact` | …集め、途中で終わらないよう /compact を禁止する。… |
| 30 | 解説 | `--continue` | …とは調べ直しても戻りません。--continue（同じディレクト… |
| 30 | 解説 | `/compact` | …。1つの大きなセッションで /compact を禁止すると、… |
| 31 | 選択肢2 | `stop_reason` | …stop_reason で終わりを判断… |
| 31 | 解説 | `stop_reason` | …ループを続けるか終えるかは stop_reason で決め、反復の… |
| 35 | 選択肢2 | `search_web` | …search_web を外し、すべて… |
| 35 | 選択肢3 | `query_stats` | …query_stats の名前を se… |
| 35 | 選択肢3 | `search_stats` | …ry_stats の名前を search_stats に変え、「検索… |
| 35 | 選択肢4 | `search_web` | …search_web の説明に「なる… |
| 35 | 解説 | `search_web` | …だけ変えても原因は残ります。search_web の説明に「なる… |
| 36 | 選択肢3 | `isError` | …失敗しても isError は false… |
| 36 | 解説 | `isError` | …該当なし」と区別できません。isError を false… |
| 37 | 選択肢4 | `tool_choice` | …執筆のサブエージェントの tool_choice を none … |
| 41 | 選択肢1 | `market_size` | …market_size は必須の数値の… |
| 41 | 選択肢2 | `market_size` | …market_size を null … |
| 41 | 選択肢3 | `market_size` | …market_size を文字列型に変… |
| 41 | 選択肢4 | `market_size` | …market_size をスキーマから… |
| 42 | 選択肢1 | `custom_id` | …類のつけ直しをバッチに移し、custom_id で照合する。… |
| 42 | 解説 | `custom_id` | …で、リクエストごとに付ける custom_id（結果と元のリク… |
| 49 | 問題文 | `session_id` | …ンジニアごと・テーマごとに session_id を保存し、翌日… |
| 49 | 選択肢1 | `session_id` | …session_id で再開し、変わ… |
| 49 | 選択肢4 | `fork_session` | …fork_session で分岐すると最… |
| 50 | 選択肢2 | `list_tables` | …list_tables の件数の上限を… |
| 51 | 選択肢1 | `calcPremium` | …Grep で "calcPremium(" を探し、見… |
| 55 | 選択肢1 | `.sh` | …src/batch/**/*.sh" に直し、サブ… |
| 55 | 選択肢3 | `batch.md` | …aily/ にも同じ内容の batch.md を置き、ディレ… |
| 55 | 選択肢4 | `batch.sh` | …ルールのファイル名を batch.sh.md に変え、… |
| 59 | 選択肢3 | `/clear` | …調査の途中で何度も /clear し、毎回ゼロか… |
| 59 | 解説 | `/clear` | …る今の状態を続けることです。/clear で消すと、それ… |
| 64 | 問題文 | `session_id` | …ジョブは、最初のレビューの session_id を保存し、新し… |
| 64 | 選択肢3 | `--continue` | …毎回 --continue で一番最近のセ… |
| 64 | 解説 | `--continue` | …イルを伝えて読み直させます。--continue はそのディレク… |
| 65 | 解説 | `--tools` | …e では、ツールを外すのは --tools・--disal… |
| 65 | 解説 | `--disallowed` | …を外すのは --tools・--disallowedTools・de… |
| 65 | 解説 | `--allowed` | …ols・deny ルールで、--allowedTools は確… |
| 66 | 問題文 | `SCANNER_TOKEN` | …述がなく、CI のログには SCANNER_TOKEN 未設定の警告が… |
| 66 | 選択肢1 | `SCANNER_TOKEN` | …ポジトリのシークレットから SCANNER_TOKEN を環境変数とし… |
| 66 | 選択肢2 | `SCANNER_TOKEN` | ….mcp.json の ${SCANNER_TOKEN} の部分を実際… |
| 68 | 選択肢1 | `--json-schema` | …--json-schema 付きの JSO… |
| 68 | 選択肢1 | `structured_output` | …付きの JSON 出力にし、structured_output から投稿する。… |
| 68 | 選択肢3 | `--output-format text` | …--output-format text のまま、最後に… |
| 68 | 解説 | `--json-schema` | …--json-schema を付けると、ス… |
| 68 | 解説 | `structured_output` | …ると、スキーマに合う出力が structured_output に入り、後の処… |
| 68 | 解説 | `structured_output` | …めます。断った場合などには structured_output がないこともあ… |
| 74 | 選択肢4 | `--max-turns` | …--max-turns を小さくして、… |
| 77 | 選択肢1 | `register_invoice` | …合格を返した抽出結果にしか register_invoice を実行させない… |
| 77 | 選択肢4 | `register_invoice` | …register_invoice の説明に検証の… |
| 78 | 解説 | `updatedToolOutput` | …DK では結果の置き換えに updatedToolOutput を使います。プ… |
| 80 | 選択肢3 | `process_document` | …process_document の説明を短くし… |
| 81 | 選択肢3 | `isError` | …エラーのときも isError は付けず、空の… |
| 82 | 選択肢4 | `.md` | …ルールのファイルの拡張子が .md であるため。拡… |
| 82 | 選択肢4 | `.yaml` | …md であるため。拡張子を .yaml に変えて読み込… |
| 82 | 解説 | `--debug` | …扱われ、常に読み込まれます。--debug で paths… |
| 82 | 解説 | `--debug` | …s は認識されているはずで、--debug の所見と合いま… |
| 82 | 解説 | `.md` | …ません。ルールのファイルは .md が前提なので、… |
| 82 | 解説 | `.yaml` | …d が前提なので、拡張子を .yaml に変えても直り… |
| 84 | 選択肢1 | `--max-turns` | …--max-turns や --max… |
| 84 | 選択肢1 | `--max-budget-usd` | …--max-turns や --max-budget-usd で止めどころを… |
| 87 | 選択肢2 | `custom_id` | …失敗した分は custom_id で特定し、その… |
| 87 | 解説 | `custom_id` | …で、リクエストごとに付ける custom_id（結果と元のリク… |

## site/ccar-p/2026-12/domain1/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 14 | 選択肢1 | `allowed_inference_geos` | …allowed_inference_geos を us に限… |
| 14 | 選択肢1 | `inference_geo` | … を us に限り、既定の inference_geo も us にす… |
| 14 | 解説 | `inference_geo` | …hropic API では inference_geo で推論の場所を… |

## site/ccar-p/2026-12/domain2/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 4 | 問題文 | `search_docs` | …どんな質問でも、必ず最初に search_docs ツールを使うこ… |
| 4 | 選択肢1 | `search_docs` | …仕様の質問では、答える前に search_docs で手順書を確か… |
| 4 | 選択肢3 | `search_docs` | …での無駄な検索をなくすため、search_docs ツールを外して… |
| 5 | 選択肢1 | `output_config` | …構造化出力（output_config.format … |
| 5 | 解説 | `reasoning_extraction` | …取り出させる依頼とみなされ、reasoning_extraction の拒否の原因に… |
| 6 | 問題文 | `step_by_step_reasoning` | …は JSON 出力の中に "step_by_step_reasoning" という項目を… |
| 6 | 解説 | `reasoning_extraction` | …をフィールドに書かせるのは reasoning_extraction の拒否の原因に… |
| 9 | 問題文 | `cache_creation_input_tokens` | …ます。usage では毎回 cache_creation_input_tokens が大きく、ca… |
| 9 | 問題文 | `cache_read_input_tokens` | …t_tokens が大きく、cache_read_input_tokens は 0 です。… |
| 11 | 選択肢3 | `/memories` | …で、読んだファイルの全文を /memories に保存し、必要… |

## site/ccar-p/2026-12/domain3/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 2 | 問題文 | `list_all_items` | …、倉庫の在庫を調べるために list_all_items ツール（全 1… |
| 2 | 選択肢2 | `list_all_items` | …list_all_items の結果をプロン… |
| 2 | 選択肢4 | `list_all_items` | …list_all_items をサブエージェ… |
| 12 | 選択肢3 | `defer_loading` | …140 個すべてに defer_loading を付けて To… |
| 12 | 解説 | `defer_loading` | …ッシュしても量は減りません。defer_loading: true を… |
| 14 | 問題文 | `error_code` | …de API から 429（error_code は ramp_… |
| 14 | 問題文 | `ramp_limit_exceeded` | …（error_code は ramp_limit_exceeded）が多発しました… |

## site/ccar-p/2026-12/domain4/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 11 | 解説 | `tools_changed` | …tools_changed は、ツールの追… |
| 11 | 解説 | `input_schema` | …ルの追加・削除・並べ替えや、input_schema の JSON … |

## site/ccar-p/2026-12/domain5/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 3 | 選択肢3 | `tool_result` | …から取得したか）を明示して tool_result で渡す。… |
| 3 | 解説 | `tool_result` | …式の設計の1つです。内容は tool_result に入れ、出どこ… |
| 5 | 選択肢1 | `read_only` | …ケットを読むセッションには read_only で付け、記憶の… |
| 5 | 解説 | `read_only` | …公式は、書く必要がなければ read_only で付けるよう勧… |
| 7 | 選択肢4 | `max_tokens` | …各リクエストに小さな max_tokens を設定して1回… |
| 7 | 解説 | `max_tokens` | …やすと負荷が増え、モデルや max_tokens の変更は枠の共… |

## site/ccar-p/2026-12/domain7/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 1 | 選択肢2 | `extraKnownMarketplaces` | …ed settings の extraKnownMarketplaces と enabl… |
| 1 | 選択肢2 | `enabledPlugins` | …arketplaces と enabledPlugins で全端末に配る… |
| 2 | 選択肢2 | `strictKnownMarketplaces` | …ed settings の strictKnownMarketplaces で社内と公式の… |
| 2 | 選択肢2 | `--plugin-dir` | …イスの出どころだけを許可し、--plugin-dir などの持ち込み… |
| 2 | 選択肢2 | `disableSideloadFlags` | …-dir などの持ち込みは disableSideloadFlags で拒否する。… |
| 2 | 選択肢4 | `strictKnownMarketplaces` | …ed settings の strictKnownMarketplaces で社内と公式の… |
| 2 | 解説 | `strictKnownMarketplaces` | …strictKnownMarketplaces は manag… |
| 2 | 解説 | `--plugin-dir` | …します。ただし許可リストは --plugin-dir を対象にしない… |
| 2 | 解説 | `disableSideloadFlags` | …dir を対象にしないので、disableSideloadFlags で持ち込みも止… |
| 3 | 選択肢2 | `allowManagedHooksOnly` | …tings で強制有効にし、allowManagedHooksOnly で manag… |
| 3 | 解説 | `allowManagedHooksOnly` | …allowManagedHooksOnly を true … |
| 4 | 選択肢1 | `--permission-mode auto` | …claude -p に --permission-mode auto を付け、危険な… |
| 4 | 選択肢2 | `--permission-mode` | …claude -p に --permission-mode dontAsk… |
| 4 | 選択肢2 | `dontAsk` | …rmission-mode dontAsk と --all… |
| 4 | 選択肢2 | `--allowed` | …ode dontAsk と --allowedTools を指… |
| 4 | 選択肢2 | `--max-turns` | …wedTools を指定し、--max-turns で上限を付ける… |
| 4 | 選択肢3 | `--dangerously-skip-permissions` | …claude -p に --dangerously-skip-permissions を付けて確認を… |
| 4 | 解説 | `dontAsk` | …dontAsk は、事前に許可… |
| 4 | 解説 | `--dangerously-skip-permissions` | …動かさない」を満たしません。--dangerously-skip-permissions は bypas… |
| 4 | 解説 | `bypassPermissions` | …permissions は bypassPermissions と同じで、コン… |
| 5 | 選択肢2 | `--bare` | …--bare を付けてフック… |
| 5 | 選択肢2 | `--allowed` | …を止め、必要なツールだけを --allowedTools で許… |
| 5 | 解説 | `--bare` | …--bare なしの -p … |
| 5 | 解説 | `--bare` | …確認のダイアログは出ない）。--bare はそれらの自動… |
| 6 | 問題文 | `canUseTool` | …で、Bash の呼び出しを canUseTool の<span … |
| 6 | 問題文 | `allowedTools` | …するつもりでした。ところが allowedTools に "Bash… |
| 6 | 選択肢1 | `canUseTool` | …canUseTool は MCP の… |
| 6 | 選択肢2 | `allowedTools` | …allowedTools に入れたツール… |
| 6 | 選択肢2 | `canUseTool` | … ルールの段階で承認されて canUseTool に届かない。検… |
| 6 | 選択肢2 | `allowedTools` | … に届かない。検査するなら allowedTools から外すか、フ… |
| 6 | 選択肢3 | `canUseTool` | …canUseTool のコールバック… |
| 6 | 選択肢4 | `permissionMode` | …permissionMode が defau… |
| 6 | 選択肢4 | `canUseTool` | …ったため確認の段階が省かれ、canUseTool を呼ぶには p… |
| 6 | 選択肢4 | `permissionMode` | …UseTool を呼ぶには permissionMode を明示的に指定… |
| 6 | 解説 | `canUseTool` | …ールで承認された呼び出しは canUseTool に届きません。… |
| 6 | 解説 | `allowedTools` | …seTool に届きません。allowedTools は「事前承認」… |
| 6 | 解説 | `canUseTool` | …ルの検査は素通りになります。canUseTool 自体は Bas… |

## site/ccar-p/2026-12/mock-exam.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 15 | 問題文 | `reasoning_extraction` | …</code>（カテゴリは reasoning_extraction）で返るようにな… |
| 15 | 選択肢4 | `max_tokens` | …max_tokens を2倍にして推… |
| 15 | 解説 | `reasoning_extraction` | …フィールドに書かせる指示は reasoning_extraction の拒否の原因に… |
| 32 | 問題文 | `overloaded_error` | …す。夕方のピークに 529 overloaded_error が数分ずつ集中… |
| 32 | 選択肢1 | `inference_geo` | …529 のときは inference_geo を globa… |
| 41 | 解説 | `tools_changed` | …し直すため伸びます。診断の tools_changed は、tools… |
| 49 | 解説 | `inference_geo` | …。Claude API の inference_geo は us と … |
| 56 | 選択肢1 | `strictKnownMarketplaces` | …ed settings の strictKnownMarketplaces で導入元をそこ… |
| 56 | 選択肢2 | `bypassPermissions` | …のファイルの読み取りを入れ、bypassPermissions も禁止する。… |
| 57 | 選択肢2 | `allowManagedHooksOnly` | … settings に置き、allowManagedHooksOnly で manag… |
| 57 | 解説 | `--settings` | …ings は開発者の設定や --settings より優先され、… |
| 57 | 解説 | `allowManagedHooksOnly` | …ttings より優先され、allowManagedHooksOnly で manag… |
| 58 | 選択肢1 | `acceptEdits` | …権限モードを acceptEdits に変え、ファイ… |
| 58 | 解説 | `--bare` | …ない内容を扱う CI では、--bare でブランチの設… |
| 58 | 解説 | `dontAsk` | …P の自動の読み込みを止め、dontAsk（事前に許可した… |
| 58 | 解説 | `acceptEdits` | …けを認め、秘密を渡しません。acceptEdits は無人の環境で… |
| 59 | 問題文 | `bypassPermissions` | …は「確認する人がいないので bypassPermissions にすればよい」… |
| 59 | 選択肢1 | `bypassPermissions` | …提案どおり bypassPermissions にし、deny… |
| 59 | 選択肢3 | `permission_mode` | …permission_mode を accep… |
| 59 | 選択肢3 | `acceptEdits` | …ission_mode を acceptEdits にし、ファイル… |
| 59 | 選択肢4 | `canUseTool` | …canUseTool のコールバック… |
| 59 | 解説 | `bypassPermissions` | …い条件はフックで確かめます。bypassPermissions は隔離したコン… |
| 59 | 解説 | `acceptEdits` | …y の列挙には抜けが出ます。acceptEdits はファイルの編… |

## site/ccar-p/domain2/05-quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 1 | 選択肢4 | `max_tokens` | …max_tokens を小さくして出… |
| 1 | 解説 | `max_tokens` | …たタスクあたりのコストです。max_tokens はモデルに見え… |
| 4 | 選択肢2 | `tool_result` | …明記し JSON で包んで tool_result で渡し、「ツー… |
| 4 | 解説 | `tool_result` | …の対策です。第三者の内容は tool_result にだけ入れ、出… |
| 5 | 解説 | `reasoning_extraction` | …ドにそのまま出させる依頼は、reasoning_extraction の拒否の原因に… |
| 7 | 選択肢4 | `max_tokens` | …max_tokens を増やして1回… |
| 9 | 解説 | `cache_control` | …ろに移し、ブレークポイント（cache_control を付けて、どこ… |

## site/ccar-p/domain3/06-quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 1 | 選択肢2 | `defer_loading` | …defer_loading と Tool … |
| 1 | 解説 | `defer_loading` | …ちるとしています。ツールに defer_loading を付けると定義… |
| 1 | 解説 | `github_list_prs` | …けを読み込みます。名前空間（github_list_prs のようにサービ… |
| 2 | 解説 | `tool_use` | …ool calling は、tool_use と tool_… |
| 2 | 解説 | `tool_result` | … は、tool_use と tool_result の往復を、コー… |
| 2 | 解説 | `tool_result` | …ール定義の料金を下げますが、tool_result の往復は減りま… |
| 8 | 選択肢3 | `defer_loading` | …305 個を一律に defer_loading にして Too… |

## site/ccar-p/domain4/05-quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 7 | 選択肢2 | `stop_reason` | …stop_reason が max_t… |
| 7 | 選択肢2 | `max_tokens` | …stop_reason が max_tokens でないか（思考… |
| 7 | 選択肢2 | `max_tokens` | …kens でないか（思考も max_tokens に含まれる）と… |
| 7 | 解説 | `stop_reason` | …かしいときに最初に見るのは stop_reason です。出力トー… |
| 7 | 解説 | `max_tokens` | …示します。思考のトークンは max_tokens の内数なので、… |
| 7 | 解説 | `max_tokens` | …る分が減り、途中で切れます。max_tokens を上げる、ef… |
| 9 | 選択肢4 | `stop_reason` | …いる可能性があるので、まず stop_reason を確認し、ma… |
| 9 | 選択肢4 | `max_tokens` | …p_reason を確認し、max_tokens を引き上げる。… |

## site/ccar-p/domain5/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 4 | 解説 | `always_ask` | …always_ask は人の承認まで… |
| 4 | 解説 | `always_allow` | …拒否・承認待ちを決める設定、always_allow は確認なしで実… |
| 4 | 解説 | `always_ask` | …P ツールセットの既定値は always_ask で、公式はこれ… |
| 4 | 解説 | `always_ask` | …うすすめています。既定値を always_ask にしておけば、… |
| 4 | 解説 | `always_allow` | …認待ちになります。既定値を always_allow にすると、新し… |
| 6 | 解説 | `always_ask` | …明記し、人の確認が必要なら always_ask を使うよう分け… |
| 6 | 解説 | `always_allow` | …の承認の代わりになりません。always_allow と翌営業日の確… |
| 7 | 解説 | `max_tokens` | …かえって隠れやすくなります。max_tokens は出力の上限で… |
| 9 | 解説 | `inference_geo` | …2026年11月時点で inference_geo の値は us … |

## site/ccar-p/domain7/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 3 | 解説 | `availableModels` | …ed settings の availableModels と maxEf… |
| 3 | 解説 | `maxEffortLevel` | …lableModels と maxEffortLevel を使います。C… |
| 4 | 解説 | `/status` | …公式は、/status の Statu… |
| 6 | 解説 | `/install-github-app` | …aude と書くと動きます。/install-github-app で GitHu… |
| 8 | 解説 | `/doctor` | …ブルシューティングは、まず /doctor で設定を点検し… |
| 8 | 解説 | `/mcp` | …octor で設定を点検し、/mcp で MCP サ… |
| 8 | 解説 | `/debug` | …ています。実行中の不具合は /debug でデバッグログ… |

## site/ccar-p/mock-exam.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 12 | 選択肢1 | `max_tokens` | …請求額が見積もりを超えたら max_tokens を小さくして調… |
| 12 | 解説 | `max_tokens` | …、難しい裾も含めて比べます。max_tokens を絞っても節約… |
| 16 | 解説 | `reasoning_extraction` | …せる昔の思考の連鎖は、拒否（reasoning_extraction。推論を本文に書… |
| 17 | 選択肢3 | `max_tokens` | …max_tokens を小さくすれば… |
| 17 | 解説 | `max_tokens` | …支出上限が最後の歯止めです。max_tokens はモデルに見え… |
| 20 | 問題文 | `list_tickets` | …ジェントに、チケット管理の list_tickets・search_… |
| 20 | 問題文 | `search_tickets` | … list_tickets・search_tickets・get_tic… |
| 20 | 問題文 | `get_ticket` | …earch_tickets・get_ticket・filter_… |
| 20 | 問題文 | `filter_tickets` | …ts・get_ticket・filter_tickets という似たツー… |
| 20 | 選択肢2 | `defer_loading` | …ch を有効にして4つとも defer_loading にし、必要にな… |
| 20 | 解説 | `tickets_search` | …空間を付けます。名前空間は、tickets_search のようにサービ… |
| 25 | 選択肢2 | `max_tokens` | …デルによる品質の点数の低下、max_tokens で切れた割合の… |
| 25 | 解説 | `max_tokens` | …きます。そのため採点の点数、max_tokens で切れた割合、… |
| 39 | 問題文 | `stop_reason` | …録されており、レスポンスの stop_reason は refus… |
| 39 | 問題文 | `stop_reason` | …は refusal でした。stop_reason が refus… |
| 39 | 選択肢2 | `stop_details` | …ーではなく応答の拒否なので、stop_details を読んで理由を… |
| 39 | 選択肢3 | `max_tokens` | …max_tokens に達した可能性… |
| 39 | 選択肢3 | `max_tokens` | … に達した可能性が高いので、max_tokens を2倍に増やし… |
| 39 | 解説 | `stop_reason` | …stop_reason はエラー（4x… |
| 39 | 解説 | `stop_details` | …応答を断ったことを表します。stop_details を読んで理由を… |
| 39 | 解説 | `reasoning_extraction` | …n>のモデルで再試行するか、reasoning_extraction（推論を本文に書… |
| 39 | 解説 | `max_tokens` | …を直すべきものかを決めます。max_tokens で切れたときは… |
| 39 | 解説 | `stop_reason` | …okens で切れたときは stop_reason が max_t… |
| 39 | 解説 | `max_tokens` | …stop_reason が max_tokens になり、障害向… |
| 40 | 選択肢1 | `max_tokens` | …max_tokens を半分に絞り、… |
| 40 | 解説 | `max_tokens` | …見直し、評価で比べ直します。max_tokens を絞っても節約… |
| 45 | 問題文 | `web_fetch` | …文書を読めるエージェントに web_fetch を許可したとこ… |
| 45 | 問題文 | `web_fetch` | …漏れない」と反論しています。web_fetch を許可したこと… |
| 45 | 選択肢1 | `web_fetch` | …web_fetch は外部から情報… |
| 45 | 選択肢3 | `web_fetch` | …のツールとメールだけなので、web_fetch は許可したまま… |
| 45 | 選択肢4 | `web_fetch` | …ようプロンプトで指示すれば、web_fetch を使っても情報… |
| 45 | 解説 | `web_fetch` | …ールだけで起きるとは限らず、web_fetch の URL に… |
| 52 | 選択肢1 | `allowed_inference_geos` | …ペースを分けて費用を把握し、allowed_inference_geos で米国内の推論… |
| 52 | 選択肢2 | `inference_geo` | …を付けて集計し、各アプリで inference_geo を "us" … |
| 52 | 解説 | `allowed_inference_geos` | …に強制」はワークスペースの allowed_inference_geos、というのが要件… |
| 52 | 解説 | `inference_geo` | …の置き換えです。各アプリで inference_geo を指定するだけ… |
| 60 | 選択肢2 | `allowManagedMcpServersOnly` | …allowManagedMcpServersOnly で、管理者が配… |
| 60 | 解説 | `allowManagedMcpServersOnly` | …きます。MCP サーバーは allowManagedMcpServersOnly で管理者が配っ… |
| 61 | 問題文 | `managed-settings.json` | …ーバー管理の設定と各端末の managed-settings.json の両方で配って… |
| 61 | 選択肢1 | `managed-settings.json` | …端末の managed-settings.json が最優先で、サ… |
| 61 | 解説 | `managed-settings.json` | …ws の管理者権限の設定）、managed-settings.json と続きます。現… |
| 61 | 解説 | `managedSourcesBehavior` | …n と続きます。現行の既定（managedSourcesBehavior が "firs… |
| 61 | 解説 | `managed-settings.json` | …の経路だけが使われ、端末の managed-settings.json とは合わされま… |
| 62 | 解説 | `enabledPlugins` | …込まれ、組織のプラグインは enabledPlugins で全員に配れま… |
| 63 | 選択肢1 | `/doctor` | …きた開発者の端末で1台ずつ /doctor を実行してもら… |
| 63 | 選択肢3 | `/rewind` | …境の問題なので、各開発者に /rewind で変更を戻して… |
| 63 | 解説 | `/doctor` | …個々の端末の不調は /doctor や /mcp … |
| 63 | 解説 | `/mcp` | …不調は /doctor や /mcp で調べますが、… |
| 63 | 解説 | `/rewind` | …秘密を含むおそれがあります。/rewind は変更を戻す機… |

## site/ccdv-f/2026-12/domain1/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 6 | 解説 | `bypassPermissions` | …適用し、deny ルールは bypassPermissions でも拒否します… |
| 7 | 解説 | `dontAsk` | …dontAsk は、事前に許可… |
| 7 | 解説 | `bypassPermissions` | …で、承認待ちで止まりません。bypassPermissions は、一覧にない… |
| 7 | 解説 | `allowed_tools` | …承認なしで通してしまいます。allowed_tools を空にしてプロ… |
| 7 | 解説 | `acceptEdits` | …トの指示は保証になりません。acceptEdits だけでは、ファ… |
| 9 | 解説 | `stop_hook_active` | …フックで止め続けないように stop_hook_active を確認します。… |
| 9 | 解説 | `stop_hook_active` | …active を確認します。stop_hook_active は、すでに S… |
| 9 | 解説 | `max_turns` | …めるだけで強制になりません。max_turns を大きくしても… |
| 10 | 解説 | `canUseTool` | …→ allow ルール → canUseTool です。canU… |
| 10 | 解説 | `canUseTool` | …canUseTool です。canUseTool は、アプリが承… |
| 10 | 解説 | `bypassPermissions` | …認は飛ばせず、deny は bypassPermissions でも効きます。… |
| 10 | 解説 | `allowed_tools` | …ssions でも効きます。allowed_tools は事前承認で、… |
| 10 | 解説 | `canUseTool` | …呼び出しとして権限モードと canUseTool に回ります。… |
| 11 | 解説 | `is_error` | …条件がないことです。失敗を is_error でエラーとして… |
| 13 | 選択肢4 | `compact_boundary` | …compact_boundary の後は指示が消… |
| 13 | 解説 | `compact_boundary` | …compact_boundary は、Agent… |
| 14 | 問題文 | `pause_turn` | …最終回答として扱っています。pause_turn の扱いの誤りを… |
| 14 | 解説 | `pause_turn` | …pause_turn は、サーバー側… |

## site/ccdv-f/2026-12/domain2/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 3 | 解説 | `max_tokens` | …efusal）や出力の上限（max_tokens）のときは、スキ… |
| 3 | 解説 | `stop_reason` | …ることがあります。使う前に stop_reason を確認します。… |
| 3 | 解説 | `additionalProperties` | …reason を確認します。additionalProperties: false … |
| 4 | 解説 | `custom_id` | …果の順序は保証されないので custom_id で対応づけます… |
| 6 | 選択肢1 | `file_id` | …き、アプリのデータベースで file_id を企業ごとに管… |
| 6 | 解説 | `file_id` | …す。1つのワークスペースで file_id をアプリの D… |
| 7 | 選択肢4 | `bypassPermissions` | …のセッションの権限モードを bypassPermissions にして、ホーム… |
| 8 | 解説 | `--model` | …から傾向が変わったことから、--model を指定せずに使… |
| 8 | 解説 | `--max-turns` | …ーン数の上限に届いておらず、--max-turns はどのモデルが… |
| 9 | 解説 | `--bare` | …どの環境に効くかの問題です。--bare はフック・スキ… |
| 9 | 解説 | `--settings` | …動読み込みを省き、フックは --settings で渡しても動き… |
| 9 | 解説 | `--bare` | …LAUDE.md の一文も --bare では読み込まれ… |
| 9 | 解説 | `--bare` | …gs.json に移しても、--bare のままではフッ… |
| 12 | 解説 | `stop_reason` | …くエラーを見落としています。stop_reason を messa… |
| 12 | 解説 | `message_start` | …stop_reason を message_start で読む誤りは終… |
| 13 | 解説 | `input_json_delta` | …いることが原因と分かります。input_json_delta はツール入力の… |
| 13 | 解説 | `content_block_stop` | …の JSON の断片なので、content_block_stop でブロックが閉… |
| 13 | 解説 | `max_tokens` | …ると、入力の一部が欠けます。max_tokens は出力全体の上… |

## site/ccdv-f/2026-12/domain3/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 2 | 解説 | `bypassPermissions` | …イルの "auto" と "bypassPermissions" は開始モード… |
| 2 | 解説 | `--permission-mode` | …せん。各自のユーザー設定や --permission-mode などで指定しま… |
| 2 | 解説 | `--permission-mode auto` | …auto は CLI でも --permission-mode auto で使えるので、… |
| 3 | 選択肢4 | `settings.json` | …settings.json と同じように、… |
| 4 | 解説 | `structured_output` | …否などで有効な出力がないと structured_output が無いので、使… |
| 4 | 解説 | `bypassPermissions` | …ときに後続の判定が壊れます。bypassPermissions は確認待ちをな… |
| 5 | 選択肢1 | `/release` | …順を書いておき、「利用者が /release と入力したとき… |
| 7 | 解説 | `--plugin-dir` | …はマーケットプレイスなしで --plugin-dir で読み込み、c… |

## site/ccdv-f/2026-12/domain4/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 9 | 解説 | `stop_reason` | …限で切れている可能性が高く、stop_reason で分かります。… |

## site/ccdv-f/2026-12/domain5/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 7 | 解説 | `cache_control` | …キャッシュ（トップレベルの cache_control）は、末尾のブレ… |

## site/ccdv-f/2026-12/domain6/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 2 | 解説 | `/clear` | …は「2回直して直らないなら /clear と、学んだこと… |
| 2 | 解説 | `/compact` | …る会話に足すだけになります。/compact は会話を要約し… |
| 6 | 問題文 | `kb_search` | …ICAL: 回答の前に必ず kb_search を使うこと」と… |
| 6 | 選択肢1 | `kb_search` | …oice</code> で kb_search を毎回強制し、… |
| 6 | 選択肢2 | `kb_search` | …最新の情報が必要な質問では kb_search を使う」のよう… |
| 6 | 選択肢4 | `kb_search` | …kb_search を削除して、社… |
| 6 | 解説 | `tool_choice` | …を書くことをすすめています。tool_choice で毎回強制する… |
| 6 | 解説 | `kb_search` | …び出しを招く原因は残ります。kb_search を外して手順を… |
| 7 | 解説 | `additionalProperties` | …わりの処理を決めておきます。additionalProperties は false… |
| 8 | 解説 | `max_tokens` | …がスキーマより優先されます。max_tokens で切れた JS… |
| 8 | 解説 | `stop_reason` | …です。どちらもパースの前に stop_reason で見分けます。… |
| 10 | 選択肢1 | `NOT_FOUND` | …い、答えがなければ推測せず NOT_FOUND とだけ返す」と… |

## site/ccdv-f/2026-12/domain7/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 1 | 選択肢2 | `tool_result` | …装）で強制し、メール本文は tool_result に分ける。… |
| 1 | 解説 | `tool_result` | …。メール本文をツールの結果（tool_result）に分けて入れる… |
| 2 | 選択肢1 | `tool_result` | …取得したページの本文は tool_result に入れ、sys… |
| 2 | 選択肢4 | `tool_result` | …ださい」という自分の指示を tool_result の中に追記する… |
| 2 | 解説 | `tool_result` | …撃です。信頼できない内容は tool_result だけに入れ、ポ… |
| 2 | 解説 | `tool_result` | …けして」という自分の指示を tool_result に混ぜると、無… |

## site/ccdv-f/2026-12/domain8/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 2 | 選択肢2 | `tool_result` | …tool_result に <code… |
| 2 | 解説 | `is_error` | …エラーは is_error で示し、何が悪… |
| 2 | 解説 | `tool_choice` | …まなので取り違えは残ります。tool_choice で毎回強制して… |
| 4 | 解説 | `defer_loading` | …tool search は、defer_loading: true を… |
| 7 | 解説 | `print()` | …けません。Python の print() は stdou… |
| 7 | 解説 | `print()` | …le HTTP に替えても print() の混入という原… |

## site/ccdv-f/2026-12/mock-exam.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 5 | 解説 | `allowed_tools` | …、deny で止められます。allowed_tools に入れるのは事… |
| 6 | 選択肢1 | `bypassPermissions` | …bypassPermissions なので、確認が… |
| 6 | 選択肢4 | `allowed_tools` | …allowed_tools に Bash … |
| 6 | 解説 | `canUseTool` | …→ allow ルール → canUseTool（アプリが承認を… |
| 6 | 解説 | `bypassPermissions` | …ルは飛ばせず、deny は bypassPermissions でも効きます。… |
| 6 | 解説 | `bypassPermissions` | …ssions でも効きます。bypassPermissions が省くのは確認… |
| 6 | 解説 | `allowed_tools` | …残ります。テストの設定でも allowed_tools に Bash … |
| 6 | 解説 | `allowed_tools` | …m が拒否されていたとおり、allowed_tools は事前承認で、… |
| 8 | 解説 | `tool_result` | …_error</code>（tool_result に付けて、ツー… |
| 11 | 問題文 | `tool_use` | …す。エラーのメッセージには、tool_use に対応する t… |
| 11 | 問題文 | `tool_result` | …ool_use に対応する tool_result が見つからない… |
| 11 | 解説 | `tool_use` | …エラーは tool_use に対応する t… |
| 11 | 解説 | `tool_result` | …ool_use に対応する tool_result が見つからない… |
| 11 | 解説 | `tool_use` | …しています。ツールの結果は、tool_use の直後の us… |
| 11 | 解説 | `tool_result` | …の user メッセージに tool_result ブロックとして… |
| 11 | 解説 | `tool_use_id` | … ブロックとして、対応する tool_use_id を付けて返しま… |
| 11 | 解説 | `tool_use` | …system に追記しても、tool_use に対応する t… |
| 11 | 解説 | `tool_result` | …ool_use に対応する tool_result がないままなの… |
| 11 | 解説 | `tool_use` | …ので 400 は消えません。tool_use ブロックをもう… |
| 11 | 解説 | `tool_use` | …う一度入れると、対応のない tool_use が増えるだけで… |
| 11 | 解説 | `tool_choice` | …_use が増えるだけです。tool_choice を none … |
| 12 | 解説 | `max_tokens` | …字までの時間を縮められます。max_tokens を下げると回答… |
| 13 | 解説 | `budget_tokens` | …から評価で精度を確かめます。budget_tokens は旧方式の e… |
| 13 | 解説 | `max_tokens` | …省かれるだけで課金は全量で、max_tokens で切ると答えが… |
| 15 | 解説 | `settingSources` | …UDE.md の読み込みは settingSources で決まるので、… |
| 15 | 解説 | `setting_sources` | …を変えても読み込みを決める setting_sources は空のままなの… |
| 15 | 解説 | `permission_mode` | …ことを手作業にするだけです。permission_mode はツールの確認… |
| 16 | 問題文 | `file_id` | …、ブラウザの開発者ツールで file_id を書き換えると… |
| 16 | 解説 | `file_id` | …ます。利用者から受け取った file_id をそのまま使う… |
| 16 | 解説 | `file_id` | …キーで扱えば、別の取引先の file_id を渡されても参… |
| 17 | 解説 | `ANTHROPIC_MODEL` | …環境変数（ANTHROPIC_MODEL など）は設定フ… |
| 19 | 解説 | `--settings` | ….local.json や --settings で上書きされた… |
| 19 | 解説 | `--settings` | …gs はどの設定ファイルや --settings でも上書きでき… |
| 19 | 解説 | `--settings` | …換えたり、ローカルの設定や --settings で外したりでき… |
| 19 | 解説 | `--settings` | …くしても、ローカルの設定や --settings で外せる点は変… |
| 21 | 問題文 | `max_tokens` | …null</code> で、max_tokens で切れた応答も… |
| 21 | 選択肢2 | `stop_reason` | …ストリーミングでは stop_reason が使えないので… |
| 21 | 解説 | `message_start` | …コードは message_start の stop_… |
| 21 | 解説 | `stop_reason` | …ssage_start の stop_reason を読んでいます… |
| 21 | 解説 | `message_delta` | …null です。最終の値は message_delta で届き、その後… |
| 21 | 解説 | `message_stop` | …delta で届き、その後 message_stop で終わるので、… |
| 21 | 解説 | `message_delta` | …e_stop で終わるので、message_delta で読みます。ス… |
| 21 | 解説 | `stop_reason` | …みます。ストリーミングでも stop_reason は届くので、非… |
| 21 | 解説 | `content_block_stop` | …ングに戻す必要はありません。content_block_stop の数はブロック… |
| 21 | 解説 | `max_tokens` | …ロックの区切りを示すだけで、max_tokens で切れたかどう… |
| 22 | 問題文 | `file_id` | …API にアップロードした file_id を <code… |
| 22 | 解説 | `container_upload` | …るなら、コード実行ツールに container_upload で渡し、コード… |
| 22 | 解説 | `container_upload` | …文に入れる方法もあります）。container_upload は、Files… |
| 23 | 選択肢1 | `bypassPermissions` | …bypassPermissions にして、確認を… |
| 23 | 選択肢2 | `acceptEdits` | …acceptEdits にして、ファイ… |
| 23 | 選択肢3 | `dontAsk` | …dontAsk にして、事前に… |
| 23 | 解説 | `bypassPermissions` | …bash など）を止めます。bypassPermissions は確認を省いて… |
| 23 | 解説 | `acceptEdits` | …機では危険な操作も通ります。acceptEdits はファイル編集… |
| 23 | 解説 | `dontAsk` | …残り、席を外すと止まります。dontAsk は事前に許可し… |
| 24 | 解説 | `--bare` | …--bare はフック・スキ… |
| 24 | 解説 | `--json-schema` | …にします。結果は json（--json-schema なら stru… |
| 24 | 解説 | `structured_output` | …son-schema なら structured_output）で受け取ります… |
| 24 | 解説 | `structured_output` | …で受け取ります。拒否などで structured_output がないこともあ… |
| 25 | 解説 | `/branch` | …の案を試すのは、会話の分岐（/branch、起動時なら -… |
| 25 | 解説 | `--resume` | …/branch、起動時なら --resume と --for… |
| 25 | 解説 | `--fork-session` | …なら --resume と --fork-session）です。比べたあ… |
| 25 | 解説 | `/clear` | …いほうの会話を続けられます。/clear は文脈を空にす… |
| 25 | 解説 | `/compact` | …書き直す作り直しになります。/compact は同じ会話を要… |
| 25 | 解説 | `/rewind` | …、元の案の会話は残りません。/rewind で最初まで戻す… |
| 27 | 解説 | `/deploy` | …では読み込まれず、利用者が /deploy と打ったときだ… |
| 31 | 解説 | `--max-turns` | …否される状態は変わりません。--max-turns を増やしても、… |
| 33 | 選択肢2 | `stop_details` | … を通常の応答と分けて扱い、stop_details を確かめて文脈… |
| 33 | 解説 | `stop_reason` | …失敗した応答の stop_reason は refus… |
| 33 | 解説 | `stop_details` | … を通常の応答と分けて扱い、stop_details（拒否の分野を示… |
| 35 | 解説 | `top_p` | …た手段に頼ることになります。top_p も tempe… |
| 38 | 解説 | `cache_control` | …します。ブレークポイントは cache_control を付けた位置の… |
| 39 | 選択肢3 | `max_tokens` | …回答の長さの指示と max_tokens で、出力の上限… |
| 39 | 解説 | `max_tokens` | …effort と出力の長さ（max_tokens）で減らします。… |
| 39 | 解説 | `cache_control` | …ャッシュのブレークポイント（cache_control を付けた位置）… |
| 40 | 解説 | `cache_control` | …減）です。ブレークポイント（cache_control を付けた位置）… |
| 42 | 解説 | `/compact` | …で文脈があふれます。手動の /compact で要約に含めて… |
| 47 | 解説 | `tool_choice` | …めてしまうおそれがあります。tool_choice はどのツールを… |
| 47 | 解説 | `tool_choice` | …5.5 などの最新モデルは tool_choice の any と… |
| 49 | 選択肢2 | `NOT_FOUND` | …場合は決まった文字列（例: NOT_FOUND）を返させ、アプ… |
| 50 | 選択肢1 | `tool_result` | …メール本文は tool_result に入れてデータ… |
| 56 | 問題文 | `find_room` | …の型は string です。find_room は空いている部… |
| 56 | 解説 | `find_room` | …だけで、date の形式も find_room との違いも書か… |

## site/ccdv-f/domain1/04-quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 6 | 選択肢4 | `max_tokens` | …s API を1回だけ呼び、max_tokens を最大にして数… |
| 6 | 解説 | `max_tokens` | …必要があるときの選択肢です。max_tokens を上限にしても… |
| 9 | 選択肢3 | `max_turns` | …max_turns はツール呼び出… |
| 9 | 解説 | `error_max_turns` | …がないと、最終の応答なしで error_max_turns の結果になりま… |
| 9 | 解説 | `max_budget_usd` | …結果になります。予算の上限（max_budget_usd）と合わせて、余… |
| 10 | 選択肢3 | `max_turns` | …サブエージェントの max_turns を増やし、どの… |
| 10 | 解説 | `max_turns` | …会話履歴は引き継がれません。max_turns を増やしたりツ… |
| 13 | 解説 | `/memories` | …ツールで、Claude は /memories 以下のファイル… |

## site/ccdv-f/domain2/06-quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 1 | 解説 | `max_tokens` | …す。バッチは待てる処理向け。max_tokens を下げると応答… |
| 2 | 解説 | `stop_reason` | …ではなく正常なレスポンスの stop_reason で、上限に達し… |
| 2 | 解説 | `stop_reason` | …か出力を短くし、処理の前に stop_reason を確かめれば直… |
| 2 | 解説 | `max_tokens` | …す。新しいモデルに替えても、max_tokens の上限で切れる… |
| 8 | 解説 | `tool_result` | …データは tool_result に入れて指示と… |
| 10 | 解説 | `stop_reason` | … が依頼を断ったことを示す stop_reason で、HTTP … |
| 10 | 解説 | `max_tokens` | …P は 200 のまま）や max_tokens で止まった場合… |
| 10 | 解説 | `stop_reason` | …キーマどおりにならないので stop_reason を確かめます。… |
| 11 | 解説 | `claude_code` | …既定は最小限のプロンプトで、claude_code プリセットのツ… |
| 12 | 解説 | `/clear` | …係のないタスクに移るときは /clear です。前のタス… |
| 12 | 解説 | `--continue` | …外れな提案の原因になります。--continue は同じ文脈を開… |

## site/ccdv-f/domain3/03-quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 2 | 解説 | `/deploy` | …スキルを読み込まず、自分で /deploy と打ったときだ… |
| 4 | 選択肢4 | `settings.json` | …settings.json に CLAUD… |
| 4 | 解説 | `/init` | …/init はコードベース… |
| 4 | 解説 | `/compact` | …書きせずに改善案を出します。/compact は今の会話を要… |
| 4 | 解説 | `package.json` | …md は作りません。手順が package.json にしか書かれて… |
| 4 | 解説 | `/clear` | …にしか書かれていない状態で、/clear で文脈を空にし… |
| 4 | 解説 | `settings.json` | …を自分ですることになります。settings.json は権限などの設… |
| 5 | 解説 | `--bare` | …で実行して結果を出力します。--bare はフック・スキ… |
| 5 | 解説 | `--output-format json` | …シンでも同じ条件になります。--output-format json なら resu… |
| 5 | 解説 | `session_id` | …n なら result や session_id を機械で読めま… |
| 6 | 解説 | `--include-partial-messages` | …1イベントの JSON で、--include-partial-messages を付けると生成… |
| 6 | 解説 | `text_delta` | …ると生成中のトークンの差分（text_delta）も届きます。最… |
| 7 | 解説 | `bypassPermissions` | …プロイなどを既定で止めます。bypassPermissions はすべて素通し… |
| 7 | 解説 | `dontAsk` | …マンドの実行には進みません。dontAsk は、試したとき… |
| 8 | 解説 | `/branch` | …/branch はこの時点の会… |
| 8 | 解説 | `--resume` | …に切り替えます。起動時なら --resume と --for… |
| 8 | 解説 | `--fork-session` | …なら --resume と --fork-session で新しいセッシ… |
| 8 | 解説 | `/clear` | … ID として再開できます。/clear は空の文脈で始… |
| 8 | 解説 | `/compact` | …ar は空の文脈で始め直し、/compact は以前に細部が… |
| 8 | 解説 | `--continue` | …けです。別のディレクトリで --continue を実行しても、… |

## site/ccdv-f/domain4/01-quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 2 | 解説 | `stop_reason` | …HTTP 200 でも、stop_reason が max_t… |
| 2 | 解説 | `max_tokens` | …stop_reason が max_tokens なら出力の上限… |
| 2 | 解説 | `max_tokens` | …の上限で途中で切れています。max_tokens を上げるか続き… |
| 2 | 解説 | `stop_reason` | …きを生成させ、使う前に必ず stop_reason を確かめます。… |
| 3 | 選択肢1 | `tool_result` | …は捕まえて空の結果を通常の tool_result として返す。… |
| 3 | 選択肢3 | `tool_result` | …エラーのときは tool_result を返さず、「在… |
| 3 | 解説 | `tool_result` | …失敗したら、エラーの内容を tool_result に入れて is… |
| 3 | 解説 | `is_error` | …l_result に入れて is_error: true で… |
| 3 | 解説 | `tool_result` | …は「データがない」と誤解し、tool_result を返さないと … |
| 7 | 解説 | `claude_code` | …トレースです。トレースでは claude_code.interac… |
| 7 | 解説 | `llm_request` | …tion（1ターン）の下に llm_request と tool … |

## site/ccdv-f/domain5/05-quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 1 | 選択肢3 | `top_k` | …ature だけでは足りず、top_k と top_p… |
| 1 | 選択肢3 | `top_p` | …では足りず、top_k と top_p も 0 にして… |
| 5 | 解説 | `max_tokens` | …上限を厳密に決めたいときは max_tokens を使います（思… |
| 5 | 解説 | `max_tokens` | …使います（思考のトークンも max_tokens の内数）。適応… |
| 12 | 解説 | `budget_tokens` | …ンで、disabled や budget_tokens を送ると 40… |
| 14 | 解説 | `input_tokens` | …キャッシュを使うと、input_tokens は最後のブレー… |
| 14 | 解説 | `cache_control` | … は最後のブレークポイント（cache_control を付けてキャッ… |
| 14 | 解説 | `input_tokens` | …けになります。入力の合計は input_tokens・cache_c… |
| 14 | 解説 | `cache_creation_input_tokens` | … input_tokens・cache_creation_input_tokens・cache_r… |
| 14 | 解説 | `cache_read_input_tokens` | …_input_tokens・cache_read_input_tokens の3つの和で、… |
| 14 | 解説 | `input_tokens` | … など）とは倍率が違います。input_tokens だけでは、キャ… |
| 14 | 解説 | `count_tokens` | …れる書き込みの分が抜けます。count_tokens は送る前に入力… |

## site/ccdv-f/domain6/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 3 | 選択肢2 | `tool_result` | …返すとき、追加の指示も同じ tool_result の中に書き足す… |
| 3 | 解説 | `tool_result` | …果があります。自分の指示を tool_result に混ぜると信頼… |
| 8 | 選択肢2 | `stop_reason` | …パースの前に stop_reason を確かめ、re… |
| 8 | 選択肢2 | `max_tokens` | …確かめ、refusal や max_tokens ならパースせず… |
| 8 | 選択肢3 | `additionalProperties` | …スキーマに additionalProperties: true を… |
| 8 | 解説 | `max_tokens` | …は 200 のまま返ります。max_tokens で切れたときも… |
| 8 | 解説 | `stop_reason` | …tputs を使っていても、stop_reason を確認してから… |

## site/ccdv-f/domain7/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 1 | 選択肢2 | `tool_result` | …検索結果は tool_result に分け、社外へ… |
| 7 | 解説 | `onFailure` | …敗したときに止めたい場合は onFailure を block… |

## site/ccdv-f/domain8/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 1 | 選択肢3 | `find_ticket_by_keyword` | …ツール名だけを find_ticket_by_keyword のような長い名… |
| 1 | 選択肢4 | `tool_choice` | …tool_choice で場面ごとにど… |
| 1 | 解説 | `tool_choice` | …りさせます。最新モデルでは tool_choice で特定のツール… |
| 2 | 選択肢1 | `tool_use` | …user メッセージに分け、tool_use と同じ順番で1… |
| 2 | 選択肢2 | `tool_result` | …3つの tool_result を1つの us… |
| 2 | 解説 | `tool_result` | …user メッセージで返し、tool_result をテキストより… |
| 2 | 解説 | `tool_use` | …初の1つだけ返すと、残りの tool_use に対応する結果… |
| 2 | 解説 | `tool_use` | …m プロンプトに追記しても、tool_use に対応する t… |
| 2 | 解説 | `tool_result` | …ool_use に対応する tool_result にはなりません… |
| 3 | 選択肢2 | `tool_result` | …tool_result に <code… |
| 3 | 選択肢3 | `tool_result` | …tool_result に <code… |
| 3 | 解説 | `is_error` | …ツールの実行エラーは is_error: true で… |
| 4 | 選択肢1 | `canUseTool` | …canUseTool コールバックや… |
| 4 | 解説 | `canUseTool` | …ます。実行前に承認を求める（canUseTool、フックの as… |
| 7 | 選択肢4 | `mcp_servers` | …mcp_servers に URL の… |
| 7 | 解説 | `mcp_servers` | …s API のリクエストの mcp_servers に書いた UR… |
| 8 | 選択肢4 | `web_fetch` | …組み込みの web_fetch ツールを有効に… |
| 10 | 選択肢2 | `web_search` | …web_search などの組み込み… |
| 10 | 解説 | `web_search` | …イアントから再利用できます。web_search などの組み込み… |

## site/ccdv-f/mock-exam.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 4 | 解説 | `stop_reason` | …ループを抜けるのは stop_reason が tool_… |
| 4 | 解説 | `tool_use` | …stop_reason が tool_use 以外のときです… |
| 4 | 解説 | `max_tokens` | …_use 以外のときですが、max_tokens（上限で切れた）… |
| 5 | 解説 | `max_turns` | …るのを良い既定としています。max_turns・max_bud… |
| 5 | 解説 | `max_budget_usd` | …います。max_turns・max_budget_usd（サブエージェン… |
| 5 | 解説 | `error_max_turns` | …age の subtype（error_max_turns、error_m… |
| 5 | 解説 | `error_max_budget_usd` | …ror_max_turns、error_max_budget_usd）で上限への到達… |
| 5 | 解説 | `bypassPermissions` | …トのお願いには強制力がなく、bypassPermissions は隔離した環境… |
| 9 | 選択肢3 | `file_id` | …API にアップロードして file_id で渡し、入力ト… |
| 9 | 解説 | `file_id` | …ボットにバッチは合いません。file_id で渡しても内容… |
| 10 | 選択肢2 | `file_id` | …ルをアップロードできるので、file_id で渡す前提にし… |
| 10 | 解説 | `file_id` | …s API が使えないため、file_id を前提にはでき… |
| 12 | 解説 | `max_tokens` | …感の待ち時間が短くなります。max_tokens を小さくすると… |
| 14 | 解説 | `custom_id` | …されません。各リクエストの custom_id（英数字・_・-… |
| 15 | 解説 | `pause_turn` | …んでいるという所見のとおり、pause_turn は、サーバーツ… |
| 15 | 解説 | `max_tokens` | …果をアプリが作る必要はなく、max_tokens はこの上限とは… |
| 18 | 解説 | `max_tokens` | …際に生成した量で数えるので max_tokens は関係ありませ… |
| 19 | 解説 | `/clear` | …きは、長い会話を続けるより /clear で文脈をリセッ… |
| 21 | 解説 | `tool_result` | …tool_result は信頼できない… |
| 22 | 解説 | `output_config` | …tured outputs（output_config.format … |
| 22 | 解説 | `max_tokens` | …ただし refusal や max_tokens で止まった場合… |
| 22 | 解説 | `stop_reason` | …止まった場合は合わないので stop_reason を確認します。… |
| 23 | 解説 | `/clear` | …係のないタスクに移るときは /clear で空の文脈から… |
| 23 | 解説 | `/resume` | …話は消えないので、必要なら /resume で戻れます。/… |
| 23 | 解説 | `/compact` | …/resume で戻れます。/compact は同じタスクを… |
| 23 | 解説 | `/branch` | …で前の作業の文脈が残ります。/branch は同じ会話から… |
| 23 | 解説 | `--continue` | …た側にも前の作業が残ります。--continue は直前のセッシ… |
| 27 | 解説 | `--json-schema` | …json の出力（必要なら --json-schema で struc… |
| 27 | 解説 | `structured_output` | …json-schema で structured_output）を使います。-… |
| 27 | 解説 | `--bare` | …_output）を使います。--bare はフック・スキ… |
| 27 | 解説 | `--continue` | …現で切り出すのは壊れやすく、--continue は前回の文脈を… |
| 35 | 解説 | `budget_tokens` | …ant の書き出しの指定）、budget_tokens、tool_ch… |
| 35 | 解説 | `tool_choice` | …budget_tokens、tool_choice の any／t… |
| 37 | 解説 | `input_tokens` | …input_tokens は最後のキャッ… |
| 37 | 解説 | `max_tokens` | …量（思考を含む）で課金され、max_tokens の値ではありま… |
| 37 | 解説 | `count_tokens` | …ens の値ではありません。count_tokens は送る前の推定… |
| 40 | 選択肢4 | `tool_result` | …n に書き、顧客名と日付は tool_result に入れて、デー… |
| 40 | 解説 | `tool_result` | …tion はツールの使い方、tool_result は外部のデータ… |
| 42 | 解説 | `max_tokens` | … でも、refusal や max_tokens で止まった応答… |
| 42 | 解説 | `stop_reason` | …スキーマに合いません。まず stop_reason を見ます。スキ… |
| 42 | 解説 | `reasoning_extraction` | …推論の過程を書かせる項目は、reasoning_extraction による拒否につ… |
| 48 | 解説 | `tool_choice` | …との違いをはっきりさせます。tool_choice で強制するとモ… |
| 48 | 解説 | `tool_choice` | …。なお試験ガイドの時点では tool_choice の any／t… |
| 49 | 解説 | `tool_result` | …ツールの実行に失敗したら、tool_result に is_er… |
| 49 | 解説 | `is_error` | …tool_result に is_error: true と… |
| 50 | 解説 | `canUseTool` | …承認を仕組みとして挟みます。canUseTool やフックの a… |
| 50 | 解説 | `readOnlyHint` | …ず依頼のキューだけにします。readOnlyHint はツールの性質… |
| 51 | 解説 | `print()` | … stderr に出します（print() は stdou… |

## site/ccdv-p/domain1/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 3 | 解説 | `always_ask` | …人が必ず見るべきツールには always_ask を付け、取り消… |
| 6 | 解説 | `mcp_servers` | …られるのは tools と mcp_servers だけで、モデル… |
| 11 | 解説 | `clear_at_least` | …キャッシュが無効になります。clear_at_least は、最低それだ… |

## site/ccdv-p/domain2/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 2 | 選択肢2 | `file_id` | …Files API が無く file_id が通らない。両… |
| 2 | 解説 | `file_id` | …て送り直す案は、原因である file_id の参照を直しま… |
| 3 | 解説 | `max_tokens` | …して扱い、入力を減らします。max_tokens（出力の上限）で… |
| 4 | 問題文 | `end_turn` | …方は「HTTP 200 で end_turn 以外はすべて失… |
| 6 | 解説 | `max_tokens` | … を減らす意味もありません。max_tokens は入力の上限に… |
| 8 | 解説 | `custom_id` | …ります。結果は順不同なので custom_id で対応づけ、バ… |
| 10 | 解説 | `top_p` | …は temperature・top_p・top_k を… |
| 10 | 解説 | `top_k` | …erature・top_p・top_k を送ると既定値… |

## site/ccdv-p/domain3/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 1 | 選択肢2 | `metadata_only` | …ontent mode を metadata_only に切り替え、ス… |
| 1 | 解説 | `input_tokens` | …API・SDK のスパンの input_tokens はキャッシュの… |
| 2 | 解説 | `system_changed` | …system_changed はシステムプロ… |
| 2 | 解説 | `model_changed` | …別の原因（期限切れ・範囲外・model_changed）への対処です。… |
| 3 | 解説 | `conversation_id` | …で、その可否を先に決めます。conversation_id は両方のモード… |
| 5 | 選択肢2 | `stop_reason` | …stop_reason が refus… |
| 5 | 選択肢2 | `max_tokens` | …n が refusal や max_tokens の依頼も失敗に… |
| 5 | 解説 | `max_tokens` | …拒否や max_tokens による途中切れ… |
| 11 | 解説 | `gen_ai` | …sion.id、スレッドは gen_ai.convers… |

## site/ccdv-p/domain4/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 10 | 解説 | `is_error` | …に頼るのではなく、ツールが is_error（ツールの結果が… |

## site/ccdv-p/domain5/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 9 | 解説 | `model_changed` | …るたびに外れます（診断では model_changed）。利用者か会話… |

## site/ccdv-p/domain6/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 6 | 選択肢2 | `max_tokens` | …max_tokens を 300 に… |
| 6 | 解説 | `max_tokens` | … への切り替えは使えません。max_tokens は厳密な上限で… |
| 7 | 選択肢2 | `tool_result` | …すべての tool_result を次の use… |
| 7 | 選択肢3 | `tool_choice` | …tool_choice に disab… |
| 7 | 選択肢3 | `disable_parallel_tool_use` | …tool_choice に disable_parallel_tool_use を設定し、1回… |
| 7 | 選択肢4 | `max_tokens` | …max_tokens を大きくして、… |
| 7 | 解説 | `tool_result` | …、1つのメッセージにまとめ、tool_result を本文より前に… |
| 7 | 解説 | `max_tokens` | …増え、かえって遅くなります。max_tokens はツール待ちの… |
| 8 | 選択肢4 | `max_tokens` | …max_tokens を大きくして途… |

## site/ccdv-p/domain7/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 4 | 選択肢3 | `web_fetch` | …web_fetch の allow… |
| 4 | 選択肢3 | `allowed_domains` | …web_fetch の allowed_domains を設定し、エー… |
| 5 | 選択肢1 | `read_only` | …ジェントにはメモリストアを read_only で付け、書き込… |
| 5 | 解説 | `read_only` | …むエージェントにはメモリを read_only で付けるよう勧… |
| 5 | 解説 | `read_write` | …るよう勧めています（既定は read_write で、後のセッシ… |
| 7 | 選択肢3 | `web_search` | …tcher に渡すツールを web_search に絞り、web… |
| 7 | 選択肢3 | `web_fetch` | …eb_search に絞り、web_fetch を外して読める… |
| 7 | 選択肢4 | `always_allow` | …writer のツールを always_allow にして処理を速… |
| 7 | 解説 | `web_search` | …止める仕組みにはなりません。web_search に絞っても、読… |
| 7 | 解説 | `always_allow` | …ままです。writer を always_allow にすると、書き… |
| 9 | 解説 | `ANTHROPIC_API_KEY` | …資格情報の優先順位では、ANTHROPIC_API_KEY がフェデレーシ… |
| 10 | 解説 | `token_lifetime_seconds` | …トークンの寿命は、ルールの token_lifetime_seconds と、提示した … |
| 11 | 解説 | `evaluated_permission` | …かを残します。イベントには evaluated_permission と evalu… |
| 12 | 解説 | `actor_sub` | …actor_sub は、トークンに… |
| 12 | 解説 | `actor_sub` | …ルの一覧取得のトークンには actor_sub がありません。… |
| 12 | 解説 | `actor_sub` | …い呼び出しは断ります。また actor_sub はその人が呼び… |

## site/ccdv-p/domain8/quiz.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 1 | 選択肢4 | `bypassPermissions` | …チームメイトの権限モードを bypassPermissions にそろえ、確認… |
| 8 | 選択肢1 | `requires_action` | …ok を受け、停止の理由が requires_action なら担当者に知… |
| 8 | 選択肢3 | `always_allow` | …ールの権限ポリシーを一律に always_allow にして、どの操… |
| 8 | 解説 | `status_idled` | …人に届ける仕組みが要ります。status_idled の Webho… |
| 8 | 解説 | `requires_action` | …d の Webhook で requires_action の理由を担当者… |
| 8 | 解説 | `always_allow` | …ます。権限ポリシーを一律に always_allow にすると、保留… |
| 9 | 解説 | `allowedMcpServers` | …定の分とも合わさるためです。allowedMcpServers と allow… |
| 9 | 解説 | `allowManagedMcpServersOnly` | …dMcpServers と allowManagedMcpServersOnly をセットで使い… |
| 10 | 選択肢2 | `CLAUDE_CODE_ENABLE_TELEMETRY` | …マネージド設定で CLAUDE_CODE_ENABLE_TELEMETRY と expor… |

## site/ccdv-p/mock-exam.html

| 問題 | 場所 | 語 | 前後 |
|---|---|---|---|
| 2 | 選択肢1 | `inline_agents` | …orkflows の両方で inline_agents を無効にし、リ… |
| 3 | 選択肢1 | `always_ask` | …返金ツールを always_ask にし、メインの… |
| 3 | 解説 | `always_ask` | …ので、お金を動かすツールは always_ask にします。サブ… |
| 5 | 問題文 | `session_id` | …かしています。利用者ごとに session_id を保存し、次の… |
| 6 | 解説 | `mcp_servers` | …られるのは tools と mcp_servers だけでモデルは… |
| 9 | 選択肢4 | `clear_at_least` | …ツールの結果の消去を使い、clear_at_least で十分に消せる… |
| 9 | 選択肢4 | `exclude_tools` | …適用し、方針に要るツールは exclude_tools で残す。… |
| 9 | 解説 | `clear_at_least` | …ってキャッシュが崩れますが、clear_at_least（1回で最低これ… |
| 9 | 解説 | `exclude_tools` | …だけ減るときにだけ適用され、exclude_tools に挙げたツール… |
| 10 | 問題文 | `cache_creation` | …り替えの直後のリクエストで cache_creation のトークンが会… |
| 10 | 解説 | `cache_creation` | …tem を書き換えるたびに cache_creation が会話全体の長… |
| 12 | 問題文 | `overloaded_error` | …要約サービスで 529 overloaded_error が続いた 20… |
| 13 | 問題文 | `stop_reason` | …、入力の検証による 400、stop_reason が refus… |
| 14 | 選択肢3 | `max_tokens` | …max_tokens を今の半分に下… |
| 14 | 解説 | `max_tokens` | …1件ずつ返す契約に反します。max_tokens は出力側の話で… |
| 16 | 問題文 | `error_code` | …下なのに、開始直後の数分は error_code が ramp_… |
| 16 | 問題文 | `ramp_limit_exceeded` | … error_code が ramp_limit_exceeded の 429 が… |
| 16 | 解説 | `ramp_limit_exceeded` | …ramp_limit_exceeded は急な増加に対… |
| 17 | 問題文 | `top_p` | …なりました。その呼び出しは top_p を指定していま… |
| 17 | 選択肢1 | `top_p` | …要約機能の top_p を既定の値に戻… |
| 17 | 選択肢2 | `top_p` | …400 が返ったら top_p を外して同じリ… |
| 18 | 問題文 | `cache_miss_reason` | …、そのたびに進行中の会話で cache_miss_reason が tools… |
| 18 | 問題文 | `tools_changed` | …miss_reason が tools_changed になってキャッ… |
| 18 | 選択肢2 | `mcp_toolset` | …mcp_toolset を許可リストに… |
| 18 | 選択肢2 | `mcp_tool_listing` | … を許可リストにし、応答の mcp_tool_listing の一覧を mc… |
| 18 | 選択肢2 | `mcp_toolset` | …_listing の一覧を mcp_toolset の tools… |
| 18 | 選択肢3 | `mcp_toolset` | …mcp_toolset を拒否リストの… |
| 18 | 解説 | `tools_changed` | …外れた理由が tools_changed だったとおり原… |
| 18 | 解説 | `mcp_tool_listing` | …因はツールの一覧の変化です。mcp_tool_listing は、API が… |
| 18 | 解説 | `mcp_toolset` | …クで、その tools を mcp_toolset に写すと AP… |
| 23 | 問題文 | `gen_ai` | …t を含むすべてのスパンの gen_ai.usage.i… |
| 23 | 選択肢1 | `model_request` | …ages.create か model_request の一方で数えて… |
| 23 | 選択肢4 | `input_tokens` | …に絞ったうえで、各スパンの input_tokens にキャッシュの… |
| 23 | 解説 | `model_request` | …ages.create か model_request の一方を数え、… |
| 23 | 解説 | `input_tokens` | …API・SDK のスパンの input_tokens はキャッシュを… |
| 24 | 問題文 | `previous_message_id` | …diagnostics に previous_message_id を付けているの… |
| 24 | 問題文 | `cache_miss_reason` | …e_id を付けているので、cache_miss_reason を集計すると、… |
| 24 | 問題文 | `system_changed` | …を集計すると、約 8 割が system_changed、約 2 割が … |
| 24 | 問題文 | `tools_changed` | …hanged、約 2 割が tools_changed でした。デプロ… |
| 24 | 解説 | `system_changed` | …system_changed は syste… |
| 24 | 解説 | `tools_changed` | …い（時刻の差し込みが典型）、tools_changed はツールの並び… |
| 26 | 問題文 | `stop_reason` | …ています。トレースを見ると、stop_reason が max_t… |
| 26 | 問題文 | `max_tokens` | …stop_reason が max_tokens の応答が 6%… |
| 26 | 選択肢2 | `stop_reason` | …「HTTP 成功かつ stop_reason が end_t… |
| 26 | 選択肢2 | `end_turn` | …stop_reason が end_turn か想定どおりの… |
| 26 | 選択肢2 | `tool_use` | …_turn か想定どおりの tool_use」を良いイベント… |
| 26 | 解説 | `stop_reason` | …の監視では決して見えません。stop_reason を含めた完了率… |
| 30 | 問題文 | `error_max_turns` | …担当したサブエージェントは error_max_turns で止まっており… |
| 30 | 問題文 | `end_turn` | …担当したサブエージェントは end_turn で終わっていま… |
| 30 | 選択肢3 | `max_turns` | …すべてのサブエージェントの max_turns を今の3倍に上… |
| 32 | 問題文 | `stop_reason` | …曜に、分析レポートの機能で stop_reason が refus… |
| 32 | 問題文 | `stop_details` | …l の応答が急に増えました。stop_details.categor… |
| 32 | 問題文 | `reasoning_extraction` | … を集計すると、ほとんどが reasoning_extraction です。デプロイ… |
| 32 | 選択肢4 | `stop_details` | …拒否の文面の stop_details.explana… |
| 32 | 解説 | `reasoning_extraction` | …を本文に全部書かせる指示は reasoning_extraction の拒否を招きま… |
| 32 | 解説 | `reasoning_extraction` | …クで受け取るのが直し方です。reasoning_extraction には推奨のフォ… |
| 46 | 選択肢1 | `tool_use` | …のツールを並列に実行し、各 tool_use に対応する t… |
| 46 | 選択肢1 | `tool_result` | …ool_use に対応する tool_result を次の use… |
| 46 | 選択肢4 | `max_tokens` | …出力の max_tokens を半分に下げて… |
| 46 | 解説 | `tool_result` | …シが下がり、並列を保つには tool_result を1つの us… |
| 46 | 解説 | `max_tokens` | …、ツール待ちには効きません。max_tokens は上限で、実際… |
| 47 | 解説 | `max_tokens` | … が良くなり、最初の1回は max_tokens: 0 のウォー… |
| 49 | 問題文 | `allowed_hosts` | …ークは limited で、allowed_hosts には業務に必要… |
| 51 | 問題文 | `web_fetch` | …意の URL を取得できる web_fetch とネットワーク… |
| 51 | 選択肢3 | `web_fetch` | …む役から外部への通信を外し、web_fetch は必要なドメイ… |
| 52 | 問題文 | `read_write` | …またいで使うメモリストアを read_write で持ち、顧客の… |
| 52 | 選択肢4 | `read_only` | …共有の規程は read_only のストアで渡し… |
| 52 | 解説 | `read_write` | …い入力を読むエージェントが read_write の共有ストアを… |
| 52 | 解説 | `read_only` | …読みます。共有の参考資料は read_only にして、書き込… |
| 53 | 問題文 | `api_key_id` | …りまで古い API キーの api_key_id で記録されてい… |
| 53 | 選択肢3 | `ANTHROPIC_API_KEY` | …すべての注入元から ANTHROPIC_API_KEY を外し、ant… |
| 53 | 解説 | `ANTHROPIC_API_KEY` | …のは、資格情報の優先順位で ANTHROPIC_API_KEY がフェデレーシ… |
| 58 | 選択肢1 | `/loop` | …ッションを開いたままにして /loop で 24 時間… |
| 58 | 解説 | `/loop` | …ランチに push します。/loop は開いたセッシ… |
| 59 | 選択肢2 | `--max-turns` | … 体のまま保ち、それぞれに --max-turns と予算の上限を… |
| 60 | 問題文 | `allowedMcpServers` | …た MCP サーバーだけを allowedMcpServers に並べました。… |
| 60 | 問題文 | `allowManagedPermissionRulesOnly` | …ます。権限ルールについては allowManagedPermissionRulesOnly をすでに有効に… |
| 60 | 選択肢1 | `deniedMcpServers` | …つかった未承認のサーバーを deniedMcpServers に1つずつ追加… |
| 60 | 選択肢3 | `allowManagedMcpServersOnly` | …マネージド設定で allowManagedMcpServersOnly: true も… |
| 60 | 選択肢4 | `allowManagedPermissionRulesOnly` | …allowManagedPermissionRulesOnly がすでに効いて… |
| 60 | 解説 | `allowedMcpServers` | …ので、利用者が広げられます。allowedMcpServers と allow… |
| 60 | 解説 | `allowManagedMcpServersOnly` | …dMcpServers と allowManagedMcpServersOnly: true を… |
