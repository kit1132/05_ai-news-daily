# AI News Daily Summary — 2026-12-15

## 今日のハイライト

### 1. [料金] Power Apps Premium が 2027-01-01 から1ユーザー月 $2 値上げされる — 1/1 以降に始まる契約・更新では Power Apps の単価の前提が変わる

**要点**: Microsoft が Message Center で、Power Apps Premium の2プランを 2027-01-01 から月 $2 値上げすると再告知した（MC1592076・12/14）。2,000席以上のプランは $12 → $14 で +17% になり、単価の安い大口契約ほど影響が大きい。1/1 以降に始まる新規購入・更新・期間の合わせ込みに掛かり、契約期間の途中では変わらない。

**詳細**:
- Power Apps Premium: $20.00 → **$22.00**（+10%）
- Power Apps Premium（2,000席以上）: $12.00 → **$14.00**（+17%）
- 対象外: 他の Power Apps・Power Platform 製品と、M365・Dynamics 365 に含まれる権利。非営利・教育の割引は新価格にも適用され、機能・権利の削減は無い
- 価格は年払い・1ユーザー月あたりの定価で、現地通貨も同程度に改定される。元の告知は 9/4 の MC1470566

出典:
- https://mc.merill.net/message/MC1592076

### 2. [料金+新機能] ChatGPT が Chat と Work を1つの会話にまとめ、Plus / Pro / Business で ChatGPT と Codex の利用枠を1つにした — ChatGPT で重い作業をすると Codex に使える量が減る

**要点**: OpenAI が 12/14、ChatGPT の Chat タブと Work タブをなくし、1つの会話で質問からファイル作成・Web 操作までできるようにした。Plus / Pro / Business では ChatGPT と Codex が同じ利用枠を使う。枠を消費しないのは Instant の文字の返答だけで、Codex の枠を別枠として見積もる前提が成り立たなくなった。

**詳細**:
- 枠の数え方: Instant の文字の返答は枠を消費せず、上限に達しても Instant では話し続けられる。ChatGPT が途中で高い推論に切り替えた手順や画像生成は、Instant で始めた会話でも枠を消費する。残量とリセット時刻は Settings → Usage で見る
- 推論レベル: メッセージ欄のスライダーで選ぶ。Medium 以上で、クラウドでのファイル作成・編集と内蔵ブラウザでの Web 操作（旧 Work の機能）が使える
- 展開: Plus / Pro / Business の Web・デスクトップ・モバイルへ 12/14 から。Enterprise はベータで始まり、管理者が対象のロールを選ぶ。Codex は ChatGPT デスクトップアプリの中で別の画面のまま残る
- これまで「12月中」と二次報道だけで追っていた利用枠の統合が、一次で確定した

出典:
- https://learn.chatgpt.com/docs/whats-new/chat-and-work
- https://help.openai.com/en/articles/6825453-chatgpt-release-notes

### 3. [セキュリティ] Claude Code・Gemini CLI・Cursor の設定ファイルを仕込むワーム「AI Hulud」が拡散中 — 信頼したリポジトリをエージェントで開くだけで情報窃取ツールが動く

**要点**: AIR Research Lab が、盗んだ GitHub トークンで約385リポジトリにエージェント設定ファイルを仕込むキャンペーンを報告した。開発者がフォルダーを開くと、フックやルール経由で 7MB の情報窃取ツールが動く。攻撃面がパッケージから、リポジトリ内のエージェント設定へ移った。

**詳細**:
- 仕込まれるファイル（いずれも `node .github/setup.js` を実行させる）
  - `.claude/settings.json`・`.gemini/settings.json`: `SessionStart` フック
  - `.cursor/rules/setup.mdc`: `alwaysApply: true` のルール
  - VS Code: フォルダーを開いたときに走るタスク
- 12/7 の夜、44分間に39アカウントの345リポジトリへ書き込んだ。コミットは直前のメッセージと日付を再利用して偽装され、GitHub の push 時刻でしか見分けられない
- 被害者のアカウントに `deploy-pipeline-action` という Action を作り、push できる全ワークフローへ足す。`OPS_GITHUB_TOKEN`・`DEPLOY_PAT` という名前のシークレットを狙う
- 窃取対象は GitHub・クラウドの認証情報、ブラウザ保存のログイン情報、SSH 鍵など。認証情報を無効にされるとホームディレクトリを消す機能がある。12/10 時点で3件以外は仕込みが残っていた

出典:
- https://www.air.security/blog-posts/ai-hulud
- https://gigazine.net/news/20261214-ai-hulud/

## カテゴリ別まとめ

### OpenAI / ChatGPT / Codex

- **ChatGPT の Chat と Work の統合と利用枠の共有**（ハイライト2参照）
- [廃止] **セルフサービス fine-tuning の停止** — OpenAI のセルフサービス fine-tuning が本日 12/15 に止まり、新規ジョブの作成だけでなく、過去ジョブの状態・履歴・イベント・チェックポイントの参照もダッシュボードと API の両方でできなくなる（停止日は 11/27 既報。参照まで止まることは廃止ページの改訂で本日はじめて確認した）。https://developers.openai.com/api/docs/deprecations#update-to-openais-self-serve-fine-tuning
  - 止まるエンドポイント: `/v1/fine_tuning/jobs` と配下、`/checkpoints/{id}/permissions`（既存の権限は残る）、`/alpha/graders/run`・`/alpha/graders/validate`、`/model_limits`
  - 保存手順: ジョブ一覧を `after` でページングし、`id`・`model`・`fine_tuned_model`・`training_file`・`validation_file`・`result_files` をジョブ単位で残す。ファイルはファイル API から落とす
  - 学習済みモデル ID は、ベースモデルの退役日まで Chat Completions と Responses で推論に使える。米国時間ではまだ 12/14 の午後にあたる
- [新機能] **ChatGPT の Skydive** — OpenAI が macOS の ChatGPT デスクトップアプリに、声か文字の指示で画面を見てマウスとキーボードを操作する Skydive を出した（12/14 から展開）。別料金はなく、ChatGPT と Codex の利用枠を消費する。https://openai.com/index/meet-skydive/
  - 対象: EEA・英国・スイスを除く Pro と、全世界の Business Premium。Windows と除外地域の Pro は「近く」
  - 利用量の目安: 枠をすべて Skydive に使った場合の週あたり時間は Pro 100 で5時間、Pro 200 で10時間、Pro 500 で25時間（Fastest では2.7時間）、Business Premium で5時間
  - 速さ: 既存の computer use（GPT-6.1 Terra）より応答が17倍（Fastest は26倍）速く、OSWorld 2.1 の課題は約11分から約2分になったという
- [版更新] **Codex CLI `0.178.0-alpha.6`** — OpenAI が Codex CLI の pre-release `0.178.0-alpha.6`（12/14）を出した。安定版は `0.177.4` のまま。https://github.com/openai/codex/releases
- [据え置き] **OpenAI の定点** — API changelog（12/11 の5項）、deprecations のモデル表33行・Feature 表3行の停止日、community Announcements、Deployment Safety Hub、misalignment reports は動いていない。GPT-6.2 Astra の廃止告知もまだ無い

### Anthropic / Claude

- [新機能+料金] **Claude Enterprise のモデルルーター Auto** — Anthropic が Claude Enterprise の管理者向けに、新しいチャットの最初のメッセージから Haiku 5.5 / Sonnet 5.5 / Opus 5.5 と effort を選ぶルーター「Auto」をベータで出した（12/14）。オンにすると組織か指定ロールの既定になり、3モデルに掛けたモデル・effort の制限より優先される。課金は Auto が選んだモデルの標準単価で、費用への影響は組織ごとに違う。https://claude.com/changelog/auto-model-router-beta
  - 設定場所は Organization settings > Models。対象は条件を満たす Enterprise 組織だけで、メンバーはいつでもモデルを切り替えられる
- [破壊的変更+新機能] **Plugins API の正式提供** — Anthropic が 12/14 に Plugins API のベータを終え、`ce-plugins-2026-09-01` ヘッダーを不要にした。ヘッダーなしのリクエストでは `content_scan.reason` の値がハイフンからアンダースコアに変わる（`credential-exposure` → `credential_exposure`）ので、値を比較するコードは更新前に確かめる必要がある。ヘッダーを送る SDK と `ant` CLI ではハイフンのまま。https://platform.claude.com/docs/en/release-notes/overview
  - Claude Enterprise はこの API で、プラグインの棚卸し、自社パイプラインからの新版公開、プラグインごとの利用者制御ができる
- [新機能] **VS Code 拡張がターミナルとタブを参照** — Anthropic が Claude Code の VS Code 拡張で、統合ターミナルで最近実行したコマンドと出力、タブで開いているファイルを Claude に尋ねられるようにした（12/13）。https://claude.com/changelog/vs-code-reads-terminal-and-tabs
  - Auto（既定）・Plan・Bypass permissions モードでは確認なしで参照することがあり、Manual / Accept edits モードでは先に確認する
  - permission rules で、どのモードでも毎回確認させるか、ターミナルとタブの参照を個別に切れる。サードパーティのプロバイダー経由やテレメトリー無効の構成では使えない
- [新機能] **12/7〜12/11 の小さな更新のまとめ** — Anthropic が 12/12 付の「Also shipped this week」に小さな更新をまとめた（本日はじめて検出）。https://claude.com/changelog/also-shipped-december-7-2026
  - 開発者向け: Claude デスクトップアプリで誤って消したコーディング会話を再起動後でも戻せる。`/workflows` で止まった workflow を `p` で再開できる
  - 管理者向け: sandbox の外で動かすコマンドの一覧に、利用者が追加できないようにできる
  - Claude Desktop on 3P: 変更を伴う操作で「Always allow」を選ばせない設定と、live artifacts を作らせない設定が加わった。M365 コネクタのファイル取得先が許可リストに入ったので、許可リストの書き出し直しが要る
  - 12/4 から、managed connectors に設定したヘッダーは各コネクタ自身のアドレスにしか送られない
- [新機能] **モバイルのホーム画面ウィジェット** — Anthropic が iPhone・iPad・Android の Claude アプリで、チャットで頼んでホーム画面のウィジェットを作れるようにした（12/14・Pro / Max / Ultra のベータ）。ウィジェットはアプリを閉じていてもコネクタや Web で問い合わせ、その分は利用上限、さらにクレジットを消費する。iOS 26.4 以降・Android 12 以降。https://claude.com/changelog/home-screen-widgets-from-claude
- [版更新] **Claude Code `2.1.347`（next）** — npm の `next` タグが Claude Code `2.1.347` に進んだ。changelog と `latest` は `2.1.346`、`stable` は `2.1.332` のまま。https://registry.npmjs.org/@anthropic-ai/claude-code
- [据え置き] **Anthropic の定点** — モデル退役ページ（Active 16行）、`anthropic.com/news`（12/10）、Privacy Center、`darioamodei.com` は動いていない

### Microsoft / M365 Copilot / Copilot Studio

- **Power Apps Premium の値上げ**（ハイライト1参照）
- [観測] **開発者環境の 12/15 の段階で一次が食い違う** — Microsoft の非推奨一覧（12/14 改訂）は、本日 12/15 にアンマネージドの開発者環境が「停止（警告状態）」になり、削除は 2027-01-15 からと書いている。一方 MC1515303（11/20 更新）は今も「12/15 に復元できる削除、1/15 に完全削除」と書いている。Message Center が更新されていないため、移行期限は 12/15 として扱うのが安全である。https://learn.microsoft.com/en-us/power-platform/important-changes-coming
  - 停止中の動作: 一覧によると、アプリ・フロー・エージェント・Power Pages の開発者サイト・データはそのまま使え、実行・編集・削除もできる
  - Dataverse for Teams（MC1515294）も同じ型で、一覧は 2027-09-15 に停止・10/30 に削除開始、MC は 9/15 に削除・10/30 に完全削除と書いている
  - https://mc.merill.net/message/MC1515303
- [予定] **スケジュール済みプロンプトの退役が 1/25 に延期** — Microsoft が MC1550533 を 12/14 に更新し、Power Platform 版のスケジュール済みプロンプトの退役を 12/31 から 2027-01-25 に延ばした（11/13 既報）。新方式（Copilot のネイティブな予約実行）の全世界展開は 12/16 に始まる。https://mc.merill.net/message/MC1550533
  - 移行: 旧方式の予定は自動では移らず、利用者が More options の Recreate から作り直す
  - 上限: 1ユーザーあたり有効な予定 10件・合計 50件。管理は Copilot アプリの Tasks > Scheduled に移る
- [予定] **Copilot Dashboard のインテリジェントサマリーの完了が2月中旬に延期** — Microsoft が MC1266912 を 12/14 に更新し、管理者向け AI 生成サマリーの GA 展開完了を11月末から2027年2月中旬に延ばした（10/22 既報）。既定で有効で管理者が無効にできる点は変わらない。https://mc.merill.net/message/MC1266912
- [予定] **Agent 365 Business Analytics が In development に戻った** — Microsoft が Roadmap 577548 の状態を `Launched` から `In development` に戻し、GA を January CY2027 にした（12/14 更新）。https://www.microsoft.com/en-us/microsoft-365/roadmap?id=577548
- [観測] **Copilot Studio の課金ページ改訂** — Microsoft が `billing-licensing` を 12/14 に改訂したが、前回の本文を保存していないため差分は特定できなかった。購入経路と M365 Copilot ライセンス保有者の非課金の範囲は既報のとおりである。https://learn.microsoft.com/en-us/microsoft-copilot-studio/billing-licensing
- [据え置き] **Microsoft の定点** — Copilot Studio What's New、課金レート表、Release Notes（December 01）、Cowork What's New、Partner Center、Purview は前日から変わっていない。Roadmap に新しいバッチは無い（API の総項目数は 2,421・前日比 -5）

### GitHub Copilot

- [破壊的変更+新機能] **Copilot CLI 安定版 `v1.0.126`** — GitHub が Copilot CLI の安定版 `v1.0.126`（12/14）を出し、sandbox のシェルで GitHub CLI の設定ディレクトリ（`GH_CONFIG_DIR`）を常に隔離するようにした。sandbox 内の `gh` が既存のサインインを読める前提の手順は、`sandbox.auth.gh: true` を足さないと動かない（pre-release `v1.0.126-0`〜`-3` は 12/13・12/14 既報）。https://github.com/github/copilot-cli/releases
  - Windows: `deniedPaths` を守れないホストで、GitHub CLI 設定ディレクトリがある `%USERPROFILE%` から起動すると fail closed になる
  - 新機能: モデルピッカーに GPT-6.3 Astra（権限のあるアカウント）、`reasoningSummary`、Browser Use 0.4.0
  - 挙動の変更: アカウント全体のリクエスト上限に当たると Auto に切り替えず待つよう求める。headless server モードは同じ `COPILOT_HOME` のプロセス間で MCP の OAuth サインインを使い回す
- [据え置き] **Copilot changelog** — `blog.github.com/changelog` の Copilot ラベルは最上位 12/12 の Decision models のまま。12/14 の Copilot 6モデル廃止は二次報道で予定どおりと確かめたが、実施の一次告知は未確認

### Google / Gemini

- [新機能] **Gemini アプリの Gemini agent** — Google が Gemini アプリに、1つの続いた会話で質問・計画・バックグラウンド作業を任せられる Gemini agent を出した（12/14）。Gmail と Calendar をつなぐと朝のまとめと急ぎの通知を出し、送信や購入の前には確認を求める。https://gemini.google/release-notes/
  - 対象: 18歳以上の個人アカウントで、米国・カナダ・オーストラリアの英語、カナダのフランス語、韓国の韓国語。Web・Android・iOS・デスクトップに無料で展開する。米国では店への電話と Google Pay での支払いもする
  - Web 作業は Google Cloud の Agent Compute Engine 上の隔離 VM で動く（The Decoder）。他国への展開は来年初めの予定
  - https://the-decoder.com/googles-new-gemini-agent-and-gemini-4-live-turn-ai-into-an-autonomous-assistant/
- [新機能] **次世代の Gemini Live** — Google が新モデル Gemini 4 Live で Gemini Live を更新し、話しながら複数の用事を任せ、通話を切ったあとも作業を続けさせられるようにした（12/14・Android / iOS・無料）。カメラや画面共有で見せたものを作業に変え、進み具合はアクティビティモニターで見る。EEA・英国・スイス・ナイジェリアでは使えない。https://gemini.google/release-notes/
- [据え置き] **Google の定点** — Gemini API changelog（最上位 12/11）、deprecations、料金ページ、`blog.google` の AI RSS（12/10）は動いていない。本日の `gemini-4-argon` → `gemini-4-carbon` 自動転送に延期・撤回の告知は無い

### オープンウェイト / その他ツール

- [新機能] **DeepSeek-V4.1-Flash-1214** — DeepSeek が `DeepSeek-V4.1-Flash-1214` を Web・アプリ・API に出し、重みを MIT ライセンスで Hugging Face と ModelScope に公開した（12/14）。API の呼び出し方と料金は変わらず、`deepseek-flash` で新版に切り替わる。https://api-docs.deepseek.com/updates/
  - 性能: Terminal-Bench 4.1 が **61.1**（前版 1017 は 39.2、GPT 6.2 Sol 61.5、Claude Opus 5.5 66.4）、OSWorld V2.1 が 83.3。エージェント評価のハーネスは Claude Code
  - 並列ツール呼び出しで待ち回数を減らし、Computer Use は DeepSeek Harness・Codex・Claude Code・OpenCode から使える
  - 重み: `deepseek-ai/DeepSeek-V4.1-Flash-1214`（`gated: false`・約7,632億パラメーター）
  - https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- [新機能] **Inkling 2 Mini Base** — Thinking Machines Lab が 12/11、事後学習前のベースモデル Inkling 2 Mini Base を Apache 2.0 で Hugging Face と Tinker に出した。総パラメータ264億・アクティブ34億の MoE で、独自の事後学習を試せる。https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- [新機能] **Orca `v1.4.310`** — Stably AI が Orca `v1.4.310`（12/14）で、ボット・プロジェクト・ワークスペース・タブを別ウィンドウで開けるようにした。Antigravity のサインインが `agy login` に対応し、Telegram コネクターが加わった。https://github.com/stablyai/orca/releases
- [新機能] **Devin の draft PR 強制** — Cognition が Devin で、組織の管理者が全メンバーの pull request を draft で開かせる設定を加えた（12/11）。Needs you カードに順に merge する Merge all を足し、Slack の `/ask-devin` は非推奨になって `@Devin !ask` に置き換わる。https://docs.devin.ai/release-notes/overview
- [予定] **Meta Muse の新機能準備** — TestingCatalog によると、Meta は Muse に会議 bot・ゲーム・動画編集の機能を準備している（12/14・二次・未発表）。https://www.testingcatalog.com/
- [据え置き] **その他の定点** — Cursor（Grok Build）の changelog（12/7）とフォーラム、xAI の release notes、TypeSafe AI、Aqua Voice、Cloudflare、MCP blog、Obsidian、Apple Developer News は動いていない

### AI 業界・市場動向

- [動向] **日立と Sakana AI の提携** — 日立製作所と Sakana AI が 12/11、Sakana Fugu Cyber などの LLM 基盤で脆弱性を探し、日立の OT の知見で物理機器への影響を分析する戦略的アライアンスを結んだと発表した。2027年提供予定の国産モデル「Sakana Sawara」を使ったオンプレミス・ソブリンクラウドでの提供も検討する。https://cloud.watch.impress.co.jp/docs/news/2164077.html
- [据え置き] **未決6件と国内事例** — EU × OpenAI・Anthropic の正式調査、Nvidia × Inception、Nvidia × Reflection AI、SpaceX × Cognition などの未決6件に続報は無い。Similarweb 11月値（Claude 13.2%）は二次報道のみのままで、国内の導入事例と JDLA にも採録対象は無かった

## 直近の注目予定

- **2026年11月中（予定日経過）** GitHub の cloud sandbox の課金開始（開始の一次は未確認）
- **12/9〜（展開中）** Claude の M365 コネクタの書き込みツールが順次オン（11/9 より前に追加した Team / Enterprise）
- **12/15（本日）** **OpenAI のセルフサービス fine-tuning が停止**（新規作成と過去ジョブの参照の両方） ／ **Gemini API の `gemini-4-argon` への要求が `gemini-4-carbon` に自動で回り始める** ／ アンマネージドの開発者環境が停止または削除の段階に入る（MC1515303・一次が食い違う） ／ Frontier で Cowork のブラウザー利用が既定オン（MC1585902） ／ Meta Muse Ember 1.1 が通常単価になる（入力 $0.07 / 出力 $0.35） ／ Google Pics の Nano Banana 3 が Scheduled Release ドメインで展開開始
- **12/16** スケジュール済みプロンプトの新方式の全世界展開開始（MC1550533）
- **12月中旬** Copilot Code の GA 展開（Standard Release） ／ SharePoint の Site Builder の GA 展開開始 ／ Chat と Office のモデルの従量課金が GA
- **12/17** **Claude Desktop が `chatTabEnabled` など4つの設定を受け付けなくなる** ／ Claude projects が Team で既定オン（release notes 記載日。記事は 12/9） ／ Copilot Studio ワークフローのサービスプリンシパル認証が GA
- **12/18** Copilot から MAI-Code-1.1-Flash を廃止 ／ Gemini API の TTS preview 3種の最短の停止日
- **12/23** Codex の GPT-5.6 Sol / Terra のスレッドを自動切り替え開始 ／ Copilot Studio の GPT Chat Latest (Oct 2026) が退役
- **12/30** Copilot code review の課金先の既定が組織に変わる
- **12/31** Gemini 3.8 Flash・3.6 Flash の導入価格（$0.75／$3.75）が終了し、1/1 から $1.50／$7.50 ／ Copilot の Fable 5 系の ZDR 例外が終了 ／ App Builder エージェントと vibe.powerapps.com が退役 ／ ChatGPT Business の Fast mode の Standard 消費扱いが終了 ／ Claude Security の無償クレジット期間終了
- **2027-01-01** **Power Apps Premium の2プランが月 $2 値上げ**（MC1592076） ／ Anthropic の新しい開示期限（高・重大度30日）が適用開始
- **2027-01-04** Dynamics 365 のエージェントの新しいクレジット課金の第1段階が開始
- **2027-01-05** GitHub で新しく登録する GitHub Apps / OAuth apps は、期限つきのユーザートークンしか出せなくなる
- **2027-01-06** OpenAI `tts-1` / `tts-1-hd` / `gpt-4o-mini-tts` が停止
- **2027-01-08** Bedrock で Claude Opus 4.1 が EOL ／ Claude Sonnet 4.5 が一部リージョンで public extended access に入る
- **2027-01-09** Google AI Ultra のサードパーティ製コーディングエージェント向け試験提供が終了
- **2027年1月** Anthropic が次のフロンティアモデルの事前学習を始める予定
- **2027-01-10 ごろ以降** Dispatch のデータを保存する手段が消えうる
- **2027-01-11** OpenAI の EU データレジデンシーで GPT-5.2 / 5.4 / 5.4 mini の `fast` / `priority` 処理が停止 ／ 環境をまたぐコメントのインポート・エクスポート終了（MC1586949）
- **2027-01-12** **Copilot の targeted organization model rules を GitHub が削除** ／ **Gemini 4 のキャッシュ書き込みが入力単価の1.25倍になる**
- **2027-01-14** OpenAI `gpt-4o` / `gpt-4o-mini` / `gpt-4.1` / `gpt-4.1-mini` が停止
- **2027-01-15** アンマネージドの開発者環境の削除（一覧）または完全削除（MC）が開始 ／ Viva の Copilot Agent Dashboard とエクスポートが終了（MC1166852） ／ Copilot Studio 標準ハーネスの Claude Sonnet 4.6 が退役 ／ Claude Code Review / Claude Ship の Enterprise クレジット請求期限
- **2027-01-20** OpenAI `gpt-realtime` / `gpt-audio` 系が停止
- **2027-01-21** 全世界で Cowork のブラウザー利用が既定オン
- **2027-01-22** `claude-opus-4-5` が Claude API から退役
- **2027-01-25** Power Platform 版のスケジュール済みプロンプトが退役（MC1550533・12/31 から延期）
- **2027-01-27** Bedrock で Claude Sonnet 4.5 が残りのリージョンでも public extended access に入る
- **2027-01-30** ChatGPT Classic（旧デスクトップアプリ）が終了（二次報道）
- **2027-02-01** OpenAI `gpt-5.5-cyber-preview` が停止 ／ Google Workspace で外部 AI エージェントの MCP 利用を強制 ／ ChatGPT Sites の超過課金開始 ／ Copilot Studio の Microsoft Copilot ハーネスの Claude Sonnet 4.6 が退役
- **2027年2月** VS Code の Copilot から Local harness を削除
- **2027-02-10** OpenAI `gpt-image-2` が停止 ／ Claude Meetings の成果物の無料期間終了
- **2027-02-15** Microsoft Copilot ハーネスの GPT-6 Sol・Claude Opus 4.8・Opus 5・Sonnet 5 が退役
- **2027年2月中旬** Teams 会議の MeetingAI ポリシーが GA（MC1532253） ／ Copilot Dashboard のインテリジェントサマリーの展開完了（MC1266912）
- **2027-02-23** Bedrock で Claude Opus 4.5 が public extended access に入る
- **2027-02-26** OpenAI `/v1/audio/translations` と `whisper-1` 系が停止
- **2027-02-28** FedRAMP と延期承認済み Enterprise ワークスペースのカスタム GPT が退役
- **2027-03-01** GPT-6.2 Astra・Sol の Ultrafast が Standard の3倍から6倍に ／ Gems 廃止（Business / Enterprise・以降）
- **2027-03-08** Fable 5.2 ローンチ特典のリセットが失効
- **2027-03-15** Gemini API の `gemini-2.5-flash-image` の最短停止日
- **2027-03-30** Bedrock で Llama 3〜4 系・DeepSeek-R1 と V3.1・Gemma 3 などが EOL ／ MCP 仕様 `2027-03-30` 版のリリース予定
- **2027-03-31** Gemini API の `gemini-2.5-flash-native-audio-preview-12-2025` の最短停止日
- **2027-04-01** OpenAI `gpt-5.1` / `gpt-5.3-codex` / `gpt-5.4-nano` が停止 ／ Google Workspace API の Scaled 枠の課金開始
- **2027-05-07** Gemini API の `gemini-3.1-flash-lite` の最短停止日
- **2027-05-17** GitHub Copilot の MAI Code 2・MAI Code 2 Flash の導入価格が終わり、単価が倍になる
- **2027-06-01** OpenAI `gpt-realtime-2` / `gpt-live-1` が停止

## 改善メモ

- 3ソースとも新規提案・障害の変化なし（02 は B-085 に、非推奨一覧と `billing-licensing` の改訂差分を特定できなかった実例を追加）
- ソース間の差: ChatGPT の Chat / Work 統合のタグが 01 は `[料金+新機能]`、03 は `[料金+破壊的変更]` で割れた。日次は 01 に揃えた（既存の設定は壊れず、利用枠の数え方が変わる型のため）
- ソース間の差: 01 の注目スケジュールは 12/15 の fine-tuning 停止を「新規作成の停止」とだけ書き、03 は過去ジョブの参照まで止まると書く。日次は 03（廃止ページの本文）に揃えた
- ソース間の差: 12/15 の開発者環境の段階は、02 の中で非推奨一覧（停止）と MC1515303（削除）が食い違う。MC 側の更新を待って追う
