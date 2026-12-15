# CCAO-F 新試験版 分野4〜6 の draft 問題のレビュー（2026-12-04）

対象: `question-bank/_parts/ccao-f-2026-12/d4.json`・`d5.json`・`d6.json` の `status: "draft"` の問題すべて。編集したのはこの3ファイルだけ。レビューした問題はすべて `status: "reviewed"`・`checked: "2026-12-04"` にし、確かめた公式の URL を `src` に足した。

## 件数

| 項目 | 件数 |
|---|---|
| レビューした問題 | 92（d4: 34、d5: 27、d6: 31） |
| 文面を変えた問題 | 12 |
| 正解の番号（`a`）を変えた問題 | 0 |
| まだ確かめられていない点が残る問題 | 0 |

正解の番号を変えた問題はありません。92問とも、もとの正解が公式の記述（ヘルプセンター、Usage Policy 2026-11-12 発効版、試験ガイド v1.1 改訂版）と合っていました。

## 変えた問題

| id | 変えたこと | 確かめた URL |
|---|---|---|
| d4-009 | 問題文の「各手順で止まらずに進む設定」を「Skip all approvals」に。Cowork は既定ではファイルの完全な削除の前に許可を求めるため、元の書き方では削除のリスクの前提が弱かった。解説に「Skip all approvals では操作を確かめる仕組みが働かず、取り消しにくい操作には人の承認を置く」というヘルプの記述を追記 | https://support.claude.com/en/articles/13364135-use-claude-cowork-safely |
| d4-029 | 問題文を「Team プランで共有している従来の版の Project」に（新しい版の Project は共有できず、チャットどうしの文脈の扱いも違うため）。解説にも同じ注記 | https://support.claude.com/en/articles/9517075-what-are-projects 、https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects |
| d5-007 | 解説の「組織で有効にしても各自の認証が要る」に、組織でまとめて認可する auto-connect の例外を併記 | https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities |
| d5-021 | 解説の末尾の「以前のヘルプセンターでは Gmail の添付はメタデータだけだった」を削除（過去の版を確かめられないため。現行の「約12MB まで開ける・チャットではコード実行とファイル作成が必要」は確認済み） | https://support.claude.com/en/articles/10166901-use-google-workspace-connectors 、https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude |
| d5-025 | 解説の「ヘルプセンターも指示どうしが矛盾すると…」を、組織の指示の記事の記述だと分かる書き方に | https://support.claude.com/en/articles/14546867-set-organization-instructions |
| d5-026 | 解説の「保存したら新しい会話で何問か試す」を、組織の指示の記事の記述で、Project の指示にも同じ確かめ方が使える、という書き方に | https://support.claude.com/en/articles/14546867-set-organization-instructions |
| d6-007 | Usage Policy の監視の禁止には「本人が同意した分析・追跡は対象外」という例外があり、「就業規則で読める」を同意と読む余地があった。問題文に「投稿者を探すための分析は社員に知らされておらず、同意も得ていない」を追加。解説を「本人の同意なく」「監視や不利益を与える目的で匿名の活動から特定」と条文に合わせ、就業規則は本人の同意ではないと説明 | https://www.anthropic.com/legal/aup |
| d6-008 | 問題文に「メモリの管理画面は話題（Topics）ごとの一覧」を追加。旧来のメモリ（一部の Team/Enterprise に残る）では、チャットを削除すると記憶の要約からも消え、項目ごとの削除もできないため、新しいメモリの前提を明示した | https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context |
| d6-011 | 解説の「コード実行ではファイルの全部のシートが渡る」を「ファイルをアップロードすると別のシートも含めてファイル全体が渡る」に（ヘルプに同じ記述がないため、一般的な事実の書き方に） | https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude |
| d6-016 | 解説に「Team プランではコネクタのページの Request からオーナーに追加を頼める（既定でオン）」を追記（正解の「依頼の手順を知らせる」の裏づけ） | https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities |
| d6-026 | 問題文の「点検したところメモリの一覧に」を「データのエクスポートを使って点検したところ」に（オーナーは利用者の記憶を見られず、エクスポートには記憶が含まれるため）。解説に「オーナーは記憶を見たり直したりできないので、削除は本人が行う」を追記 | https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context |

## 主に確かめた事実（変えなかった問題の根拠）

- Research: Mobile で始めると Web だけでコネクタを使わず、エラーも出ない／利用上限を早く使う（11088861）。Web 検索は1〜2回のツール呼び出し、Research は5回以上（11095361）
- Cowork: 定期タスクはクラウドで動き、購入・メッセージ送信など取り消しにくい操作は避ける。ブラウザで機密情報を扱う操作は強く非推奨。不審な動きは止めて報告。第三者サイトの規約（自動アクセスの制限を含む）を守るのは利用者の責任（13364135、13854387）
- Skills: 共有した Skill は次の利用時に更新版になる。レビューが必要な組織では、更新も承認まで全員が承認済みの版を使う。description で使うかを判断。コード実行が前提。warn のスキャン結果と Allow anyway（12512180、12512176、12512198、15927065）
- コネクタ: 本人の権限を引き継ぎ、共有の認証情報のカスタムコネクタはその届く範囲すべてに届く。Tools タブの Always allow / Needs approval / Blocked は全員に効き上書き不可。推論の地域設定は第三者サービスの場所を変えない（11176164）。Tool access の3モード（13730515）。Google Drive は文字だけを取り出し画像は処理しない、Drive からの追加は非公開の Project だけ、アクセスを失うとプレビューが消える（10166901）
- Projects・メモリ・シークレットチャット: Project ごとのメモリと Use account memory、「+」メニューでチャット単位のメモリのオフ（履歴には残る）、削除したチャットからの記憶は残る、リセットは Project のメモリも消す、組織でオフにしても既存の記憶は残り利用者は見られない、シークレットチャットは Project の外だけで Team/Enterprise ではエクスポートに含まれる、アーカイブしても共有は外れない、共有オフの表示文言（9517075、9519177、11817273、12260368、9927533、9519189）
- 指示: 組織の指示はメンバーから見えず、直接ぶつかると組織の指示が優先（14546867）。個人の Instructions はすべての会話に入る（10185728）
- データ: 法人向けは既定で学習に使わないが、👍/👎 のフィードバックは会話全体を最長5年保存し学習に使うことがあり、Rate chats でオフにできる（7996868）。HIPAA は Enterprise だけで BAA の対象機能でだけ PHI を扱う（13296973）
- Usage Policy（2026-11-12 発効）: 雇用（シフト・評価）・教育（多肢選択式を除く卒業等を決める採点）の高リスク分野と、有資格者の確認・開示の要件、社内の下書き・調査・要約の除外、刑事司法での判断・提案の禁止、他のサービスの規約やガードレールの回避の禁止、作り物の人物で出どころを誤解させることの禁止（https://www.anthropic.com/legal/aup ）

## 確認

`python3 -I question-bank/merge.py` → `python3 -I references/question_bank_check.py question-bank/ccao-f-2026-12.json --list` で 判定: OK、形・アンカー・重複の指摘 0 件（択一で正解が最長 19%、極端な語が誤答だけ 0）。
