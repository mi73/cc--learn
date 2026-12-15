# CCAO-F 新試験版 分野1〜3 の draft 問題のレビュー（2026-12-04）

対象: `question-bank/_parts/ccao-f-2026-12/d1.json`・`d2.json`・`d3.json` で `status: "draft"` だった 91問（d1 28問・d2 36問・d3 27問）。編集したのはこの3ファイルだけ。全問を `status: "reviewed"`・`checked: "2026-12-04"` にし、確かめた公式の URL（または改訂版ガイドのテキスト版）を `src` に足した。

確かめた情報源（各1回取得して使い回した）: ヘルプセンターの記事 23本（Projects・共有、Artifacts、カスタムビジュアル、Skills と組織への配布、コネクタ、Google Workspace コネクタ、コード実行とファイル作成、リサーチ、ウェブ検索、使い分け、モデル・effort・思考、コンテキストウィンドウ、使用量のコツ、メモリと過去のチャットの検索、シークレットチャット、パーソナライズ、新しい Claude の体験、カスタム Skill の作り方、誤った回答、プロンプトのコツ）、Platform docs の Prompting best practices・Reduce hallucinations・Choosing a model、`references/exam-guides/text/CCAO-F_exam-guide_v1.1-2026-12-07_ja.txt`。

## 集計

| 項目 | 数 |
|---|---|
| レビューした問題 | 91 |
| 文を直した問題 | 10 |
| 正解の添字（`a`）を変えた問題 | 0 |
| 公式で確かめきれない点が残る問題 | 2 |

正解の添字は1問も変えていない（91問とも、もとの正解が公式の記述と問題文の事実から1つに決まった）。

## 直した問題・未確認の点が残る問題

| id | 内容 | 根拠の URL |
|---|---|---|
| d1-007 | 解説の「資料が大きすぎるサイン」という一般論を、改訂版ガイドの「単一のリクエストで扱うには大きすぎる」成果物への分解の適用に言い換えた | `references/exam-guides/text/CCAO-F_exam-guide_v1.1-2026-12-07_ja.txt` |
| d1-013 | 正解が「コード実行を有効にして」なのに、問題文にオフである事実がなかった（Pro などでは既定でオン）。問題文に「コード実行とファイル作成（Create and edit files）はオフ」を足し、解説も合わせた | https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude |
| d1-030 | 解説の「例が1つだと話題まで引きずられる」（公式にない言い方）を、公式の「意図しない型を拾わないよう多様な例を 3〜5個」に直した | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#use-examples-effectively |
| d2-006 | 解説の「長い資料の後半が抜ける典型」（一般論）を削った。答えはこの一般論に依存しない | — |
| d2-012 | 問題文を「Team プランで共有している従来の版の Project」に（新しい版は共有できない）。誤答「Claude の自己点検」の解説が、公式の Reduce hallucinations が書いたあとに根拠を探させる手法を挙げていることと食い違っていたので、「補助の手法だが原因はそのまま、後から拾う手」に直した | https://support.claude.com/en/articles/9517075-what-are-projects 、https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations |
| d3-006 | 正解の選択肢「Project を作り5人に共有する」を「従来の版の Project」に。解説に新しい版（ベータ）は作った本人だけのもので共有できない点を併記 | https://support.claude.com/en/articles/9517075-what-are-projects 、https://support.claude.com/en/articles/9519189-manage-project-visibility-and-sharing |
| d3-015 | 設定の名前「personal preferences」を現行の「Settings の Instructions」に（シークレットチャットの FAQ は profile information〈custom styles, personal preferences〉が参照されると書く） | https://support.claude.com/en/articles/12260368-use-incognito-chats 、https://support.claude.com/en/articles/10185728-understanding-claude-s-personalization-features |
| d3-016 | 解説が「ノートでは」だけを根拠にしていたので、改訂版ガイドの「やり直す・要約する・Project に保存する・メモリに頼るの判断のタイミング」を前に置いた。**未確認**: 「古い誤りに引きずられたらやり直す」という基準そのものはノートの整理で、ヘルプセンターに同じ記述はない | `references/exam-guides/text/CCAO-F_exam-guide_v1.1-2026-12-07_ja.txt` |
| d3-028 | 問題文の Project を「従来の版」に（新しい版は1つの会話で、「Project の中の新しい会話」が成り立たない。過去のチャットの検索の範囲の記述も従来の版の前提） | https://support.claude.com/en/articles/9517075-what-are-projects 、https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context |
| d3-030 | 「部の Project」を「部で共有している従来の版の Project」に | https://support.claude.com/en/articles/9517075-what-are-projects 、https://support.claude.com/en/articles/12260368-use-incognito-chats |
| d1-010 | **未確認（文は変えていない）**: 新しい Claude の体験で Claude が手順を自分で進めることは確認済み。「どこで止めて見せるかを決めるのは依頼する人」はノートの整理（一般知識）。答えはガイドの「ステップ間の検証チェックポイント」で決まる | https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude |

## 確認の結果

`python3 -I question-bank/merge.py` → `python3 -I references/question_bank_check.py question-bank/ccao-f-2026-12.json --list` で 判定: OK、形・アンカー・重複の指摘 0 件（択一で正解が最長 19%）。
