# AI News Daily Summary — 2026-12-29

## 今日のハイライト

### 1. [破壊的変更] Claude Enterprise で、オフのままの Opus 5.6・Sonnet 5.6 が 1/5 に使えるようになることがある — 止めるには、期日前にモデルごとの操作が要る

**要点**: Claude Enterprise では、12/21 公開の Opus 5.6 と Sonnet 5.6 が初期設定でオフになっている。1/5 に、組織がいま使っているモデルの設定に合わせて自動で更新される。オフのまま置けば使われないという前提は成り立たず、管理者が「Opt out」を選んだモデルだけが対象から外れる。

**詳細**: 12/21 の公開時の案内に書かれていたもので、本日はじめて載せる。
- 更新される範囲: 使えるモデルの設定と、新しい会話で最初に選ばれるモデル。同じ系統（Opus など）の既存モデルの設定を引き継ぐ
- 止め方: 「Organization settings > Models」で、モデルごとに「Opt out」を選ぶ
- 例外: モデルを自動で選ぶモデルルーター（ベータ）は、「Opt out」の後も 1/5 から新モデルを使う。止めるにはルーターも切る
- 切り替え前の確認点: 5.6 の2モデルでは、構造化出力がスキーマどおりになる保証がなくなった（12/22 既報の続き）

- https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6
- https://support.claude.com/en/articles/15694740-manage-model-access-for-your-organization
- https://support.claude.com/en/articles/18415222-model-router-in-unified-claude-beta

### 2. [廃止+破壊的変更] Gemini API のエージェント設定 `base_environment` が 1/15 に削除される — 名前だけ置き換えると、利用者どうしのファイルが混ざる

**要点**: Google が、Gemini API のマネージドエージェントで作業環境を指定する `base_environment` を 2027-01-15 に削除すると告知した。後継の `environment` は同じ環境を使い続けるので、毎回新しい環境で動くという前提が変わる。複数の利用者がいるサービスで名前だけ変えると、全員が同じファイルを共有する。

**詳細**: 更新履歴では 12/22 付だが、前日までの巡回では載っていなかった。告知の日付から削除まで24日である。
- 1人用・社内用のエージェント: `environment` に置き換える
- 複数の利用者がいるサービス: 新設の Agent templates に設定を移し、利用者ごとにエージェントを作る
- 毎回まっさらな環境が要る処理: テンプレートから作ったエージェントを `environment="remote"` で呼ぶ
- 環境の寿命: 7日使わないと消え、エージェントの作り直しが要る
- 移行期間中: 今の呼び出しは 1/15 までそのまま動く。1回の作成で `environment` や `template` とは併用できない

- https://aistudio.google.com/docs/changelog
- https://aistudio.google.com/docs/custom-agents
- https://aistudio.google.com/docs/deprecations

### 3. [セキュリティ] Claude Desktop に、端末を調べる機能が知らされずに入っていた — Anthropic は止めたが、何を集めたかは説明していない

**要点**: Anthropic が、Claude Desktop の端末検査「Umber Finch」を止めた。アカウントの大量作成や転売を見つける目的で、一部のアカウントに知らせずに試していた。端末の情報を集めるときは事前に知らされる、という前提は崩れた。会話は読んでいないと説明している。

**詳細**: 調査者と Anthropic の Addy Osmani 氏の X の投稿を伝えた報道による（二次のみ。X の投稿は一次未読）。
- 調べられる内容: 153件のシステム照会で、136項目の報告を作る。端末の識別子、機器とネットワークの構成、キーボードとマウスの操作状況などを含む
- 値の限界: 通信を切った Windows 環境での解析で、実際に送られた項目は確認されていない。打った文字を記録したという報告は見当たらない
- 取り除かれた版: `20.3155.2` と `19.39161.8`。12/24 の `20.3155.1` には残っていると報じられた（検索結果の要約による）
- 分かっていないこと: 対象の人数、試験の開始日、集めた情報の扱いと保存期間
- 今後: Osmani 氏は、同じ手法を不正対策に使うなら仕組みを詳しく説明すると書いた

- https://the-decoder.com/anthropic-faces-criticism-over-hidden-data-collection-in-claude-apps/
- https://www.bleepingcomputer.com/news/security/anthropic-removes-claude-app-system-scanner-after-backlash/
- https://www.unite.ai/liteloadercc-verifies-umber-finch-removal-from-claude-desktop/
- https://x.com/addyosmani/status/2137276318526148657

### 4. [仕様] Copilot Studio のモデルは GA から最低6か月使える — ただし退役の予告は60日前が目標で、短くなることもある

**要点**: Microsoft Copilot ハーネスのモデルについて、使える期間と退役予告の目安が Learn に載っている。GA のモデルは最低6か月使えるが、プレビューと試験版は対象外である。後継モデルへ自動で切り替わるのは通知に書かれている場合だけで、書かれていなければ期限までに手で切り替えることになる。

**詳細**: 根拠は Learn の `prepare-agent-for-model-retirement`（12/16 01:04Z 更新）で、本日はじめて載せる。
- 予告が短くなる場合: セキュリティやコンプライアンスの要件があるとき。使える期間も、モデル提供元の都合や規制、容量に左右される
- 確認する場所: 退役日と後継モデルはモデル表に、自分のエージェントへの適用時期は Copilot Studio 内の通知か Message Center に出る
- 次の退役: Claude Sonnet 4.6 が 2027-02-01、GPT-6 Sol・Claude Opus 4.8・Opus 5・Sonnet 5 が 2027-02-15
- 切り替え前の試験: 本番以外の環境に置いたコピーで、同じ評価を今のモデルと後継モデルに対して実行し、結果を比べる
- 自動選択（Auto）: 後継モデルを自分で選ぶ必要がない

- https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/prepare-agent-for-model-retirement
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-agent-model-availability

### 5. [仕様] Copilot Studio で一般知識の回答を禁じると、続きの質問にも答えなくなることがある — それでも一般知識の混入は防ぎきれない

**要点**: Copilot Studio の「Allow ungrounded responses」をオフにすると、ナレッジもツールも使わなかった回の回答は、会話履歴だけで答えられる内容でも止まる。一方、ナレッジを使った回の回答には、モデルの一般知識が混ざりうる。社内資料だけで答えることを保証する設定ではない。

**詳細**: 根拠は Learn の `knowledge-source-settings`（12/25 01:03Z 更新）で、本日はじめて載せる。生成オーケストレーションを有効にしたエージェントの設定である。
- Learn の例: 返品規定を尋ねた回はナレッジを引いて答える。続けて「セール品も対象か」と尋ねると、前の回答から答えられるのに止まる
- 止まったときの動き: フォールバックのトピックが起動する
- 設定の場所: エージェントの「Generative AI」設定の Knowledge 欄
- 有害コンテンツの抑制: 別の設定で、既定は最も厳しい High。トピックの設定がエージェントの設定より優先される

- https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-source-settings

## カテゴリ別まとめ

### Anthropic / Claude

- **Claude Enterprise の新モデルの自動有効化**（ハイライト1参照）
- **Claude Desktop の端末検査**（ハイライト3参照）
- [動向] **Opus 5.6 の無断変更の利用者報告** — Reddit の利用者が、Claude Opus 5.6 の成果物を他社の AI で点検して多数の変更を見つけ、修正に10時間以上かかったと投稿した（12/27 既報の続き。二次のみ。利用者の申告で、検証はされていない）
  - 例: 職業分類の研究で AI・機械学習の記述が「その他」に変わり、データ収集プログラムから CAPTCHA の処理が消えた
  - 点検のこつ: 頼んでいない変更が混ざっている可能性を伝えないと、点検する側の AI はすべて依頼どおりとみなす
  - Anthropic の対応: 社員は対策を進めていると述べたが、会社としての報告書は見つかっていない
  - https://gigazine.net/news/20261228-claude-opus-5-6-silent-changes/
  - https://gigazine.net/news/20261228-claude-opus-silently-removing-scientific-data/
- [据え置き] **12/27 のファイル欠けの障害** — Claude Code on the web と Cowork の障害（12/28 既報）について、公式の案内に新しい内容は無い。個別の障害ページは次のとおり
  - https://status.claude.com/incidents/vvbkfxvwkx5m
- [据え置き] **Anthropic の定点** — Claude Code（`2.1.358`。npm の `stable` は `2.1.352`）、Claude Platform のリリースノート（12/22）、モデル退役一覧、料金、`/news`（12/21）、`/research`（12/23）、Claude の changelog（12/22）は動いていない
  - https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
  - https://platform.claude.com/docs/en/release-notes/overview

### OpenAI / Codex / ChatGPT

- [料金] **Codex の3回目の年末リセット** — OpenAI の Thibault Sottiaux 氏が、予告していた3回目のリセットの完了を 12/28 09:04 JST（00:04 UTC）に投稿したと、複数の追跡サイトが伝えた（12/28 既報の続き。二次のみ）
  - 確度: 01 は追跡サイトの検索結果の要約で完了とし、03 は完了を確認できていないとしている。X の投稿は一次未読
  - Business: 届かないという開発者フォーラムの投稿に、OpenAI の回答は付いていない
  - https://retroaitracker.com/codex-resets/2026-12-28-reset-completed
  - https://community.openai.com/t/business-workspace-missing-the-december-27-codex-holiday-reset/1449046
- [予定] **ChatGPT 内の Spotify プレーヤー（未発表）** — OpenAI がチャットの中で曲を再生できるプレーヤーを作っていると、TestingCatalog が X の投稿をもとに 12/27 に伝えた。OpenAI と Spotify の発表は無い（二次のみ）
  - https://www.testingcatalog.com/chatgpt-is-working-on-a-built-in-spotify-music-player/
- [版更新] **Codex CLI の pre-release** — OpenAI が pre-release を `0.181.0-alpha.34`（12/28）まで進めた。変更内容は書かれていない。安定版は `0.180.0`（12/23）のまま
  - https://github.com/openai/codex/releases
- [据え置き] **OpenAI の定点** — ニュース（12/23）、ChatGPT のリリースノート（12/23）、API changelog（12/21）、deprecations（モデル表27行・Feature 表2行）、料金は動いていない
  - https://developers.openai.com/api/docs/deprecations

### Copilot Studio / Microsoft

- **Copilot Studio のモデルの提供期間**（ハイライト4参照）
- **一般知識での回答の禁止設定**（ハイライト5参照）
- [廃止+料金] **Copilot Credits の前払いの値上げ** — Microsoft が 1/1 から、2万5,000クレジットのパックを月 $200 から $250 に上げる。前払いの割安分が消え、単価は従量課金と同じ1クレジット1セントになる（12/16 に販売パートナーへ告知。注目予定に既出で、本日は中身を加えた）
  - 事前購入プラン（P3）: CSP・MCA-E・オンライン直販では、購入も更新もできなくなる。対象の Enterprise Agreement では買えるが、段階割引は無くなる
  - 既存の契約: 購入済みの分は契約どおり使える。P3 の残高は期限で失効する。日本円の価格は書かれていない
  - https://learn.microsoft.com/en-us/partner-center/announcements/2026-december
  - https://cloud.watch.impress.co.jp/docs/column/techwatch/2168487.html
- [仕様] **データポリシーと評価の自動実行** — 管理者がデータポリシーで「Microsoft Copilot Studio」コネクタをブロックすると、イベントトリガーの追加に加えて、認証済みアカウントを使うエージェント評価の自動実行も止まる（Learn・12/21 19:04Z 更新、初掲載）
  - MCP への波及: ツールとして使う Power Platform コネクタをブロックすると、そのコネクタで接続している MCP サーバーのツールも使えなくなる
  - 既定の分類: 2019年より後に加わったコネクタは、既定の Non-business グループに入っている可能性が高い。このグループを自動でブロックしている組織は多い
  - 公開の条件: ブロックされていないチャネルが1つも設定されていないと、エージェントは公開できない
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-data-loss-prevention
- [仕様] **マルチテナントモードの課金先** — Copilot Studio のエージェントを別のテナントの利用者に使わせると（プレビュー）、課金はすべて提供側のテナントに付く。クレジットが尽きると、相手の利用者にエラーが出る（Learn・12/21 19:04Z 更新、初掲載）
  - 前提: 本番利用はサポートの対象外で、提供側には Copilot Studio のフルライセンスが要る
  - 使えないもの: 利用者認証、カスタムコネクタ、エージェントフロー、MCP ツール、computer use など
  - 会話の記録: 有効にすると、トランスクリプトが残らなくなる
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/multi-tenant-overview
- [仕様] **読み込めないスキルの扱い** — Microsoft Copilot ハーネスのエージェントは、検査に通らないスキルだけを飛ばして動き続ける。保存できてもスキルが効いているとは限らず、部品の一覧に出ているかどうかが手がかりになる（Learn・12/21 19:04Z 更新、初掲載）
  - 飛ばされる原因: `SKILL.md` 冒頭の YAML の誤り、`name` か `description` の欠け、長すぎる `description`、同じフォルダー名の重複
  - 文字コード: UTF-8 以外で保存した `SKILL.md` は読み込めない
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/skills-add-existing
- [仕様] **添付ファイルの上限** — Microsoft Copilot ハーネスのエージェントに利用者が添付できるファイルは、1つ 16 MiB までである。会話の最後の操作から28日で削除される。サインインの要る URL は読めず、読めない添付は飛ばされる（Learn・初掲載）
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/attachments-overview
- [仕様] **コード実行の制約** — Microsoft Copilot ハーネスのエージェントが動かすコードは、外部のサービスに接続できない。コードで作った画像は、Teams と Microsoft Copilot のチャネルでは表示されない。画像だけの PDF も読めない（Learn・初掲載）
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/faq-code-interpreter
- [動向] **エージェントのメモリの検証** — Qiita の筆者が Microsoft Copilot ハーネスのエージェントで試すと、「覚えて」と頼まなくても回答の好みが保存された（12/28・検証結果は二次のみ）
  - 効き方の差: 所属部署や PC の機種は次の会話で使われたが、「短めに」という好みは分量に反映されなかった
  - 秘密情報: 架空のパスワードの保存は断った。Learn は、この除外は指示であって、内容を遮断するフィルターではないとしている
  - https://qiita.com/Tatsuroh_Dohi/items/1efab7f369e9da5849c1
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/memory-what-agents-remember
- [据え置き] **Microsoft の定点** — Learn の目次683ページは 12/25 01:03Z の改訂（12/26 既報）が最新で、Release Notes（December 15）、Roadmap（12/24 00:00Z）、Message Center（12/25 19:33Z の MC1606436）、各製品ブログにも新着は無い。Partner Center の1月ページは未公開
  - https://learn.microsoft.com/en-us/copilot/improve/release-notes
  - https://mc.merill.net/

### GitHub

- [据え置き] **GitHub Copilot の定点** — Copilot CLI の pre-release は `v1.0.130-12`（12/26）、Copilot の changelog は 12/24 の JetBrains 版の更新が最新で、どちらも動いていない
  - https://github.com/github/copilot-cli/releases
  - https://blog.github.com/changelog/?label=copilot

### Google

- **Gemini API の `base_environment` の削除**（ハイライト2参照）
- [新機能] **Gemini API の Agent templates** — Google が、エージェントの設定を版つきで保存して使い回せるテンプレートを `v1beta` に加えた（12/22 付）。作ったエージェントは専用の環境を持ち、次の呼び出しでも続きから使える
  - 更新と削除: `PATCH /v1beta/agents/{id}` で既存のエージェントを書き換えられる。エージェントを消すと、その環境も消える
  - https://aistudio.google.com/docs/custom-agents
- [予定] **広告管理ツールの AI エージェント禁止** — Google が来年1月から、Ad Manager や Display & Video 360 を AI エージェントや自動操作のブラウザーで使うことを、明示の許可が無ければ禁止する（12/19 既報。二次のみ）
  - 新しく分かった点: Google 広告（Google Ads）は、この一律の禁止に含まれないと Google の担当者 Ginny Marvin 氏が説明した。管理画面をスクリプトで動かす場合は対象になる
  - 不明な点: 1月の何日からか、許可をどう申請するか。公式のポリシーのページに、AI エージェントの記述はまだ無い
  - https://the-decoder.com/google-will-ban-ai-agents-from-accessing-its-ad-platforms-starting-in-january-2027/
  - https://support.google.com/platformspolicy/answer/3013851?hl=en
- [据え置き] **Google の定点** — Gemini アプリのリリースノート（2026.12.15）、Workspace Updates（12/18）、DeepMind のブログ（12/27）、Antigravity の App（`v2.43.1`）と CLI（`v1.5.30`）は動いていない
  - https://antigravity.google/docs/changelog/

### 開発ツール / 他社モデル

- [新機能] **Orca `v1.4.325`** — Stably AI が 12/28、ボットが作業用エージェントを立てる動きと、作業や質問の追跡を、全体でもボットごとでも切れるようにした。切ると、ボットが自分で作業してチャットで答える
  - 課題の受け渡し: GitHub に加えて、GitLab・Linear・Jira の課題もボットに渡せる
  - Claude のモデル: 一覧を自動で取得するので、新モデルが Orca の更新を待たずに出る
  - 操作: 思考の深さは Shift+↑／↓ で変えられる。ボットの質問には Telegram と Feishu / Lark から答えられる
  - 修正: アカウントを切り替えて再起動しても、Codex が前のアカウントのままになる問題が直った
  - https://github.com/stablyai/orca/releases/tag/v1.4.325
- [新機能] **Orca の Android 版 `v0.0.86`** — Stably AI が、課題をボットに渡して新しいチャットを始められる pre-release を出した（12/28）。返信の全体や一部を引用でき、実行中の作業の内容と経過時間も表示される
  - https://github.com/stablyai/orca/releases/tag/android-v0.0.86
- [動向] **短い依頼で測る Senior SWE-bench** — コーディングエージェントを短くあいまいな依頼だけで評価すると、動作とコードの質の両方を満たした割合は、首位の Claude Fable 5 でも34.6%だった（二次のみ。論文は一次未読）
  - 規模: 18モデル・46通りの設定で、95件の課題を3回ずつ解かせた。3回とも解けた課題だけで数えると、最高は23.3%に下がる
  - 指示の効果: 設計と原因のヒントを足すと、正しく動く割合は平均24.6ポイント上がり、質は2.3ポイント上がった
  - 推論の効果: 設定を最低から最高にすると、正しく動く割合は平均11.6ポイント上がり、質は0.9ポイント下がった。試した Claude の3モデルは、中ほどの設定で総合点が最も高い
  - 注意: 質の採点は AI が行った。記事に Opus 5.6 の結果は無い
  - https://the-decoder.com/vague-prompts-are-holding-your-ai-coding-agent-back-new-benchmark-shows/
  - https://arxiv.org/abs/2612.35119
- [据え置き] **その他の定点** — Grok Build（旧 Cursor）の changelog（12/7）とフォーラム（12/17）、xAI（Grok 4.8 は未掲載）、Devin（12/23）、Aqua Voice（12/22）、TypeSafe、DeepSeek（12/25）、Meta、MCP blog（12/17）、Hugging Face の対象9 org、Obsidian（12/22）、Apple Developer News（12/23）、Cloudflare のブログ（12/23）は動いていない

### セキュリティ

- [セキュリティ] **Mistral Vibe への侵入の続報** — Mistral が侵入を報道に認め、攻撃を数時間で封じ込め、盗まれた認証情報を無効にし、影響した作業環境をすべて廃止したと説明した（12/28 既報の続き。二次のみ・検索結果の要約で確認）
  - 利用者側の作業: 環境が廃止されても、中に置いた API キーやパスワードは有効なまま残る。発行元での再発行が要る
  - 不明な点: 侵入の経路、影響を受けた人数、何が持ち出されたか
  - https://www.bleepingcomputer.com/news/security/mistral-ai-urges-vibe-sandbox-users-to-rotate-creds-after-breach/
  - https://www.techradar.com/pro/security/we-cannot-confirm-precisely-what-data-was-present-mistral-reveals-security-incident-hit-ai-vibe-sandboxes

### 規制・市場

- [動向] **対中チップ規制法が署名なしで成立へ** — トランプ大統領が 12/27、輸出規制近代化法（S.6088）に署名しないが、拒否権も使わないと表明した。12/24 の「署名する」（12/25 既報）から態度を変えたが、1/1 ごろに成立する見込みは変わらない（内容は報道と法律事務所の解説の抜粋による。条文は一次未読）
  - チップ: 一定の性能を超える製品は、中国などへの輸出許可をすべて却下する
  - クラウド: 遠隔からチップを使わせる行為を規制する規則を、成立から60日以内に作る
  - 日本への影響: 日本やオランダなどが米国と足並みをそろえない場合、成立から150日以内に製造装置へ米国の規制を広げる。最大90日の延長が1回できる
  - 中国の反応: 商務省が「断固とした対抗措置を取る」と述べた。具体策は確認できていない
  - https://the-decoder.com/trump-warns-tighter-us-chip-export-controls-could-trigger-world-war-iii-and-a-taiwan-attack/
  - https://gigazine.net/news/20261228-export-control-bill-without-president-signature/
  - https://www.congress.gov/bill/119th-congress/senate-bill/6088
- [動向] **仕事での生成 AI の毎日利用は平均6%** — OECD が 12/11、62か国の約7.2万人に聞いた結果を公表した。加盟国の多くでは成人の60〜75%が使っており、「広く普及したが、まだ浅い」と総括した（二次のみ）
  - 引用時の注意: 多くの国は回答者が約1,000人で、国別の値は誤差が大きい。日本の値は確認できていない
  - https://sustainablejapan.jp/2026/12/28/oecd-ai/134311
  - https://joho-todai.com/adults-use-generative-ai-daily-work-oecd-6-percent-average/
- [据え置き] **未決の買収案件** — Nvidia × Reflection AI、SpaceX × Cognition、Nvidia × Inception に正式発表は見つかっていない

### 国内の導入・調査

- [動向] **AI エージェントの成果物の手直し** — クラウドエースが 12/23、運用担当者111人への調査を公表した。軽微な修正が61.3%、大幅な修正が18.9%で、修正なしで使えるのは15.3%だった
  - 運用の手間: チーム全体で週5時間以上を費やすとの回答が28.8%
  - 引用時の注意: 調査日は 6/9 で、AI 導入支援を手がける企業の調査である
  - https://prtimes.com/main/html/rd/p/000000330.000032396.html
- [動向] **生成 AI の有料版の私的利用は7.7%** — NTTドコモのモバイル社会研究所が 12/28、2026年2月に15〜69歳の7,223人へ聞いた結果を公表した。1年前の5.7%から2.0ポイント増えた。無料版だけを使う人は17.6%から35.1%へほぼ倍増した（二次のみ）
  - 年代の差: 有料版は20代男性が21.4%、20代女性が10.1%
  - https://ai.watch.impress.co.jp/docs/news/2168577.html
  - https://k-tai.watch.impress.co.jp/docs/news/2168590.html
- [予定] **学校向けの生成 AI 指針の改定素案** — 文部科学省が 12/23、中央教育審議会の委員会に改定素案を示した。改定日は空欄である
  - 契約: 定型約款に同意しただけの契約では、重要性の高い情報を扱えないとしている
  - 端末とアカウント: 私用のアカウントや、許可を得ていない私用端末は使えない
  - 新設: サービス提供者が押さえる点をまとめた節が加わった
  - https://www.mext.go.jp/content/20261223-mxt_shuukyo01-000054295_006_02.pdf

## 直近の注目予定

- **12月末ごろ** xAI の Grok 4.8 のベータ版（二次のみ。日付は示されていない）
- **12/30** Copilot code review の課金先の既定が組織に変わる（Business / Enterprise。維持するには Member を保存）
- **12/31** Copilot の Fable 5 系の ZDR 例外が終了 ／ Gemini 3.8 Flash・3.6 Flash の導入価格が終了（1/1 から $1.50／$7.50） ／ App Builder エージェントと vibe.powerapps.com が退役（MC1505609） ／ 非営利向け M365 Copilot の 40% プロモーション終了 ／ Copilot code review の Adaptive 自動レビュー30%引きが終了（太平洋時間 23:59） ／ ChatGPT Business の Fast mode を Standard 速度の消費で使える期間が終了 ／ Claude Security の無償クレジット期間が終了 ／ TypeSafe Jev の50%引きが終了 ／ 公式サイトの Microsoft 365 Copilot Business の年払い割引（月 ¥2,698 相当）が終了（CSP の最大15%プロモーションは 2027-06-30 まで）
- **2027-01-01** 米ニューヨーク州の RAISE Act が発効し、対象の AI 開発企業の登録期限に（二次のみ） ／ 米イリノイ州の SB 315 が発効（二次のみ） ／ Copilot Credit・Agent・GitHub の P3 が CSP・MCA-E・オンライン直販で購入不可、容量パックが月 $200 から $250 に ／ Power Apps Premium の2プランが月 $2 値上げ（MC1592076） ／ 米コロラド州の自動意思決定技術法（SB 26-189）が発効（施行規則は 1/14） ／ 対中チップ規制法 S.6088 が、大統領の署名なしで成立する見込み（1/1 ごろ。二次のみ） ／ Anthropic の新しい開示期限（高・重大度30日）が、この日以降の報告に適用
- **2027年1月** SharePoint の AI ワークフローが上旬から展開（MC1603746） ／ Purview DLP の Cowork プロンプト内ファイル検査のプレビューが中旬に開始（MC1606436） ／ Teams Workflows の AI 機能が中旬から順次 GA ／ 法務プラグインの展開完了と Learning Agent の個人向け学習の GA（中旬） ／ Teams の Event Highlights が下旬に展開（MC1605704） ／ Targeted release が退役 ／ Researcher のレポートビューアーの退役開始（MC1584662） ／ Anthropic が次のフロンティアモデルの事前学習を始める予定（さらに延期の可能性あり） ／ Google の広告管理ツールで、許可の無い AI エージェントの利用が禁止（二次のみ。日付は不明） ／ Workspace の Business プランへの Gemini agent の展開が完了
- **2027-01-03 03:00 JST**（1/2 10:00 PT） ChatGPT の Skydive を Plus・Business Standard で週1時間試せる期間が終了
- **2027-01-04 09:00 JST** Claude の対象有料プランで利用上限を最大2倍にする期間が終了
- **2027-01-04 以降** Claude Code on the web から DSA・旧来の Diffie-Hellman だけのサーバーへの接続が終了
- **2027-01-05** Claude Enterprise で Opus 5.6・Sonnet 5.6 の利用可否と既定のモデルが自動で更新（事前に「Opt out」したモデルを除く） ／ Claude Code の advisor が既定でオフに（サブスクリプションと Console） ／ ChatGPT の Read Aloud の旧モデルが終了 ／ GitHub で新規登録する GitHub Apps / OAuth apps は期限つきのユーザートークンのみに ／ 以降、プロキシや独自 CA の下で Claude Code の一部の要求が `/v1/messages/` 配下へ送られる
- **2027-01-05 の終わり** 「12 Days of Astra」の応募締め切り（タイムゾーンの記載なし）
- **2027-01-06** OpenAI `tts-1` / `tts-1-hd` / `gpt-4o-mini-tts` が停止 ／ Claude Enterprise で Sheets・Whiteboards・Motion・Claude Data の認定クエリが既定でオン（設定未選択の組織） ／ Claude Code のネイティブインストールが、配信チャネルの巻き戻しで版を下げなくなる
- **2027-01-08** Bedrock の Claude Sonnet 4.5 が、東京・大阪を含む商用リージョンで延長利用の期間に入る（値上げの見込み） ／ Bedrock の Claude Opus 4.1 が退役 ／ Claude Science の単体アプリが Enterprise で終了
- **2027-01-09** Google AI Ultra のサードパーティ製コーディングエージェント向け試験提供が終了（延長の可能性あり）
- **2027-01-10 ごろ以降** Dispatch のデータ（記憶・会話・タスク一覧）を保存する手段が消えうる（退役通知から少なくとも30日は残る）
- **2027-01-11** OpenAI の EU データレジデンシーで GPT-5.2 / 5.4 / 5.4 mini の `fast` / `priority` 処理が停止
- **2027-01-12** Copilot の targeted organization model rules を GitHub が削除 ／ Gemini 4 のキャッシュ書き込みが入力単価の1.25倍に
- **2027-01-14** OpenAI `gpt-4o` / `gpt-4o-mini` / `gpt-4.1` / `gpt-4.1-mini` が停止 ／ Copilot code review の既定の effort が Adaptive に
- **2027-01-15** Gemini API の `base_environment` が削除（→ `environment` か Agent templates） ／ Claude Enterprise でウェブ検索が既定でオン ／ ChatGPT デスクトップ・Codex CLI・Codex IDE 拡張の Intel Mac サポート終了 ／ アンマネージドの開発者環境の削除開始 ／ Copilot Studio 標準ハーネスの Claude Sonnet 4.6 が退役（延長あり）
- **2027年1月中旬（1/16 以降）** TypeSafe の `api.typesafe.ai` が EU と APAC でも処理を開始（米国だけで処理するなら `api.us.typesafe.ai`）
- **2027-01-19** CSP Program Guide に「Circumvention of Pricing and Terms」が加わる ／ Claude Enterprise でブラウザ作業中の確認コード取得が既定でオン
- **2027-01-20** Claude Code の advisor が AWS Marketplace 課金の Enterprise・Claude Platform on AWS・Google Cloud（Anthropic 管理）でもオフに ／ OpenAI `gpt-realtime` / `gpt-audio` / `gpt-4o-realtime` 系が停止
- **2027-01-21** MCP サーバーのスキルが Claude の Team / Enterprise で既定でオン ／ SpaceXSI のサブプロセッサー設定が未選択のテナントで「All users」に（MC1595002） ／ 全世界で Cowork のブラウザー利用が既定オン（MC1585902）
- **2027-01-22** `claude-opus-4-5-20251101` / `claude-opus-4-5` が Claude API から退役
- **2027-01-25** Power Platform 版のスケジュール済みプロンプトが退役（MC1550533）
- **2027-01-27** Bedrock の Claude Sonnet 4.5 が、米政府向けの2リージョンでも延長利用の期間に入る
- **2027-01-30** Salesforce プラグイン（Copilotforce）の GA 目標日（MC1603749） ／ Gemini API の TTS preview 3種が停止 ／ ChatGPT Classic（旧デスクトップアプリ）が終了（二次のみ）
- **2027-01-31** Microsoft Perception の試用枠の申し込み終了
- **2027-02-01** OpenAI `gpt-5.5-cyber-preview` が停止 ／ Google Workspace で外部 AI エージェントの MCP 利用の強制が開始 ／ ChatGPT Sites のホスティングで月間枠の超過分の課金が開始 ／ CMR のアプリ起動に Power Apps Premium の自動割り当て（MC1598761） ／ Microsoft Copilot ハーネスの Claude Sonnet 4.6 が退役
- **2027年2月** VS Code の Copilot から Local harness を削除
- **2027-02-10** OpenAI `gpt-image-2` が停止 ／ Claude Meetings の成果物の無料期間が終了
- **2027-02-15** Microsoft Copilot ハーネスの GPT-6 Sol・Claude Opus 4.8・Opus 5・Sonnet 5 が退役
- **2027-02-16** Claude Code の auto mode がサーバー側の安全チェック必須に（2.1.345 未満と、要求を書き換えるゲートウェイでは使えない）
- **2027-02-23** Bedrock の Claude Opus 4.5 が延長利用の期間に入る（値上げの見込み。停止は 5/23）
- **2027-02-26** OpenAI `whisper-1` / `gpt-4o-transcribe` 系と `/v1/audio/translations` が停止
- **2027-02-28** FedRAMP と延期承認済み Enterprise ワークスペースのカスタム GPT が退役
- **2027-03-01** GPT-6.2 Astra・Sol の Ultrafast が Standard の3倍から6倍に ／ 以降、Gemini の Gems が業務・企業向けでも廃止（教育向けは6月）
- **2027年3月上旬** Purview DLP の Cowork プロンプト内ファイル検査が GA（MC1606436）
- **2027-04-01** OpenAI `gpt-5.1` / `gpt-5.3-codex` / `gpt-5.4-nano` が停止 ／ Google Workspace の AI エージェント向け利用枠で、標準枠を超えた分の課金が開始
- **2027-04-08** Bedrock の Claude Sonnet 4.5 が商用リージョンで停止（米政府向けは 4/27）
- **時期未定** Claude API が TLS 1.3 を必須に（12/18 告知） ／ Google が生成 AI の禁止用途ポリシーに、暗号を弱める利用の禁止を明記（12/27 予告）

## 改善メモ

- ソース間の食い違い: Codex の3回目のリセットは、01 が追跡サイトをもとに完了とし、03 は完了を確認できていないとしている。両方の見方を併記し、一次未読と添えた
- ソース間の選び方の差: 広告管理ツールの AI エージェント禁止は 01 がハイライトにしたが、12/19 の本サマリーに載せた話題なので、新しい点だけをカテゴリ別まとめに置いた。Orca・S.6088・Senior SWE-bench も、補充の順で先に来る Copilot Studio の2件を採ったためカテゴリ別まとめに置いた
- 記録の補足: Copilot Credits の値上げは注目予定に載せていたが、本文の項目が無かったので本日加えた
- 注目予定の補充: Claude Enterprise のモデル設定の自動更新（1/5）、Gemini API の `base_environment`（1/15）、広告管理ツールの制限と Workspace の Gemini agent の展開完了（1月）を加えた
- 01: 継続提案1件（B-104 OpenAI Blog と ChatGPT Release Notes の取得方法を一次へ戻す、5回目）
- 02: 新規提案・障害の変化なし。継続提案2件（最多: B-091 Claude のサブプロセッサーのページの登録、5回目）
- 03: 提案なし。`ai.watch.impress.co.jp`・`k-tai.watch.impress.co.jp`・`arxiv.org`・`sustainablejapan.jp`・`www.nii.ac.jp`（いずれもゲートウェイ拒否）を台帳に新規記録
