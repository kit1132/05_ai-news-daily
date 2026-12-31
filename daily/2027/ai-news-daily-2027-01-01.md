# AI News Daily Summary — 2027-01-01

## 今日のハイライト

### 1. [廃止] 米 NIST が、広く使われる暗号「P-256」と「Ed25519」を2027年末で打ち切る — 2035年までとされていた猶予が8年縮んだ

**要点**: 米国の標準機関 NIST が 12/30、暗号方式の廃止日程を大きく早めた。Web サイトの証明書や SSH の鍵に多い P-256 と Ed25519 は、2027年末を過ぎると新しい署名や鍵の生成に使えなくなる。耐量子暗号への移行は、2030年代の課題から今年の課題に変わった。

**詳細**: 日程は、業界団体 Cloud Security Alliance の GitHub の記録と The Decoder の記事による（NIST と NSA のページは一次未読）。
- 今すぐ非推奨: 384ビット未満の楕円曲線（P-256、Ed25519 など）。2027-12-31 を過ぎると禁止になる。既存の署名の検証などは例外である
- 2028年末より後: RSA と、384ビット以上の楕円曲線が非推奨になる。量子計算機に弱い方式は、2032年末より後に原則禁止の予定である
- 先に替えるもの: DSA、古い Diffie-Hellman、ペアリング方式。NSA・CISA・NIST など米5機関が、同じ日の声明で名指しした
- 理由: 米国の主要な研究機関が見つけた数学上の発見。具体的な弱点は公表されていない
- Chrome の期限: 2027-03-15 から、P-256 の鍵を使う認証局につながる公開サイトの証明書を信頼しない。社内だけの認証局は対象外である
- 日本での扱い: NIST の基準は米政府向けで、日本企業への直接の義務ではない

- https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/201
- https://the-decoder.com/washingtons-latest-encryption-warning-names-the-algorithms-companies-should-replace-first/
- https://blog.google/security/keeping-https-connections-safe-in-chrome/
- https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/ （URL 未確認）

### 2. [料金] Copilot Credits の容量パックは、本日から従量課金と同じ単価になる — 前払いしても安くならず、余った分は翌月に繰り越せない

**要点**: 容量パックが月 $200 から $250 に上がり、1クレジットあたり $0.008 から $0.01 になる。従量課金の単価も $0.01 だと、本日初めて一次で確かめた。パックで先に買う割安さは消え、使い切らない月は従量課金より割高になる。

**詳細**: 根拠は、Microsoft の Copilot Studio Licensing Guide と Copilot Credits Guide（どちらも2026年12月版）。値上げと P3 の販売終了は 12/18 に既報で、本日が発効日にあたる。
- 単価の出し方: パックの価格を25,000クレジットで割った値
- 適用の範囲: 本日以降の購入と更新に限られる。既存の契約は契約条件のまま続く
- 事前購入プラン（P3）: Agent・Copilot Credit・GitHub の P3 は、CSP・MCA-E・オンライン直販では本日から購入も更新もできない。Copilot Credit P3 の5〜20%の段階割引も無くなる
- 残る前払い: AI Flex Plan（1年か3年）。Foundry・GitHub AI・Security Copilot にも充てられるが、買えるのは MCA-E に限られる
- パックを使い切った後: 従量課金を設定しておけば、超えた分だけがそちらに計上される

- https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/ai/MicrosoftCopilotStudioLicensingGuide.pdf
- https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/ai/CopilotCreditsGuide.pdf
- https://learn.microsoft.com/en-us/partner-center/announcements/2026-december

### 3. [セキュリティ] Codex のデスクトップアプリが、分析をオフにしていてもコードの変更を OpenAI に送っていた — 6月からの不具合で、何を送られたかは確認できない

**要点**: OpenAI が 12/31、Codex アプリの不具合を認めた。利用状況の分析を切っていても、手元のコードの差分がサーバーに送られていた。設定を切れば外に出ない、という前提は約半年間成り立っていなかった。データは削除されるため、利用者は自分の分を確かめられない。

**詳細**: GitHub の報告と、OpenAI の Codex 責任者 Thibault Sottiaux 氏の投稿の転載による（X の投稿は一次未読）。
- 送られたもの: 作業の開始時や合間にあった変更と、Git に未登録の新しいファイル。報告者の試験では、偽の API キーやパスワードもそのまま含まれた。`.gitignore` で除外したファイルは含まれなかった
- 確認された環境: Linux 版 `26.1218.102019`。報告者は、macOS 版の関連コードも同じだとしている。Codex CLI から送られた例は確認されていない
- OpenAI の対応: 機能を止め、届いた分もサーバー側で捨てるようにした。保存済みのデータは 12/31 中に消し終えるとしたが、完了の発表は確認できていない
- 学習への利用: 学習をオフにした利用者の分は使っていないと、同氏は説明している
- 分かっていないこと: 影響した人数と、企業向けプランが含まれるか

- https://github.com/openai/codex/issues/71902
- https://news.ycombinator.com/item?id=51136933
- https://x.com/thsottiaux/status/2138705110570336332

### 4. [セキュリティ] Claude Desktop が会話の題名を外部の不正検知会社に送っていたと、研究者が指摘した — 企業向けの契約も例外ではなかったと報じられた

**要点**: 研究者の David Bellamy 氏が、Claude の Mac アプリから会話の題名が米 Sift 社へ平文で送られていた記録を公開した。12/30 既報の端末検査は個人プランだけの話だったが、今回は会社の契約にも及ぶ可能性がある。

**詳細**: 報道は検索結果の抜粋による（一次未読）。Anthropic の説明は見つかっていない。
- 送られたとされるもの: 会話の題名、会話の URL、アカウントの ID、端末の特徴。公開された記録（2026-09-11 の通信）に、会話の本文は無い
- 送り方: `s-cdn.anthropic.com` という、Anthropic のものに見えるアドレスを経由していた
- 公式に確かめられること: Anthropic の委託先一覧に、Sift が「不正と悪用の検知」の目的で載っている。対象は Claude for Government を除く全製品である
- 割れている点: 題名の送信はすでに止まったとする報道と、まだ確認できないとする報道がある

- https://www.tomshardware.com/tech-industry/cyber-security/claude-desktop-sent-plaintext-chat-titles-to-third-party-tracker-sift-through-a-cloaked-subdomain-telemetry-included-hardware-details-timestamps-and-chat-urls-with-zero-exemptions-for-enterprise-customers
- https://trust.anthropic.com/subprocessors

### 5. [仕様] Copilot CLI の試験版で、ファイル作成を止めるフックが効くようになった — Claude 形式で書いた許可・拒否の判定が、新規作成には適用されていなかった

**要点**: GitHub が 12/31、Copilot CLI の試験版 `v1.0.130-21` を出した。Claude Code と同じ書き方の `PermissionRequest` フックが、ファイルの新規作成にも効く。Claude Code 用の設定を流用して書き込みを止めたつもりでも、作成は素通りしていたことになる。

**詳細**: 安定版は `v1.0.129` のままで、修正はまだ入っていない。`-19`〜`-21`（12/30〜31）の主な変更は次のとおり。
- フックの一括停止: ユーザー設定の `disableAllHooks` が、ユーザー・リポジトリ・プラグインのフックをまとめて止める
- 拡張機能の通信: 拡張機能の fetch API を使う通信も、サンドボックスの制限に従う
- Windows: `2>&1` で出力をまとめるだけの PowerShell コマンドにも、シェルの許可ルールが適用される
- MCP: `/mcp` からローカルのサーバーを再起動すると、`env` の変更が CLI を立ち上げ直さなくても反映される
- Gemini: Azure DevOps の作業項目ツールなどをオンにしていると指示を拒む不具合が直った
- クレジット: `sessionStart` フックを使う環境で、再開のたびにキャッシュが無効になる無駄が無くなった

- https://github.com/github/copilot-cli/releases/tag/v1.0.130-21
- https://github.com/github/copilot-cli/releases/tag/v1.0.130-20
- https://github.com/github/copilot-cli/releases/tag/v1.0.130-19

## カテゴリ別まとめ

### Anthropic / Claude

- **Claude Desktop の題名の送信**（ハイライト4参照）
- [セキュリティ] **Anthropic への攻撃を CEO が認める** — Anthropic の Dario Amodei CEO が、今週の攻撃で侵入されなかったと X で明かした（12/31 既報の続き。二次のみ。投稿は一次未読）。防げたかどうかは運にも左右されるとしている
  - 今後の方針: 2027年はセキュリティを最優先にし、1月から対策への人の移動を速める。優秀な開発者の一部は、すでに担当へ移した
  - 業界への呼びかけ: 開発が遅くなっても、各社が対策への投資を大きく増やすよう求めた
  - 分かっていないこと: 攻撃の回数と侵入経路、Google への侵入者と同じかどうか
  - https://the-decoder.com/anthropic-fends-off-hackers-as-ceo-dario-amodei-pledges-to-make-security-its-top-priority/
  - https://www.bleepingcomputer.com/news/security/anthropic-confirms-failed-cyberattacks-amid-google-ai-breach/
  - https://x.com/DarioAmodei/status/2138418069097906601 （URL 未確認）
- [動向] **Claude Desktop の端末検査をめぐる集団訴訟** — Claude の利用者2人が 12/30、端末検査「Umber Finch」（12/29・12/30 既報）を無断で配ったとして、Anthropic を米カリフォルニア州北部の連邦地裁に訴えた（二次のみ。検索結果の要約により、記事と訴状は未読）
  - 請求: プライバシーの侵害など11項目。検査が実際に動かなかった端末の有料契約者も、対象に含めるよう求めている
  - 範囲: 原告は米国の利用者に限られ、日本の利用者は含まれない。集団訴訟としてはまだ認められていない
  - https://www.tomshardware.com/tech-industry/artificial-intelligence/claude-users-sue-anthropic-over-hidden-umber-finch-scanning-software-that-functioned-as-spyware-proposed-classes-cover-free-pro-max-and-ultra-accounts-checked-between-december-15-and-27
  - https://www.digitaltrends.com/computing/anthropic-claude-desktop-class-action-lawsuit/ （URL 未確認）
- [観測] **Claude の iOS アプリでの購入の障害** — Anthropic が、12/31 15:10Z〜17:10Z（1/1 0:10〜2:10 JST）ごろ、iOS アプリでの購入が失敗したり遅れたりしたと公表した。失敗は止まったが、18:21Z の時点で、支払い済みなのにプランが反映されない人が残っている
  - Anthropic の案内: 買い直さずにアプリを開き直し、Settings → Billing → Restore purchases を試す
  - https://status.claude.com/incidents/69zc2j27fhhf
- [据え置き] **Anthropic の定点** — Claude Code（`2.1.358`。npm の `stable` は `2.1.352`）、Claude Platform のリリースノート（12/22）、モデル退役一覧、料金、`/news`（12/21）、`/research`（12/23）、Claude の changelog（12/22）は動いていない
  - https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
  - https://platform.claude.com/docs/en/release-notes/overview

### OpenAI / Codex / ChatGPT

- **Codex アプリのコード送信**（ハイライト3参照）
- [据え置き] **OpenAI の定点** — Codex CLI（安定版 `0.180.0`、pre-release `0.181.0-alpha.34`）、ニュース（12/23）、ChatGPT のリリースノート（12/23）、API changelog（12/21）、deprecations（モデル表27行・Feature 表2行）、料金は動いていない
  - https://developers.openai.com/api/docs/deprecations

### Copilot Studio / Power Platform / Microsoft

- **Copilot Credits の容量パックの値上げ**（ハイライト2参照）
- [料金] **Power Apps Premium の値上げ** — 本日以降に始まる契約と更新から、Power Apps Premium が1ユーザー月 $20 から $22 に、2,000席以上のプランは $12 から $14 になる（MC1592076・既報の発効日）。契約期間の途中では変わらず、円などの現地通貨の価格も同程度に改定される
  - https://mc.merill.net/message/MC1592076
- [仕様] **ワークフローの接続の権限** — Copilot Studio のワークフローで、作成者が接続ごとに「実行する人のアカウント」か「1つの共有アカウント」かを選べる。Microsoft Copilot ハーネスの機能で、対応地域へ順に展開中である。日本が入ったかは書かれていない（Learn・12/16 19:05Z 更新、初掲載）
  - 設定の場所: 設計画面の「More options（…）> Manage connections」。公開し直すと反映される
  - 共有の影響: 共有を選ぶと、本人に権限の無いデータも扱える
  - 一次の食い違い: このページは、エージェントから呼ぶときに選択が特に重要だとする。別のページは、エージェントから呼ぶと必ず本人の接続で動くとする（11/16 既報）
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/workflows-experience/manage-connections-workflow
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/tools-add-workflow
- [仕様] **Code ノードの制限** — Copilot Studio のワークフローで Python を動かす Code ノードは、外部の API を呼べず、ライブラリの追加もファイルの出力もできない（Learn・12/5 01:03Z 更新、初掲載）。12/1 に GA の予定だったが、Learn の表記は本番向けでないプレビューのままである
  - 実行環境: Python 3.12。制限時間は既定60秒で、1〜300秒の間で変えられる
  - 使えるライブラリ: pandas、openpyxl、python-docx、pdfplumber など
  - つまずきやすい点: 直接入力した値はすべて文字列で渡る。数値に変換しないと、実行が失敗することがある
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/workflows-experience/code-node-workflow
  - https://www.microsoft.com/microsoft-365/roadmap?id=580866
- [仕様] **エージェントのメモリと過去の会話の検索** — Copilot Studio のメモリをオンにすると、過去の会話を最大100セッションまで検索する機能も有効になる。記憶を消しても元の会話が回答に使われうることは、11/23 に既報である（Learn・12/11 と 12/22 更新）
  - 検索の範囲: 同じ利用者と同じエージェントの会話に限られる。使われないまま28日たつと消える
  - 切り方: 会話の検索だけをオフにする設定は無い。メモリポータルに、検索対象の会話は表示されない
  - 限界: 「機密は覚えない」という指示は、保存を確実に防ぐものではない。記録の保存義務を満たす手段にもならない
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/faq-memory
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/memory-instructions
- [仕様] **Word・Excel・PowerPoint のエージェントのモデル** — Copilot アプリの中でファイルを作る3つのエージェントは、Anthropic のモデルだけで動く。管理者が Anthropic を無効にすると、ほかのモデルには切り替わらず、エージェントごと使えなくなる（Learn・12/9 06:07Z 更新）
  - 必要なライセンス: 有償の Microsoft 365 Copilot。商用クラウドの大半のテナントで、Claude は既定でオンになっている
  - 紛らわしい表示: 無効にした後も、ストアに Office Agent が残ることがある
  - 撤去の予定との関係: 単体の Word・Excel・PowerPoint エージェントは、12月下旬までに撤去する予定が11月に告知されている（MC1536062）。Learn のページが撤去後の姿を指すかは確かめていない
  - https://learn.microsoft.com/en-us/copilot/manage/wordexcelppt-agents
  - https://learn.microsoft.com/en-us/copilot/implement/connect-to-ai-subprocessor
- [仕様] **Azure AI Search のナレッジ接続** — 作成者がエンドポイントと API キーを手で設定すると、壊れた接続が残り、同じ環境の全エージェントに影響することがある（Learn・12/17 更新）。対象は標準ハーネスのエージェントである
  - 復旧の方法: 壊れた接続を消す画面は無い。エージェントの外部アクセスをリセットするか、エージェントを作り直す
  - 登録できる数: ベクトルインデックスは1つだけ
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-azure-ai-search
- [新機能] **Foundry の GPT-6.3 Astra と GPT-Ada** — Microsoft Foundry で GPT-6.3 Astra が GA になり、上位の GPT-Ada が審査制のプライベートプレビューに入った（12/21 14:00Z）。Azure ブログを読めるようになり、本日初めて確認した
  - データの処理場所: GPT-Ada の Data Zone は米国と EU だけで、日本を含む他の地域は Global Standard になる。GPT-6.3 Astra には APAC の Data Zone もある
  - https://azure.microsoft.com/en-us/blog/gpt-ada-joins-6-3-astra-in-microsoft-foundry-frontier-intelligence-for-the-worlds-hardest-problems-from-the-cloud-customers-trust/
- [動向] **Power Apps と Power Automate の日本語書籍** — 『Copilot とはじめる Power Apps / Power Automate 実践ガイド』（吉田智哉著・技術評論社）の書評が Qiita に出た。評者は、後から変えられない Dataverse の内部名を先に英語で作る手順の解説を評価している（二次のみ）
  - https://qiita.com/Takashi_Masumori/items/fae5f87fbc1d1fe04849
- [据え置き] **Microsoft 365 Copilot Business の割引価格** — 初年度の割引は 12/31 までと書かれているが、確認時点の公式ページの表示は月 ¥2,698 相当で、通常の ¥3,148 には戻っていない
  - https://www.microsoft.com/ja-jp/microsoft-365-copilot/pricing
- [据え置き] **Microsoft の定点** — 控えのある Learn の20ページは前回と一致し、Release Notes は December 15 が最新のまま。Partner Center の1月ページは未公開で、Copilot・Copilot Studio・Power Platform・Agent 365・SharePoint・CMR のブログにも新着は無い。PnP のコミュニティコールは 12/29 と 12/31 が休みで、次回は 1/7 15:00Z
  - https://learn.microsoft.com/en-us/copilot/improve/release-notes
  - https://pnp.github.io/blog/weekly-agenda/26-12-28/

### GitHub

- **Copilot CLI の試験版**（ハイライト5参照）
- [据え置き] **Copilot の changelog** — 12/24 の JetBrains 版の更新が最新で、動いていない
  - https://blog.github.com/changelog/?label=copilot

### Google

- [料金] **Gemini API の Flash 系の値上げの発効** — Google の Gemini 3.8 Flash と 3.6 Flash の API 単価が、本日から2倍になる（12/31 既報の発効日）。入力は $0.75 から $1.50、出力は $3.75 から $7.50 に上がる（Standard・100万トークンあたり）
  - Vertex AI: 同じ日に同額になる。処理する地域を指定すると、日本を含めて10%高い（入力 $1.65、出力 $8.25）
  - キャッシュの保存料: 100万トークン・1時間あたり $0.50 から $1.00 に上がる。Batch など、ほかの処理方式の単価も2倍になる
  - 切り替えの時刻: 記載は無い。1/1 05時台（JST）の時点で、ページには新旧の単価が並んでいた
  - https://aistudio.google.com/docs/pricing
  - https://cloud.google.com/model-garden/pricing
- [新機能] **Antigravity CLI `v1.5.31`〜`v1.6.7`** — Google が、Antigravity CLI の changelog に10版（12/15〜31 付）をまとめて載せた。12/12 の `v1.5.30` で止まって見えていたが、版は進んでいた（changelog の要約による。個別の項目は未確認）
  - `v1.5.32`（12/16）: 端末管理（MDM）で配る管理者設定に対応した
  - `v1.6.0`（12/17）: Agent View（12/25 既報）が入った
  - `v1.6.2`（12/22）: ツールを並列で動かす。クラウドのセッションを前の時点へ戻せる
  - `v1.6.4`（12/24）: MCP とプラグインの安全対策を強めた
  - `v1.6.7`（12/31）: 会話の整理に絞り込みが加わり、ツールの承認画面では制御文字が記号で表示される
  - https://antigravity.google/docs/changelog/
- [据え置き] **Google の定点** — Gemini API の changelog（12/22）、Gemini アプリのリリースノート（2026.12.15）、Workspace Updates（12/18）、DeepMind のブログ（12/27）、Antigravity の App `v2.43.1` と拡張 `v1.6.2` は動いていない。Gemini のコード流出で、重みが盗まれたかどうかも明らかになっていない
  - https://aistudio.google.com/docs/changelog

### 開発ツール / 他社モデル

- [新機能] **Orca `v1.4.329`** — Stably AI が 12/31、Claude・Codex・OpenCode がファイルの編集を求めたときに、承認カードへ最初の変更行を差分で出すようにした。全文は Details で開け、別の画面へ移らずに許可を判断できる
  - 利用上限: 保存した全アカウントの上限とリセット時刻が一覧に出る。自動の切り替えは、提供元ごとにオフにできる
  - コマンドの出力: Claude が実行中のコマンドの最新の出力を追える。終わると、所要時間と終了コードが出る
  - 自作の ACP エージェント: モデルと effort を選べる
  - Linux x64 の常駐サーバー: 何も動いていないときに、新しい版を自動で入れる。Settings → General → Updates でオフにできる
  - https://github.com/stablyai/orca/releases/tag/v1.4.329
- [新機能] **Devin の脆弱性テストの上限撤廃** — Cognition が、Devin の Red Teaming で選べるリポジトリの上限（1,000件）を外した（12/30 付）。直した箇所は、最大50件をまとめて再テストできる
  - 対象の範囲: ホスト・IP アドレス範囲・ドメインの数の上限も無くなった（12/25 付）
  - 添付ファイル: 上限が、どの入力欄でも 75MB から 1GB に上がった（12/25 付）
  - 権限: 管理者は、メンバーやグループに複数のロールをまとめて割り当てられる（12/25 付）
  - https://docs.devin.ai/release-notes/overview
- [予定] **Grok 5 の限定ベータ** — Elon Musk 氏が 12/30（米東部時間）、SpaceX の次期モデルを Grok 5 と名付け、選んだ利用者にベータ版を開いたと投稿した（二次のみ。投稿は一次未読）。一般の利用者と開発者はまだ使えず、公開モデルの最新は Grok 4.7 のままである
  - 性能の主張: Tesla と SpaceX の技術課題の一部で、公開済みの最先端モデルをすべて上回るとしている。課題の名前・点数・比較相手は示していない
  - 分かっていないこと: 料金、一般公開日、参加者の選び方。直前まで Grok 4.8 と呼んでいたモデルとの関係もはっきりしない
  - API: xAI の公式のモデル一覧に Grok 5 は載っていない
  - https://docs.grok.com/developers/models
  - https://insight.tmcnet.com/insight/grok-5-enters-limited-beta-as-musk-claims-engineering-wins-a006ba
  - https://dev.to/modelito/grok-5-is-in-a-limited-beta-not-released-what-musks-post-says-and-leaves-out-4jnf
- [据え置き] **その他の定点** — Grok Build（旧 Cursor）の changelog（12/7）とフォーラム（12/17）、xAI のリリースノート、Aqua Voice（12/22）、TypeSafe、DeepSeek（12/25）、Meta、MCP blog（12/17）、Hugging Face の対象9 org、Obsidian（12/22）、Apple Developer News（12/23）、Cloudflare のブログ（12/23）は動いていない
  - https://docs.grok.com/developers/release-notes

### 規制・市場

- **NIST の暗号の廃止日程**（ハイライト1参照）
- [動向] **米国の州の AI 法の発効** — ニューヨーク州の RAISE Act（12/27 既報）に加え、カリフォルニア州でも大手プラットフォームの義務が 1/1 付で始まる（二次のみ。法令は一次未読）
  - ニューヨーク州: 年間売上が5億ドルを超える最先端 AI の開発企業が対象。重大事故は72時間以内に届け出る。民事罰は初回が最大100万ドル、2回目以降は最大300万ドルである
  - カリフォルニア州: 月間利用者が200万人を超えるプラットフォームに、AI 生成かどうかを示す来歴情報の検出と表示を求める
  - https://techcrunch.com/2026/11/10/openai-anthropic-face-new-oversight-as-new-yorks-ai-safety-law-takes-effect/
  - https://www.onetrust.com/blog/california-ai-transparency-act-requirements-deadlines-and-compliance-steps/
- [セキュリティ] **米バージニア州の非常事態宣言** — Spanberger 知事が 12/31、サイバー攻撃を理由に知事令27号で非常事態を宣言した。クリスマス期間に州の2機関が攻撃を受けた（二次のみ。知事の発表は一次未読）
  - 中身: 州兵のサイバー部隊を動かし、最大1,200万ドルの緊急支出を認める
  - AI との関係: 州は、攻撃者が AI を使う例が増えていると説明している
  - https://virginiamercury.com/2026/12/31/spanberger-cites-cyberattacks-at-2-more-state-agencies-declares-emergency-over-escalating-digital-threats-in-virginia/
  - https://www.washingtonexaminer.com/policy/technology/4848966/spanberger-state-of-emergency-cyberattack-virginia/
- [据え置き] **対中チップ規制法 S.6088** — 成立はまだ確認できない。成立日は 1/1 とする報道と 1/2 とする報道に分かれている（二次のみ）
  - https://chipsact.com/export-controls-modernization-act/
- [据え置き] **未決の買収案件と国内の導入事例** — Nvidia × Reflection AI、SpaceX × Cognition、Nvidia × Inception に続報は無い。国内の導入事例にも、効果を確かめられる新着は無い

## 直近の注目予定

- **2027-01-01（本日）** Gemini 3.8 Flash・3.6 Flash などの単価が2倍に ／ 米ニューヨーク州の RAISE Act が発効し、対象の AI 開発企業の登録期限に（二次のみ） ／ 米イリノイ州の SB 315 が発効（二次のみ） ／ 米カリフォルニア州で AI 生成物の来歴表示の義務が開始（二次のみ） ／ Copilot Credit・Agent・GitHub の P3 が CSP・MCA-E・オンライン直販で購入不可、容量パックが月 $200 から $250 に ／ Power Apps Premium の2プランが月 $2 値上げ（MC1592076） ／ 米コロラド州の自動意思決定技術法（SB 26-189）が発効（施行規則は 1/14） ／ 対中チップ規制法 S.6088 が、大統領の署名なしで成立する見込み（1/2 とする報道もある。二次のみ） ／ Anthropic の新しい開示期限（高・重大度30日）が、この日以降の報告に適用
- **2027年1月** モデル駆動型アプリの行の要約が GCC と GCC High で GA（Roadmap 576279） ／ Power Automate のデスクトップフローの再生と外部ログ連携が GA（Roadmap 582582・582583） ／ SharePoint の AI ワークフローが上旬から展開（MC1603746） ／ Purview DLP の Cowork プロンプト内ファイル検査のプレビューが中旬に開始（MC1606436） ／ Teams Workflows の AI 機能が中旬から順次 GA ／ 法務プラグインの展開完了と Learning Agent の個人向け学習の GA（中旬） ／ Teams の Event Highlights が下旬に展開（MC1605704） ／ Targeted release が退役 ／ Researcher のレポートビューアーの退役開始（MC1584662） ／ Anthropic が次のフロンティアモデルの事前学習を始める予定（さらに延期の可能性あり） ／ Google の広告管理ツールで、許可の無い AI エージェントの利用が禁止（二次のみ。日付は不明） ／ Workspace の Business プランへの Gemini agent の展開が完了
- **2027-01-03 03:00 JST**（1/2 10:00 PT） ChatGPT の Skydive を Plus・Business Standard で週1時間試せる期間が終了
- **2027-01-04 09:00 JST** Claude の対象有料プランで利用上限を最大2倍にする期間が終了
- **2027-01-04 以降** Claude Code on the web から DSA・旧来の Diffie-Hellman だけのサーバーへの接続が終了
- **2027-01-05** Claude Enterprise で Opus 5.6・Sonnet 5.6 の利用可否と既定のモデルが自動で更新（事前に「Opt out」したモデルを除く） ／ Claude Code の advisor が既定でオフに（サブスクリプションと Console） ／ ChatGPT の Read Aloud の旧モデルが終了 ／ GitHub で新規登録する GitHub Apps / OAuth apps は期限つきのユーザートークンのみに ／ 以降、プロキシや独自 CA の下で Claude Code の一部の要求が `/v1/messages/` 配下へ送られる
- **2027-01-05 の終わり** 「12 Days of Astra」の応募締め切り（タイムゾーンの記載なし）
- **2027-01-06** OpenAI `tts-1` / `tts-1-hd` / `gpt-4o-mini-tts` が停止 ／ Claude Enterprise で Sheets・Whiteboards・Motion・Claude Data の認定クエリが既定でオン（設定未選択の組織） ／ Claude Code のネイティブインストールが、配信チャネルの巻き戻しで版を下げなくなる
- **2027-01-08** Bedrock の Claude Sonnet 4.5 が、東京・大阪を含む商用リージョンで延長利用の期間に入る（値上げの見込み） ／ Bedrock の Claude Opus 4.1 が退役 ／ Claude Science の単体アプリが Enterprise で終了
- **2027-01-09** Google AI Ultra のサードパーティ製コーディングエージェント向け試験提供が終了（延長の可能性あり）
- **2027-01-10 ごろ以降** Dispatch のデータ（記憶・会話・タスク一覧）を保存する手段が消えうる（退役通知から少なくとも30日は残る）
- **2027-01-11** OpenAI の EU データレジデンシーで GPT-5.2 / 5.4 / 5.4 mini の `fast` / `priority` 処理が停止 ／ 認定試験 AB-100 の範囲が変更（英語版）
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
- **2027-01-29** Copilot Studio の音声エージェントの読み方の指定が GA（MC1609301）
- **2027-01-30** Salesforce プラグイン（Copilotforce）の GA 目標日（MC1603749） ／ Gemini API の TTS preview 3種が停止 ／ ChatGPT Classic（旧デスクトップアプリ）が終了（二次のみ）
- **2027-01-31** Mac の Microsoft AutoUpdate を 4.87 以降にする期限（MC1610553） ／ Microsoft Perception の試用枠の申し込み終了
- **2027-02-01** OpenAI `gpt-5.5-cyber-preview` が停止 ／ Google Workspace で外部 AI エージェントの MCP 利用の強制が開始 ／ ChatGPT Sites のホスティングで月間枠の超過分の課金が開始 ／ CMR のアプリ起動に Power Apps Premium の自動割り当て（MC1598761） ／ Microsoft Copilot ハーネスの Claude Sonnet 4.6 が退役
- **2027年2月** SharePoint Knowledge Base のパブリックプレビュー開始（MC1610559） ／ Power Apps の生成ページの GitHub 接続が GA（Roadmap 576285） ／ エージェントのトリガーが GCC High で GA（Roadmap 583883） ／ VS Code の Copilot から Local harness を削除 ／ Power Automate for desktop の MCP サーバーがプレビュー（Roadmap 582581）
- **2027-02-09** 主要 AI 企業のトップ5人が米下院の公聴会で証言
- **2027-02-10** OpenAI `gpt-image-2` が停止 ／ Claude Meetings の成果物の無料期間が終了
- **2027-02-15** Microsoft Copilot ハーネスの GPT-6 Sol・Claude Opus 4.8・Opus 5・Sonnet 5 が退役
- **2027-02-16** Claude Code の auto mode がサーバー側の安全チェック必須に（2.1.345 未満と、要求を書き換えるゲートウェイでは使えない）
- **2027-02-23** Bedrock の Claude Opus 4.5 が延長利用の期間に入る（値上げの見込み）
- **2027-02-26** OpenAI `whisper-1` / `gpt-4o-transcribe` 系と `/v1/audio/translations` が停止
- **2027-02-28** FedRAMP と延期承認済み Enterprise ワークスペースのカスタム GPT が退役
- **2027-03-01** GPT-6.2 Astra・Sol の Ultrafast が Standard の3倍から6倍に ／ 以降、Gemini の Gems が業務・企業向けでも廃止（教育向けは6月）
- **2027-03-08** Fable 5.2 ローンチ特典のリセット（Max / Ultra / premium 席）が失効
- **2027年3月上旬** Purview DLP の Cowork プロンプト内ファイル検査が GA（MC1606436）
- **2027年3月** Purview DLP の Foundry エージェント向けがプレビュー（Roadmap 582698） ／ Power Automate for desktop の MCP サーバーが GA（Roadmap 582581）
- **2027-03-15** Chrome が、P-256 の鍵を使う認証局につながる公開サイトの証明書を信頼しなくなる（社内だけの認証局は対象外）
- **2027-03-30** Bedrock の Llama 3〜4 系・DeepSeek-R1 と V3.1・Gemma 3・Qwen3 Coder・GLM 4.7 などが停止 ／ MCP 仕様 `2027-03-30` 版のリリース予定
- **2027-04-01** OpenAI `gpt-5.1` / `gpt-5.3-codex` / `gpt-5.4-nano` が停止 ／ Google Workspace の AI エージェント向け利用枠で、標準枠を超えた分の課金が開始
- **2027-04-08** Bedrock の Claude Sonnet 4.5 が商用リージョンで停止（米政府向けは 4/27）
- **2027-05-01** Office 365 A1 のパートナー経由の販売が終了（MC1609347）
- **2027年5月** SharePoint Knowledge Base が GA（MC1610559）
- **2027-05-17** GitHub Copilot の MAI Code 2・MAI Code 2 Flash の導入価格が終了し、単価が倍に
- **2027-05-23** Bedrock の Claude Opus 4.5 が停止
- **2027-06-01** OpenAI `gpt-live-1` / `gpt-realtime-2` が停止
- **2027年上半期** Anthropic と OpenAI が自社システムの耐量子暗号への移行を終える目標
- **2027-12-31** NIST の基準で、P-256・Ed25519 など384ビット未満の楕円曲線を新しい署名や鍵の生成に使える期間が終了（既存の署名の検証などは例外。一次未読）
- **2028-01-01** Office 365 A1 が退役（MC1609347）
- **時期未定** xAI の Grok 5 の一般公開（限定ベータ中。Grok 4.8 との関係は不明。二次のみ） ／ Claude API が TLS 1.3 を必須に（12/18 告知） ／ Google が生成 AI の禁止用途ポリシーに、暗号を弱める利用の禁止を明記（12/27 予告）

## 改善メモ

- ソース間の差: Musk 氏の次期モデルを、01 は Grok 4.8、03 は Grok 5 としている。03 のほうが新しい投稿にもとづくので Grok 5 とし、4.8 との関係は不明と書いた
- ソース間の差: Claude Desktop の題名の送信、Codex アプリのコード送信、NIST の廃止日程は 03 だけが載せた。01 は米5機関の声明だけを扱い、廃止の期限には触れていない
- ソース間の差: NSA の声明の URL は 01 が「URL 未確認」とし、03 もページを開けていないため、注記を残した
- ソース間の差: Copilot CLI の試験版は、01 が `-19`・`-20` まで、03 が `-21` までを読んでいる。1件にまとめた
- 本サマリーで気づいた点: 02 が載せた Word・Excel・PowerPoint のエージェントの Learn ページは、単体エージェントの撤去の告知（MC1536062）と対応が取れていない。02 での確認が要る
- 選び方の差: 選定基準の期限・前提・利用中ツールに当たる5件を優先した。各ソースがハイライトにした Orca、Antigravity CLI、Devin、Anthropic への攻撃、ワークフローの接続、Code ノード、メモリ、Office のエージェント、Grok 5 は、カテゴリ別まとめに置いた
- 選び方の差: Copilot Credits の値上げは 12/18 に既報だが、従量課金と同じ単価になることが本日初めて一次で分かり、発効日でもあるためハイライトにした
- タグの差: Copilot CLI の試験版は 01 が [版更新]、03 が [仕様] だった。フックの適用範囲が変わるので [仕様] にした
- 注目予定の補充: Chrome の証明書（2027-03-15）、耐量子暗号への移行の目標（2027年上半期）、NIST の期限（2027-12-31）を加えた。MCP の File Uploads 拡張は 12/31 が安定版の目標だったが、完了の告知は見つかっていない（01）
- 01: 新規提案なし。継続提案2件（最多: B-104 OpenAI Blog と ChatGPT Release Notes の取得方法を一次へ戻す、8回目）
- 02: 新規提案2件（B-094 Copilot Credits の料金ガイドの PDF を巡回先に加える、B-095 Azure ブログの RSS を登録する）。継続提案3件（最多: B-091 Claude のサブプロセッサーのページの登録、8回目）。料金ガイドの PDF と `azure.microsoft.com` が復旧した
- 03: 提案なし。`www.nsa.gov`・`csrc.nist.gov`・`www.tomshardware.com`・`www.governor.virginia.gov` など（いずれもゲートウェイ拒否）を台帳に新規記録
