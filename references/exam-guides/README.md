# 公式の試験ガイド（保存版）

取得元: Anthropic Partner Academy（https://anthropic-partners.skilljar.com/page/partner-certifications ）
最終取得日: 2026-12-22（この日に全試験の最新版を取り直し、CCAR-F の v1.2 だけが新しかった。ほかの試験ガイド・利用規約・試験ポリシーは保存済みのファイルとバイト単位で同じ）

## どの版をいつ使うか

| 版 | ファイル名の目印 | 適用 | 備考 |
|---|---|---|---|
| v1.0（2026年7月） | `<CODE>_exam-guide_{ja,en}.pdf` | 初版 | このサイトの「改定前の版」のノートはこの版にもとづく |
| v1.1（2026年11月発効） | `<CODE>_exam-guide_v1.1-2026-11_{ja,en}.pdf` | 〜2026-12-06（CCAR-F は v1.2 の公開まで） | v1.0 とほぼ同じで、体裁の変更が中心。分野・配点・受験料は同じ |
| v1.1（2026-12-07 発効、改訂版） | `<CODE>_exam-guide_v1.1-2026-12-07_{ja,en}.pdf` | **2026-12-07〜**（CCAO-F・CCDV-F・CCAR-P） | 目標・説明・サンプル問題を改訂。70問（採点60問）、シナリオ形式。このサイトの「新試験版」のノートはこの版にもとづく |
| CCAR-F v1.2（2026年12月） | `CCAR-F_exam-guide_v1.2_{ja,en}.pdf` | CCAR-F の現行（2026-12-22 に確認） | 分野・配点・問題数・タスクステートメント・シナリオ・サンプル問題は v1.1 と同じ。出題形式が「択一式および複数選択式」から「シナリオに基づく多肢選択式」（en: Scenario-based multiple-choice items）に変わり、複数選択の記述が消えた。知識とスキルに 3.1（設定ファイルの権限ルールとフック、CLAUDE.md との使い分け）、3.6（`--max-turns`・`--max-budget-usd`・`--system-prompt`・`--append-system-prompt`、REVIEW.md）、5.1（スライディングウィンドウ、ツール定義が消費するコンテキスト）を追加し、出題範囲内のトピックにも足した |
| CCDV-P v1.0（2026年11月） | `CCDV-P_exam-guide_v1.0-2026-11_{ja,en}.pdf` | 新しい試験 | Developer – Professional |

改訂版と現行 v1.1 の表記はどちらも「Version 1.1」なので、発効日（2026年11月 / 2026-12-07）で見分ける。

## ファイル一覧

| 試験 | v1.0 | v1.1（〜12/6） | 改訂版（12/7〜） |
|---|---|---|---|
| CCAO-F | [ja](CCAO-F_exam-guide_ja.pdf) / [en](CCAO-F_exam-guide_en.pdf) | [ja](CCAO-F_exam-guide_v1.1-2026-11_ja.pdf) / [en](CCAO-F_exam-guide_v1.1-2026-11_en.pdf) | [ja](CCAO-F_exam-guide_v1.1-2026-12-07_ja.pdf) / [en](CCAO-F_exam-guide_v1.1-2026-12-07_en.pdf) |
| CCAR-F | [ja](CCAR-F_exam-guide_ja.pdf) / [en](CCAR-F_exam-guide_en.pdf) | [ja](CCAR-F_exam-guide_v1.1-2026-11_ja.pdf) / [en](CCAR-F_exam-guide_v1.1-2026-11_en.pdf) | （12/7 の改定の対象外）。v1.2（2026年12月）: [ja](CCAR-F_exam-guide_v1.2_ja.pdf) / [en](CCAR-F_exam-guide_v1.2_en.pdf) |
| CCAR-P | [ja](CCAR-P_exam-guide_ja.pdf) / [en](CCAR-P_exam-guide_en.pdf) | [ja](CCAR-P_exam-guide_v1.1-2026-11_ja.pdf) / [en](CCAR-P_exam-guide_v1.1-2026-11_en.pdf) | [ja](CCAR-P_exam-guide_v1.1-2026-12-07_ja.pdf) / [en](CCAR-P_exam-guide_v1.1-2026-12-07_en.pdf) |
| CCDV-F | [ja](CCDV-F_exam-guide_ja.pdf) / [en](CCDV-F_exam-guide_en.pdf) | [ja](CCDV-F_exam-guide_v1.1-2026-11_ja.pdf) / [en](CCDV-F_exam-guide_v1.1-2026-11_en.pdf) | [ja](CCDV-F_exam-guide_v1.1-2026-12-07_ja.pdf) / [en](CCDV-F_exam-guide_v1.1-2026-12-07_en.pdf) |
| CCDV-P | — | [ja](CCDV-P_exam-guide_v1.0-2026-11_ja.pdf) / [en](CCDV-P_exam-guide_v1.0-2026-11_en.pdf)（v1.0） | — |

4試験に共通する文書（英語）:
- 認定資格利用規約: [PDF](Certification_Terms_and_Conditions.pdf) / [テキスト](text/Certification_Terms_and_Conditions.txt)
- 認定試験ポリシー: [PDF](Exam_Policy.pdf) / [テキスト](text/Exam_Policy.txt)

## テキスト版について

- `text/` に、各 PDF と同じ名前の `.txt` がある。Claude Code の Read ツールは、この環境では PDF を開けない（poppler が入っていない）ため、参照するときは**テキスト版を読む**。
- 取り出し方: pypdf で抽出 → 私用領域の文字（U+E000〜F8FF、記号や罫線）を除去 → 日本語は文字の間の空白を詰め、康熙部首の字形（「⽐」など）を普通の漢字にそろえる。
- 表の列がくっつくなど、細かい崩れがある。数値や表を引用するときは PDF で確かめる。
- 改訂版の英語テキストから見出しを機械的に抜き出すと、スキルを取りこぼすことがある（実際に起きた）。スキルの一覧は日本語版と突き合わせる。改訂版のスキル数: CCAO-F 21、CCDV-F 24、CCAR-P 39。
