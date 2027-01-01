# 一次情報台帳（2026-12-30 JST）

仕様本文、原著者論文、開発元の技術解説、標準・推奨文書を区別する。以下は今回公開検索・本文表示で該当概念を照合した資料。仕様は固定版の学習基準であって最新版という主張ではない。公開検索で確認できた範囲を超える実装詳細は次工程で再照合する。ベンダー資料は実装例・設計経験であって普遍的な規格ではない。

| ID | 原典・発行元・版 | 該当箇所・利用範囲 |
|---|---|---|
| P01 | [Building effective agents](https://www.anthropic.com/research/building-effective-agents) — Anthropic, 2024-12-19, 技術解説 | What are agents?, augmented LLM, workflows, agents; 制御方式、適用条件、コスト |
| P02 | [A practical guide to building AI agents](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/) — OpenAI, ガイド | Agentの構成、オーケストレーション、ガードレール、人間介入 |
| P03 | [Intelligent Agents](https://aima.cs.berkeley.edu/4th-ed/slides-pdf/chapter02-6pp.pdf) — AIMA 著者公式教材、第2章 | Agentと環境、知覚と行動；歴史的な広義の概念の参照 |
| P04 | [Attention Is All You Need](https://arxiv.org/abs/1706.03762) — Vaswani et al., 2017, 原著論文 | Abstract、Transformerの由来。現行LLM全体を規定しない |
| P05 | [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — Anthropic, 2025-09-29 | context engineering vs prompt engineering、長いコンテキスト、状態維持 |
| P06 | [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401) — Lewis et al., 2020, 原著論文 | Abstract; 検索と生成を組み合わせる原理。現行RAG構成の保証ではない |
| P07 | [ReAct](https://arxiv.org/abs/2210.03629) — Yao et al., 2022/ICLR 2023, 原著論文 | Abstract; 行動と推論の反復の研究例。内部思考の観測可能性を保証しない |
| P08 | [Function calling](https://developers.openai.com/api/docs/guides/function-calling) — OpenAI API, 動的文書 | tool calling flow、tool schema、アプリ側実行と結果返却 |
| P09 | [MCP Architecture](https://modelcontextprotocol.io/specification/2025-11-25/architecture) — MCP, 2025-11-25 | Core Components, Design Principles, Capability Negotiation |
| P10 | [MCP Tools](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) — MCP, 2025-11-25 | User Interaction Model, Capabilities, Listing/Calling Tools |
| P11 | [MCP Resources](https://modelcontextprotocol.io/specification/2025-11-25/server/resources) / [Prompts](https://modelcontextprotocol.io/specification/2025-11-25/server/prompts) — MCP, 2025-11-25 | 導入、User Interaction Model |
| P12 | [MCP Lifecycle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle) — MCP, 2025-11-25 | Lifecycle Phases, Initialization |
| P13 | [MCP Authorization](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization) — MCP, 2025-11-25 | Purpose and Scope, Protocol Requirements, Roles, Access Token Usage, Security Considerations |
| P14 | [Agent Skills Specification](https://agentskills.io/specification) — Agent Skills, 動的仕様 | Directory structure, SKILL.md format；製品固有の権限とは別 |
| P15 | [A2A Specification](https://a2a-protocol.org/v0.3.0/specification/) / [Core Concepts](https://a2a-protocol.org/v0.3.0/topics/key-concepts/) — A2A, v0.3.0 | §5 Agent Discovery, Agent Cards, Messages, Tasks; 版依存 |
| P16 | [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html) — IETF, 2020-01, Standards Track | §1.1 delegation vs impersonation、§2 token exchange。全Agentに必須ではない |
| P17 | [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html) — IETF, 2025-01, BCP 240 | §2.2, §2.3, §2.5；OAuthトークンの再利用・権限・対象制約 |
| P18 | [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/top-10-for-agentic-applications-2026/) — OWASP, 2026版, リスクガイド | ASI01〜10。特に[ASI01](https://genai.owasp.org/agentic-applications-2026/asi01-agent-goal-hijack/)、[ASI02](https://genai.owasp.org/agentic-applications-2026/asi02-tool-misuse-and-exploitation/)、[ASI03](https://genai.owasp.org/agentic-applications-2026/asi03-identity-and-privilege-abuse/) |
| P19 | [AI RMF／SI RMF案内](https://www.nist.gov/itl/ai-risk-management-framework) — NIST, 動的ページ。AI RMF 1.0 (2023)とSI RMF 2.0草案（2026-12-09公開）を案内 | 任意枠組み、正式版と草案を区別。個別法の解釈ではない |
| P20 | [AI 600-1 GenAI Profile](https://doi.org/10.6028/NIST.AI.600-1) — NIST, 2024 | 生成AI向けRMF補足。今回公式公開ページで位置付け確認、個別管理策は次工程照合 |
| P21 | [Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) — OpenAI, 動的文書 | 非決定的出力、評価データ・基準、継続評価 |
| P22 | [OpenTelemetry Semantic Conventions](https://opentelemetry.io/docs/specs/semconv/) / [GenAI attributes](https://opentelemetry.io/docs/specs/semconv/registry/attributes/gen-ai/) — OTel, 動的仕様 | span/metric/attributes の意味、GenAI属性。安定性・版を実装時に確認 |
| P23 | [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) — Amazon Builders' Library, 技術解説 | retries and side effects, client request identifiers |
| P24 | [agents-cli skills reference](https://google.github.io/agents-cli/reference/skills/) — Google, 動的文書 | デプロイ、環境、テスト、ロールバックを扱う具体的製品例 |

## 代表教材の根拠粒度
教材内の[Pxx]は上記原典の概念参照。事例・設計案・問いは本教材独自（架空）であり、原典が唯一の正解として定めた設計ではない。出典原文の図・コード・長文は転載していない。P09〜P13、P15〜P17の規範語と対象版を保持する。製品仕様は変動するため公開時点の原典・版を確認する。全72テーマの本文を収録済みだが、全規範要件の網羅監査ではない。

## Phase 2追加資料（確認日2026-12-30）
| ID | 原典・発行元・版 | 参照箇所・利用範囲 |
|---|---|---|
| P25 | [Understanding and counting tokens](https://help.openai.com/en/articles/4936856-understanding-and-counting-tokens) — OpenAI, 動的文書 | Overview, Understand how text becomes tokens; 言語・モデル依存 |
| P26 | [Structured model outputs](https://developers.openai.com/api/docs/guides/structured-outputs) — OpenAI, 動的文書 | JSON Schema, handling user input, mistakes; 製品例 |
| P27 | [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/) — OpenAI, 動的文書 | primitives, guardrails, tracing; SDKの具体例 |
| P28 | [Signals](https://opentelemetry.io/docs/concepts/signals/) — OpenTelemetry, 動的文書 | Traces, Metrics, Logs; 信号種別 |
| P29 | [Use isolated sessions for agents](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-sessions.html) — AWS, 動的文書 | session isolation, lifecycle; 製品例であり一般的保証ではない |
| P30 | [AI RMF 1.0 本文](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf) — NIST, 2023 | GOVERN/MAP/MEASURE/MANAGE; 公式文書の管理機能 |

## Phase 3追加資料（2026-12-30 JST確認）
| ID | 原典・発行元・版 | 範囲 |
|---|---|---|
| P31 | [MCP Transports](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports) — MCP, 固定版2025-11-25 | stdio, Streamable HTTP, transport security |
| P32 | [MCP Key Changes](https://modelcontextprotocol.io/specification/2026-07-28/changelog) — MCP, 2026-07-28 | Major changes; セッションと初期化ハンドシェイクの廃止等。旧版と混同しない |
| P33 | [Hybrid Search Scoring](https://learn.microsoft.com/en-us/azure/search/hybrid-search-ranking) — Microsoft, 動的文書 | full-text / vector queries, RRFの製品例 |
| P34 | [Images and vision](https://developers.openai.com/api/docs/guides/images-vision) — OpenAI, 動的文書 | 画像入力と制約・コストの製品例 |
| P35 | [RFC 6749](https://www.rfc-editor.org/rfc/rfc6749.html) — IETF, 2012-10, Standards Track | §1.1 roles、§1.4 access token、§3.3 scope、§5.1 token response；セキュリティ推奨はP17参照 |
| P36 | [Holistic Evaluation of Language Models](https://arxiv.org/abs/2211.09110) — Liang et al., 2022, 原著論文 | Abstract: 評価シナリオと複数評価指標 |
| P37 | [NIST SP 800-61 Rev.3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) — NIST, 2025-04 | CSF 2.0 Community Profile; インシデント準備・検知・対応・復旧 |
| P38 | [NIST SP 800-218 SSDF v1.1](https://csrc.nist.gov/pubs/sp/800/218/final) — NIST, 2022-02 | 安全な開発・供給網管理の推奨 |
| P39 | [Service Level Objectives](https://sre.google/sre-book/service-level-objectives/) — Google SRE Book, 2016 | SLI, SLO, SLA; 測定の考え方 |
| P40 | [SPIFFE Concepts](https://spiffe.io/docs/latest/spiffe-about/spiffe-concepts/) / [SPIFFE Standard](https://spiffe.io/docs/latest/spiffe-specs/) / [SPIFFE overview](https://spiffe.io/docs/latest/spiffe-about/overview/) — SPIFFE, 動的文書 | ワークロードIDと検証可能な資格情報の実例 |
| P41 | [ASI08 Cascading Failures](https://genai.owasp.org/agentic-applications-2026/asi08-cascading-failures/) / [ASI06 Memory & Context Poisoning](https://genai.owasp.org/agentic-applications-2026/asi06-memory-context-poisoning/) — OWASP, 2026 | 障害伝播と永続情報の汚染 |
| P42 | [NIST AI 600-1 本文](https://nvlpubs.nist.gov/nistpubs/AI/NIST.AI.600-1.pdf) — NIST, 2024 | リスク・推奨アクション、MAP 4.1等。個別法上の義務ではない |
| P43 | [MCP Authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) — MCP, 2026-07-28 | HTTP系認可の適用範囲・対象資源・トークン検証 |
| P44 | [What's New in v1.0](https://a2a-protocol.org/latest/whats-new-v1/) — A2A, v1.0変更解説（動的URL） | Agent Card、Part、ListTasks、エラー、版移行 |
| P45 | [A2A Protocol Specification](https://a2a-protocol.org/latest/specification/) — A2A, 最新仕様入口（確認時v1.0） | Task、Message、Artifact、操作・版管理 |
| P46 | [RFC 7519](https://www.rfc-editor.org/rfc/rfc7519.html) — IETF, 2015-05 | JWTの名称・定義。OAuthアクセストークンの形式はP35参照 |
| P47 | [LLM01:2025 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) — OWASP, 2025（2027-01-01確認） | 直接・間接型、可視性、対策の限界 |
| P48 | [RFC 9110 §9.2.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2) — IETF, 2022-06（2027-01-01確認） | HTTPメソッドの冪等性と再試行条件。業務APIの保証は契約による |

固定版学習の注意: MCPの2026-07-28版変更履歴を確認した。2025-11-25版の接続初期化やHTTPセッションの説明を2026-07-28版に読み替えてはならない。A2Aのv0.3.0本文と最新仕様入口（https://a2a-protocol.org/latest/specification/）は別である。A2A v1.0変更解説と仕様を確認し、代表的な差分を07-03〜05に補足した。MCPの後続版は05-02、05-04、05-05に補足。全規範要件・全差分の網羅監査ではない。
