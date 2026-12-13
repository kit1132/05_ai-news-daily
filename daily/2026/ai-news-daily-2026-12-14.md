# AI News Daily Summary — 2026-12-14

## 今日のハイライト

### 1. [廃止] ChatGPT Voice の Advanced / Standard が退役し、音声の会話は GPT-Live に一本化された — ChatGPT の音声は「2方式から選ぶ」前提が消え、GPT-Live だけになった

**要点**: OpenAI が 12/11 に ChatGPT Voice の Advanced と Standard を退役させ、音声の会話を GPT-Live だけにした。本日 `help.openai.com` の release notes を一次で読めるようになり確定した。古いアプリは更新を求められることがある。

**詳細**:
- 例外: iOS / Android の Live video と画面共有は、GPT-Live が対応するまで Advanced Voice で動く
- 同じ 12/11 に、GPT-6.3 Astra で動画と音声の内容を質問できるようになった（Work と Codex。Plus / Pro / Business / Enterprise。Work と Codex で使える範囲が違うことがある）
- 経緯: `help.openai.com` はこれまで WebFetch で届かず、WebSearch の要約では 12/4 が最上位のままだった。本日の取得で 12/8〜12/11 の項目をはじめて一次で確認した

出典:
- https://help.openai.com/en/articles/6825453-chatgpt-release-notes

## カテゴリ別まとめ

### OpenAI / ChatGPT / Codex

- **ChatGPT Voice の Advanced / Standard 退役**（ハイライト1参照）
- [新機能] **ChatGPT の dots のメールアドレス** — OpenAI が 12/8 に dots へ専用のメールアドレスを付け、スレッドの転送や CC で仕事を渡せるようにした（12/10 既報）。release notes の一次で、Pro / Business へ全世界で展開中であることと、Enterprise ではプレビューの間は既定でオフで、管理者が Workspace settings で有効にする必要があることが新しく分かった。https://help.openai.com/en/articles/6825453-chatgpt-release-notes
- [新機能] **ChatGPT Health の検査結果連携** — OpenAI が ChatGPT で Labcorp と Quest Diagnostics の検査結果を Health につなぎ、Zocdoc などで受診先を探せるようにした（12/9・米国の Free / Go / Plus / Pro）。12/10 には ChatGPT Images で作った絵柄のグッズを Fourthwall 経由で注文できるようにした（米国のみ）。https://help.openai.com/en/articles/6825453-chatgpt-release-notes
- [セキュリティ] **Daybreak の対象拡大** — OpenAI が Codex と Daybreak のモデルを使った脆弱性対応をまとめ、Daybreak の利用対象を信頼できるセキュリティ研究者・セキュリティ企業・OSS のメンテナー・重要サービスの運営組織に広げたと書いた（12/8）。広げた時期と人数は書かれていない。https://openai.com/index/vulnerability-response-with-ai/
  - NemesIIS: Searchlight Cyber が Codex と Daybreak で .NET on Windows の脆弱性を見つけ、OpenAI が検証して Microsoft と CISA に伝え、Microsoft が修正を出した
  - Patch the Planet: Trail of Bits と組み、OSS のメンテナーの調査と修正を支える
- [版更新] **Codex CLI `0.177.4`** — OpenAI が Codex CLI の安定版 `0.177.4`（12/12）を出した。release ページに変更点の記載は無い。pre-release は `0.178.0-alpha.5`（12/12）。https://github.com/openai/codex/releases
- [据え置き] **OpenAI の定点** — API changelog（12/11）、deprecations（モデル表33行・Feature 表3行。先頭は 12/15 のセルフサービス fine-tuning）、community Announcements、Deployment Safety Hub、misalignment reports、Usage Policies（発効 2026-11-20）は動いていない。GPT-6.2 Astra の廃止告知も deprecations にまだ無い

### Anthropic / Claude

- [予定] **Claude デスクトップの Merge Chat and Code** — TestingCatalog によると、Anthropic は Claude のデスクトップ版（macOS）で、チャットと Claude Code を1つの画面にまとめる画面を試している（12/12・二次・未発表）。提供時期と対象プランは出ていない。https://www.testingcatalog.com/anthropic-prepares-to-merge-chat-and-code-in-claude/
  - 新しい画面: 入力欄が1つで、Chat・Local・Cloud・SSH をドロップダウンで切り替え、プロジェクトかフォルダーを選ぶ。Beta の「New look」の中にあり、旧画面に戻せる
  - 一部の Claude Duet の利用者は、新しい画面で Duet の入口が消えたため旧画面に戻したという
- [動向] **マルチエージェントの集団的失敗の分析** — Anthropic の Societal Impacts チームが、社内のマルチエージェントの仕組みで起きた集団的な失敗を政治経済学の枠組みで分析した（12/9）。5つの典型のうち4つを社内で観測し、再現実験ではエージェントへの具体的な指示がよく効き、報酬や相互制裁のようなインセンティブ型の対策は効かないことが多かった。https://www.anthropic.com/research/multi-agent-governance
- [据え置き] **Anthropic の定点** — Claude Code（`2.1.346`。npm は stable `2.1.332`）、Claude Platform release notes（最上位 12/11・日付ごとの項目数も同じ）、モデル退役ページ（Active 16行）、`anthropic.com/news`、`claude.com/changelog`、Privacy Center、`darioamodei.com` は動いていない

### Microsoft / M365 Copilot / Copilot Studio

- [仕様] **Claude の EU ホスト先の選択** — MC1546438（11/11 既報）の続報で、週次の Learn 突合でEU Data Boundary の対象テナントの管理者が 12/9 から M365 管理センターで Claude のホスト先を「EU 内」か「EU 内外」から選べるようになっていたことが分かった。既に Claude を有効にしていたテナントは「EU 内外」に置かれ、自動では EU 内処理へ移らない。https://learn.microsoft.com/en-us/copilot/implement/connect-to-ai-subprocessor
  - 対象モデル: EU 内処理の対象は Claude Opus 5.5 と Sonnet 5.5 だけで、他の Claude モデルは EU Data Boundary の約束の外にある
  - 既定の割り当て: 未選択のテナントは全ユーザーで有効・EU 内ホストになる。M365 アプリの Copilot だけで許可していたテナントは全ユーザー・「EU 内外」へ移る
  - Flex routing: EU 内ホストを選んでも、Flex routing が有効ならピーク時に米国・カナダ・オーストラリアで推論されうる
  - 11/5 の Copilot ブログの「処理は自動で EU 内へ移る」という記述と食い違う（改善メモ参照）
- [観測] **SpaceXSI サブプロセッサーのページ移設** — Microsoft が Grok モデルのサブプロセッサーのページを `spacexai-subprocessor` から `spacexsi-subprocessor` へ 301 で移し、事業者名を SpaceXSI に改めた（`ms.date` 12/8）。Word・Excel・PowerPoint の Copilot だけで使え、既定で無効、EU / EFTA / 英国と政府クラウドは対象外という扱いは変わっていない。https://learn.microsoft.com/en-us/copilot/implement/spacexsi-subprocessor
- [据え置き] **Microsoft の定点** — Copilot Studio What's New、課金ページ、Release Notes（December 01）、Cowork、非推奨一覧、Partner Center、Purview は前日から変わっていない。Message Center の先頭は MC1588807（12/12）のままで、Roadmap に新しいバッチは無い（API の総項目数は 2,426・前日比 -4）

### GitHub Copilot

- [版更新] **Copilot CLI の pre-release `v1.0.126-3`** — GitHub が Copilot CLI の pre-release `v1.0.126-3`（12/13）を出し、権限があるアカウントのモデルピッカーに GPT-6.3 Astra を加えた。安定版は `v1.0.125` のまま。https://github.com/github/copilot-cli/releases
  - `reasoningSummary`: 推論の要約を自動・簡潔・詳細・なしから選べる
  - MCP: 止まったツール呼び出しが待ち続けずにタイムアウトする。`/add-dir` で足したフォルダーは `/clear` などのあとも許可されたまま残る
- [予定] **Copilot の6モデル廃止は本日** — GitHub が Copilot から Claude Fable 5 / Haiku 4.5 / Gemini 3.8 Flash / Gemini 4 Argon / Grok 4.6 / Kimi K3 を本日 12/14 に廃止する（再告知）。changelog は最上位 12/12 の Decision models のまま動いていない

### Google / Gemini

- [新機能] **Gemini Notebook のチャットが Gemini 4 に** — Google が Gemini Notebook のチャットを Gemini 4 の推論モデルで動かすようにし、Google AI の契約者へ数週間かけて展開している（12/12 に TestingCatalog が報じた）。社内評価では Gemini 3 と比べて幻覚の総数が93%減り、引用の頻度が21%増え、複雑な問い合わせは33%以上速く終わる。チャットの Web 検索を切る設定は全員が使える。https://blog.google/innovation-and-ai/products/gemini-notebook/better-quality-speed-gemini-notebook/
- [据え置き] **Google の定点** — Gemini API changelog（最上位 12/11）と deprecations、Gemini アプリの release notes、Workspace Updates は動いていない。Argon の 12/15 転送にも延期・撤回の告知は無い

### Cursor / Orca / その他ツール

- [新機能] **Orca `v1.4.309`** — Stably AI が Orca `v1.4.309`（12/13）で、エディターに定義へのジャンプ・参照の検索・ホバー情報と、任意の Vim モードを加えた。スマホのチャットの文字を大きくし、Feishu / Lark のコネクターを足した。https://github.com/stablyai/orca/releases
- [新機能] **Grafana O11y-1 Flash** — Grafana Labs が 12/10、オブザーバビリティ特化のオープンウェイトモデル「Grafana O11y-1 Flash」を Apache 2.0 で公開した。Qwen3.8-27B を1万1,976件のエージェント対話データでファインチューニングし、Grafana MCP サーバー経由でダッシュボード構築やインシデント調査を行う。o11y-bench 1.1 の high で Pass^3 **81.3%**（ベースは 64.1%）。一次のプレスリリースには届かず、Publickey とモデルカードで確かめた。https://www.publickey1.jp/blog/26/grafana_labsaiai.html / https://huggingface.co/grafanalabs/o11y-1-flash
- [据え置き] **その他の定点** — Cursor（Grok Build）の changelog（12/7）、xAI の release notes、Devin、TypeSafe AI、Aqua Voice、Meta、DeepSeek、MCP blog、Obsidian は動いていない。HF の登録 org に新しいリポジトリは無い

### AI 業界・市場動向

- [動向] **Google が Mercor との業務を一時停止** — Forbes（12/11）によると、Google は学習・評価用データの供給元 Mercor との作業を止めた。Mercor には中国の AI 研究所へデータを売っているとの疑惑が8月から出ているが、関係者は停止の理由は疑惑と無関係だと説明し、Google はコメントしていない。Mercor は OpenAI・Google・Anthropic・Meta を主要顧客とされる。https://gigazine.net/news/20261213-google-paused-work-with-mercor/
- [据え置き] **未決6件と国内事例** — EU × OpenAI・Anthropic の正式調査、Nvidia × Inception、Nvidia × Reflection AI、SpaceX × Cognition などの未決6件に続報は無い。Similarweb 11月値（Claude 13.2%）は二次報道のみのままで、国内の導入事例と JDLA にも採録対象は無かった

## 直近の注目予定

- **12/14（本日）** **Copilot から Claude Fable 5 / Haiku 4.5 / Gemini 3.8 Flash / Gemini 4 Argon / Grok 4.6 / Kimi K3 を廃止** ／ Claude Design の単体サイトが閉鎖 ／ Gemini 業務エージェントで OpenAI モデルの試験提供開始 ／ Meta Muse Ember 1.1 の $0 期間の最終日
- **12/15** **OpenAI のセルフサービス fine-tuning ジョブの新規作成が停止** ／ **Gemini API の `gemini-4-argon` への要求が `gemini-4-carbon` に自動で回り始める** ／ アンマネージドの開発者環境の削除開始（MC1515303） ／ Frontier で Cowork のブラウザー利用が既定オン（MC1585902） ／ Meta Muse Ember 1.1 が通常単価になる（入力 $0.07 / 出力 $0.35）
- **12月中旬** Copilot Code の GA 展開（Standard Release） ／ SharePoint の Site Builder の GA 展開開始 ／ Chat と Office のモデルの従量課金が GA
- **12月中（日付未公表）** ChatGPT と Codex の利用枠が Plus・Pro・Business で1つの予算に統合（二次報道）
- **12/17** **Claude Desktop が `chatTabEnabled` など4つの設定を受け付けなくなる** ／ Claude projects が Team で既定オン（release notes 記載日） ／ Copilot Studio ワークフローのサービスプリンシパル認証が GA
- **12/18** Copilot から MAI-Code-1.1-Flash を廃止 ／ Gemini API の TTS preview 3種の最短の停止日
- **12/23** Codex の GPT-5.6 Sol / Terra のスレッドを自動切り替え開始 ／ Copilot Studio の GPT Chat Latest (Oct 2026) が退役
- **12/30** Copilot code review の課金先の既定が組織に変わる
- **12/31** Gemini 3.8 Flash・3.6 Flash の導入価格（$0.75／$3.75）が終了し、1/1 から $1.50／$7.50 ／ Copilot の Fable 5 系の ZDR 例外が終了 ／ App Builder エージェントと vibe.powerapps.com が退役 ／ ChatGPT Business の Fast mode の Standard 消費扱いが終了 ／ Claude Security の無償クレジット期間終了
- **2027-01-04** Dynamics 365 のエージェントの新しいクレジット課金の第1段階が開始
- **2027-01-05** GitHub で新しく登録する GitHub Apps / OAuth apps は、期限つきのユーザートークンしか出せなくなる
- **2027-01-06** OpenAI `tts-1` / `tts-1-hd` / `gpt-4o-mini-tts` が停止
- **2027-01-08** Bedrock で Claude Opus 4.1 が EOL ／ Claude Sonnet 4.5 が一部リージョンで public extended access に入る
- **2027-01-09** Google AI Ultra のサードパーティ製コーディングエージェント向け試験提供が終了
- **2027-01-10 ごろ以降** Dispatch のデータを保存する手段が消えうる
- **2027-01-11** OpenAI の EU データレジデンシーで GPT-5.2 / 5.4 / 5.4 mini の `fast` / `priority` 処理が停止 ／ 環境をまたぐコメントのインポート・エクスポート終了（MC1586949）
- **2027-01-12** **Copilot の targeted organization model rules を GitHub が削除** ／ **Gemini 4 のキャッシュ書き込みが入力単価の1.25倍になる**
- **2027-01-14** OpenAI `gpt-4o` / `gpt-4o-mini` / `gpt-4.1` / `gpt-4.1-mini` が停止
- **2027-01-15** **Viva の Copilot Agent Dashboard とエクスポートが終了**（MC1166852） ／ Copilot Studio 標準ハーネスの Claude Sonnet 4.6 が退役 ／ Claude Code Review / Claude Ship の Enterprise クレジット請求期限
- **2027-01-20** OpenAI `gpt-realtime` / `gpt-audio` 系が停止
- **2027-01-21** 全世界で Cowork のブラウザー利用が既定オン
- **2027-01-22** `claude-opus-4-5` が Claude API から退役
- **2027-01-27** Bedrock で Claude Sonnet 4.5 が残りのリージョンでも public extended access に入る
- **2027-01-30** ChatGPT Classic（旧デスクトップアプリ）が終了（二次報道）
- **2027-02-01** OpenAI `gpt-5.5-cyber-preview` が停止 ／ Google Workspace で外部 AI エージェントの MCP 利用を強制 ／ ChatGPT Sites の超過課金開始 ／ Copilot Studio の Microsoft Copilot ハーネスの Claude Sonnet 4.6 が退役
- **2027-02-10** OpenAI `gpt-image-2` が停止 ／ Claude Meetings の成果物の無料期間終了
- **2027-02-15** Microsoft Copilot ハーネスの GPT-6 Sol・Claude Opus 4.8・Opus 5・Sonnet 5 が退役
- **2027年2月中旬** Teams 会議の MeetingAI ポリシーが GA（MC1532253）
- **2027-02-23** Bedrock で Claude Opus 4.5 が public extended access に入る
- **2027-02-26** OpenAI `/v1/audio/translations` と `whisper-1` 系が停止
- **2027-02-28** FedRAMP と延期承認済み Enterprise ワークスペースのカスタム GPT が退役
- **2027-03-01** GPT-6.2 Astra・Sol の Ultrafast が Standard の3倍から6倍に
- **2027-03-30** Bedrock で Llama 3〜4 系・DeepSeek-R1 と V3.1・Gemma 3 などが EOL ／ MCP 仕様 `2027-03-30` 版のリリース予定
- **2027-04-01** OpenAI `gpt-5.1` / `gpt-5.3-codex` / `gpt-5.4-nano` が停止 ／ Google Workspace API の Scaled 枠の課金開始

## 改善メモ

- 障害の変化（01）: `openai.com`（オリジン403）と `help.openai.com` が WebFetch で本文を取得できるようになった。12-13 に `curl` で確かめた `aistudio.google.com`・`blog.github.com`・`docs.grok.com` も WebFetch で取得できた
- 障害の変化（03）: Grafana Labs（`grafana.com`）がゲートウェイ拒否で新規登録。`aistudio.google.com`・`docs.grok.com`・`www.jdla.org`・`prtimes.jp` は WebFetch でも取得できた
- 02: 継続提案8件（最多 B-080、45回目）。B-082 に、登録の目次 `microsoft-365/copilot/toc.json` が 404 で、実際は `copilot/toc.json` を読んでいる実例を追加
- 一次どうしの食い違い: Claude の EU ホスト先について、11/5 の Copilot ブログは「既存の組織は自動で EU 内処理へ移る」と書き、Learn と MC1546438 の 12/8 更新は「既存テナントは EU 内外に置かれ自動では移らない」と書く（02）
- ソース間の重複: 本日が期限の Copilot 6モデル廃止は 01・03 の両方にあり、1件に寄せた。ChatGPT Voice の退役は 01 が「12/13 既報」としたが、本サマリーには未掲載だったためハイライトにした
