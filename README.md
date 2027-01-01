# AI Agent Learning Guide

Version 1.0.0

AI Agentの概念、構成、設計、運用、安全性、評価、ガバナンス、導入判断を体系的に学ぶ日本語教材。全12編・72テーマ（基礎36・発展36）。各テーマの理解度チェック、比較・設計例、検索・用語索引、一次情報へのリンクを収録しています。

## 利用方法
`index.html` をChrome等で開きます。JavaScriptを有効にしてください。原典リンクの参照以外はネット接続不要。JavaScriptを利用できない環境では `lessons/` のMarkdown教材を参照してください。

## ソース・再生成
`lessons.json`、`curriculum-review.md`、`glossary.md`、`primary-sources.md`、`LICENSE` と `tools/` を使用し、Python 3で `python tools/build_html.py` を実行すると同じHTMLを生成できます。文字コードはUTF-8、出力改行はLF固定です。

## 内容と出典
例題・店舗・判断例は架空です。固定版仕様と製品固有の実装は区別し、現行実装や採用判断では原典・対象製品・運用条件を個別に確認してください。出典は `primary-sources.md` に記載。第三者資料の権利は各権利者に帰属します。本教材は学習目的であり、特定の製品や設計の安全性・適合性を保証するものではありません。

## ライセンス
Copyright (c) 2027 peridotan

- 独自プログラム（HTMLの構造・CSS・JavaScript、Python生成スクリプト）：MIT License（[LICENSE](LICENSE)）。
- 独自教材（HTML内の学習本文・問題・解説・表・用語、JSON、Markdown内の独自記述）：[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)（[LICENSE-CONTENT](LICENSE-CONTENT)）。改変して利用する場合は出典・著作者・ライセンス・変更を明示してください。
- 原典・第三者の商標・資料・引用部分には上記の独自ライセンスを付与しません。各権利者の条件に従ってください。
- 表示例：AI Agent Learning Guide v1.0.0, peridotan, CC BY 4.0（改変した場合はその旨を追記）。配布元へのリンクも可能な範囲で添えてください。

単一HTMLにも権利とライセンスの通知をソース内に同梱しています。
