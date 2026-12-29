# AI News Daily Summary — 2026-12-30

## 今日のハイライト

### 1. [セキュリティ] Google から Gemini 4 の2モデルのコードが盗まれた — 利用者のデータに被害の形跡は無いが、モデルの重みが含まれるかは分からない

**要点**: Google が、Gemini を置いたテスト環境に 12/24〜25 に侵入され、Gemini 4 Hydrogen と Gemini 4 Carbon のコードをコピーされたと公表した。サービスは通常どおり動いている。モデルの中身は提供元の中で守られている、という前提が揺らいだ。

**詳細**: Google のブログと、親会社 Alphabet が 12/29 に米証券取引委員会へ出した届出（検索結果の抜粋で確認・一次未読）による。
- 入り口: 従業員の認証情報が絡む脆弱性。中身は説明されていない
- 範囲: 本番とは切り離されたクラウドのテスト環境
- 形跡が無いとされたもの: 顧客・利用者・学習データへのアクセス、未公開を含む他のモデルへのアクセス、モデルの改ざん、内部者の関与
- 明らかにしていないこと: 盗まれた量と、重みが含まれるか。どちらの文書も「コード」とだけ書いている
- 対応: 侵入者のアクセスを遮断し、捜査機関と協力している

- https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/
- https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000091/goog-20261224.htm
- https://the-decoder.com/hacker-steals-code-from-two-of-googles-gemini-ai-models/
- https://www.bleepingcomputer.com/news/security/google-confirms-hackers-stole-gemini-4-ai-model-code-in-breach/

### 2. [セキュリティ] Claude Code と Cursor の認証情報を盗むマルウェアが、偽の配布サイトで広がっている — ツールの欠陥ではなく、別のソフトの入手先から感染する

**要点**: Palo Alto Networks の Unit 42 が 12/28、Windows 向けマルウェア「Digger」の調査を公表した。1月から世界で数百台が感染した。狙いがブラウザーのパスワードだけでなく、コーディングツールのログイン情報にも広がった。盗まれると、非公開のコードを見られたり、利用枠を使われたりするおそれがある。

**詳細**: 数値は、Unit 42 の報告を伝えた記事と検索結果の抜粋による（一次未読）。
- 入り口: PuTTY や FortiClient など約40製品をかたる、100以上の偽サイト。4月には、ChatGPT が案内したリンクから感染した例があった
- 手口: 偽のソフトが遠隔操作ツール ScreenConnect をこっそり入れ、Microsoft Defender を止めて Digger を動かす
- 盗むもの: Claude Code の認証情報、Cursor の認証トークン、ブラウザーの Cookie、Discord のトークン
- 中国の警告: 国家コンピュータウイルス緊急対応センターも同じ日に、よく似たトロイの木馬を警告した。`.claude` フォルダーの `.credentials.json` を外部へ送る
- 分かっていないこと: Claude Code や Cursor の情報を実際に盗まれた人数

- https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/
- https://www.coindesk.com/tech/2026/12/29/crypto-mining-campaign-that-fooled-chatgpt-now-targets-claude-code-and-cursor-logins
- https://joho-todai.com/windows-ai-development-malware-warning-credential-theft/

### 3. [廃止] 教育機関向けの無償プラン Office 365 A1 が2028年1月に退役する — Copilot Chat を含むのは有償の A2 以上になる

**要点**: Office 365 A1 は、パートナー経由の販売が 2027-05-01 に終わり、2028-01-01 に退役する。続けて使う利用者には代わりのライセンスが要る。無償の A0 は学生専用で、メールも Teams も含まない。Copilot Chat を含むと書かれているのは、有償の A2・A3・A5・A7 だけである。

**詳細**: 根拠は MC1609347（12/29 01:51Z・教育機関のテナントだけで確認）と Learn の2ページ。退役の発表は 11/5 で、本日はじめて載せる。
- 対象: Office 365 A1、Student Use Benefit、卒業生向けの無償 Exchange Online
- 切り替えの時期: 2028-01-01 以降、最初の更新か延長のとき。それまでは今の契約とライセンスが有効である
- 販売の終了: Web での直販は 11/5 に終わっている
- 保存容量: 同じ更新時に、テナント共通の 100 TB が無くなり、有償ライセンスの数で決まる方式に変わる
- 一次の食い違い: 契約期間中に A1 を使い続けられる条件を、FAQ は「2027-05-01 より前に始まった契約」、概要ページは「2028-01-01 より前に始まった契約」としている

- https://mc.merill.net/message/MC1609347
- https://learn.microsoft.com/en-us/training/educator-center/instructor-materials/microsoft-365-education-portfolio
- https://learn.microsoft.com/en-us/training/educator-center/instructor-materials/microsoft-365-education-frequently-asked-questions

### 4. [廃止+予定] Foundry のプロンプトを Purview 側の設定だけで検査する計画が中止になった — 代わりになりうる別の計画は、プレビューが2027年3月

**要点**: Microsoft Foundry のアプリとエージェント向けに、機微情報を含むプロンプトを DLP で止める計画が取り下げられた。GA は10月の予定だった。いま Learn が対応済みとしているのは、開発者がアプリに Purview の API を組み込む方法で、管理者の設定だけでは完結しない。

**詳細**: 根拠は Roadmap 558565（12/29 00:08Z に `Cancelled`）。「現時点では進めないと決めた」とあり、理由は書かれていない。
- 今できること: 機微情報の種類を条件にプロンプトをブロックする。PowerShell で対象アプリを指定し、アプリ側が Purview の API を呼ぶ
- 残っている計画: Roadmap 582698「DLP for Microsoft Foundry agents」。プロンプトに加え、応答とツール呼び出しも対象になる
- 残っている計画の時期: プレビューが2027年3月、GA が2027年6月
- 両者の関係: 582698 が後継だとは、どちらの項目にも書かれていない

- https://www.microsoft.com/microsoft-365/roadmap?id=558565
- https://www.microsoft.com/microsoft-365/roadmap?id=582698
- https://learn.microsoft.com/en-us/purview/ai-azure-foundry

### 5. [新機能] AWS が、OpenAI のエージェント実行基盤を Bedrock でプレビュー公開した — OpenAI の API キーは要らないが、東京リージョンでは使えない

**要点**: AWS が 12/28 のブログで「Bedrock Managed Agents for OpenAI」を紹介した。OpenAI の Codex と同じ実行の仕組みを AWS が運用する。OpenAI のモデルでも、推論と会話の履歴を AWS 内に置いたままエージェントを作れるようになった。

**詳細**: 4月に限定プレビューとして発表されていたものである。
- 料金: プレビュー中は追加料金なし。モデルの推論と、使った AWS リソースの分だけを払う。正式提供で変わる可能性がある
- リージョン: バージニア北部・オハイオ・オレゴン・ムンバイの4つ
- 権限と監査: IAM のロールで認証し、CloudTrail に記録できる
- コマンドの実行場所: 自分の AWS アカウント内の AgentCore Runtime、自前のマシン、実行環境なしの3通り
- 旧エンドポイントの利用者: `bedrock-mantle` からの早めの移行を求めている。新機能は 12/1 開始の新エンドポイントにだけ加わり、既存のセッションは引き継がれない。旧側の終了日は書かれていない

- https://aws.amazon.com/blogs/machine-learning/introducing-amazon-bedrock-managed-agents-for-openai-preview
- https://docs.aws.amazon.com/bedrock/latest/userguide/bedrock-managed-agents-openai.html
- https://docs.aws.amazon.com/bedrock/latest/userguide/bedrock-managed-agents-openai-migrate.html

## カテゴリ別まとめ

### Anthropic / Claude

- **Claude Code の認証情報を狙うマルウェア**（ハイライト2参照）
- [セキュリティ] **Claude Desktop の端末検査の続報** — Anthropic が、端末検査「Umber Finch」（12/29 既報）で集めた項目と対象をヘルプで公表し、集めたデータを削除していると説明した
  - 対象: 12/15〜27 に Claude Desktop を使った Free / Pro / Max / Ultra アカウントの10%未満。会社の端末で個人プランを使っていた人は含まれうる
  - 対象外: Team・Enterprise・API のアカウントと、ターミナルの Claude Code
  - 集めた情報: 端末の識別番号（送信前にハッシュ化）、構成と OS の版、ディスク暗号化とウイルス対策の状態、VPN の利用、会社の管理端末かどうか
  - 集めていないもの: 会話、文書、打った文字。ただし、集めなかったデータにも届く作りだったと認めた
  - 直った版: stable は `20.3155.2`、latest は `20.9373.0` 以降、staggered は `19.39161.8` 以降。Linux で apt から入れた場合は手動で更新する
  - 削除とスマートフォン: 削除の申請は要らず、法律で保存が必要な分は残る。iOS と Android のアプリにも似たコードがあり、すでに止めた
  - https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude
  - https://the-decoder.com/anthropic-apologizes-for-secretly-collecting-claude-users-device-data-and-says-its-deleting-it/
- [据え置き] **Anthropic の定点** — Claude Code（`2.1.358`。npm の `stable` は `2.1.352`）、Claude Platform のリリースノート（12/22）、モデル退役一覧、料金、`/news`（12/21）、`/research`（12/23）、Claude の changelog（12/22）は動いていない
  - https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
  - https://platform.claude.com/docs/en/release-notes/overview

### OpenAI / Codex / ChatGPT

- **OpenAI のエージェント実行基盤の Bedrock 版**（ハイライト5参照）
- [新機能] **Codex Cloud の iPhone・iPad プレビュー** — OpenAI が 12/28、Codex Cloud で作った iPhone・iPad アプリを、ブラウザーの中で操作できるようにした。試作の段階では Mac と Xcode が要らなくなった
  - 使えるプラン: Codex Cloud を使える ChatGPT Plus / Pro / Business。Enterprise の記載は無い
  - iPhone での確認: クラウド環境の持ち主のアカウントでサインインし、会話に出る非公開リンクを開く。アプリは端末に入らない
  - Mac が要る作業: アプリのビルド、署名、端末へのインストール
  - 対象外: Android と Apple Watch のプレビュー
  - https://help.openai.com/en/articles/20001545-using-codex-cloud
  - https://community.openai.com/t/build-and-preview-iphone-apps-from-your-iphone/1450446
  - https://www.testingcatalog.com/openai-adds-iphone-and-ipad-app-previews-to-codex-cloud/
- [料金] **Codex の年末リセットの続報** — 追跡サイトによると、12/25 からの利用枠リセットは 12/29 分まで毎日告知されている（12/29 既報の続き。二次のみ）
  - Business: 届かないという報告が、開発者フォーラムで2件になった。枠は戻らないまま、週の更新日だけが約1日延びたという。OpenAI の回答は付いていない
  - https://community.openai.com/t/business-workspace-missing-the-december-27-codex-holiday-reset/1449046
  - https://retroaitracker.com/codex-resets/2026-12-28-reset-completed
- [動向] **利用者数より売上を優先する OpenAI の方針** — OpenAI の Greg Brockman 氏が社員に、最も重要な指標は売上だと伝えたと Financial Times が報じた（二次のみ。FT の記事は未読）
  - 売上の柱: 用途別のモデル、広告、自社チップ。Microsoft・Amazon・Google のクラウド経由の販売も広げる
  - 上場: 2027年上半期の計画は変わっていない。目標の評価額1兆2,500億ドルには、多くの投資家が難色を示している
  - https://the-decoder.com/openai-prioritizes-revenue-and-efficiency-over-user-growth-ahead-of-its-planned-ipo/
  - https://www.ft.com/content/2041badc-7d50-419d-aa76-fa40c01d530a
- [据え置き] **OpenAI の定点** — Codex CLI（安定版 `0.180.0`、pre-release `0.181.0-alpha.34`）、ニュース（12/23）、ChatGPT のリリースノート（12/23）、API changelog（12/21）、deprecations（モデル表27行・Feature 表2行）、料金は動いていない
  - https://developers.openai.com/api/docs/deprecations

### Copilot Studio / Power Platform / Microsoft

- **Office 365 A1 の退役**（ハイライト3参照）
- **Foundry 向け DLP の計画の中止**（ハイライト4参照）
- [仕様] **作成中のアプリのデータの保存先** — Copilot Studio でアプリを作っている間のデータは、環境の地域ではなく、作成者の Entra ID の「国または地域」などで決まる場所に置かれる。値が `US` の人が EU の環境で作ると、作成中のデータは EU の外に出る（Learn・12/29 19:04Z 更新、初掲載）
  - 公開後のアプリ: Copilot Managed Runtime に公開したものは、環境の地域に保存される
  - 判定の順番: 優先データの場所（Multi-Geo のテナントだけ）、作成者の国または地域、テナントの国または地域の順に見る
  - 値の書き方: 「France」のような国名は無視され、テナントの国が使われる。存在しない2文字のコードだと、作成のセッションが始まらない
  - 見落としやすい点: 「利用場所」（usage location）を設定しても、保存先には影響しない
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/geo-data-residency-build-apps
- [予定] **Power Automate for desktop の MCP サーバー** — 手元の AI コーディングツールへの指示で、デスクトップフローを作成・修正・調査できるようになる。プレビューは2027年2月、GA は3月の予定（Roadmap 582581・12/29 00:04Z 新規）
  - 対応するツール: GitHub Copilot CLI、Claude Code、Codex、Cursor、OpenCode
  - 実行時の AI: AI が画面を操作して調べた結果は通常のアクションとして保存されるので、実行のたびに AI を動かす必要はない
  - ライセンス: 既存の Power Automate ライセンスを使い続けられるとしている。MCP サーバー自体の料金は書かれていない
  - https://www.microsoft.com/microsoft-365/roadmap?id=582581
- [予定] **失敗したデスクトップフローの再生** — 実行履歴から、そのとき動いた版のフローをデザイナーで開き、操作とログと変数の値を順に追えるようになる。GA は2027年1月で、再生してもフローは実行されない（Roadmap 582582・12/29 00:03Z 新規）
  - 録画との同期: 無人実行でビデオログを有効にしていれば、録画も並べて再生できる
  - 外部のログ（582583・同じく1月 GA）: 管理者が環境ごとに保管先の URL を設定すると、実行履歴から該当のログへ移れる
  - https://www.microsoft.com/microsoft-365/roadmap?id=582582
  - https://www.microsoft.com/microsoft-365/roadmap?id=582583
- [予定] **音声エージェントの読み方の指定** — Copilot Studio の作成者が社名や製品名の読み方を登録できる機能が、2027-01-29 に GA になる。いまはプレビューで、標準ハーネスの音声エージェントが対象である（MC1609301・12/28 23:21Z）
  - 登録の方法: 国際音声記号か、読みをつづった文字列で指定する。1言語につき2,500件まで
  - 反映の条件: 保存だけでは効かず、「Train」を実行してから公開する
  - https://mc.merill.net/message/MC1609301
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/voice-custom-pronunciation
- [仕様] **会話ログに残らない内容** — Copilot Studio からダウンロードする会話ログには、SharePoint をナレッジにした回答の本文が入らず、`REDACTED` と表示される。質問と、回答に使った文書の内容は残る（Learn・12/29 19:04Z 更新、初掲載）
  - 長い回答: CSV には、1回の応答につき先頭の512文字だけが入る
  - 期間: ダウンロードできるのは過去28日分。それより長く残すには、Dataverse の保存期間を変える
  - 権限: 「Bot Transcript Viewer」ロールが要り、既定では管理者だけが持つ
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-transcripts-studio
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-share-bots
- [予定] **政府クラウドのワークフロー** — Copilot Studio のワークフローの所有者をサービスプリンシパルにする機能と、共同所有者との共有が、GCC に2027年1月、GCC High に2月に来る（Roadmap 583878〜583881・12/29 新規）。全世界向けの同じ2件（580863・580864）は12月の予定だが、`In development` のままである
  - https://www.microsoft.com/microsoft-365/roadmap?id=583878
  - https://www.microsoft.com/microsoft-365/roadmap?id=583880
- [動向] **SharePoint の日付のずれ** — Qiita の筆者が Power Automate で SharePoint リストの日付を絞り込む式を調べると、日本時間のつもりの範囲が1日ずれる計算になっていた（12/29・二次のみ）
  - 原因: サイトの設定が日本時間でも、フローには UTC の値が届く。日付だけの列は、UTC では前日の15時（15:00Z）として渡る
  - 確認の範囲: 値が UTC で届くことは実行履歴で確かめている。ずれた CSV を実際に出力する検証はしていない
  - https://qiita.com/Kanata177/items/4234949ddb1e63f2139f
- [観測] **Copilot Studio の Learn の一括更新** — Learn の27ページが 12/29 19:04Z に同じコミットで更新されたが、前の版の控えが無く、変更点は特定できていない。課金・モデル・Cowork などの控えのある20ページは、すべて前回と一致した
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-quotas
- [据え置き] **Microsoft の定点** — Release Notes（December 15）と Copilot Studio What's New（12/16）は動いておらず、各製品ブログにも新着は無い。Partner Center の1月ページは未公開
  - https://learn.microsoft.com/en-us/copilot/improve/release-notes

### GitHub

- [料金+破壊的変更] **Copilot code review の組織払いへの切り替え** — GitHub が本日 12/30 から、課金先を選んでいない Business・Enterprise の組織で、コードレビューの費用をメンバーの枠ではなく組織の AI Credits から引く（予定日どおりに切り替わったかは確認できていない）
  - 従来どおりにする方法: 組織か Enterprise のポリシー設定で「Member」を選ぶ
  - https://github.blog/changelog/2026-11-25-copilot-code-review-billing-will-default-to-the-organization
- [新機能] **Copilot CLI `v1.0.130-13`〜`-15`** — GitHub が試験版で、`copilot -p` に `--mode` や `--agent` を付けると、回答が無いまま終了コード 0 で終わることがある問題を直した（12/28〜29）。安定版は `v1.0.129` のまま
  - フックで止めた場合: `copilot -p --autopilot` は、`userPromptSubmitted` フックが指示を止めると終了コード 1 を返す。`--fleet` を付けたときは未対応
  - 許可の確認: 保存済みのコマンド許可があっても、引用符つきの変数を通じて許可フォルダーの外を読むスクリプトでは確認が出る
  - 表示: Zed など、端末出力に対応した ACP クライアントで、シェルの出力がその場に出る
  - https://github.com/github/copilot-cli/releases/tag/v1.0.130-13
  - https://github.com/github/copilot-cli/releases/tag/v1.0.130-14
  - https://github.com/github/copilot-cli/releases/tag/v1.0.130-15
- [据え置き] **Copilot の changelog** — 12/24 の JetBrains 版の更新が最新で、動いていない
  - https://blog.github.com/changelog/?label=copilot

### Google

- **Gemini 4 の2モデルのコード流出**（ハイライト1参照）
- [新機能] **Antigravity Apps** — Google の開発ツール Antigravity で、作った Web アプリをそのまま公開できるようになった。サーバー、データベース、Google ログインの設定をエージェントが代行し、公開 URL を返す（公開日の記載は無く、二次情報では 12/26 ごろ）
  - 対象: 個人の Google アカウントで Google AI Pro か Ultra を契約している人。無料プラン、AI Plus、職場や学校のアカウントは対象外
  - 使える場所: クラウドで動く Remote Agents だけ。手元で作ったアプリは、GitHub に上げてから公開する
  - 無料枠: クレジットカードなしで10個まで。Google AI Studio などと枠を共有する。各アプリの同時稼働は1台までで、使われないと停止する。地域などの条件で使えないことがある
  - https://antigravity.google/docs/apps/
  - https://discuss.ai.google.dev/t/build-and-publish-live-web-apps-straight-from-antigravity/218876
- [新機能] **Antigravity 拡張 `v1.6.2`** — Google が JetBrains・Zed・Xcode 向けの拡張を更新し、エージェントが複数のツールを同時に動かせるようにした（12/22 付だが、前日までの巡回では載っていなかった）
  - そのほかの追加: 画像などのファイルを読める。サブエージェントを対話なしで動かせる
  - 修正: 改善13件・修正28件と表示されている。個別の内容は未確認
  - 旧版からの更新: JetBrains と Zed では、更新後に1回サインインし直すと、以前の会話は開き直したときに取り込まれる
  - https://antigravity.google/docs/changelog/
  - https://antigravity.google/docs/ide/extensions/jetbrains/
- [据え置き] **Google の定点** — Gemini API の changelog（12/22）、Gemini アプリのリリースノート（2026.12.15）、Workspace Updates（12/18）、DeepMind のブログ（12/27）、Antigravity の App（`v2.43.1`）と CLI（`v1.5.30`）は動いていない
  - https://aistudio.google.com/docs/changelog

### 開発ツール / 他社モデル

- [新機能] **Orca `v1.4.327`** — Stably AI が 12/29、新しいモデルに新しい版の Claude や Codex が要るとき、内蔵の版を自動で上げるようにした。12/29 に紹介した `v1.4.325` にはターミナルの画面が落ちる不具合があり、12/28 の `v1.4.326` で原因の変更が取り消された
  - 開始画面: プロジェクトや worktree を選ばずに、ボットやエージェントとチャットを始められる
  - タブの移動: チャットやターミナルのタブを、別の作業場所や別のウィンドウへドラッグできる
  - 提供形態: Windows ARM64 のインストーラーが付く。`v1.4.326` では、Linux 向けに署名つきの APT と RPM のリポジトリも公開した
  - https://github.com/stablyai/orca/releases/tag/v1.4.327
  - https://github.com/stablyai/orca/releases/tag/v1.4.326
- [新機能] **Orca の Android 版 `v0.0.87`** — Stably AI が、＋ボタンから文字か音声で作業を頼み、作業場所・チャット・ボットのどれで始めるかを選べる pre-release を出した（12/29）。Linear と GitHub の課題の画像も本文の中に出る
  - https://github.com/stablyai/orca/releases/tag/android-v0.0.87
- [新機能] **NVIDIA の研究用ツール「NOCA」** — NVIDIA が、パソコンを操作する AI の研究用ツールを Apache 2.0 で公開した（二次情報では 12/16 の公開で、本日はじめて載せる）。操作される側のマシンを分け、認証情報を隔離環境の外に置く
  - 性能: Claude Opus 5.5 と組み合わせ、OSWorld 1.0 の360課題で88.1%を完了した（NVIDIA の自己申告）。モデルは付属しない
  - https://github.com/NVIDIA/NOCA
- [動向] **指揮役を置かないエージェントチーム** — Microsoft Research Asia などの研究者が、手が足りないと気づいたエージェントが自分で仲間を増やす方式「SMAT」のほうが、固定の編成より成績が良く費用も低かったと報告した（二次のみ。論文は査読前で一次未読）
  - 結果: GPT-6.2 Sol で、テストの合格率は平均73%。固定の編成は64%で、費用は4割強下がった
  - 引用時の注意: 数値は The Decoder の記事の要約による。記事の有料部分は読めていない
  - https://the-decoder.com/ai-coding-agents-work-better-and-cheaper-when-you-fire-their-boss-microsoft-tests-suggest/
  - https://arxiv.org/abs/2612.34628
- [予定] **Grok 4.8 のベータ版の提供先** — Elon Musk 氏が X で、ベータ版は SpaceX・Tesla・信頼する提携先だけで試していると答えたと、複数の記事が伝えた（12/28・二次のみ。検索結果の要約で確認し、記事の本文は未読）。一般に使える日は示されていない
  - https://docs.grok.com/developers/release-notes
- [据え置き] **その他の定点** — Grok Build（旧 Cursor）の changelog（12/7）とフォーラム（12/17）、Devin（12/23）、Aqua Voice（12/22）、TypeSafe、DeepSeek（12/25）、Meta、MCP blog（12/17）、Hugging Face の対象9 org、Obsidian（12/22）、Apple Developer News（12/23）、Cloudflare のブログ（12/23）は動いていない

### 規制・市場

- [予定] **AI 企業トップ5人の議会証言** — 米下院エネルギー・商業委員会の次期委員長 Pallone 氏が 12/29、主要 AI 企業のトップ5人が 2027-02-09 の公聴会で証言すると発表した。AI のルール作りを論点に挙げている（発表文は一次未読）
  - 出席予定: OpenAI の Altman 氏、Anthropic の Amodei 氏、Google の Pichai 氏、Meta の Zuckerberg 氏、SpaceX の Musk 氏
  - https://democrats-energycommerce.house.gov/media/press-releases/pallone-announces-february-9-hearing-ai-ceos
  - https://www.axios.com/2026/12/29/ai-anthropic-amodei-altman-musk-meta-hearing
- [据え置き] **対中チップ規制法 S.6088** — 12/28 時点の議会の記録は「大統領に提出済み」のままで、まだ成立していない（12/29 既報の続き。二次のみ）
  - https://ghalbouniconsulting.substack.com/p/s6088-export-controls-cloud
- [据え置き] **未決の買収案件** — Nvidia × Reflection AI、SpaceX × Cognition、Nvidia × Inception に、12月下旬の新しい報道は見つかっていない

### 国内の導入・調査

- [動向] **AI を導入していない企業は4.9%** — パーソルワークスイッチコンサルティングが 12/23、従業員100人以上の企業に勤める6,040人への調査（10月）を公表し、勤め先が AI を導入していないとの回答が前年の9.8%から4.9%に減った（二次のみ）
  - 満足度との関係: AI をよく使う人の中でも、自分で判断する姿勢の強い人ほど仕事の充実度の点数が高く、差は7.5点あった
  - 引用時の注意: 前年とは調査対象の条件が完全には同じでない
  - https://jinjibu.jp/news/detl/27320/
  - https://news.mynavi.jp/techplus/article/20261223-5589565/

## 直近の注目予定

- **12/30（本日）** Copilot code review の課金先の既定が組織に変わる（Business / Enterprise。維持するには Member を保存）
- **12/31** Copilot の Fable 5 系の ZDR 例外が終了 ／ Gemini 3.8 Flash・3.6 Flash の導入価格が終了（1/1 から $1.50／$7.50） ／ App Builder エージェントと vibe.powerapps.com が退役（MC1505609） ／ 非営利向け M365 Copilot の 40% プロモーション終了 ／ Copilot code review の Adaptive 自動レビュー30%引きが終了（太平洋時間 23:59） ／ ChatGPT Business の Fast mode を Standard 速度の消費で使える期間が終了 ／ Claude Security の無償クレジット期間が終了 ／ TypeSafe Jev の50%引きが終了 ／ 公式サイトの Microsoft 365 Copilot Business の年払い割引（月 ¥2,698 相当）が終了（CSP の最大15%プロモーションは 2027-06-30 まで）
- **2027-01-01** 米ニューヨーク州の RAISE Act が発効し、対象の AI 開発企業の登録期限に（二次のみ） ／ 米イリノイ州の SB 315 が発効（二次のみ） ／ Copilot Credit・Agent・GitHub の P3 が CSP・MCA-E・オンライン直販で購入不可、容量パックが月 $200 から $250 に ／ Power Apps Premium の2プランが月 $2 値上げ（MC1592076） ／ 米コロラド州の自動意思決定技術法（SB 26-189）が発効（施行規則は 1/14） ／ 対中チップ規制法 S.6088 が、大統領の署名なしで成立する見込み（1/1 ごろ。二次のみ） ／ Anthropic の新しい開示期限（高・重大度30日）が、この日以降の報告に適用
- **2027年1月** Power Automate のデスクトップフローの再生と外部ログ連携が GA（Roadmap 582582・582583） ／ SharePoint の AI ワークフローが上旬から展開（MC1603746） ／ Purview DLP の Cowork プロンプト内ファイル検査のプレビューが中旬に開始（MC1606436） ／ Teams Workflows の AI 機能が中旬から順次 GA ／ 法務プラグインの展開完了と Learning Agent の個人向け学習の GA（中旬） ／ Teams の Event Highlights が下旬に展開（MC1605704） ／ Targeted release が退役 ／ Researcher のレポートビューアーの退役開始（MC1584662） ／ Anthropic が次のフロンティアモデルの事前学習を始める予定（さらに延期の可能性あり） ／ Google の広告管理ツールで、許可の無い AI エージェントの利用が禁止（二次のみ。日付は不明） ／ Workspace の Business プランへの Gemini agent の展開が完了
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
- **2027-01-29** Copilot Studio の音声エージェントの読み方の指定が GA（MC1609301）
- **2027-01-30** Salesforce プラグイン（Copilotforce）の GA 目標日（MC1603749） ／ Gemini API の TTS preview 3種が停止 ／ ChatGPT Classic（旧デスクトップアプリ）が終了（二次のみ）
- **2027-01-31** Microsoft Perception の試用枠の申し込み終了
- **2027-02-01** OpenAI `gpt-5.5-cyber-preview` が停止 ／ Google Workspace で外部 AI エージェントの MCP 利用の強制が開始 ／ ChatGPT Sites のホスティングで月間枠の超過分の課金が開始 ／ CMR のアプリ起動に Power Apps Premium の自動割り当て（MC1598761） ／ Microsoft Copilot ハーネスの Claude Sonnet 4.6 が退役
- **2027年2月** VS Code の Copilot から Local harness を削除 ／ Power Automate for desktop の MCP サーバーがプレビュー（Roadmap 582581）
- **2027-02-09** 主要 AI 企業のトップ5人が米下院の公聴会で証言
- **2027-02-10** OpenAI `gpt-image-2` が停止 ／ Claude Meetings の成果物の無料期間が終了
- **2027-02-15** Microsoft Copilot ハーネスの GPT-6 Sol・Claude Opus 4.8・Opus 5・Sonnet 5 が退役
- **2027-02-16** Claude Code の auto mode がサーバー側の安全チェック必須に（2.1.345 未満と、要求を書き換えるゲートウェイでは使えない）
- **2027-02-23** Bedrock の Claude Opus 4.5 が延長利用の期間に入る（値上げの見込み。停止は 5/23）
- **2027-02-26** OpenAI `whisper-1` / `gpt-4o-transcribe` 系と `/v1/audio/translations` が停止
- **2027-02-28** FedRAMP と延期承認済み Enterprise ワークスペースのカスタム GPT が退役
- **2027-03-01** GPT-6.2 Astra・Sol の Ultrafast が Standard の3倍から6倍に ／ 以降、Gemini の Gems が業務・企業向けでも廃止（教育向けは6月）
- **2027年3月上旬** Purview DLP の Cowork プロンプト内ファイル検査が GA（MC1606436）
- **2027年3月** Purview DLP の Foundry エージェント向けがプレビュー（Roadmap 582698） ／ Power Automate for desktop の MCP サーバーが GA（Roadmap 582581）
- **2027-04-01** OpenAI `gpt-5.1` / `gpt-5.3-codex` / `gpt-5.4-nano` が停止 ／ Google Workspace の AI エージェント向け利用枠で、標準枠を超えた分の課金が開始
- **2027-04-08** Bedrock の Claude Sonnet 4.5 が商用リージョンで停止（米政府向けは 4/27）
- **2027-05-01** Office 365 A1 のパートナー経由の販売が終了（MC1609347）
- **2027-05-17** GitHub Copilot の MAI Code 2・MAI Code 2 Flash の導入価格が終了し、単価が倍に
- **2027-06-01** OpenAI `gpt-live-1` / `gpt-realtime-2` が停止
- **2028-01-01** Office 365 A1 が退役（MC1609347）
- **時期未定** xAI の Grok 4.8 の一般公開（ベータ版は社内と一部の提携先だけ。二次のみ） ／ Claude API が TLS 1.3 を必須に（12/18 告知） ／ Google が生成 AI の禁止用途ポリシーに、暗号を弱める利用の禁止を明記（12/27 予告）

## 改善メモ

- ソース間の差: Gemini 4 のコード流出は、01 が Google のブログ、03 が米証券取引委員会への届出（一次未読）をもとにしていた。内容は一致したので1件に統合した
- ソース間の差: エージェントチームの研究は、01 が評価の数値を未確認とし、03 は The Decoder の要約から数値を載せた。数値は出どころを添えて採った。論文の URL は、01 では「URL 未確認」になっている
- ソース間の差: Antigravity は、01 が App と CLI の changelog に動きなしとし、03 が公式ドキュメントで Antigravity Apps を見つけた。changelog だけでは拾えない機能だった
- 選び方の差: Codex Cloud の iPhone プレビューは 01 と 03 がともにハイライトにしたが、選定基準の期限・前提・利用中ツールに当たる5件を優先し、カテゴリ別まとめに置いた。Copilot Studio の作成中データの保存先も、仕様が変わったとは確かめられていないため同じ扱いにした
- タグの差: Foundry 向け DLP は 02 が [予定] としていたが、計画の中止が主旨なので [廃止+予定] にした
- 注目予定の補充: デスクトップフローの再生（1月）、音声の読み方の指定（1/29）、デスクトップフローの MCP サーバー（2月・3月）、議会証言（2/9）、Foundry 向け DLP（3月）、Office 365 A1（5/1・2028-01-01）、MAI Code 2 の導入価格（5/17）、OpenAI の音声モデル（6/1）を加えた
- 01: 継続提案1件（B-104 OpenAI Blog と ChatGPT Release Notes の取得方法を一次へ戻す、6回目）
- 02: 新規提案・障害の変化なし。継続提案2件（最多: B-091 Claude のサブプロセッサーのページの登録、6回目）
- 03: 提案なし。`unit42.paloaltonetworks.com`・`www.coindesk.com`・`discuss.ai.google.dev`・`democrats-energycommerce.house.gov`・`jinjibu.jp`（いずれもゲートウェイ拒否）を台帳に新規記録
