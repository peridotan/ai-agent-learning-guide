# 主要用語の索引（レビュー版）
本文を正本とし、この索引は短い参照案内。出典・留保は対応テーマの記述を参照する。

| 用語 | 本教材での整理 | 主担当テーマ |
|---|---|---|
| Agent | 環境から情報を得て行動を選ぶ仕組み。広義とLLM Agentの定義を区別 | 01-01 |
| 自律性 | 処理・操作を任せる範囲と程度 | 01-03 |
| LLM | Large Language Model、大規模言語モデル | 02-01 |
| Token | モデルが処理する単位。文字や単語と必ずしも一致しない | 02-01 |
| Context window | 一度の処理で利用できる情報量に関係する制約 | 02-02 |
| Structured output | スキーマ等で構造を指定した出力。意味的正しさとは別 | 02-03 |
| Agent loop | 観察、行動選択、検査、実行、結果、終了を組み合わせる制御 | 03-02 |
| Orchestration | モデル・ツール・状態・人間を連携させる制御 | 03-04 |
| Memory | 後から取り出して利用する情報の保持 | 04-05 |
| RAG | Retrieval-Augmented Generation、検索拡張生成 | 04-02 |
| Embedding | 文書等を数値表現に変換して扱う方式 | 04-04 |
| Function Calling | モデルによる機能要求の生成・アプリ等での実行連携 | 05-01 |
| MCP | Model Context Protocol、AIアプリと外部機能・情報の接続 | 05-02、05-04 |
| Host/Client/Server | MCP基準版の構成主体 | 05-02 |
| Agent Skills | 再利用可能な作業手順・資料等の公開形式 | 05-03、05-06 |
| Workflow | 処理の組合せ・経路を定める仕組み | 06-01 |
| Idempotency | 同じ要求を繰り返した場合の意図する効果が1回と同じになる特性。応答の同一性ではない | 06-03、08-04 |
| A2A | Agent2Agent、Agent提供サービス間の協働方式 | 07-03 |
| Agent Card | A2Aの能力・接続情報。仕様版によって構造が異なる | 07-04 |
| Message / Task / Artifact | A2A基準版のやり取り、状態を持つ仕事、成果物 | 07-04、07-05 |
| Authentication / Authorization | 認証と認可。主体確認と操作許可の区別 | 09-01 |
| Delegation | 他者のために仕事や権限を限定して委ねること。技術的方式は別 | 09-02、09-04 |
| OAuth | 保護資源への限定的なアクセス認可の枠組み | 09-04 |
| Workload ID | 稼働するソフトウェア主体の識別 | 09-04 |
| Prompt injection | 外部データ等が意図しない命令として作用するリスク | 09-03 |
| Least privilege | 必要な対象・操作・期間に限定する権限管理 | 09-02 |
| Observability | 処理状態・原因を信号から把握する考え方 | 10-02 |
| SLI/SLO/SLA | 指標・目標・サービス合意 | 10-06 |
| AI RMF | NISTの任意AIリスク管理枠組み | 11-04 |
| Human oversight | 人間による方針・確認・介入・停止を含む監督 | 11-02 |
| TCO | Total Cost of Ownership、導入・運用・撤退までの総費用の考え方 | 12-05 |
| API | Application Programming Interface、ソフトウェア間で機能を利用する接点 | 05-01 |
| コンテキスト | モデルが入力として利用する指示・履歴・データなど | 02-02 |
| Tool calling | Function Callingを含む、外部機能の利用要求と実行連携 | 05-01 |
| HITL / Human-in-the-loop | 人間を処理や承認の流れに組み込む設計 | 11-02 |
| 冪等性 | Idempotency。同じ要求を繰り返しても意図する効果が1回と同じになる特性 | 06-03、08-04 |
| Guardrail | 許可範囲・入力・出力・操作を検査、制約する仕組みの総称 | 09-03 |
| Trace | 処理内の複数の操作と関係を追跡する情報 | 10-02 |
| SDK | Software Development Kit、開発に利用するツールやライブラリ等のセット | 08-02 |
| JSON | JavaScript Object Notation、データ表現形式。形式の正しさと内容の正しさは別 | 02-03 |
| JWT | JSON Web Token、クレームを表現する形式の一つ。すべてのアクセストークンがJWTとは限らない | 09-04 |
| SVID | SPIFFE Verifiable Identity Document、ワークロードがIDを証明するための検証可能な文書 | 09-04 |
| ReAct | Reasoning and Acting、推論と行動を組み合わせる研究例 | 01-04、03-02 |
| Sandbox / サンドボックス | 実行環境・権限・通信等を分離または制限する構成。万能ではない | 08-03 |
| Evaluation / 評価 | モデル出力、実際の操作、業務成果等を定めた条件で測ること | 10-01 |
