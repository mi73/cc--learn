"""question-bank/*.json の問題を、試験ごとの「問題集」ページ（site/.../question-bank.html）に埋め込む。

使い方:  python3 -I references/build_question_banks.py

- ページの枠（head・上部のバー・サイドナビ・版の帯）は、同じ試験の模擬試験のページ（mock-exam.html。新試験版の CCAO-F・CCDV-F・CCAR-P は共通シナリオ型の mock-exam-story.html）から取る。
  分野とスキル（CCAR-F はタスクステートメント）の定義も模擬試験の DOMAINS・SKILLS（TASKS）をそのまま使う
- 問題のデータは HTML の中に埋め込む（ファイルを開くだけで動くように。fetch は file:// で使えない）
- 解いた記録は localStorage（キー qb-<試験>）に保存する
- 問題集の JSON を直したら、このスクリプトを実行し、続けて build_exports.py で exports/ を作り直す
"""
import json, re, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BANKS = [
    # (問題集, 出力, 模擬試験のページ, 試験の表示名, 保存のキー)
    ('question-bank/ccao-f-2026-12.json', 'site/ccao-f/2026-12/question-bank.html', 'site/ccao-f/2026-12/mock-exam-story.html', 'CCAO-F 新試験版', 'qb-ccao-f-2026-12'),
    ('question-bank/ccar-p-2026-12.json', 'site/ccar-p/2026-12/question-bank.html', 'site/ccar-p/2026-12/mock-exam-story.html', 'CCAR-P 新試験版', 'qb-ccar-p-2026-12'),
    ('question-bank/ccdv-f-2026-12.json', 'site/ccdv-f/2026-12/question-bank.html', 'site/ccdv-f/2026-12/mock-exam-story.html', 'CCDV-F 新試験版', 'qb-ccdv-f-2026-12'),
    ('question-bank/ccdv-p.json', 'site/ccdv-p/question-bank.html', 'site/ccdv-p/mock-exam-story.html', 'CCDV-P', 'qb-ccdv-p'),
    ('question-bank/ccar-f.json', 'site/ccar-f/question-bank.html', 'site/ccar-f/mock-exam.html', 'CCAR-F', 'qb-ccar-f'),
]

STYLE = '''<style>
  /* ---- 問題集（build_question_banks.py が作る） ---- */
  .qb-target { margin: 4px 0 10px; font-size: 14px; font-weight: 600; display: flex; flex-wrap: wrap; gap: 6px 10px; align-items: center; }
  .qb-vbadge { font-size: 12px; font-weight: 800; padding: 2px 10px; border-radius: 99px; color: #fff; background: var(--ink-3); }
  .qb-vbadge.new { background: #d6336c; }
  /* 「問題を解く」と「使い方と説明」のタブ */
  .qb-tabs { display: flex; gap: 4px; border-bottom: 2px solid var(--line); margin: 14px 0 4px; }
  .qb-tabs button { font: inherit; font-size: 14.5px; font-weight: 700; padding: 8px 16px; border: 1px solid transparent; border-bottom: 0; border-radius: 10px 10px 0 0; background: none; color: var(--ink-2); cursor: pointer; margin-bottom: -2px; }
  .qb-tabs button[aria-selected="true"] { background: var(--surface); border-color: var(--line); border-bottom: 2px solid var(--surface); color: var(--accent); }
  .qb-tabs button:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
  .qb-guide-link { font-size: 13px; margin: 4px 0 0; }
  #tab-guide h2 { margin-top: 22px; }
  .qb-panel { background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius); padding: 14px 16px; margin: 14px 0; }
  .qb-filters { display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 10px 14px; }
  .qb-filters label { display: grid; gap: 3px; font-size: 13px; color: var(--ink-2); }
  .qb-filters select { font: inherit; font-size: 14px; padding: 6px 8px; border-radius: 8px; border: 1px solid var(--line); background: var(--bg); color: var(--ink); min-width: 0; width: 100%; }
  .qb-actions { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; margin-top: 12px; }
  .qb-btn { font: inherit; font-size: 14px; padding: 8px 16px; border-radius: 9px; border: 1px solid var(--line); background: var(--surface-2); color: var(--ink); cursor: pointer; }
  .qb-btn.primary { background: var(--accent); border-color: var(--accent); color: #fff; font-weight: 700; }
  .qb-btn:disabled { opacity: .45; cursor: default; }
  .qb-diag { display: flex; flex-wrap: wrap; gap: 4px 12px; align-items: center; margin-top: 14px; padding-top: 12px; border-top: 1px dashed var(--line); font-size: 14px; }
  .qb-diag > span { flex: 1 1 260px; color: var(--muted); }
  .qb-count { font-size: 13px; color: var(--ink-2); }
  .qb-stats { width: 100%; border-collapse: collapse; font-size: 13.5px; }
  .qb-stats td, .qb-stats th { padding: 5px 6px; border-bottom: 1px solid var(--line); text-align: left; }
  .qb-stats td.n { text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }
  .qb-bar { height: 8px; border-radius: 99px; background: var(--surface-2); overflow: hidden; display: flex; min-width: 60px; }
  .qb-bar i { display: block; height: 100%; } .qb-bar i.ok { background: var(--green); } .qb-bar i.ng { background: var(--red); }
  .qb-head { display: flex; flex-wrap: wrap; gap: 6px 12px; align-items: center; font-size: 13px; color: var(--ink-2); margin-bottom: 8px; }
  .qb-head b { color: var(--ink); font-variant-numeric: tabular-nums; }
  .qb-tag { font-size: 12px; padding: 1px 8px; border-radius: 99px; background: var(--surface-2); }
  .qb-tag.multi { background: var(--amber-soft); color: var(--amber); font-weight: 700; }
  .qb-scn { margin: 0 0 10px; font-size: 14px; } .qb-scn summary { cursor: pointer; font-weight: 700; }
  .qb-scn .ctx { background: var(--surface-2); border-radius: 10px; padding: 10px 12px; margin-top: 6px; }
  /* 1問ずつ解くとき: 共通シナリオの問題は、模擬試験と同じく左にシナリオ・右に問題（広い画面） */
  .qb-split { display: grid; grid-template-columns: minmax(0, 1fr); gap: 0 22px; align-items: start; }
  .qb-scnpane { background: var(--violet-soft); border: 1px solid var(--line); border-left: 5px solid var(--violet); border-radius: 12px; padding: 14px 18px; margin: 14px 0 0; font-size: 14.5px; line-height: 1.8; }
  .qb-scnpane .eyebrow2 { font-size: 12.5px; color: var(--violet); font-weight: 700; letter-spacing: .02em; }
  .qb-scnpane h3 { font-size: 17px; margin: 2px 0 2px; }
  .qb-scnpane .co { font-size: 13px; color: var(--ink-3); margin: 0 0 8px; }
  .qb-scnpane .ctx { margin: 0; }
  .qb-scnpane .pos { font-size: 12.5px; color: var(--ink-3); margin: 10px 0 0; border-top: 1px dashed var(--line); padding-top: 8px; }
  @media (min-width: 1100px) {
    .qb-split.has-scn { grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); }
    .qb-split.has-scn .qb-scnpane { position: sticky; top: 76px; }
  }
  @media (max-width: 640px) { .qb-scnpane { padding: 12px 14px; font-size: 14px; } }
  .qb-res { margin-top: 12px; padding: 10px 14px; border-radius: 10px; font-size: 14px; overflow-wrap: anywhere; } /* 解説の中の長い英数字（環境変数名など）を狭い画面で折り返す */
  .qb-res.ok { background: var(--green-soft); } .qb-res.ng { background: var(--red-soft); }
  .qb-res .vd { font-weight: 700; margin-bottom: 4px; }
  .qb-res .vd.ok { color: var(--green); } .qb-res .vd.ng { color: var(--red); }
  .qb-res p { margin: 4px 0; }
  .qb-done li { margin: 4px 0; font-size: 14px; }
  @media (max-width: 640px) { .opt > span { min-width: 0; overflow-wrap: anywhere; } }
  /* 使い方の手順 */
  .qb-steps { list-style: none; padding: 0; margin: 12px 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 8px; counter-reset: qbstep; }
  .qb-steps li { counter-increment: qbstep; background: var(--surface); border: 1px solid var(--line); border-radius: 10px; padding: 8px 10px 8px 40px; position: relative; font-size: 13.5px; line-height: 1.55; }
  .qb-steps li::before { content: counter(qbstep); position: absolute; left: 10px; top: 8px; width: 22px; height: 22px; border-radius: 50%; background: var(--accent); color: #fff; font-weight: 700; font-size: 12.5px; display: grid; place-items: center; }
  .qb-steps b { display: block; color: var(--ink); }
  .qb-filters small { font-size: 12px; color: var(--ink-3); line-height: 1.45; }
  .qb-sel { font-size: 13px; color: var(--ink-2); }
  /* 答え合わせの札（色だけに頼らない） */
  .qb-mark { display: inline-block; font-size: 12px; font-weight: 700; padding: 1px 8px; border-radius: 99px; margin: 0 6px 4px 0; vertical-align: 1px; color: #fff; }
  .qb-mark.ok { background: var(--green); } .qb-mark.you { background: var(--ink-2); } .qb-mark.you.ng { background: var(--red); }
  .qb-marks { display: block; }
  /* 記録 */
  .qb-sum { display: flex; flex-wrap: wrap; gap: 6px 16px; font-size: 14px; margin-bottom: 8px; } .qb-sum b { font-variant-numeric: tabular-nums; }
  .qb-row { display: grid; grid-template-columns: minmax(0, 1fr) auto minmax(80px, 28%); gap: 4px 10px; align-items: center; padding: 6px 0; font-size: 13.5px; }
  .qb-row .n { text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; color: var(--ink-2); }
  .qb-row .n b { color: var(--ink); }
  .qb-dom { border-bottom: 1px solid var(--line); } .qb-dom > summary { cursor: pointer; list-style: none; } .qb-dom > summary::-webkit-details-marker { display: none; }
  .qb-dom > summary .nm::before { content: "▸ "; color: var(--ink-3); } .qb-dom[open] > summary .nm::before { content: "▾ "; }
  .qb-dom > summary .nm { font-weight: 700; }
  .qb-skills { padding: 0 0 6px 16px; } .qb-skills .qb-row { font-size: 13px; padding: 3px 0; }
  .qb-bar.rate i.ok { background: var(--green); }
  .qb-next-box { border-left: 4px solid var(--accent); }
  .qb-review { margin: -4px 0 14px; padding: 10px 14px; border-radius: 10px; background: var(--accent-soft, var(--surface-2)); border-left: 4px solid var(--accent); }
  .qb-review h3 { margin: 0 0 4px; font-size: 15px; }
  .qb-review p { margin: 2px 0; font-size: 14px; }
  .qb-review .qb-actions { margin-top: 8px; }
  .qb-next-box h3 { margin: 0 0 6px; font-size: 15px; }
  .qb-next-box p { margin: 4px 0; font-size: 14px; }
  @media (max-width: 520px) { .qb-row { grid-template-columns: minmax(0, 1fr) auto; } .qb-row .qb-bar { grid-column: 1 / -1; } }
  /* 本番形式（模擬試験の画面の部品は head の枠の CSS を使う。模擬試験で本文の中に置いている部品だけをここに足す） */
  .ex-box h2 { margin-top: 0; }
  .ex-plan { font-size: 13.5px; line-height: 1.7; } .ex-plan b { font-variant-numeric: tabular-nums; }
  .ex-types { margin: 6px 0 0; padding-left: 1.2em; font-size: 13px; color: var(--ink-2); } .ex-types li { margin: 2px 0; }
  .jumpbar { display: flex; gap: 8px; flex-wrap: wrap; align-items: center; margin: -4px 0 14px; }
  .jumpbar .btn { font-size: 13.5px; padding: 6px 14px; }
  .navgrid button.part { border-style: dashed; border-color: var(--ex-acc, var(--blue)); color: var(--ex-acc, var(--blue)); }
  .legend .l-part { border-style: dashed; border-color: var(--ex-acc, var(--blue)); }
  .nextsteps ol { margin: 0; padding-left: 1.4em; display: grid; gap: 8px; font-size: 14.5px; }
  .nextsteps ul { margin: 4px 0 0; padding-left: 1.2em; }
  .bars-note { font-size: 13px; margin: -4px 0 0; }
  .bars .track { position: relative; }
  .bars .track .goal { position: absolute; top: 0; bottom: 0; left: 72%; width: 2px; background: var(--ink); opacity: .55; }
  .otags { display: flex; gap: 6px; flex-wrap: wrap; margin-bottom: 4px; }
  .otag { font-size: 12px; font-weight: 700; padding: 0 8px; border-radius: 99px; border: 1.5px solid; line-height: 1.7; background: var(--bg); }
  .otag.right { color: var(--green); border-color: var(--green); }
  .otag.mine { color: var(--ex-acc, var(--blue)); border-color: var(--ex-acc, var(--blue)); }
  #ex-result .result, #ex-review .qtext { overflow-wrap: anywhere; }
  #ex-qbox { scroll-margin-top: 140px; }
</style>
'''

MAIN = '''<main><div class="content">
  <div class="eyebrow">QUESTION BANK ・ {label}</div>
  <h1>問題集（オリジナル {n}問）</h1>
  <p class="qb-target"><span class="qb-vbadge {vkind}">{vbadge}</span>{vtext}</p>
  <div class="qb-tabs" id="qb-tabs" role="tablist" aria-label="問題集の画面">
    <button type="button" role="tab" id="qb-tab-solve" aria-controls="tab-solve" aria-selected="true">問題を解く</button>
    <button type="button" role="tab" id="qb-tab-guide" aria-controls="tab-guide" aria-selected="false">使い方と説明</button>
  </div>
  <div id="tab-solve" role="tabpanel" aria-labelledby="qb-tab-solve">
  <p class="muted qb-guide-link">はじめての方は、<a href="#guide">使い方と説明</a>を先に読んでください。</p>

  <section id="setup" class="qb-panel" aria-label="出題の設定">
    <div class="qb-review" id="review" aria-live="polite" hidden></div>
    <div class="qb-filters">
      <label>分野<select id="qb-d"></select><small>試験ガイドの分野。（ ）は問題数です。</small></label>
      <label>{skill_label}<select id="qb-s"></select><small>分野の中の細かい項目。分野を選ぶと、その分野のものだけになります。</small></label>
      {scn_select}
      <label>出す問題<select id="qb-pool"><option value="all">すべて</option><option value="new">まだ解いていない問題</option><option value="wrong">前回まちがえた問題</option><option value="due">復習の時期が来た問題</option></select><small>「前回まちがえた」は、最後に解いたときに不正解だった問題です。「復習の時期」は、まちがえた問題は1日後、続けて正解するたびに3日・7日・14日・30日と間隔を空けて出します。</small></label>
      <label>順番<select id="qb-order"><option value="rand">ランダム</option><option value="seq">番号順</option></select><small>番号順は、問題集に載っている順です。</small></label>
      <label>問題数<select id="qb-num"><option value="10">10問</option><option value="20" selected>20問</option><option value="0">全部</option></select><small>途中でやめても、それまでの記録は残ります。</small></label>
    </div>
    <div class="qb-actions"><button class="qb-btn primary" id="qb-start" type="button">この条件で始める</button><span class="qb-count" id="qb-match" aria-live="polite"></span></div>
    <div class="qb-diag" id="diag"><b>はじめての方は診断から</b><span>各分野から2問ずつ、まだ解いていない問題を出します（約<span id="qb-diag-n"></span>問）。終わったら下の「これまでの記録」で、分野ごとの正答率を見てください。</span><button class="qb-btn" id="qb-diag" type="button">診断を始める</button></div>
  </section>

  <section id="practice" hidden>
    <div class="qb-split" id="qb-split">
    <aside class="qb-scnpane" id="qb-scnpane" aria-label="シナリオの前提" hidden></aside>
    <div class="qb-panel">
      <div class="qb-head"><b id="qb-pos"></b><span id="qb-meta"></span></div>
      <div class="qtext" id="qb-q"></div>
      <div class="opts" id="qb-opts"></div>
      <div id="qb-res" aria-live="polite"></div>
      <div class="qb-actions"><button class="qb-btn primary" id="qb-check" type="button" disabled>答え合わせ</button><span class="qb-sel" id="qb-selhint"></span><button class="qb-btn primary" id="qb-next" type="button" hidden>次の問題へ</button><button class="qb-btn" id="qb-quit" type="button">やめて結果を見る</button></div>
    </div>
    </div>
  </section>

  <section id="done" class="qb-panel" hidden>
    <h2 style="margin-top:0">この回の結果</h2>
    <p id="qb-done-sum"></p>
    <ul class="qb-done" id="qb-done-list"></ul>
    <div class="qb-actions"><button class="qb-btn primary" id="qb-again-wrong" type="button">この回でまちがえた問題だけ解き直す</button><button class="qb-btn" id="qb-back" type="button">設定に戻る</button><a href="#stats" class="qb-count">これまでの記録を見る ↓</a></div>
  </section>

  <section id="ex-intro" class="qb-panel ex-box" aria-label="本番形式で解く">
    <h2>本番形式で解く（毎回違う60問・120分）</h2>
    <div class="examfacts">
      <div><b>60問</b><span>配点どおりに毎回引き直し</span></div>
      <div><b>120分</b><span>本番と同じ。一時停止できます</span></div>
      <div><b>まとめて採点</b><span>途中で正誤は出ません</span></div>
      <div><b id="ex-pool-n"></b><span>引く元の問題（問題集＋模擬試験）</span></div>
    </div>
    <p class="muted qb-guide-link">引き方・目安スコアの注意・保存のしかたは<a href="#ex-about">使い方と説明</a>にあります。</p>
    <div class="startbox"><button class="btn primary" id="ex-start" type="button">本番形式を始める（60問・120分）</button><button class="btn" id="ex-resume" type="button" hidden>続きから再開する</button><button class="btn" id="ex-last" type="button" hidden>前回の結果を見る</button><span class="muted" id="ex-resume-info"></span></div>
    <div class="history" id="ex-history"></div>
  </section>

  <section id="stats">
    <h2>これまでの記録</h2>
    <div class="qb-panel qb-next-box" id="qb-advice"></div>
    <p class="muted" style="font-size:13px">各問の最後の解答で数えます（同じ問題を解き直すと、新しい結果で上書きされます）。棒は「解いた問題のうちの正答率」です。分野の行を押すと、{skill_label}ごとの内訳が開きます。</p>
    <div class="qb-panel"><div class="qb-sum" id="qb-sum"></div><div id="qb-stats"></div>
      <div class="qb-actions"><button class="qb-btn" id="qb-reset" type="button">記録をすべて消す</button></div></div>
  </section>

  </div>
  <div id="tab-guide" role="tabpanel" aria-labelledby="qb-tab-guide" hidden>
  <section id="intro">
    <h2 id="guide">使い方</h2>
    <p class="lead">分野・スキルで絞り込んで、1問ずつ解いてすぐに答え合わせをする練習用の問題集です。時間を測って通しで解くなら、毎回違う60問を引く<a href="#ex-intro">本番形式</a>か、{mock_lead}を使ってください。</p>
    <ol class="qb-steps" aria-label="使い方">
      <li><b>絞り込む</b>分野・{skill_label}や「まだ解いていない問題」で、出す問題を選びます。</li>
      <li><b>解く</b>選択肢を選んで「答え合わせ」を押します（2つ選ぶ問題は2つ選んでから）。</li>
      <li><b>解説を読む</b>正解・あなたの答え・解説と、関連するノートへのリンクが出ます。</li>
      <li><b>弱いところを解き直す</b>「問題を解く」の「これまでの記録」で正答率の低い{skill_label}を見つけ、そこだけ解き直します。</li>
    </ol>
    <p class="muted" style="font-size:13px">問題はすべてこのサイトのオリジナルです（本番の問題ではありません）。書き方は改訂版の試験ガイドのサンプルにそろえています。解いた記録は、このブラウザの localStorage にだけ保存されます（ほかの端末やブラウザには引き継がれず、ブラウザのデータを消すと消えます）。{scn_note}</p>
  </section>

  <section id="ex-about">
    <h2>本番形式のしくみ</h2>
    <p id="ex-desc">この問題集の{n}問と<a href="{mock_href}">模擬試験</a>の問題を合わせた中から、<strong>分野の配点どおりの問題数で60問</strong>を毎回ランダムに引きます。直前の回に出た問題はなるべく避けるので、模擬試験の答えを覚えてしまっても、仕上がりを何度でも確かめられます。</p>
    <p class="ex-plan" id="ex-plan"></p>
    <div id="ex-scn-note"></div>
    <div class="callout warn">
      <span class="label">⚠ 目安スコアについて</span>
      <p>目安スコアは、<strong>分野ごとの正答率を試験ガイドの配点（<span id="ex-w"></span>%）で重み付けし、1,000点に換算したサイト独自の目安</strong>です。公式の採点方法（スケールスコアの算出）は公開されておらず、本番の点数とは一致しません。720 の線も「配点で重み付けした正答率 72%」に当たるだけです。</p>
    </div>
    <p class="muted" style="font-size:13px">途中経過と結果はこのブラウザの localStorage に保存され、ページを閉じても続きから再開できます（タイマーは一時停止の状態で戻ります）。「問題を解く」の「これまでの記録」（1問ずつ解いた記録）とは別に保存するので、本番形式で解いても問題集の記録は変わりません。</p>
  </section>
  <p class="src">問題: <code>question-bank/{bank}</code>（{n}問、作成 {checked}）。各問の根拠は、解説の下のノートと公式ドキュメント。分野・配点は試験ガイドにもとづく。</p>
  </div>

  <section id="ex-area" hidden aria-label="本番形式の問題">
    <div class="scoreboard">
      <div class="big"><span class="timer" id="ex-timer">120:00</span><small id="ex-timer-label"> 残り</small></div>
      <button id="ex-pause" type="button">一時停止</button>
      <div class="progress" aria-hidden="true"><i id="ex-pg" style="width:0"></i></div>
      <span class="muted" id="ex-answered"></span>
      <button class="submit" id="ex-submit" type="button">採点する</button>
    </div>
    <div id="ex-paused" class="card paused" hidden>
      <div class="big">⏸ 一時停止中</div>
      <p class="muted">タイマーは止まっています。問題は再開するまで隠しています。</p>
      <div class="startbox" style="justify-content:center"><button class="btn primary" id="ex-unpause" type="button">再開する</button><button class="btn" id="ex-leave" type="button">問題集に戻る（あとで続きから再開できます）</button></div>
    </div>
    <div id="ex-body">
      <div class="navgrid" id="ex-navgrid"></div>
      <div class="legend"><span><i class="l-ans"></i>回答済み</span><span><i class="l-part"></i>選ぶ数が足りない</span><span><i></i>未回答</span><span><i class="l-flag"></i> 見直し</span></div>
      <div class="jumpbar"><button class="btn" id="ex-jump-unans" type="button">次の未回答へ</button><button class="btn" id="ex-jump-flag" type="button">次の見直しへ</button></div>
      <div id="ex-qbox"></div>
    </div>
  </section>

  <section id="ex-result" hidden>
    <h2><span class="num">RESULT</span><span id="ex-result-title">採点結果</span></h2>
    <div class="card" id="ex-scorecard"></div>
    <h3>次にやること</h3>
    <div class="card nextsteps" id="ex-nextsteps"></div>
    <h3>分野ごとの正答率</h3>
    <p class="muted bars-note">棒の色は、正答率 50% 未満が赤、72% 未満が黄です。縦線は 72% の位置で、すべての分野がこの線に届くと目安スコアも 720 以上になります（目安スコアはサイト独自の値です）。右の数は「正解 / 出題数」で、出題数は配点どおりです。</p>
    <div class="bars" id="ex-bars"></div>
    <details>
      <summary>{skill_label}ごとの結果を見る</summary>
      <div class="skilltable-wrap"><table class="skilltable" id="ex-skilltable"></table></div>
    </details>
    <div class="startbox">
      <button class="btn primary" id="ex-retry" type="button">間違えた問題だけ解き直す</button>
      <button class="btn" id="ex-new" type="button">新しく本番形式を始める</button>
      <button class="btn" id="ex-home" type="button">問題集に戻る</button>
    </div>
    <h3 id="ex-review-h">問題と解説</h3>
    <div class="filters" id="ex-filters">
      <button class="btn" type="button" data-f="wrong" aria-pressed="true">間違えた・未回答</button>
      <button class="btn" type="button" data-f="flag" aria-pressed="false">見直しの印</button>
      <button class="btn" type="button" data-f="all" aria-pressed="false">すべて</button>
    </div>
    <div id="ex-review"></div>
  </section>
  <nav class="pager">
    <a href="{mock_href}"><small>← 時間を測って解く</small>模擬試験</a>
    <a class="next" href="cheatsheet.html"><small>おさらい →</small>チートシート</a>
  </nav>
</div></main>
'''

ENGINE = r'''
const STORE = '__STORE__';
const SKEY = Object.keys(SK);
const SKL = '__SKL__';
const $ = id => document.getElementById(id);
// 記録の形: { <問題の id>: { n: 解いた回数, ok: 最後の解答が正解か, t: 時刻, b: 続けて正解した回数（不正解で 0） } }。形の合わない値は読み飛ばす（古い記録や壊れた値で落ちないように）
function load() {
  try {
    const v = JSON.parse(localStorage.getItem(STORE));
    if (!v || typeof v !== 'object' || Array.isArray(v)) return {};
    const out = {};
    Object.keys(v).forEach(k => { const r = v[k]; if (r && typeof r === 'object') out[k] = { n: +r.n || 1, ok: !!r.ok, t: +r.t || 0, b: r.b != null ? Math.max(0, +r.b || 0) : (r.ok ? 1 : 0) }; });
    return out;
  } catch (e) { return {}; }
}
function save() { try { localStorage.setItem(STORE, JSON.stringify(R)); } catch (e) {} }
// 1問の結果を記録する（1問ずつの練習と本番形式の採点の両方から呼ぶ）
function record(id, ok) {
  const prev = R[id] || { n: 0, b: 0 };
  R[id] = { n: prev.n + 1, ok, t: Date.now(), b: ok ? (prev.b || 0) + 1 : 0 };
}
let R = load();
function shuffle(a) { a = a.slice(); for (let k = a.length - 1; k > 0; k--) { const r = Math.floor(Math.random() * (k + 1)); [a[k], a[r]] = [a[r], a[k]]; } return a; }
// 問題文の最後の1文（設問文）を別の段落に分ける（模擬試験と同じ処理）
function qHtml(q) {
  const cut = []; let pre = false; let depth = 0, tag = false;
  for (let i = 0; i < q.length; i++) {
    const c = q[i];
    // コード（<pre>）の中は文の区切りに数えず、コードの終わりを区切りにする
    if (q.startsWith('<pre', i)) pre = true;
    if (q.startsWith('</pre>', i)) { pre = false; cut.push(i + 6); i += 5; continue; }
    if (pre) continue;
    if (c === '<') tag = true; else if (c === '>') tag = false;
    else if (!tag && c === '「') depth++; else if (!tag && c === '」') depth = Math.max(0, depth - 1);
    else if (!tag && depth === 0 && c === '。' && i < q.length - 1) cut.push(i + 1);
  }
  let k = cut.length - 1;
  if (k >= 0 && /^\s*(<[^>]+>)*\s*[0-9０-９２-５]+つ(<\/[^>]+>)*選んでください。\s*$/.test(q.slice(cut[k]))) k--;
  if (k < 0) return `<p class="ask">${q}</p>`;
  // <p> の中に <pre> は置けないので、コードの前後で段落を閉じて開き直す
  const head = `<p>${q.slice(0, cut[k])}</p>`.replace(/<pre>/g, '</p><pre>').replace(/<\/pre>/g, '</pre><p>').replace(/<p>\s*<\/p>/g, '');
  return `${head}<p class="ask">${q.slice(cut[k])}</p>`;
}
const skillOf = q => SK[q.s] || { d: q.d, name: q.s, page: '' };
const skName = k => `${(SK[k] && SK[k].no) || k} ${(SK[k] && SK[k].name) || ''}`.trim();
const isMulti = q => q.multi || q.a.length > 1;
const pct = (a, b) => b ? Math.round(a / b * 100) : 0;

// ---- 設定 ----
function fillSkills() {
  const d = $('qb-d').value;
  $('qb-s').innerHTML = '<option value="">すべて</option>' + SKEY.filter(k => !d || String(SK[k].d) === d)
    .filter(k => BANK.some(q => q.s === k)).map(k => `<option value="${k}">${skName(k)}（${BANK.filter(q => q.s === k).length}問）</option>`).join('');
}
function pool() {
  const d = $('qb-d').value, s = $('qb-s').value, p = $('qb-pool').value, c = $('qb-c') ? $('qb-c').value : '';
  return BANK.filter(q => (!d || String(q.d) === d) && (!s || q.s === s) && (!c || (c === '*' ? !!q.c : q.c === c))
    && (p === 'all' || (p === 'new' && !R[q.id]) || (p === 'wrong' && R[q.id] && !R[q.id].ok) || (p === 'due' && isDue(q.id))));
}
// 復習の時期: まちがえた問題は1日後。続けて正解するたびに、3日・7日・14日・30日と間隔を広げて出す（間隔を空けて思い出すため）
const DAY = 86400000, GAPS = [1, 3, 7, 14, 30];
function dueAt(id) { const r = R[id]; return r ? r.t + GAPS[Math.min(r.ok ? r.b : 0, GAPS.length - 1)] * DAY : Infinity; }
function isDue(id) {
  return dueAt(id) <= Date.now();
}
function updateMatch() {
  const n = pool().length, num = +$('qb-num').value, p = $('qb-pool').value;
  const take = num ? Math.min(num, n) : n;
  let msg = `条件に合う問題: ${n}問`;
  if (n) msg += take < n ? ` → このうち ${take}問を出します` : ` → ${take}問を出します`;
  else if (p === 'wrong') msg += '（この条件で、最後に不正解だった問題はまだありません）';
  else if (p === 'new') msg += '（この条件の問題は、すべて一度は解いています）';
  else if (p === 'due') msg += '（この条件で、復習の時期が来た問題はまだありません）';
  $('qb-match').textContent = msg; $('qb-start').disabled = !n;
}
$('qb-d').innerHTML = '<option value="">すべて</option>' + Object.keys(DOMAINS).map(k => `<option value="${k}">分野${k} ${DOMAINS[k].name}（${BANK.filter(q => String(q.d) === k).length}問）</option>`).join('');
if ($('qb-c')) $('qb-c').innerHTML = '<option value="">すべて</option>' + (Object.keys(MSCN).length || BANK.every(q => q.c) ? '' : `<option value="*">共通シナリオの問題だけ（${BANK.filter(q => q.c).length}問）</option>`) + Object.keys(SCN).map(k => `<option value="${k}">${k} ${SCN[k].name}</option>`).join('');
fillSkills();
['qb-d', 'qb-s', 'qb-pool', 'qb-c', 'qb-num'].forEach(id => $(id) && $(id).addEventListener('change', () => { if (id === 'qb-d') fillSkills(); updateMatch(); }));
updateMatch();
// 記録の「解き直す」ボタンから、条件を入れて設定の画面を開く（すぐには始めない。条件を確かめてから始められるように）
function preset(o) {
  if (run) { if (!confirm('解いている途中の回をやめて、条件を変えます。よろしいですか？（ここまでの記録は残ります）')) return; }
  $('qb-d').value = o.d || ''; fillSkills(); $('qb-s').value = o.s || '';
  if ($('qb-c')) $('qb-c').value = '';
  $('qb-pool').value = o.pool || 'all';
  back();
  $('setup').scrollIntoView({ block: 'start' });
  $('qb-start').focus({ preventScroll: true });
}

// ---- 出題 ----
let run = null;
function start(list) {
  run = { list, i: 0, res: [] };
  $('setup').hidden = true; $('done').hidden = true; $('practice').hidden = false;
  document.body.classList.add('answering'); // 解答中は左の目次を隠す
  show();
}
$('qb-start').addEventListener('click', () => {
  let l = pool();
  // シナリオで絞ったときは、シナリオの順番だけを入れ替え、シナリオの中はストーリーの順のままにする
  if ($('qb-order').value === 'rand') l = ($('qb-c') && $('qb-c').value) || IS_STORY ? shuffle([...new Set(l.map(q => q.c))]).flatMap(c => l.filter(q => q.c === c)) : shuffle(l);
  const n = +$('qb-num').value; if (n) l = l.slice(0, n);
  start(l);
});
// 今日の復習: まちがえた問題を先に、そのあと間隔の来た正解の問題を、時期の古い順に最大20問
function dueList() {
  const due = BANK.filter(q => isDue(q.id));
  const by = (a, b) => dueAt(a.id) - dueAt(b.id);
  return due.filter(q => !R[q.id].ok).sort(by).concat(due.filter(q => R[q.id].ok).sort(by));
}
function renderReview() {
  const box = $('review'); if (!box) return;
  const list = dueList(), wrong = list.filter(q => !R[q.id].ok).length;
  if (!Object.keys(R).length) { box.hidden = true; return; }
  box.hidden = false;
  if (list.length) {
    box.innerHTML = `<h3>今日の復習: ${list.length}問</h3><p>まちがえた問題 ${wrong}問と、正解してから間隔が来た問題 ${list.length - wrong}問です。まちがえた問題から先に出します。</p><div class="qb-actions"><button class="qb-btn primary" id="qb-review" type="button">復習を始める（${Math.min(20, list.length)}問）</button></div>`;
    $('qb-review').addEventListener('click', () => start(dueList().slice(0, 20)));
  } else {
    const next = Math.min(...BANK.filter(q => R[q.id]).map(q => dueAt(q.id)));
    const d = new Date(next), soon = BANK.filter(q => R[q.id] && dueAt(q.id) <= next + DAY).length;
    box.innerHTML = `<h3>今日の復習: なし</h3><p>復習の時期が来た問題はありません。次は <strong>${d.getMonth() + 1}月${d.getDate()}日</strong>ごろから ${soon}問です。新しい問題を解きましょう。</p>`;
  }
}
// 診断: 分野ごとに2問。まだ解いていない問題から選び、足りなければ解いた問題からも選ぶ
function diagList() {
  return Object.keys(DOMAINS).flatMap(k => {
    const qs = BANK.filter(q => String(q.d) === k);
    const fresh = shuffle(qs.filter(q => !R[q.id])), old = shuffle(qs.filter(q => R[q.id]));
    return fresh.concat(old).slice(0, 2);
  });
}
$('qb-diag-n').textContent = Object.keys(DOMAINS).length * 2;
$('qb-diag').addEventListener('click', () => start(diagList()));
function selHint(q) {
  const need = isMulti(q) ? q.a.length : 1;
  $('qb-selhint').textContent = need > 1 ? `選んだ数: ${run.sel.length} / ${need}` : (run.sel.length ? '' : '選択肢を1つ選んでください');
}
function show() {
  const q = run.list[run.i], sk = skillOf(q);
  run.order = shuffle(q.o.map((_, k) => k)); run.sel = [];
  $('qb-pos').textContent = `${run.i + 1} / ${run.list.length}`;
  $('qb-meta').innerHTML = `<span class="qb-tag">分野${q.d}</span><span class="qb-tag">${sk.no || q.s} ${sk.name}</span>` + (isMulti(q) ? '<span class="qb-tag multi">2つ選ぶ</span>' : '') + (R[q.id] ? `<span class="qb-tag">前回 ${R[q.id].ok ? '○ 正解' : '× 不正解'}</span>` : '');
  // 共通シナリオの問題: 左にシナリオの前提（狭い画面では問題の上）
  const sc = q.c && SCN[q.c], inScn = sc ? run.list.map((x, k) => x.c === q.c ? k : -1).filter(k => k >= 0) : [];
  $('qb-split').classList.toggle('has-scn', !!sc); $('qb-scnpane').hidden = !sc;
  $('qb-scnpane').innerHTML = sc ? `<div class="eyebrow2">シナリオ ${q.c}</div><h3>${sc.name}</h3>${sc.co ? `<p class="co">${sc.co}</p>` : ''}<p class="ctx">${sc.ctx}</p><p class="pos">この回の、このシナリオの ${inScn.indexOf(run.i) + 1} / ${inScn.length} 問目</p>` : '';
  $('qb-q').innerHTML = qHtml(q.q);
  $('qb-opts').innerHTML = run.order.map((k, j) => `<button class="opt" type="button" data-k="${k}" aria-pressed="false"><span class="key">${'ABCDE'[j]}</span><span>${q.o[k]}</span></button>`).join('');
  $('qb-res').innerHTML = ''; $('qb-check').hidden = false; $('qb-check').disabled = true; $('qb-next').hidden = true; $('qb-selhint').hidden = false;
  selHint(q);
  $('qb-opts').querySelectorAll('.opt').forEach(b => b.addEventListener('click', () => {
    const k = +b.dataset.k, need = isMulti(q) ? q.a.length : 1;
    if (need === 1) run.sel = [k];
    else if (run.sel.includes(k)) run.sel = run.sel.filter(x => x !== k);
    else if (run.sel.length < need) run.sel.push(k);
    $('qb-opts').querySelectorAll('.opt').forEach(x => { const on = run.sel.includes(+x.dataset.k); x.classList.toggle('sel', on); x.setAttribute('aria-pressed', on); });
    $('qb-check').disabled = run.sel.length !== need;
    selHint(q);
  }));
  $('practice').scrollIntoView({ block: 'start' });
}
$('qb-check').addEventListener('click', () => {
  const q = run.list[run.i], sk = skillOf(q);
  const ok = run.sel.length === q.a.length && run.sel.every(k => q.a.includes(k));
  $('qb-opts').querySelectorAll('.opt').forEach(b => {
    const k = +b.dataset.k, isA = q.a.includes(k), mine = run.sel.includes(k); b.disabled = true;
    if (isA) b.classList.add('is-answer'); else if (mine) b.classList.add('is-wrong');
    if (isA || mine) b.lastElementChild.insertAdjacentHTML('afterbegin', `<span class="qb-marks">${isA ? '<span class="qb-mark ok">✓ 正解</span>' : ''}${mine ? `<span class="qb-mark you ${isA ? '' : 'ng'}">${isA ? 'あなたの答え' : '× あなたの答え'}</span>` : ''}</span>`);
  });
  record(q.id, ok); save();
  run.res.push({ q, ok });
  const link = sk.page ? `<p><a href="${sk.page}${q.l || ''}">ノートで確認する: ${sk.no || q.s} ${sk.name} →</a></p>` : '';
  $('qb-res').innerHTML = `<div class="qb-res ${ok ? 'ok' : 'ng'}"><div class="vd ${ok ? 'ok' : 'ng'}">${ok ? '○ 正解' : '× 不正解'}</div><p>${q.e.replace(/^決め手/, '<strong>決め手</strong>').replace('ほかの案: ', '<br><strong>ほかの案:</strong> ')}</p>${link}</div>`;
  $('qb-check').hidden = true; $('qb-selhint').hidden = true; $('qb-next').hidden = false;
  $('qb-next').textContent = run.i + 1 < run.list.length ? `次の問題へ（${run.i + 2} / ${run.list.length}）` : 'この回の結果を見る';
  $('qb-next').focus({ preventScroll: true });
  renderStats();
});
$('qb-next').addEventListener('click', () => { run.i++; if (run.i < run.list.length) show(); else finish(); });
$('qb-quit').addEventListener('click', () => { if (run.res.length) finish(); else back(); });
function finish() {
  $('practice').hidden = true; $('done').hidden = false; document.body.classList.remove('answering');
  const ok = run.res.filter(r => r.ok).length;
  $('qb-done-sum').textContent = `${run.res.length}問中 ${ok}問 正解（${pct(ok, run.res.length)}%）` + (run.res.length < run.list.length ? `。予定の ${run.list.length}問のうち、${run.res.length}問で終えました。` : '');
  const wrong = run.res.filter(r => !r.ok);
  $('qb-done-list').innerHTML = wrong.length ? wrong.map(r => { const sk = skillOf(r.q); return `<li>× 分野${r.q.d}・${sk.no || r.q.s} ${sk.name}${sk.page ? ` — <a href="${sk.page}${r.q.l || ''}">ノートで確認する</a>` : ''}</li>`; }).join('') : '<li>まちがえた問題はありません。</li>';
  $('qb-again-wrong').disabled = !wrong.length;
  $('qb-again-wrong').onclick = () => start(shuffle(wrong.map(r => r.q)));
  run = null;
  $('done').scrollIntoView({ block: 'start' });
}
function back() { run = null; $('practice').hidden = true; $('done').hidden = true; $('setup').hidden = false; document.body.classList.remove('answering'); updateMatch(); }
$('qb-back').addEventListener('click', back);

// ---- 記録 ----
function tally(qs) { const done = qs.filter(q => R[q.id]), ok = done.filter(q => R[q.id].ok).length; return { all: qs.length, done: done.length, ok }; }
function row(name, t, cls) {
  const rate = t.done ? `<b>${pct(t.ok, t.done)}%</b>（${t.ok}/${t.done}）` : '<span>—</span>';
  return `<div class="qb-row ${cls || ''}"><span class="nm">${name}</span><span class="n">正答率 ${rate}・解いた ${t.done}/${t.all}</span><div class="qb-bar rate" role="img" aria-label="正答率 ${t.done ? pct(t.ok, t.done) + '%' : 'まだ解いていません'}"><i class="ok" style="width:${t.done ? t.ok / t.done * 100 : 0}%"></i><i class="ng" style="width:${t.done ? (t.done - t.ok) / t.done * 100 : 0}%"></i></div></div>`;
}
function renderStats() {
  const T = tally(BANK);
  $('qb-sum').innerHTML = `<span>解いた問題 <b>${T.done} / ${T.all}</b></span><span>正答率 <b>${T.done ? pct(T.ok, T.done) + '%' : '—'}</b></span><span>最後に不正解だった問題 <b>${T.done - T.ok}</b></span>`;
  const open = new Set([...document.querySelectorAll('#qb-stats details[open]')].map(x => x.dataset.d));
  $('qb-stats').innerHTML = Object.keys(DOMAINS).map(k => {
    const qs = BANK.filter(q => String(q.d) === k);
    const sks = SKEY.filter(s => qs.some(q => q.s === s));
    return `<details class="qb-dom" data-d="${k}" ${open.has(k) ? 'open' : ''}><summary>${row(`分野${k} ${DOMAINS[k].name}`, tally(qs))}</summary><div class="qb-skills">${sks.map(s => row(skName(s), tally(qs.filter(q => q.s === s)))).join('')}</div></details>`;
  }).join('');
  $('qb-reset').disabled = !T.done;
  renderReview();
  renderAdvice(T);
}
// 次にやること: 解いた数が2問以上のスキルのうち、正答率が一番低いもの
function renderAdvice(T) {
  const box = $('qb-advice');
  if (!T.done) {
    box.innerHTML = `<h3>次にやること</h3><p>まだ記録はありません。まずは分野を1つ選んで、10問ほど解いてみてください。解き終えると、ここに一番弱い${SKL}が出ます。</p>`;
    return;
  }
  const cand = SKEY.map(s => ({ s, t: tally(BANK.filter(q => q.s === s)) })).filter(x => x.t.done >= 2 && x.t.ok < x.t.done)
    .sort((a, b) => a.t.ok / a.t.done - b.t.ok / b.t.done || (b.t.done - b.t.ok) - (a.t.done - a.t.ok));
  const left = T.all - T.done;
  let html = '<h3>次にやること</h3>';
  if (cand.length) {
    const w = cand[0], sk = SK[w.s] || {}, wrongN = w.t.done - w.t.ok;
    html += `<p>一番弱い${SKL}は <strong>分野${sk.d}・${skName(w.s)}</strong> です（正答率 ${pct(w.t.ok, w.t.done)}%、${w.t.done}問中 ${w.t.ok}問 正解）。解説とノートを読み直してから、まちがえた問題を解き直しましょう。</p>`
      + `<div class="qb-actions"><button class="qb-btn primary" type="button" data-pre="wrong" data-s="${w.s}">この${SKL}のまちがえた問題（${wrongN}問）を解き直す</button>`
      + (w.t.all > w.t.done ? `<button class="qb-btn" type="button" data-pre="new" data-s="${w.s}">この${SKL}のまだ解いていない問題（${w.t.all - w.t.done}問）</button>` : '')
      + (sk.page ? `<a class="qb-count" href="${sk.page}">ノートを読む →</a>` : '') + '</div>';
  } else if (T.done > T.ok) {
    html += `<p>最後に不正解だった問題が ${T.done - T.ok}問あります（どの${SKL}も解いた数が少ないため、弱いところはまだ決められません）。</p><div class="qb-actions"><button class="qb-btn primary" type="button" data-pre="wrong" data-s="">まちがえた問題を解き直す</button></div>`;
  } else {
    html += `<p>解いた問題は、最後の解答がすべて正解です。${left ? `まだ解いていない問題が ${left}問あります。` : ''}</p>` + (left ? '<div class="qb-actions"><button class="qb-btn primary" type="button" data-pre="new" data-s="">まだ解いていない問題に進む</button></div>' : '');
  }
  box.innerHTML = html;
  box.querySelectorAll('[data-pre]').forEach(b => b.addEventListener('click', () => { const s = b.dataset.s; preset({ d: s ? String(SK[s].d) : '', s, pool: b.dataset.pre }); }));
}
$('qb-reset').addEventListener('click', () => {
  const n = Object.keys(R).length;
  if (confirm(`この問題集の記録（${n}問ぶん）をすべて消します。元には戻せません。よろしいですか？`)) { R = {}; try { localStorage.removeItem(STORE); } catch (e) {} renderStats(); updateMatch(); }
});
renderStats();
// ======== 本番形式: 問題集＋模擬試験の問題から、分野の配点どおりに60問を毎回引く（画面・採点は模擬試験と同じ考え方） ========
const EX_STORE = STORE + '-exam';  // 問題集の記録（STORE）とは別のキーに保存する
const IS_ARF = Object.keys(MSCN).length > 0;
// 共通シナリオ型（CCAO-F・CCDV-F・CCAR-P 新試験と CCDV-P）: 本番の形（500〜600字ほどのシナリオ1つに5〜6問、70問・120分。CCDV-P は一部が2つ選ぶ）にそろえ、シナリオ単位で引く
const IS_STORY = !IS_ARF && Object.keys(MSCN_X).length > 0;
const EX_N = IS_STORY ? 70 : 60, EX_SEC = 120 * 60, KEYS = 'ABCDEF', SEC_PER_Q = 100;
const DKEYS = Object.keys(DOMAINS);
const exFmt = sec => { sec = Math.max(0, Math.round(sec)); return `${String(Math.floor(sec / 60)).padStart(2, '0')}:${String(sec % 60).padStart(2, '0')}`; };
// 模擬試験の問題には id がないので、問題文から短い id を作る（模擬試験の並びが変わっても、保存した回の問題を取り違えないように）
const hashId = t => { let h = 5381; for (let i = 0; i < t.length; i++) h = (h * 33 ^ t.charCodeAt(i)) >>> 0; return h.toString(36); };
const EXQ = {};
BANK.forEach(q => { EXQ[q.id] = Object.assign({}, q, { src: 'bank' }); });
MQ.forEach(q => { const sk = SK[q.s]; if (!sk) return; const id = 'mock-' + hashId(q.q); EXQ[id] = Object.assign({}, q, { id, d: sk.d, c: q.c != null ? 'M' + q.c : undefined, src: 'mock' }); });
const EXALL = Object.values(EXQ);
// CCAR-F のシナリオ: 問題集の S01・S02 は模擬試験のシナリオ1と同じ種類（サポート）、S03・S04 はシナリオ2（Claude Code での開発）…のように、
// 番号の2つずつが模擬試験の6つの種類に当たる（S13 以降はシナリオの type で種類を持つ）。本番と同じく6種類から4つを抽選し、種類ごとにどれか1つのシナリオを使う
const EXSCN = {};
Object.keys(SCN).forEach(k => { EXSCN[k] = { name: SCN[k].name, ctx: SCN[k].ctx, src: '問題集', type: SCN[k].type || String(Math.ceil(parseInt(k.replace(/\D/g, ''), 10) / 2)) }; });
Object.keys(MSCN_X).forEach(k => { EXSCN['M' + k] = { name: MSCN_X[k].name + (MSCN_X[k].co ? `・${MSCN_X[k].co}` : ''), ctx: MSCN_X[k].ctx, src: '模擬試験', type: String(k) }; });
Object.keys(MSCN).forEach(k => { EXSCN['M' + k] = { name: MSCN[k].name + (MSCN[k].co ? `（${MSCN[k].co}）` : ''), ctx: MSCN[k].ctx, src: '模擬試験', type: String(k) }; });
// 分野ごとの問題数: 60 × 配点 を最大剰余法で整数にする
const EX_T = (() => {
  const W = DKEYS.reduce((s, k) => s + DOMAINS[k].w, 0), raw = DKEYS.map(k => ({ k, v: EX_N * DOMAINS[k].w / W })), t = {};
  raw.forEach(r => { t[r.k] = Math.floor(r.v); });
  let rest = EX_N - DKEYS.reduce((s, k) => s + t[k], 0);
  raw.slice().sort((a, b) => (b.v % 1) - (a.v % 1) || DOMAINS[b.k].w - DOMAINS[a.k].w).forEach(r => { if (rest > 0) { t[r.k]++; rest--; } });
  return t;
})();

// 状態: run = 進行中または直近の回（mode: full / retry、ids = 問題の id、ans・perm・flag は id ごと）、history = 本番形式の回の記録
function exLoad() {
  let o = {};
  try { const v = JSON.parse(localStorage.getItem(EX_STORE)); if (v && typeof v === 'object' && !Array.isArray(v)) o = v; } catch (e) {}
  o.history = Array.isArray(o.history) ? o.history.filter(h => h && typeof h === 'object') : [];
  const r = o.run;
  // 問題集を作り直して問題がなくなった、などで形の合わない回は捨てる
  if (!r || typeof r !== 'object' || !Array.isArray(r.ids) || !r.ids.length || !r.perm
      || !r.ids.every(id => EXQ[id] && Array.isArray(r.perm[id]) && r.perm[id].length === EXQ[id].o.length)) o.run = null;
  else {
    r.ans = r.ans && typeof r.ans === 'object' ? r.ans : {}; r.flag = Array.isArray(r.flag) ? r.flag.filter(id => EXQ[id]) : [];
    r.elapsed = +r.elapsed || 0; r.cur = Math.max(0, Math.min(r.ids.length - 1, +r.cur || 0));
  }
  return o;
}
function exSave() { try { localStorage.setItem(EX_STORE, JSON.stringify(EX)); } catch (e) {} }
let EX = exLoad(), exTicking = null, exLastTick = 0, exFilter = 'wrong';

// ---- 出題 ----
// 候補から n 問を選ぶ。直前の回に出た問題は後回しにし、まず別々のスキルから1問ずつ取ってから残りを埋める
function exPick(cands, n, prev) {
  const order = shuffle(cands).sort((a, b) => prev.has(a.id) - prev.has(b.id)), out = [], seen = new Set();
  order.forEach(q => { if (out.length < n && !seen.has(q.s)) { seen.add(q.s); out.push(q); } });
  order.forEach(q => { if (out.length < n && !out.includes(q)) out.push(q); });
  return out;
}
function exDrawFlat(prev) {
  return { ids: shuffle(DKEYS.flatMap(d => exPick(EXALL.filter(q => String(q.d) === d), EX_T[d], prev).map(q => q.id))), scn: null };
}
// CCAR-F: 4つのシナリオに、分野ごとの問題数を割り振る（1シナリオ 13〜17問）。割り振れない組み合わせは null
const AV = (c, d) => EXALL.filter(q => q.c === c && String(q.d) === d).length;
function exAlloc(sc) {
  const x = {}, tot = {}, av = {};
  sc.forEach(c => { x[c] = {}; tot[c] = 0; av[c] = {}; DKEYS.forEach(d => { x[c][d] = 0; av[c][d] = AV(c, d); }); });
  const slack = d => sc.reduce((s, c) => s + av[c][d], 0) - EX_T[d];
  for (const d of DKEYS.slice().sort((a, b) => slack(a) - slack(b))) {
    for (let k = 0; k < EX_T[d]; k++) {
      const cand = sc.filter(c => x[c][d] < av[c][d] && tot[c] < 17);
      if (!cand.length) return null;
      const m = Math.min(...cand.map(c => tot[c])), mins = cand.filter(c => tot[c] === m), c = mins[Math.floor(Math.random() * mins.length)];
      x[c][d]++; tot[c]++;
    }
  }
  return sc.every(c => tot[c] >= 13) ? x : null;
}
function exDrawScn(prev, prevScn) {
  const byT = {};
  Object.keys(EXSCN).forEach(c => { (byT[EXSCN[c].type] = byT[EXSCN[c].type] || []).push(c); });
  const types = Object.keys(byT), combos = [];
  const prod = (ts, i, acc) => { if (i === ts.length) combos.push(acc); else byT[ts[i]].forEach(c => prod(ts, i + 1, acc.concat(c))); };
  const choose = (st, acc) => { if (acc.length === 4) prod(acc, 0, []); else for (let i = st; i < types.length; i++) choose(i + 1, acc.concat(types[i])); };
  choose(0, []);
  // 組み合わせを混ぜ、直前の回と重なるシナリオが少ない順に並べて、配点どおりに割り振れる最初のものを使う
  const shared = sc => sc.filter(c => prevScn.includes(c)).length;
  let pick = null;
  for (const sc of shuffle(combos).sort((a, b) => shared(a) - shared(b))) {
    let x = null; for (let t = 0; t < 4 && !x; t++) x = exAlloc(sc);
    if (x) { pick = { sc, x }; break; }
  }
  if (!pick) { // 配点どおりにできない場合（問題のデータが変わったときの保険）: シナリオごとに15問
    const sc = shuffle(combos)[0];
    return { ids: sc.flatMap(c => shuffle(EXALL.filter(q => q.c === c)).slice(0, 15).map(q => q.id)), scn: sc };
  }
  const order = shuffle(pick.sc);
  return { ids: order.flatMap(c => shuffle(DKEYS.flatMap(d => exPick(EXALL.filter(q => q.c === c && String(q.d) === d), pick.x[c][d], prev)))).map(q => q.id), scn: order };
}
// 共通シナリオ型: シナリオの組み合わせを何度も試し、合計が 66〜73問で、分野の問題数が配点（EX_T）に一番近いものを選ぶ。直前の回のシナリオはなるべく避ける
function exDrawStory(prevScn) {
  const byC = {}; EXALL.forEach(q => { if (q.c && EXSCN[q.c]) (byC[q.c] = byC[q.c] || []).push(q); });
  const cs = Object.keys(byC); let best = null;
  for (let t = 0; t < 4000; t++) {
    const pick = [], cnt = {}; let n = 0;
    for (const c of shuffle(cs)) { if (n >= 66) break; if (n + byC[c].length > 73) continue; pick.push(c); n += byC[c].length; byC[c].forEach(q => { cnt[q.d] = (cnt[q.d] || 0) + 1; }); }
    if (n < 66) continue;
    const score = DKEYS.reduce((s, d) => s + Math.abs((cnt[d] || 0) - EX_T[d]), 0) + 2 * pick.filter(c => prevScn.includes(c)).length;
    if (!best || score < best.score) best = { pick, score };
  }
  if (!best) { const pick = shuffle(cs); return { ids: pick.flatMap(c => byC[c].map(q => q.id)), scn: pick }; }
  // シナリオの中は、ストーリーの順（問題集・模擬試験に載っている順）のまま
  return { ids: best.pick.flatMap(c => byC[c].map(q => q.id)), scn: best.pick };
}
function exNewRun(mode, ids, scn) {
  EX.run = { mode, ids, scn: scn || null, cur: 0, ans: {}, flag: [], tq: {}, elapsed: 0, paused: false, done: false,
    // 選択肢の並びは回ごとに決めて保存する（再読み込みで正解の位置が変わらないように）
    perm: Object.fromEntries(ids.map(id => [id, shuffle(EXQ[id].o.map((_, j) => j))])) };
  exSave(); exShowExam();
}
function exStartFull() {
  if (EX.run && !EX.run.done && !confirm('途中の本番形式の回を消して、新しく始めますか？')) return;
  if (run) back(); // 1問ずつの練習の途中なら終える（記録は残る）
  const last = EX.run && EX.run.mode === 'full' ? EX.run : (EX.lastFull || null);
  const prev = new Set(last ? last.ids : []), prevScn = last && Array.isArray(last.scn) ? last.scn : [];
  const draw = IS_ARF ? exDrawScn(prev, prevScn) : IS_STORY ? exDrawStory(prevScn) : exDrawFlat(prev);
  EX.lastFull = { ids: draw.ids, scn: draw.scn };
  exFilter = 'wrong'; exNewRun('full', draw.ids, draw.scn);
}
const exOk = id => { const a = EX.run.ans[id] || [], q = EXQ[id]; return a.length === q.a.length && q.a.every(k => a.includes(k)); };
const exNav = id => { const k = (EX.run.ans[id] || []).length; return k === 0 ? '' : k >= EXQ[id].a.length ? 'ans' : 'part'; };
const exNeeds = id => exNav(id) !== 'ans';
const exAnswered = () => EX.run.ids.filter(id => !exNeeds(id)).length;
const exScns = r => (r.scn || []).filter(c => r.ids.some(id => EXQ[id].c === c));
const exSk = q => SK[q.s] || { d: q.d, name: q.s, page: '' };

// ---- タブ（「問題を解く」と「使い方と説明」） ----
function qbTab(t, focus) {
  ['solve', 'guide'].forEach(k => { const on = k === t; $('qb-tab-' + k).setAttribute('aria-selected', on); $('qb-tab-' + k).tabIndex = on ? 0 : -1; $('tab-' + k).hidden = !on; });
  // 1問ずつ解いている途中だけ左の目次を隠す（説明のタブを開いたら戻す）
  document.body.classList.toggle('answering', t === 'solve' && !!run && !$('practice').hidden);
  if (focus) $('qb-tab-' + t).focus();
}
['solve', 'guide'].forEach(k => $('qb-tab-' + k).addEventListener('click', () => qbTab(k, false)));
$('qb-tabs').addEventListener('keydown', e => { if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') { e.preventDefault(); qbTab($('qb-tab-solve').getAttribute('aria-selected') === 'true' ? 'guide' : 'solve', true); } });
// ページ内リンク（目次・本文）の行き先が閉じたタブの中なら、そのタブを開いてから移る
function qbGoHash(h) {
  const el = h && h.length > 1 && document.getElementById(decodeURIComponent(h.slice(1)));
  if (!el || $('qb-tabs').hidden) return false;
  const pane = el.closest('#tab-solve, #tab-guide');
  if (pane) qbTab(pane.id === 'tab-guide' ? 'guide' : 'solve', false);
  el.scrollIntoView({ block: 'start' }); return true;
}
document.addEventListener('click', e => { const a = e.target.closest('a[href^="#"]'); if (a && qbGoHash(a.getAttribute('href'))) { e.preventDefault(); history.replaceState(null, '', a.getAttribute('href')); } });
if (location.hash) setTimeout(() => qbGoHash(location.hash), 0);

// ---- 画面の切り替え（home = 問題集のページ、exam = 解いている途中、result = 採点結果） ----
function exView(v) {
  document.body.classList.toggle('answering', v === 'exam'); // 解答中は左の目次を隠す
  ['intro', 'ex-intro', 'setup', 'stats'].forEach(id => { $(id).hidden = v !== 'home'; });
  if (v !== 'home') { $('practice').hidden = true; $('done').hidden = true; }
  // 解いている途中と採点結果では、タブとタブの中身を隠す（戻るときは「問題を解く」を開く）
  $('qb-tabs').hidden = v !== 'home'; $('tab-solve').hidden = v !== 'home'; $('tab-guide').hidden = true;
  if (v === 'home') qbTab('solve', false);
  $('ex-area').hidden = v !== 'exam'; $('ex-result').hidden = v !== 'result';
  if (v === 'home') { exStop(); exRenderIntro(); $('ex-intro').scrollIntoView({ block: 'start' }); }
}
function exShowExam() { exView('exam'); exRenderNav(); exRenderQ(); exUpdateBar(); exSetPaused(EX.run.paused); $('ex-area').scrollIntoView({ block: 'start' }); }
function exRenderNav() {
  exUpdateJumps();
  const r = EX.run, btn = (id, n) => `<button type="button" class="${[exNav(id), r.flag.includes(id) ? 'flag' : '', n === r.cur ? 'cur' : ''].join(' ')}" data-n="${n}" aria-label="問${n + 1}">${n + 1}</button>`;
  const items = r.ids.map((id, n) => ({ id, n }));
  $('ex-navgrid').innerHTML = IS_ARF || IS_STORY
    ? exScns(r).map((c, k) => `<div class="navgroup"><div class="gl"><b>${k + 1}</b> ${EXSCN[c].name}</div><div class="navrow">${items.filter(x => EXQ[x.id].c === c).map(x => btn(x.id, x.n)).join('')}</div></div>`).join('')
    : items.map(x => btn(x.id, x.n)).join('');
}
// 今の問題の次から順に探し、条件に合う問題へ移る（最後まで行ったら先頭に戻る）
function exJump(test) { const r = EX.run, n = r.ids.length; for (let k = 1; k < n; k++) { const m = (r.cur + k) % n; if (test(r.ids[m])) { exGo(m); return; } } }
function exUpdateJumps() {
  const r = EX.run, cq = r.ids[r.cur], un = r.ids.filter(exNeeds).length, fl = r.flag.length;
  $('ex-jump-unans').textContent = `次の未回答へ（${un}）`; $('ex-jump-unans').disabled = un - (exNeeds(cq) ? 1 : 0) <= 0;
  $('ex-jump-flag').textContent = `次の見直しへ（${fl}）`; $('ex-jump-flag').disabled = fl - (r.flag.includes(cq) ? 1 : 0) <= 0;
}
$('ex-jump-unans').addEventListener('click', () => exJump(exNeeds));
$('ex-jump-flag').addEventListener('click', () => exJump(id => EX.run.flag.includes(id)));
$('ex-navgrid').addEventListener('click', e => { const b = e.target.closest('button'); if (b) exGo(+b.dataset.n); });
// 問題の先頭が画面の上に隠れているときだけ、先頭まで戻す（上に貼り付く採点のバーの分は CSS の scroll-margin-top で空ける）
function exGo(n) {
  const prevC = EXQ[EX.run.ids[EX.run.cur]].c;
  EX.run.cur = Math.max(0, Math.min(EX.run.ids.length - 1, n)); exSave(); exRenderNav(); exRenderQ();
  if ($('ex-qbox').getBoundingClientRect().top < 0 || (IS_STORY && EXQ[EX.run.ids[EX.run.cur]].c !== prevC)) $('ex-qbox').scrollIntoView({ block: 'start' });
}
function exRenderQ() {
  const r = EX.run, id = r.ids[r.cur], item = EXQ[id], perm = r.perm[id];
  const need = item.a.length, sel = r.ans[id] || [], flagged = r.flag.includes(id);
  let scnBox = '';
  if (IS_STORY && item.c && EXSCN[item.c]) {
    const scns = exScns(r), inScn = r.ids.filter(x => EXQ[x].c === item.c);
    const dots = inScn.map(x => `<i class="${[exNav(x), x === id ? 'cur' : ''].join(' ')}"></i>`).join('');
    scnBox = `<aside class="scn-pane" aria-label="シナリオの前提"><div class="eyebrow2">シナリオ ${scns.indexOf(item.c) + 1} / ${scns.length}</div><h3>${EXSCN[item.c].name}</h3><p class="ctx">${EXSCN[item.c].ctx}</p><p class="pos">このシナリオの ${inScn.indexOf(id) + 1} / ${inScn.length} 問目<span class="dots" aria-hidden="true">${dots}</span></p></aside>`;
  } else if (!IS_ARF && item.c && EXSCN[item.c]) scnBox = `<details class="qb-scn" open><summary>共通シナリオ: ${EXSCN[item.c].name}</summary><div class="ctx">${EXSCN[item.c].ctx}</div></details>`;
  if (IS_ARF && item.c && EXSCN[item.c]) {
    const scns = exScns(r), inScn = r.ids.filter(x => EXQ[x].c === item.c);
    scnBox = `<details class="scn" open><summary>シナリオ ${scns.indexOf(item.c) + 1} / ${scns.length}: ${EXSCN[item.c].name} <small>・このシナリオの ${inScn.indexOf(id) + 1} / ${inScn.length} 問目</small></summary><p>${EXSCN[item.c].ctx}</p></details>`;
  }
  $('ex-qbox').className = IS_STORY ? 'split' : '';
  $('ex-qbox').innerHTML = `${scnBox}<article class="q">
    <div class="qhead"><span class="no">問${r.cur + 1}</span><span class="muted">/ ${r.ids.length}</span>${need > 1 ? '<span class="pill amber">2つ選ぶ</span>' : `<span class="pill ${IS_ARF ? 'violet' : 'blue'}">1つ選ぶ</span>`}</div>
    <div class="qtext">${qHtml(item.q)}</div>
    <div class="opts">${perm.map((orig, j) => `<button type="button" class="opt${sel.includes(orig) ? ' sel' : ''}" data-o="${orig}" aria-pressed="${sel.includes(orig)}"><span class="key">${KEYS[j]}</span><span>${item.o[orig]}</span></button>`).join('')}</div>
    <div class="qfoot">
      <button type="button" class="btn" id="ex-prev" ${r.cur === 0 ? 'disabled' : ''}>← 前へ</button>
      <button type="button" class="btn flagbtn" id="ex-flag" aria-pressed="${flagged}">${flagged ? '★ 見直しの印を外す' : '☆ 見直しの印を付ける'}</button>
      <span class="hint">${need > 1 ? `${need}つ選んでください（${sel.length}/${need}）` : ''}</span>
      <span class="sp"></span>
      <button type="button" class="btn${r.cur === r.ids.length - 1 ? '' : ' primary'}" id="ex-next">${r.cur === r.ids.length - 1 ? '採点へ' : '次へ →'}</button>
    </div></article>`;
  $('ex-qbox').querySelectorAll('.opt').forEach(b => b.addEventListener('click', () => {
    const o = +b.dataset.o; let a = (r.ans[id] || []).slice();
    if (need === 1) a = [o]; else if (a.includes(o)) a = a.filter(x => x !== o); else if (a.length < need) a.push(o);
    r.ans[id] = a; exSave(); exRenderQ(); exRenderNav(); exUpdateBar();
  }));
  $('ex-prev').addEventListener('click', () => exGo(r.cur - 1));
  $('ex-next').addEventListener('click', () => r.cur === r.ids.length - 1 ? exSubmit() : exGo(r.cur + 1));
  $('ex-flag').addEventListener('click', () => { r.flag = flagged ? r.flag.filter(x => x !== id) : r.flag.concat(id); exSave(); exRenderQ(); exRenderNav(); exUpdateBar(); });
}
function exUpdateBar() {
  const r = EX.run, n = exAnswered();
  $('ex-answered').textContent = `回答 ${n} / ${r.ids.length}・見直し ${r.flag.length}`;
  $('ex-pg').style.width = (n / r.ids.length * 100) + '%';
  if (r.mode === 'full') { const left = EX_SEC - r.elapsed; $('ex-timer').textContent = exFmt(left); $('ex-timer-label').textContent = ' 残り'; $('ex-timer').classList.toggle('low', left <= 600); }
  else { $('ex-timer').textContent = exFmt(r.elapsed); $('ex-timer-label').textContent = ' 経過（解き直し・時間制限なし）'; $('ex-timer').classList.remove('low'); }
}
function exStop() { clearInterval(exTicking); exTicking = null; }
function exSetPaused(p) {
  EX.run.paused = p; exSave();
  $('ex-paused').hidden = !p; $('ex-body').hidden = p; $('ex-pause').textContent = p ? '再開' : '一時停止';
  exStop(); if (!p) { exLastTick = Date.now(); exTicking = setInterval(exTick, 1000); }
}
function exTick() {
  const now = Date.now(), dt = (now - exLastTick) / 1000; EX.run.elapsed += dt; exLastTick = now;
  const cid = EX.run.ids[EX.run.cur]; EX.run.tq = EX.run.tq || {}; EX.run.tq[cid] = (EX.run.tq[cid] || 0) + dt;
  if (EX.run.mode === 'full' && EX.run.elapsed >= EX_SEC) { EX.run.elapsed = EX_SEC; exUpdateBar(); alert('120分が経過しました。採点します。'); exFinish(); return; }
  exUpdateBar(); exSave();
}
$('ex-pause').addEventListener('click', () => exSetPaused(!EX.run.paused));
$('ex-unpause').addEventListener('click', () => exSetPaused(false));
$('ex-leave').addEventListener('click', () => exView('home'));
function exSubmit() {
  const r = EX.run, rest = r.ids.length - exAnswered();
  if (confirm(rest ? `未回答（または選んだ数が足りない問題）が ${rest} 問あります。採点しますか？` : (r.flag.length ? `見直しの印が ${r.flag.length} 問に残っています。採点しますか？` : '採点しますか？'))) exFinish();
}
$('ex-submit').addEventListener('click', exSubmit);

// ---- 採点と結果 ----
function exScore(r) {
  const byD = {};
  r.ids.forEach(id => { const d = String(EXQ[id].d); byD[d] = byD[d] || { ok: 0, n: 0 }; byD[d].n++; if (exOk(id)) byD[d].ok++; });
  const ds = Object.keys(byD), wsum = ds.reduce((s, d) => s + DOMAINS[d].w, 0);
  const rate = ds.reduce((s, d) => s + DOMAINS[d].w * byD[d].ok / byD[d].n, 0) / wsum;
  return { byD, rate, score: Math.round(rate * 1000), ok: r.ids.filter(exOk).length };
}
function exFinish() {
  exStop();
  const r = EX.run; r.done = true; r.paused = false;
  // 問題集の問題は、答えた分を問題集の記録にも入れる（まちがえた問題が「今日の復習」に出るように）。模擬試験から引いた問題は入れない
  r.ids.forEach(id => { if (EXQ[id].src === 'bank' && !exNeeds(id)) record(id, exOk(id)); });
  save(); renderStats(); updateMatch();
  if (r.mode === 'full') {
    const sc = exScore(r);
    EX.history.unshift({ at: new Date().toISOString().slice(0, 16).replace('T', ' '), ok: sc.ok, n: r.ids.length, score: sc.score, min: Math.round(r.elapsed / 60), scn: r.scn ? r.scn.map(c => EXSCN[c] ? EXSCN[c].name : c) : null });
    EX.history = EX.history.slice(0, 10);
  }
  exSave(); exShowResult();
}
function exShowResult() {
  const r = EX.run, sc = exScore(r), full = r.mode === 'full', pass = sc.score >= 720;
  exView('result');
  $('ex-result-title').textContent = full ? '採点結果（本番形式）' : '解き直しの結果';
  const fromBank = r.ids.filter(id => EXQ[id].src === 'bank').length;
  const mix = `出題の内訳: ${DKEYS.filter(d => sc.byD[d]).map(d => `分野${d} ${sc.byD[d].n}問`).join('・')}（問題集から ${fromBank}問、模擬試験から ${r.ids.length - fromBank}問）`;
  $('ex-scorecard').innerHTML = `<div class="scorehero">
      <div><div class="num">${full ? sc.score : sc.ok}<small>${full ? ' / 1000（目安）' : ` / ${r.ids.length} 問正解`}</small></div></div>
      <div>${full ? `<div class="verdict ${pass ? 'pass' : 'fail'}">${pass ? '目安の 720 を超えています' : '目安の 720 に届いていません'}</div>
        <div class="scale" aria-hidden="true"><i style="width:${sc.score / 10}%"></i><b style="left:72%"></b></div>
        <div class="scale-l"><span>0</span><span>720</span><span>1000</span></div>` : ''}
        <p class="muted" style="margin:8px 0 0">${full ? `${sc.ok} / ${r.ids.length} 問正解・` : ''}かかった時間 ${exFmt(r.elapsed)}${full ? '。目安スコアは、分野ごとの正答率を配点で重み付けして 1,000点に換算したサイト独自の値で、本番のスケールスコアとは別物です。' : '。解き直しは重み付けの目安スコアを出しません。'}</p>
        <p class="muted" style="margin:4px 0 0">${mix}</p>
        ${(IS_ARF || IS_STORY) && r.scn ? `<p class="muted" style="margin:4px 0 0">出題されたシナリオ: ${exScns(r).map(c => `${EXSCN[c].name}（${r.ids.filter(id => EXQ[id].c === c).length}問）`).join(' ／ ')}</p>` : ''}</div></div>`;
  $('ex-bars').innerHTML = DKEYS.filter(d => sc.byD[d]).map(d => {
    const b = sc.byD[d], p = b.ok / b.n * 100;
    return `<div class="row"><a href="domain${d}/index.html">${d} ${DOMAINS[d].name} <small>${DOMAINS[d].w}%</small></a><div class="track"><i class="${p < 50 ? 'low' : p < 72 ? 'mid' : ''}" style="width:${p}%"></i><b class="goal" aria-hidden="true"></b></div><span>${b.ok} / ${b.n}（${Math.round(p)}%）</span></div>`;
  }).join('');
  if (IS_STORY) {
    let tt = $('ex-timetable');
    if (!tt) { $('ex-bars').insertAdjacentHTML('afterend', '<h3>シナリオごとの正解数と時間</h3><p class="muted bars-note">時間は、そのシナリオの問題を表示していた時間の合計です。目安は1問あたり100秒（120分 ÷ 70問）で、目安を超えたシナリオは赤で示します。</p><div class="table-wrap"><table class="timetable" id="ex-timetable"></table></div>'); tt = $('ex-timetable'); }
    const tq = r.tq || {};
    tt.innerHTML = '<tr><th>シナリオ</th><th>正解</th><th>かかった時間</th><th>目安</th></tr>' + exScns(r).map((c, k) => {
      const ids = r.ids.filter(id => EXQ[id].c === c), t = ids.reduce((s, id) => s + (tq[id] || 0), 0), goal = ids.length * SEC_PER_Q;
      return `<tr><td>${k + 1}. ${EXSCN[c].name}</td><td>${ids.filter(exOk).length} / ${ids.length}</td><td class="${t > goal ? 'over' : ''}">${exFmt(t)}</td><td>${exFmt(goal)}</td></tr>`;
    }).join('');
  }
  const bySk = {};
  r.ids.forEach(id => { const s = EXQ[id].s; bySk[s] = bySk[s] || { ok: 0, n: 0 }; bySk[s].n++; if (exOk(id)) bySk[s].ok++; });
  $('ex-skilltable').innerHTML = `<tr><th>${SKL}</th><th>正解</th></tr>` + SKEY.filter(k => bySk[k]).map(k =>
    `<tr><td>${SK[k].no || k} ${SK[k].page ? `<a href="${SK[k].page}">${SK[k].name}</a>` : SK[k].name}</td><td>${bySk[k].ok} / ${bySk[k].n}</td></tr>`).join('');
  $('ex-retry').disabled = !r.ids.some(id => !exOk(id));
  exRenderNext(r, sc); exRenderReview();
  $('ex-result').scrollIntoView({ block: 'start' });
}
// 採点後の「次にやること」: 正答率が一番低い分野と、間違えが多いスキル（タスクステートメント）のノートを示す
function exRenderNext(r, sc) {
  const wrong = r.ids.filter(id => !exOk(id));
  if (!wrong.length) { $('ex-nextsteps').innerHTML = `<p style="margin:0">この回は全問正解でした。目安スコアはサイト独自の値で、本番の合否を示すものではありません。<a href="cheatsheet.html">チートシート</a>で、まだ自信のない項目がないか確かめてください。</p>`; return; }
  const ds = Object.keys(sc.byD).map(d => ({ d, ok: sc.byD[d].ok, n: sc.byD[d].n, p: sc.byD[d].ok / sc.byD[d].n })).sort((a, b) => a.p - b.p || DOMAINS[b.d].w - DOMAINS[a.d].w);
  const wd = ds[0], by = {}, dp = k => { const b = sc.byD[String(SK[k].d)]; return b ? b.ok / b.n : 1; };
  r.ids.forEach(id => { const s = EXQ[id].s; by[s] = by[s] || { ok: 0, n: 0 }; by[s].n++; if (exOk(id)) by[s].ok++; });
  const ks = SKEY.filter(k => by[k] && by[k].ok < by[k].n).sort((a, b) => by[a].ok / by[a].n - by[b].ok / by[b].n || (by[b].n - by[b].ok) - (by[a].n - by[a].ok) || dp(a) - dp(b)).slice(0, 3);
  $('ex-nextsteps').innerHTML = `<ol>
    <li><b>正答率が一番低い分野のノートを読み直す</b>: <a href="domain${wd.d}/index.html">分野${wd.d} ${DOMAINS[wd.d].name}</a>（${wd.ok} / ${wd.n}、${Math.round(wd.p * 100)}%）</li>
    <li><b>間違えが多い${SKL}を確かめる</b><ul>${ks.map(k => `<li><a href="${SK[k].page}">${SK[k].no || k} ${SK[k].name}</a>（${by[k].ok} / ${by[k].n}）</li>`).join('')}</ul></li>
    <li><b>解説を読む</b>: 下の<a href="#ex-review-h">問題と解説</a>で、間違えた・未回答の問題の解説を読み、「ノートで確認する」から該当の箇所へ戻ります。</li>
    <li><b>解き直す</b>: 「間違えた問題だけ解き直す」で、間違えた・未回答の ${wrong.length} 問をもう一度解きます。</li>
  </ol>`;
}
function exTags(item, o, sel) {
  const t = (item.a.includes(o) ? '<span class="otag right">✓ 正解</span>' : '') + (sel.includes(o) ? '<span class="otag mine">あなたの答え</span>' : '');
  return t ? `<span class="otags">${t}</span>` : '';
}
function exRenderReview() {
  const r = EX.run;
  document.querySelectorAll('#ex-filters button').forEach(b => b.setAttribute('aria-pressed', b.dataset.f === exFilter));
  const list = r.ids.map((id, n) => ({ id, n })).filter(({ id }) => exFilter === 'all' || (exFilter === 'flag' ? r.flag.includes(id) : !exOk(id)));
  let lastC = null;
  $('ex-review').innerHTML = list.length ? list.map(({ id, n }) => {
    const item = EXQ[id], sk = exSk(item), ok = exOk(id), sel = r.ans[id] || [], perm = r.perm[id];
    const head = IS_ARF && item.c !== lastC && EXSCN[item.c] ? `<h3 class="scn-h">シナリオ: ${EXSCN[item.c].name}</h3><details class="scn"><summary>シナリオの前提を読む</summary><p>${EXSCN[item.c].ctx}</p></details>`
      : IS_STORY && item.c !== lastC && EXSCN[item.c] ? `<h4 class="scn-h">${EXSCN[item.c].name}</h4><p class="scn-r">${EXSCN[item.c].ctx}</p>`
      : !IS_STORY && !IS_ARF && item.c && EXSCN[item.c] ? `<details class="qb-scn"><summary>共通シナリオ: ${EXSCN[item.c].name}</summary><div class="ctx">${EXSCN[item.c].ctx}</div></details>` : '';
    lastC = item.c;
    return `${head}<article class="q ${ok ? 'correct' : 'wrong'}">
      <div class="qhead"><span class="no">問${n + 1}</span>${item.nw ? '<span class="tag-new">NEW</span>' : ''}<span class="pill">分野${item.d}・${sk.no || item.s} ${sk.name}</span><span class="pill">${item.src === 'mock' ? '模擬試験の問題' : '問題集の問題'}</span>${r.flag.includes(id) ? '<span class="pill amber">見直し</span>' : ''}</div>
      <div class="qtext">${qHtml(item.q)}</div>
      <div class="opts">${perm.map((orig, j) => `<button type="button" class="opt${item.a.includes(orig) ? ' is-answer' : sel.includes(orig) ? ' is-wrong' : ''}" disabled><span class="key">${KEYS[j]}</span><span>${exTags(item, orig, sel)}${item.o[orig]}</span></button>`).join('')}</div>
      <div class="result"><b class="v">${ok ? '✓ 正解' : sel.length ? '✕ 不正解' : '— 未回答'}</b> 正解は <b>${perm.map((o, j) => item.a.includes(o) ? KEYS[j] : '').filter(Boolean).join('・')}</b><p style="margin:6px 0">${item.e.replace(/^決め手/, '<strong>決め手</strong>').replace('ほかの案: ', '<br><strong>ほかの案:</strong> ')}</p>${sk.page ? `<a href="${sk.page}${item.l || ''}">→ ノートで確認する（${sk.no || item.s} ${sk.name}）</a>` : ''}</div></article>`;
  }).join('') : '<p class="muted">該当する問題はありません。</p>';
}
$('ex-filters').addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; exFilter = b.dataset.f; exRenderReview(); });
$('ex-retry').addEventListener('click', () => { const w = EX.run.ids.filter(id => !exOk(id)); if (w.length) { exFilter = 'wrong'; exNewRun('retry', w, EX.run.scn); } });
$('ex-start').addEventListener('click', exStartFull);
$('ex-new').addEventListener('click', () => { EX.run = null; exSave(); exStartFull(); });
$('ex-home').addEventListener('click', () => exView('home'));
$('ex-resume').addEventListener('click', () => { if (run) back(); exShowExam(); });
$('ex-last').addEventListener('click', exShowResult);

// ---- 最初の表示 ----
function exRenderIntro() {
  const r = EX.run;
  $('ex-resume').hidden = !(r && !r.done); $('ex-last').hidden = !(r && r.done);
  $('ex-resume-info').textContent = r && !r.done ? `${r.mode === 'full' ? '本番形式' : '解き直し'}が途中です（回答 ${exAnswered()} / ${r.ids.length}・${r.mode === 'full' ? '残り ' + exFmt(EX_SEC - r.elapsed) : '経過 ' + exFmt(r.elapsed)}）` : '';
  $('ex-history').innerHTML = EX.history.length ? '<h3>これまでの本番形式の記録（このブラウザ）</h3><ul>' + EX.history.map(h =>
    `<li>${h.at} ・ ${h.ok} / ${h.n} 問正解 ・ 目安スコア ${h.score} ・ ${h.min} 分${Array.isArray(h.scn) ? ' ・ ' + h.scn.join('／') : ''}</li>`).join('') + '</ul>' : '';
}
(function exInit() {
  if (IS_ARF) document.documentElement.style.setProperty('--ex-acc', 'var(--violet)');
  if (IS_STORY) {
    $('ex-navgrid').classList.add('grouped');
    // 問題の一覧は長くなるので、模擬試験と同じく折りたたむ
    { const g = $('ex-navgrid'), lg = g.nextElementSibling, dt = document.createElement('details'); dt.className = 'navwrap'; dt.innerHTML = '<summary>問題の一覧（シナリオごと）</summary>'; g.before(dt); dt.append(g); if (lg && lg.classList.contains('legend')) dt.append(lg); }
    $('ex-intro').querySelector('h2').textContent = '本番形式で解く（毎回違うシナリオの組み合わせ・約70問・120分）';
    $('ex-desc').innerHTML = `この問題集と<a href="mock-exam-story.html">共通シナリオ型の模擬試験</a>の共通シナリオ（計${new Set(EXALL.filter(q => q.c).map(q => q.c)).size}個）から、<strong>合計が約70問になるシナリオの組み合わせ</strong>を毎回引きます。分野の問題数が配点に近い組み合わせを選び、直前の回のシナリオはなるべく避けます。シナリオの中の問題は、ストーリーの順に出ます。`;
    const f = $('ex-intro').querySelector('.examfacts div'); f.querySelector('b').textContent = '約70問'; f.querySelector('span').textContent = '500〜600字ほどのシナリオ × 5〜6問';
    $('ex-start').textContent = '本番形式を始める（約70問・120分）';
    { const ld = $('intro').querySelector('.lead'); ld.innerHTML = ld.innerHTML.replace('毎回違う60問を引く', '毎回違うシナリオの組み合わせで約70問を引く'); }
    const bn = $('ex-bars').previousElementSibling; if (bn && bn.classList.contains('bars-note')) bn.textContent = bn.textContent.replace('出題数は配点どおりです。', '出題数は、選ばれたシナリオの組み合わせで決まります（配点に近づけています）。');
  }
  const nb = EXALL.filter(q => q.src === 'bank').length;
  const pool = IS_STORY ? EXALL.filter(q => q.c && EXSCN[q.c]) : EXALL, pb = pool.filter(q => q.src === 'bank').length;
  $('ex-pool-n').textContent = `${pool.length}問`;
  $('ex-pool-n').nextElementSibling.textContent = `問題集 ${pb}問＋模擬試験 ${pool.length - pb}問から引きます`;
  $('ex-w').textContent = DKEYS.map(d => DOMAINS[d].w).join('/');
  $('ex-plan').innerHTML = (IS_STORY ? '分野ごとの問題数の目安（70問 × 配点。シナリオの組み合わせで近づけます）: ' : '毎回の分野ごとの問題数（60問 × 配点）: ') + DKEYS.map(d => `分野${d} <b>${EX_T[d]}問</b>`).join('・');
  if (IS_ARF) {
    const byT = {};
    Object.keys(EXSCN).forEach(c => { (byT[EXSCN[c].type] = byT[EXSCN[c].type] || []).push(c); });
    $('ex-scn-note').innerHTML = `<p class="muted" style="font-size:13px;margin-bottom:0">本番と同じく、<strong>6種類のシナリオから4つ</strong>を抽選し、シナリオごとにまとめて出します。種類ごとに、問題集の2つと模擬試験の1つ（計${Object.keys(EXSCN).length}シナリオ）のどれか1つを使います。分野の問題数が上の数にそろう組み合わせだけを選ぶため、1つのシナリオの問題数は13〜17問になります（模擬試験は15問ずつ）。</p>`
      + `<ol class="ex-types">${Object.keys(byT).map(t => `<li>${byT[t].map(c => EXSCN[c].name).join(' ／ ')}</li>`).join('')}</ol>`;
  }
  if (EX.run && !EX.run.done) EX.run.paused = true;
  exRenderIntro();
})();
'''


def block(src, name):
    """模擬試験のページから `const NAME = {...};` を取り出す。"""
    i = src.index(f'const {name} = {{')
    j = src.index('\n};', i) + 3
    return src[i:j]


def build(bank, out, mock, label, store):
    data = json.load(open(os.path.join(ROOT, bank), encoding='utf-8'))
    qs = data['questions']
    src = open(os.path.join(ROOT, mock), encoding='utf-8').read()
    has_scn = bool(data.get('scenarios'))
    is_arf = has_scn and 'ccar-f' in out  # CCAR-F: タスクステートメント・模擬試験のシナリオ抽選
    skills_name = 'TASKS' if 'const TASKS = {' in src else 'SKILLS'
    meta_js = block(src, 'DOMAINS') + '\n' + block(src, skills_name).replace(f'const {skills_name} =', 'const SK =', 1) + '\n'
    keep = ('id', 'd', 's', 'c', 'multi', 'q', 'o', 'a', 'e', 'l')
    slim = [{k: q[k] for k in keep if k in q and q[k] not in (None, False, '')} for q in qs]
    scn = {k: dict({'name': v['name'], 'co': v.get('co', ''), 'ctx': v['ctx']}, **({'type': str(v['type'])} if v.get('type') else {})) for k, v in data.get('scenarios', {}).items()}  # type: CCAR-F の模擬試験の種類（1〜6）。ないときは番号から決める
    data_js = ('const BANK = ' + json.dumps(slim, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + ';\n'
               + 'const SCN = ' + json.dumps(scn, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + ';\n')
    # 枠: head〜サイドナビの前まで、サイドナビ、main の前後
    head = src[:src.index('</head>')]
    head = re.sub(r'<title>[^<]*</title>', f'<title>問題集（{len(qs)}問） | {label} | Claude Certified 学習ノート</title>', head, 1)
    head = head.replace('  .content { max-width: 1120px; }\n', '')  # 共通シナリオ型の模擬試験だけの幅
    head += STYLE + '</head>\n'
    body_top = src[src.index('</head>') + len('</head>'):src.index('<main>')]
    body_top = re.sub(r'/ 模擬試験[^<]*</nav>', '/ 問題集</nav>', body_top, 1)
    body_top = re.sub(r'\n[ \t]*<a href="question-bank.html">.*?</a>', '', body_top)
    body_top = re.sub(r'<a class="active" href="(mock-exam[\w-]*\.html)">(.*?)</a>',
                      lambda m: f'<a href="{m.group(1)}">{m.group(2)}</a>\n  <a class="active" href="question-bank.html">🗂️ 問題集 <small>{len(qs)}問</small></a>', body_top, 1)
    body_top = re.sub(r'<div class="toc">.*?</div>',
                      '<div class="toc">\n    <a href="#setup">出題の設定</a>\n    <a href="#practice">問題</a>\n    <a href="#stats">これまでの記録</a>\n    <a href="#guide">使い方と説明</a>\n  </div>', body_top, 1, flags=re.S)
    if '2026-12' in out:
        vk, vb, vt = 'new', '新試験版', '2026-12-07 以降に受ける試験（改訂版の試験ガイド v1.1）向けです。改定前（〜12/6）の版の問題集はありません。'
    elif 'ccar-f' in out:
        vk, vb, vt = 'cur', '現行版', 'CCAR-F は 12/7 の改定の対象外です。ガイド v1.2（2026年12月）の出題形式に合わせて全問1つ選ぶ形にし、v1.2 で増えた範囲（3.1・3.6・5.1）の問題も入れています。'
    else:
        vk, vb, vt = 'cur', '現行版', 'CCDV-P はガイド v1.0（2026-11 新設）の1版だけです。'
    mock_href = os.path.basename(mock)
    mock_lead = (f'固定の70問の<a href="{mock_href}">共通シナリオ型の模擬試験</a>' if 'story' in mock_href else f'固定の60問の<a href="{mock_href}">模擬試験</a>')
    main = MAIN.format(mock_href=mock_href, mock_lead=mock_lead, vkind=vk, vbadge=vb, vtext=vt, label=label, n=len(qs), bank=os.path.basename(bank), checked=data.get('meta', {}).get('created', '2026-12-04'),
                       skill_label='タスクステートメント' if is_arf else 'スキル',
                       scn_select=('<label>シナリオ<select id="qb-c"></select><small>本番と同じく、問題は共通のシナリオの下に置いています。</small></label>' if is_arf else
                                   '<label>共通シナリオ<select id="qb-c"></select><small>1つのシナリオに5〜6問が続く形（受験者の体験にもとづく）の問題です。シナリオの中はストーリーの順に出ます。</small></label>' if has_scn else ''),
                       scn_note=(' CCAR-F の問題は、本番と同じく共通のシナリオの下に置いています（' + str(len(data.get('scenarios', {}))) + 'シナリオ）。' if is_arf else
                                 f' 問題は、受験者の体験にもとづき、本番と同じく<strong>{len(data["scenarios"])}の共通シナリオ（500〜600字ほど）に5〜6問ずつ</strong>続く形にしています（{sum(1 for q in qs if q.get("c"))}問。公式に示された形式ではありません）。' if has_scn else ''))
    vb = re.search(r'  <div class="version-bar[^"]*">.*?</div>\n', src)
    if vb:
        main = main.replace('<main><div class="content">\n', '<main><div class="content">\n' + vb.group(0).replace('模擬試験です', '問題集です'), 1)
    # 目次が <div class="toc"> でないページ向け: 模擬試験のページ内の見出しへのリンクを、問題集の見出しに付け替える
    body_top = re.sub(r'\n[ \t]*<a href="#format">[^<]*</a>', '', body_top)  # 共通シナリオ型の模擬試験だけの見出し
    for old, new, text in (('#intro', '#setup', '出題の設定'), ('#exam-area', '#practice', '問題'), ('#result', '#stats', 'これまでの記録')):
        body_top = re.sub(r'<a href="' + old + r'">[^<]*</a>', f'<a href="{new}">{text}</a>', body_top)
    # 目次の最後に「使い方と説明」のタブへのリンクを足す（.toc の形では上で足し済み）
    body_top = re.sub(r'([ \t]*)<a href="#stats">これまでの記録</a>(?!\s*<a href="#guide">)', r'\1<a href="#stats">これまでの記録</a>\n\1<a href="#guide">使い方と説明</a>', body_top, 1)
    # 本番形式の出題に使う、模擬試験の問題（const Q）とシナリオ（CCAR-F の const SCN）
    qi = src.index('const Q = [')
    mock_js = src[qi:src.index('\n];', qi) + 3].replace('const Q =', 'const MQ =', 1) + '\n'
    mock_js += (block(src, 'SCN').replace('const SCN =', 'const MSCN =', 1) if is_arf else 'const MSCN = {};') + '\n'
    # 共通シナリオ型の模擬試験（CCAR-F 以外）: 問題に付いたシナリオの前提を、本番形式でも出せるようにする
    mock_js += (block(src, 'SCN').replace('const SCN =', 'const MSCN_X =', 1) if (not is_arf and 'const SCN = {' in src) else 'const MSCN_X = {};') + '\n'
    html = head + body_top + main + '\n<script>\n' + meta_js + data_js + mock_js + ENGINE.replace('__STORE__', store).replace('__SKL__', 'タスクステートメント' if is_arf else 'スキル') + '</script>\n</body>\n</html>\n'
    os.makedirs(os.path.dirname(os.path.join(ROOT, out)), exist_ok=True)
    open(os.path.join(ROOT, out), 'w', encoding='utf-8').write(html)
    miss = sorted({q['s'] for q in qs} - set(re.findall(r"^\s*'?([\w.\-]+)'?\s*:\s*\{\s*d:", block(src, skills_name), re.M)))
    print(f'{out}: {len(qs)}問' + (f'（スキルの定義がない s: {miss}）' if miss else ''))


if __name__ == '__main__':
    for b in BANKS:
        build(*b)
