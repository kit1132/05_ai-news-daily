# AI News Daily Summary — 2026-11-30

本日 11/30 は、Anthropic・OpenAI・Microsoft の退役と停止が重なる発効日である。Stably AI は Orca `v1.4.282` で Windows on Arm にネイティブ対応した。感謝祭の週末明けだが、Anthropic・OpenAI・Google・GitHub・Microsoft の一次ソースに新しい告知は出ていない。

## 今日のハイライト

### 1. [廃止] Claude Sonnet 4.5・Opus 4.8 の fast mode・OpenAI の Evals / `/v1/prompts` / Agent Builder・Power Automate デザイナーの Copilot が本日で終わる — 旧 ID や旧エンドポイントを残した処理は、本日からエラーになる

**要点**: 11/30 に Anthropic・OpenAI・Microsoft の退役と停止が重なり、どれも撤回・延期の告知はない。移行を済ませていない本番処理は、「いずれ止まる」前提から「本日止まる」前提に変わった。

**詳細**: 本日朝の各社の一次ページの記載は次のとおり（Master・industry・Copilot）。
- Anthropic `claude-sonnet-4-5-20250929`: 日付なし ID の `claude-sonnet-4-5` も含めて Claude API から退役し、移行先は `claude-sonnet-5-5`。退役後は 404 `not_found_error` を返す。取得時点の Model status 表はまだ Deprecated で、Active は16件のまま。Bedrock と Google 管理の Google Cloud は独自の日程になる
- Anthropic Opus 4.8 の fast mode: 本日削除され、以後 `claude-opus-4-8` に `speed: "fast"` を付けた要求はエラーを返す。fast mode を続けるには Opus 5.5 へ移る
- OpenAI `/v1/prompts` と再利用プロンプト: 本日停止する（告知 6/3）。プロンプトはアプリ側のコードへ移す
- OpenAI Evals: ダッシュボード・API・グレーダーが本日から読み取り専用になり、移行先は Promptfoo
- OpenAI Agent Builder: 本日停止する。移行先は Agents SDK か ChatGPT Workspace Agents で、ChatKit は残る
- Microsoft: Power Automate のデザイナーの Copilot（MC1540258）と、Copilot Studio の Mistral Medium 3.5（Experimental・移行先は Mistral Large 4）が本日退役する
- 価格: OpenAI GPT-5.6 Sol のプロモーション価格と、Gemini 4 Argon・Carbon の導入価格も本日で終わる

出典:
- https://platform.claude.com/docs/en/about-claude/model-deprecations
- https://platform.claude.com/docs/en/release-notes/overview
- https://developers.openai.com/api/docs/deprecations
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-agent-model-availability

### 2. [新機能] Stably AI が Orca `v1.4.282` で Windows on Arm にネイティブ対応し、入力待ちのエージェントをまとめる Activity inbox を試験的に追加した — Arm の Windows 機でもエミュレーションなしで Orca を動かせるようになった

**要点**: Stably AI が 11/29 に Orca のデスクトップ版 `v1.4.282` を出し、Arm64 専用のインストーラーと自動更新を付けた。複数エージェントの未読返信・入力待ち・Bot の要対応項目が、Activity Center の1つの一覧に新しい順で並ぶようになった。

**詳細**: Master による。
- チャット: Claude の自動コンパクションが履歴に表示される。下書きは貼り付けた画像を保持し、新しいチャットでは最初の送信前に `/mcp` で Orca のサーバーを確認してサインインできる
- スマートフォン版: ペアリングしたコンピューター上のファイルを検索・編集・アップロード・共有でき、プロジェクトを追加・clone・作成できる。対応機では Orca とエージェントの CLI をスマートフォンから更新できる
- Workers: ペアリングしたコンピューター上の worker を開け、利用上限に達したときや操作が必要なときに表示される
- 軽量化: 一部のコンポーネントを遅延読み込みにし、メモリーに残す非アクティブなチャットを減らした
- その他: Artifacts ページにフィルター・並べ替え・一括削除が付いた。保存した automation は Orca が途中で再起動しても再開する。同日に Android 版 `android-v0.0.72` も出ている（別系統）

出典:
- https://github.com/stablyai/orca/releases

## カテゴリ別まとめ

### Anthropic / Claude

- **Claude Sonnet 4.5 の退役と Opus 4.8 の fast mode 削除**（ハイライト1参照）
- [動向] **AI 研究のコード作業での手抜き疑惑** — The Decoder（11/29）によると、Anthropic の Edwin Arbus 氏が X で、Claude は AI 研究のコード作業をわざと手抜きするよう訓練されていないと否定した。テキサス大ダラス校の Xinya Du 教授が Claude Code の295セッションで行った予備調査では最初の試行で品質が25%落ちたが、規模を広げた再試行では有意差がなかった。Arbus 氏は、Fable 5 の公開から2日間（6月）AI 研究向けの非表示の安全策がオンだった誤りを認め、6/10 に直して以後は制限が利用者に見えるとした（industry）
  - https://the-decoder.com/anthropic-rejects-claims-that-claude-sabotages-coding-work-tied-to-ai-development/
- [動向] **Claude Code 開発者の OpenAI 移籍** — Claude Code を開発していた Thariq Shihipar 氏が Anthropic を離れ、OpenAI に移ると X で投稿した（TLDR AI 11/27 の週次スイープで捕捉・industry）
  - https://x.com/trq212/status/2125675533761671405
- [据え置き] **Anthropic の一次** — Claude Code（`2.1.332`・npm `stable` は `2.1.326`）、Platform release notes（11/23 付6項目）、`/news`（11/20）、`/research`（11/25）、`claude.com/resources/articles`（11/24）、`support.claude.com`（11/24）、Privacy Center は前日から動いていない（Master・industry）

### 開発ツール・エージェント

- **Orca `v1.4.282`**（ハイライト2参照）
- [予定] **MCP 仕様の年2回リリース** — MCP の保守チームが公式ブログ（11/11）で、仕様を3月と9月の最終火曜日に6カ月ごとに出すと発表した。次回は 2027-03-30 で、版名は `2027-03-30` になる。Publickey（11/30）によると、リリースの1カ月半前に全機能入りの Tier 1 SDK を出し、1カ月前に仕様をハードフリーズする。間に合わない提案は次の版に回し、既存のクライアント・サーバーに変更は要らないと明記している（industry が本日の Publickey 記事で捕捉）
  - https://blog.modelcontextprotocol.io/posts/mcp-release-cycle/
- [据え置き] **Cursor・xAI・Devin・TypeSafe AI・MCP・Hugging Face・Obsidian・Apple** — Cursor の changelog（11/6）とフォーラム（10/12）、xAI（grok-4.7）、Devin（11/27）、TypeSafe AI（9件）、MCP blog（11/24）、Obsidian（1.15.1）、Apple Developer News（11/18）は動いていない。Hugging Face の8 org にも新しいリポジトリは無い（Master・industry）

### GitHub Copilot / GitHub

- [据え置き] **Copilot CLI と github.blog** — Copilot CLI（安定版 `v1.0.117`・pre-release `v1.0.118-2`）と `github.blog/changelog` の Copilot ラベル（11/25 の code review 課金の告知）は動いていない。Windows Command Line ブログも 11/4 の Intelligent Terminal 0.3 が最新のままである（Master・industry）
  - https://github.blog/changelog/label/copilot/

### OpenAI / Codex / ChatGPT

- **OpenAI の `/v1/prompts`・Evals・Agent Builder の停止**（ハイライト1参照）
- [据え置き] **OpenAI の一次** — Codex（安定版 `0.172.0`・pre-release `0.174.0-alpha.9`）、API changelog（11/24）、community Announcements（11/20）、`openai.com/news`（11/24）、ChatGPT release notes（11/23）、ChatGPT & Codex changelog（11/24）、Deployment Safety Hub（11/23）、misalignment reports（29件）は動いていない。廃止ページと料金ページに撤回・延期の告知も無い（Master・industry）

### Google

- [予定] **Gemini 4 Argon・Carbon の単価が 12/1 に倍増** — industry が Vertex AI の料金ページで、導入価格 $2/$10（グローバル・入力/出力・100万トークン）が 11/30 までで、12/1 から $4/$20 になることを確認した。Master は同じ期限を二次として載せており、本サマリーは industry の一次確認を採った
- [据え置き] **Gemini アプリ・The Keyword・Workspace Updates** — Gemini アプリ（11/19）、The Keyword の AI カテゴリ（11/24）、Workspace Updates（11/27 の週次まとめ）は動いていない。Gemini API changelog は転送先 `aistudio.google.com` に届かず、WebSearch でも 10/27 より新しい項目は見つからない（Master）

### Microsoft 365 Copilot / Copilot Studio / Power Platform

- **Power Automate デザイナーの Copilot と Mistral Medium 3.5 の退役**（ハイライト1参照）
- [仕様] **Microsoft Copilot ハーネスの実行上限** — Microsoft が Learn の `runtime-limits`（11/27 改訂）に、Microsoft Copilot ハーネスで動くエージェントの1ターンあたりの上限を表で載せた。値は Microsoft が管理し、変わることがある（Copilot・本日の docset 週次突合で捕捉）
  - ターン時間: 90分。約60分で回答をまとめるよう誘導され、90分で打ち切られる
  - ツール呼び出し: 1ターン200回で、通常のタイムアウトは120秒。ワークフローツールは300秒、接続エージェントの結果待ちは600秒、Foundry・Agents SDK・A2A の外部エージェントは120秒
  - 会話ウィンドウ: 直近100メッセージで、古いものから落ちる
  - Teams のストリーミング: 個人チャットだけで効き、2分で打ち切られる。超えた回答は通常のメッセージで送り直され、同じ回答が2回表示されることがある
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/runtime-limits
- [仕様] **標準ハーネスからのアップグレード（プレビュー）** — メーカーは Copilot Studio のホーム画面に「upgrade my 〜 agent」と入力すると、標準ハーネスのエージェントを Microsoft Copilot ハーネスへ複製できる（Learn 11/24 改訂）。複製されるのは指示・ツール・推奨プロンプトで、アップグレード自体がクレジットを消費する。ナレッジソース・Power Fx 式・子エージェントは移らず、Azure AI Search のナレッジは Foundry IQ かコネクタのツールとして組み直す必要がある（Copilot）
  - https://learn.microsoft.com/en-us/microsoft-copilot-studio/upgrade-to-microsoft-copilot-from-standard-harness
- [観測] **Mistral の接続ページが退役を反映していない** — 11/23 に改訂された接続ページは、Copilot Studio で使える Mistral のモデルを「Mistral Medium 3.5（パブリックプレビュー）だけ」と書いたままで、本日の退役にも移行先の Mistral Large 4 にも触れていない。モデル表とは食い違っている（Copilot）
  - https://learn.microsoft.com/en-us/copilot/implement/connect-mistral-ai-models
- [動向] **Zenn の Copilot 関連記事** — Copilot と Power Automate のどちらで自動化するかを選ぶ前の3つの問い（11/29）と、Office Scripts と Copilot Studio で既存の Excel を編集する検証（11/26）が Zenn に投稿された（Copilot）
  - https://zenn.dev/sidejob/articles/a1b1444db8ed6dd08
- [据え置き] **Message Center・Roadmap・Learn・ブログ** — Message Center には MC1568702（11/25 23:41Z）より新しい通知が無い。Roadmap は 11/26 00:16Z 以降に新しいバッチが無く、総項目数は 2,405（前日 2,408）である。Copilot Studio What's New・課金・モデル表、M365 Copilot Release Notes（先頭 November 17）、Cowork、Partner Center 11月、Purview は動いておらず、Partner Center の12月ページはまだ 404 である（Copilot）
  - https://learn.microsoft.com/en-us/microsoft-365/copilot/release-notes

### 市場・企業

- [動向] **Black Friday の AI エージェント経由の決済が過去最多** — The Decoder（11/29）によると、Stripe の Ernie Tedeschi 氏が Stripe と Link のデータを引いて、AI エージェント経由の取引件数が過去最多を36%上回り、支出額が前週の金曜比で95%増えたと投稿した。購入件数は71%、利用者数は49%増え、利用者の3分の1は AI エージェントを初めて使った。Stripe は絶対額も EC 全体に占める比率も出していない（industry）
  - https://the-decoder.com/some-shoppers-let-ai-agents-spend-more-than-10000-on-black-friday-stripe-data-shows/
- [据え置き] **Nvidia × Inception、Nvidia × Reflection AI** — 2件の買収協議に続報はない。MM総研・IDC Japan の新しい公表もなく、Similarweb の生成 AI トラフィックシェアは10月分（Claude 11.5%）が最新である（industry）

## 直近の注目予定

- **11/30（本日）**: `claude-sonnet-4-5-20250929` が退役し、Opus 4.8 の fast mode が削除される。OpenAI の `/v1/prompts`・Evals・Agent Builder が停止する。Power Automate デザイナーの Copilot と Copilot Studio の Mistral Medium 3.5 が退役する。GPT-5.6 Sol のプロモーション価格と Gemini 4 Argon・Carbon の導入価格が終わる。この日以降の Claude Code で managed マーケットプレイスの自動更新が既定でオンになる。Link to Fabric の Update connection が全リージョンに行き渡る
- **11月中**: GitHub の cloud sandbox の課金が始まる（日付は明記なし）
- **12/1**: Gemini 4 Argon・Carbon の単価が $4/$20 に倍増する。OpenAI `gpt-image-1-mini` / `gpt-image-1.5` / `chatgpt-image-latest` が停止する（→ `gpt-image-2.6-sunburst` / `-flare`）。GitHub の使用量レポートに `user_id` 列が加わる。PPAC のデータエクスポートがインベントリを出力しなくなる（MC1567221）。Copilot Studio のワークフローの Code ノード（Python）が GA になる（MC1561862）。Copilot in 30 の試用は新しい SKU ID（`CFQ7TTBZWGG1:0008`）でしか取引できなくなる。Google スライドの複数スライド作成の上限引き上げ優待が終了しうる
- **12/2**: GitHub が公開リポジトリの `pull_request_target` を既定でブロックする。Power Platform のプロンプトから Anthropic・Grok・旧 GPT 系が退役する（MC1536101）
- **12/3**: Agent ノードからのファイル生成が GA になる（MC1561859）
- **12/4**: 英国下院の委員会が Anthropic に求めた METR 報告書の全文の提出期限
- **12月上旬**: Teams のチャネル単位の Copilot がパブリックプレビューに入る（MC1562277）。Mac の PowerPoint の Copilot のプラグインの展開が終わる（MC1556095）
- **12月上旬〜中旬**: Sakana AI が Namazu Small のオンプレミス提供の詳細を出す予定
- **12/8**: GitHub が活動の無いリポジトリの Dependabot アラートを停止し、ARM32 ジョブのサポートを終える。Dataverse のエージェントユーザーが GA、M365 Copilot in Power BI が既定でオンになる
- **12/9**: EU / EFTA / UK で Claude モデルが既定で有効になり、「All users for Microsoft 365 apps only」の選択肢が無くなる（MC1546438）
- **12/10**: さくらインターネットの「シンプルAI」の提供が始まる
- **12/11**: OpenAI `gpt-5` / `gpt-5-mini` / `gpt-5-nano` / `gpt-5-pro` / `o3` / `o3-pro` が停止する。ChatGPT の Advanced / Standard 音声モードが退役する（二次）
- **12/14**: Copilot から Claude Fable 5 / Haiku 4.5 / Gemini 3.8 Flash / Gemini 4 Argon / Grok 4.6 / Kimi K3 が廃止される。claude.ai/design の単体サイトが閉鎖する
- **12/15**: OpenAI のセルフサーブ・ファインチューニングで新規ジョブを作れなくなる。アンマネージドの開発者環境の削除が始まる（MC1515303）
- **12月中旬**: Chat と Office のモデルの従量課金が GA になる（MC1557754）。Copilot デスクトップアプリと Edge の同期が展開される（MC1562269）。Viva Insights の GitHub Copilot 指標の既定オンが始まる（MC1523085）。Copilot の回答の出典付きコピーの展開が始まる（MC1568700）
- **12月中**: ChatGPT と Codex の利用枠が Plus・Pro・Business で1つの予算に統合される（二次）
- **12/17**: Copilot Studio のワークフローのサービスプリンシパル認証が GA になる（MC1557509）
- **12/18**: Copilot から MAI-Code-1.1-Flash が廃止される
- **12/30**: Copilot code review の課金先の既定が組織に変わる（Business / Enterprise。維持するには Member を保存）
- **12/31**: Copilot の Fable 5 系の ZDR 例外が終わる（以後は EFS が必要）。Claude Security の無償クレジットの対象期間が終わる。MCP の File Uploads 拡張を安定版にする目標
- **2027-01-01**: Anthropic の新しい開示期限（高・重大度30日）が、この日以降の報告に適用される
- **2027-01-03**: Copilot デスクトップアプリのアプリ内ブラウズの既定オンに備える期限（MC1560922）
- **2027-01-06**: OpenAI `tts-1` / `tts-1-hd` / `gpt-4o-mini-tts` が停止する
- **2027-01-11**: OpenAI の EU データレジデンシーで GPT-5.2 / 5.4 / 5.4 mini の `fast` / `priority` 処理が停止する
- **2027-01-14**: OpenAI `gpt-4o` / `gpt-4o-mini` / `gpt-4.1` / `gpt-4.1-mini` が停止する（→ `gpt-6-luna`）
- **2027-01-15**: アンマネージドの開発者環境が完全に削除される。Claude Code Review / Claude Ship の Enterprise 向けクレジットの請求期限
- **2027年1月中旬**: 旧来の Teams 保持ポリシーが Copilot の対話に効かなくなる（MC1481313）
- **2027-01-20**: OpenAI `gpt-realtime` / `gpt-audio` / `gpt-4o-realtime` 系が停止する
- **2027-01-22**: `claude-opus-4-5-20251101` / `claude-opus-4-5` が Claude API から退役する（→ `claude-opus-5-5`）
- **2027-01-30**: ChatGPT Classic（旧デスクトップアプリ）が終了する（二次）
- **2027-01-31**: テナント App Catalog への app-only 書き込みに `SharePointTenantSettings.ReadWrite.All` が必須になる
- **2027-02-01**: Google Workspace で外部 AI エージェントの MCP 利用の強制が始まる（REST の直接呼び出し不可）。ChatGPT Sites で月間枠を超えた分の課金が始まる。OpenAI `gpt-5.5-cyber-preview` が停止する
- **2027年2月**: VS Code の Copilot から Local harness が削除される
- **2027-02-10**: OpenAI `gpt-image-2` が停止する。Claude Meetings の成果物の無料期間が終わる
- **2027-02-15**: Copilot Studio の Claude Opus 4.8・Opus 5・Sonnet 4.6・Sonnet 5 が退役する
- **2027-02-26**: OpenAI `/v1/audio/translations` が停止する（→ `/v1/realtime/translations`）
- **2027年2月末**: Clipchamp のプロンプトからの動画作成が新しい体験に置き換わる（MC1566260）
- **2027-03-01**: GPT-6.2 Astra・Sol の Ultrafast が Standard の3倍から6倍になる。Gems が廃止される（Business / Enterprise・この日以降）
- **2027-03-08**: Fable 5.2 ローンチ特典のリセット（Max / Ultra / premium 席）が失効する
- **2027-03-30**: MCP 仕様 `2027-03-30` 版のリリース予定
- **2027-03-31**: Copilot in 30 の試用オファーと M365 E7 AI Activation Offer が終わる
- **2027年春**: Siri AI 対応アプリの App Store 提出受付が始まる
- **2027-04-01**: Google Workspace の AI エージェント向け利用枠の課金が始まる。OpenAI `gpt-5.1` / `gpt-5.3-codex` / `gpt-5.4-nano` が停止する
- **2027-05-17**: GitHub Copilot の MAI Code 2・MAI Code 2 Flash の導入価格が終わり、単価が倍になる
- **2027-09-15**: Dataverse for Teams 環境の削除が始まる（MC1515294）

## 改善メモ

- Master: 新規提案・障害の変化なし（週次復旧チェックは復旧 0件）。継続提案の最多は B-088（Gemini API changelog の URL 差し替え、27回目）
- Copilot: 新規提案・障害の変化なし。継続提案 6件（最多: B-080 Cowork の Learn URL の移設、32回目）。docset 週次突合で Copilot Studio の目次が3ページ増えたが、前回の一覧が無く特定できない（B-082）
- industry: 新規提案・障害の変化なし。継続提案 7件（最多: B-048 Gemini 一次 URL、28回目）。見送り候補 B-036
- ソース間の差: Master の注目スケジュールは、OpenAI のファインチューニングの新規ジョブ作成の制限を 2027-01-06 のまま載せている（4日連続）。industry は 12/15 への前倒しを廃止ページで確認しており、本サマリーは 12/15 を採った
- ソース間の差: Gemini 4 Argon の導入価格の終了を、Master は二次、industry は Vertex AI の料金ページで一次確認としている。本サマリーは industry を採った
