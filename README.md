# 株式売買予測アプリ仕様書セット

このフォルダは、手書きメモから抽出したルール、および対話で整理した要件定義・画面設計・API設計を、AIや開発者が読みやすいMarkdown形式に再編した仕様書セットです。

## ファイル一覧

- `01_product_requirements.md` : プロダクト目的、機能要件、非機能要件、MVP範囲
- `02_ui_screens.md` : 画面一覧、画面ごとの役割、主要UI要素、遷移
- `03_api_spec.md` : 画面対応API一覧、入出力データ項目、バリデーション条件
- `04_rules_dictionary.md` : 売買ルール、テクニカル/ファンダメンタル/タイミング条件、ルール設計方針
- `05_source_notes.md` : 元画像メモのOCR要約と仕様化時の注意点

## 想定用途

- AIエージェントへの仕様投入
- 要件整理と実装引き継ぎ
- API設計・画面設計・DB設計の前提資料
- 開発チーム内レビュー

## 仕様上の前提

- 本アプリは「未来を断定的に当てる予測アプリ」ではなく、**ルールベースの株式売買シグナル判定アプリ**として定義する。
- 売買判定は以下3系統の情報を統合する。
  1. ローソク足パターンなどのテクニカル条件
  2. PER / PBR / ROE / 営業利益率などのファンダメンタル条件
  3. RSI / 過熱感 / 一時的下落 / 最高値更新などのタイミング条件
- 一部の手書き原稿はOCR不確実性があるため、一般的な市場用語に正規化して設計する。
- 資料内で閾値に揺れがある項目（例: 配当性向）は、固定値ではなくルールセットで調整可能とする。

## 元資料URL

- https://www.genspark.ai/api/files/s/03tsrt6c
- https://www.genspark.ai/api/files/s/cG1mU8ra
- https://www.genspark.ai/api/files/s/yX2QNQTT
- https://www.genspark.ai/api/files/s/4HDIFYK3
- https://www.genspark.ai/api/files/s/UEdBr2hS
- https://www.genspark.ai/api/files/s/6ePQpvVv
- https://www.genspark.ai/api/files/s/mJ4y7ibb
- https://www.genspark.ai/api/files/s/dW5RkWCY
