# AI News Daily Summary — 2026-12-21

## 今日のハイライト

### 1. [仕様] Microsoft IQ Business Plugins は Frontier テナントで既定「All users」になり、問い合わせデータを Fabric へ送る — Copilot の境界の外に出るデータが既定で生じる

**要点**: Microsoft が、Frontier の対象テナントで Copilot Chat が Microsoft IQ のプレイブックを参照する設定を既定で全員に有効にすると Learn に記載した。有効な間、利用者の問い合わせデータは Microsoft Fabric に送られ、Copilot ではなく Fabric のコンプライアンスとデータ処理の条件で扱われる。Copilot の契約条件の内側で完結するという前提が、この機能では成り立たない。

**詳細**: `copilot/manage/manage-microsoft-iq-business-plugins`（12/17 00:12Z 改訂・`ms.date` 12/16）による。Roadmap と Message Center に対応する項目は見当たらない。
- 設定場所: M365 管理センター > Copilot > Settings > View all > Microsoft IQ Business Plugins in Microsoft Copilot (Frontier)。No users / All users / 特定のユーザーとグループの3択で、変更には AI Administrator などのロールが要る
- 参照元: Work IQ・Fabric IQ・Foundry IQ・Web IQ。各 IQ を個別に止める設定は引き続き効く
- No users にした場合: キャッシュ済みのプレイブックの結果も使わなくなる。プレイブックの作成・編集と Power BI / Fabric の統制は変わらない
- 対象面: Microsoft Copilot Chat だけで、Frontier の参加資格は迂回しない

出典:
- https://learn.microsoft.com/en-us/copilot/manage/manage-microsoft-iq-business-plugins

### 2. [新機能] Microsoft Copilot に Microsoft が運用するクラウドブラウザーが加わった — 端末を閉じてもブラウザー作業が続き、統制は Edge のポリシーではなく管理センターの別設定になる

**要点**: Microsoft が、Cowork と Copilot Chat が端末の Edge に加えて Microsoft のクラウドで動く隔離ブラウザーでもサイトを操作できるようにした（既定オフ）。これまで Copilot のブラウザー作業は端末の Edge と Edge のポリシーで統制する前提だったが、クラウドブラウザーには Edge のポリシーが掛からず、M365 管理センターの設定と URL リストで統制する。

**詳細**: `copilot/manage/use-remote-browser-microsoft-copilot`（12/19 00:42Z 改訂・`ms.date` 12/11）による。Roadmap と Message Center に対応する項目は見当たらない。
- 管理者の設定: M365 管理センター > Copilot Settings > View all > Allow Copilot to use a remote Microsoft Edge browser to perform tasks on behalf of users。全員かセキュリティグループで絞るかを選び、同じ画面で許可リストとブロックリストを設定する
- 端末上のブラウザーとの違い: Cookie・保存パスワード・開いているタブを使わず、サインインは利用者が改めて入力する。サインインを覚えさせる「Save cloud browsing data」は既定オフ
- 提供面: Cowork は Edge・他のブラウザー・デスクトップアプリ、Copilot Chat は Web だけ。モバイルアプリではどちらも使えない
- 同意: 端末上とクラウドは別々に同意する。企業アカウントでは M365 のセキュリティ・DLP・監査のポリシーが掛かる
- 関連: 全世界で Cowork のブラウザー利用（端末上）が 2027-01-21 に既定オンになる（MC1585902）

出典:
- https://learn.microsoft.com/en-us/copilot/manage/use-remote-browser-microsoft-copilot

### 3. [仕様] Cowork が送るメールに固定ヘッダーが付き、Exchange のメールフロールールで止められる — Cowork のメール送信をテナント側で拒否・承認待ち・複製にできる

**要点**: Microsoft が、Cowork が利用者のメールボックスから送るメールに `X-MS-Mail-Application: Copilot Cowork` と操作種別のヘッダーを自動で付けると明記した。Exchange 管理者はこれを条件にメールフロールールを作り、拒否・承認回し・別メールボックスへの複製ができる。Cowork のメールを統制する場所が、Copilot の設定だけでなく Exchange のメールフローにも広がった。

**詳細**: `copilot/cowork/cowork-email-headers`（12/16 13:06Z 改訂・`ms.date` 12/14）による。対象は worldwide テナントの職場・学校アカウント。
- `X-MS-Mail-Application`: 値は常に `Copilot Cowork`。利用者・組織・会話の識別子は含まず、オフにする設定は無い
- `X-MS-Mail-Operation-Type`: Send・Reply・Forward・Draft（下書きの保存・編集）
- 手順: まずテストモード（Test without Policy Tips）でルールを作って一致を確かめてから有効にするよう勧めている。組織内の送信者に絞るには `-FromScope InOrganization` を付ける

出典:
- https://learn.microsoft.com/en-us/copilot/cowork/cowork-email-headers

## カテゴリ別まとめ

### Microsoft / Copilot / Cowork

- **Microsoft IQ Business Plugins の既定**（ハイライト1参照）
- **Microsoft Copilot のクラウドブラウザー**（ハイライト2参照）
- **Cowork のメールヘッダー**（ハイライト3参照）
- [新機能] **Cowork on mobile** — Microsoft が、iOS と Android の Microsoft Copilot アプリから Cowork を使い、タスクの開始・ファイル添付・音声入力・操作の承認をできるようにした（`copilot/cowork/cowork-mobile`・12/18 新設）。タスクはブラウザーとデスクトップアプリに同期されるが、モバイルでは端末上のブラウザー操作（Cowork Browsing）は使えない。GCC ではタスクがクラウドで動くので、ノート PC を閉じていてもスマートフォンから承認できる
  - https://learn.microsoft.com/en-us/copilot/cowork/cowork-mobile
- [仕様] **Cowork の GCC 向けページ** — Microsoft が、GCC の管理者は Cowork を含む支出ポリシーに利用者を加えて有効にすると明記した（`ms.date` 12/14。12/10 既報の GCC GA の続報）。Anthropic のモデル・App Builder・機能プラグインは使えず、Web 検索は既定オフ、イベント駆動のタスクはメールと予定表のトリガーに限られる
  - https://learn.microsoft.com/en-us/copilot/cowork/cowork-government
- [観測] **週次の Learn 文書突合** — 02 が目次3本（Copilot Studio 496・Copilot 148・Cowork 41 リンク）と追跡ページの計702 URL を突き合わせ、12/12 以降に約120本が改訂されたと確かめた。前回（12/14）から Copilot Studio と Cowork のページが1本ずつ増え、掲載歴のない5本（ハイライト1〜3と上の2件）を拾った。Roadmap API の総項目数は 2,434（前日比 -5）
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/toc.json
- [据え置き] **Copilot Studio / M365 Copilot / GitHub Copilot の一次** — Copilot Studio の What's New・モデル表・課金ページ、M365 Copilot Release Notes（December 15）、Cowork の What's New と `cowork-models`、Partner Center 12月、非推奨一覧、Purview は前日から変わっていない。Message Center（先頭 MC1599509）と Roadmap に新着は無く、GitHub Copilot changelog（最上位 12/18）と Copilot CLI（`v1.0.129`）も動いていない
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new

### Anthropic / Claude

- [予定] **次の Opus での LLM 事前学習研究のブロック** — Anthropic が、ブロックにかかった作業はアプリでは旧モデルへ自動で切り替え、API では開発者がオプトインすると旧モデルへ切り替わると説明している（12/18 発表・12/20 既報）。対象は事前学習データ・トークナイザー・アーキテクチャ・オプティマイザー・スケーリングで、強化学習とカーネルの大半は次の Opus では対象外だが、今後のモデルで加える可能性があるとした
  - https://www.anthropic.com/news/expanding-safeguards-ai-research
- [新機能] **Claude Desktop（3P）の Entra ID サインイン** — Anthropic が、Bedrock などを通して Claude Desktop を使う組織向けに、OS のアカウントブローカーが無いか失敗したとき Microsoft Entra ID のサインインをブラウザーで続けられるようにした（12/19 の週次まとめ・12/14〜18 分）。同じまとめの `inferenceIdpOidc`・`pluginRedirects`・`/code-review --stack` などは 12/16〜18 既報
  - https://claude.com/changelog/also-shipped-december-14-2026
- [据え置き] **Claude Code と Claude の定点** — Claude Code は `2.1.353`（npm `latest` / `next`、`stable` は `2.1.352`）のままである。API release notes（最上位 12/18）、モデル退役ページ（最上位 Claude Opus 4.5）、Privacy Center（12/18 改訂・ハッシュ一致）、`/research`、Claude Blog も動いていない
  - https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md

### OpenAI / ChatGPT / Codex

- [据え置き] **OpenAI の定点** — OpenAI の API changelog（12/18 GPT-Live-1.2）、ChatGPT release notes（12/18）、ChatGPT & Codex changelog（12/17）、Deployment Safety Hub、misalignment reports、Usage Policies に新しい項目は無かった。deprecations はモデル表27行・Feature 表2行で停止日は前日と同じで、03 によると md5 は変わったが新しい行は無い。Codex CLI は安定版 `0.179.0`、pre-release `0.180.0-alpha.8` のまま
  - https://developers.openai.com/api/docs/deprecations

### Google

- [新機能] **Looker の ChatGPT Work 用プラグイン** — Google Cloud が 12/19、ChatGPT Work の Data agent から Looker の指標を問い合わせるプラグインを公開した。質問は Looker 管理の MCP サーバーを通り、LookML で定義済みの指標と既存の行レベル権限で答えるので、ChatGPT 側に指標定義と権限を作り直す必要がない
  - 有効化: OpenAI 組織の管理者がオンにすると Data agent の「Business Intelligence」プラグインに出る。ChatGPT Business・Enterprise 向けには Looker のアプリテンプレートもあり、両方の管理者が設定する
  - 接続先: BigQuery・Spanner・AlloyDB for PostgreSQL など、Looker の既存のデータベース接続をそのまま使う
  - 正式提供かプレビューか、料金は記事に書かれていない
  - https://cloud.google.com/blog/products/business-intelligence/looker-governed-metrics-for-the-data-agent-in-chatgpt-work
- [据え置き] **Gemini / Google の定点** — Gemini API changelog（12/18 Gemini Helium GA）・退役ページ・料金ページ、Gemini アプリのリリースノート（2026.12.15）、Workspace Updates（12/18）、The Keyword（12/18）は動いていない
  - https://aistudio.google.com/docs/changelog

### オープンウェイト / その他エージェント

- [新機能] **Orca `v1.4.316`** — Stably AI が Orca `v1.4.316`（12/20）を出し、依頼を先に打ってからエージェントを起動するランチャーと、プロジェクトやボットなしで会話を始められる Threads ビュー（実験的機能）を加えた。ターミナルのリンクにホバーすると GitHub の PR のタイトル・状態・CI・差分の大きさが出るようになり、Source Control は Force Push を1クリックで実行できる
  - https://github.com/stablyai/orca/releases
- [据え置き] **その他エージェントと MCP・オープンウェイトの定点** — Grok Build（旧 Cursor）の changelog（12/7）、xAI、Devin（12/17）、Aqua Voice（12/15）、DeepSeek（12/14）、TypeSafe、Meta、MCP blog（12/17）、Hugging Face の9 org、Obsidian、Apple Developer News、Cloudflare、Dario Amodei の論考一覧は動いていない

### 業界・市場動向

- [動向] **OpenAI の新規融資の短期化** — The Decoder が 12/20、FT の報道として、OpenAI の新しい借入の協議で貸し手が満期を5年から3年に縮め、リース満了までの完済を求めていると伝えた。信用格付けが無く社債を出せないため割高な融資に頼っており、The Information によると資金流出は 2026年 $450億・2027年 $400億の見込みで、上場は 2027年春を目指している。FT の一次は確かめていない
  - https://the-decoder.com/nervous-lenders-are-reportedly-closing-the-door-on-five-year-loans-for-openai/
- [据え置き] **未決案件と市場データの定点** — 03 は、EU × OpenAI・Anthropic の正式調査、Nvidia × Inception、Nvidia × Reflection AI、SpaceX × Cognition など未決6件に続報が無いと確認した。Similarweb 11月値は二次報道のままである

## 直近の注目予定

- **2026年11月中（予定日経過）** GitHub の cloud sandbox の課金開始（開始の一次は未確認）
- **12/9〜（展開中）** Claude の M365 コネクタの書き込みツールが順次オン（11/9 より前に追加した Team / Enterprise）
- **時期未定** Claude API が TLS 1.3 を必須にする（12/18 告知） ／ Anthropic が次の Opus から LLM 事前学習研究への利用をブロック
- **12/21** M365 管理センターの Copilot 利用状況レポートで「ライセンス済み」の数え方の切り替えが終わる（MC1593018）
- **12/22** 英国議会が Anthropic に求めた METR 報告書の開示の回答期限
- **12/23** Codex の GPT-5.6 Sol / Terra のスレッドを自動切り替え開始（→ GPT-6.2 Sol / GPT-6.1 Terra） ／ Copilot Studio の GPT Chat Latest (Oct 2026) が退役
- **12月下旬** Copilot Workspaces のスキルとプラグインが Frontier で展開を終える（MC1596389）
- **12/30** Copilot code review の課金先の既定が組織に変わる
- **12/31** Gemini 3.8 Flash・3.6 Flash の導入価格が終了 ／ Copilot の Fable 5 系の ZDR 例外が終了（以後は EFS が必要） ／ App Builder エージェントと vibe.powerapps.com が退役 ／ 非営利向け M365 Copilot の 40% プロモーションが終了 ／ Copilot code review の Adaptive 自動レビュー30%引きが終了 ／ ChatGPT Business の Fast mode の優遇期間が終了 ／ Claude Security の無償クレジットの対象期間が終了 ／ TypeSafe Jev の 50% 引きが終了 ／ MCP の File Uploads 拡張を安定版にする目標
- **2027-01-01** Copilot Credit・Agent・GitHub の P3 が CSP・MCA-E・直販で買えなくなり、容量パックが月 $250 に ／ Power Apps Premium の2プランが月 $2 値上げ ／ Anthropic の新しい開示期限（高・重大度30日）が適用
- **2027-01-02** OpenAI Skydive の Plus / Business Standard 向け無料試用が終了
- **2027-01-04 以降** **Claude Code on the web から DSA・旧来の Diffie-Hellman だけのサーバーへの接続が終了**
- **2027-01-05** ChatGPT の読み上げの旧音声が終了 ／ GitHub の新規 Apps / OAuth apps は期限つきトークンのみ ／ Claude Code の全有料プランで、プロキシや独自 CA の下の一部の要求が `/v1/messages/` 配下へ
- **2027-01-06** OpenAI `tts-1` / `tts-1-hd` / `gpt-4o-mini-tts` が停止 ／ **Claude Enterprise で Sheets・Whiteboards・Motion・Claude Data の認定クエリが既定でオン** ／ Claude Code のネイティブインストールが、チャネルが `2.1.353` より前に戻っても今の版に留まる
- **2027-01-08** Claude Science の単体アプリが Enterprise で終了 ／ Bedrock で Claude Opus 4.1 が EOL、Claude Sonnet 4.5 が一部リージョンで public extended access に
- **2027-01-09** Google AI Ultra のサードパーティ製コーディングエージェント向け試験提供が終了
- **2027-01-10 ごろ以降** Dispatch のデータ（記憶・会話・タスク一覧）を保存する手段が消えうる（退役通知から少なくとも30日は残る）
- **2027-01-11** OpenAI の EU データレジデンシーで GPT-5.2 / 5.4 / 5.4 mini の `fast` / `priority` 処理が停止
- **2027-01-12** Copilot の targeted organization model rules を削除 ／ Gemini 4 のキャッシュ書き込みが入力単価の1.25倍に
- **2027-01-14** OpenAI `gpt-4o` / `gpt-4o-mini` / `gpt-4.1` / `gpt-4.1-mini` が停止 ／ Copilot code review の既定 effort が Adaptive に
- **2027-01-15** **Claude Enterprise でウェブ検索が既定でオン**（設定未保存の既存組織） ／ **ChatGPT デスクトップ・Codex CLI・Codex IDE 拡張の Intel Mac サポート終了** ／ Copilot Studio 標準ハーネスの Claude Sonnet 4.6 が退役 ／ アンマネージドの開発者環境の削除が開始 ／ Claude Code Review / Claude Ship の Enterprise 向けクレジットの請求期限
- **2027年1月** Microsoft 365 の Targeted release が退役 ／ Researcher のレポートビューアーの退役が開始し、1月末に完了（MC1584662） ／ Google 広告プラットフォームで AI エージェントのアクセスに明示的な許可が必要に ／ 富士通の AI-Driven SAP Delivery の提供開始 ／ Anthropic が次のフロンティアモデルの事前学習を始める予定 ／ Workspace の Business プランへの Gemini agent の展開が完了
- **2027年1月中旬** TypeSafe の `api.typesafe.ai` が EU と APAC でも処理を開始（1/16 以降） ／ Copilot デスクトップアプリと Edge の同期の展開開始（2月末完了。MC1562269）
- **2027-01-19** **Claude Enterprise でブラウザ作業中の確認コード取得が既定でオン**
- **2027-01-20** OpenAI `gpt-realtime` / `gpt-audio` 系が停止
- **2027-01-21** **MCP サーバーのスキルが Claude の Team / Enterprise で既定でオン** ／ SpaceXSI のサブプロセッサー設定が未選択のテナントで「All users」に（MC1595002） ／ 全世界で Cowork のブラウザー利用が既定オン（MC1585902）
- **2027-01-22** `claude-opus-4-5-20251101` / `claude-opus-4-5` が Claude API から退役
- **2027-01-25** Power Platform 版のスケジュール済みプロンプトが退役（MC1550533）
- **2027-01-27** Bedrock で Claude Sonnet 4.5 が残りのリージョンでも public extended access に
- **2027年1月下旬** Microsoft が耐量子暗号への移行の詳しい予定を示す
- **2027-01-30** Gemini API の TTS preview 3種が停止 ／ ChatGPT Classic（旧デスクトップアプリ）が終了（二次報道）
- **2027-02-01** **CMR のアプリ起動に Power Apps Premium の自動割り当てが掛かり始める**（MC1598761） ／ OpenAI `gpt-5.5-cyber-preview` が停止 ／ Google Workspace で外部 AI エージェントの MCP 利用の強制が開始 ／ ChatGPT Sites のホスティングで月間枠超過分の課金開始 ／ Copilot Studio の Microsoft Copilot ハーネスの Claude Sonnet 4.6 が退役
- **2027-02-02** Anthropic が英国議会で再証言
- **2027年2月** VS Code の Copilot から Local harness を削除
- **2027-02-10** OpenAI `gpt-image-2` が停止 ／ Claude Meetings の成果物の無料期間が終了
- **2027-02-15** Microsoft Copilot ハーネスの GPT-6 Sol・Claude Opus 4.8・Opus 5・Sonnet 5 が退役
- **2027-02-16** **Claude Code の auto mode がサーバー側の安全チェック必須に**（2.1.345 未満・書き換えるゲートウェイでは使えない）
- **2027-02-26** OpenAI `whisper-1` / `gpt-4o-transcribe` 系と `/v1/audio/translations` が停止
- **2027-02-28** FedRAMP と延期承認済み Enterprise ワークスペースのカスタム GPT が退役
- **2027-03-01** GPT-6.2 Astra・Sol の Ultrafast が Standard の3倍から6倍に ／ Gems 廃止（Business / Enterprise・以降）
- **2027-03-08** Fable 5.2 ローンチ特典のリセットが失効
- **2027-03-15** Gemini API の `gemini-2.5-flash-image` の最短停止日
- **2027-03-30** MCP 仕様 `2027-03-30` 版のリリース予定 ／ Bedrock で Llama 3〜4 系・DeepSeek-R1 などが EOL
- **2027-03-31** Gemini API の `gemini-2.5-flash-native-audio-preview-12-2025` の最短停止日
- **2027-04-01** OpenAI `gpt-5.1` / `gpt-5.3-codex` / `gpt-5.4-nano` が停止 ／ Google Workspace API の Scaled 枠の課金開始
- **2027-05-07** Gemini API の `gemini-3.1-flash-lite` の最短停止日
- **2027-05-17** GitHub Copilot の MAI Code 2・MAI Code 2 Flash の導入価格が終わり、単価が倍に
- **2027年5月** Power Apps の XSLT 依存の旧画面の代替がすべて出そろう予定（MC1592704）
- **2027-06-01** OpenAI `gpt-live-1` / `gpt-realtime-2` が停止
- **2027-06-30** 非営利向け M365 Copilot のプロモーション提供期限 ／ CSP の Copilot Business 最大15%プロモーションが終了

## 改善メモ

- 01: 週次復旧チェック（月曜）で復旧・新規の取得障害・分類の変化はいずれも0件。継続提案1件（B-100）
- 02: 継続提案8件（最多 B-080 Cowork の Learn ページの恒久リダイレクト、52回目）。新規提案・障害の変化なし。見送り候補 B-083
- 03: 新規提案・障害の変化なし
- ソース間の食い違い: Claude の 12/14 週の週次まとめを、01 は既報のみとして `[据え置き]`、03 は Claude Desktop（3P）の Entra ID サインインを新規として `[新機能]` とした。Entra ID の項目は 12/16〜18 の本サマリーに無いため、本サマリーは `[新機能]` を採った
- ハイライト: 01 と 03 は選定基準に当たる新規事項を挙げなかった（03 の Looker プラグインは kit の利用ツールの挙動変更に当たらないためカテゴリ別に置いた）。02 のハイライト3件をそのまま採った
