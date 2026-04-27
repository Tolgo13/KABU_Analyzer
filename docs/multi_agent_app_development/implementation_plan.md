# 株式売買予測アプリ マルチエージェント実装計画

提案したマルチエージェント構成に基づき、アプリ開発を順次、齟齬が起きないように進めるための実装計画です。

## User Review Required

> [!IMPORTANT]
> 開発を本格的に開始する前に、以下の「フォルダ構成」と「開発フェーズ」の計画をご確認いただき、問題なければ承認をお願いします。

## Open Questions

> [!NOTE]
> **確定した技術スタック**
> - **バックエンド/エージェント**: Python (データ解析、yfinance等と連携)
> - **API**: FastAPI (UIとの連携用、将来的なマルチプラットフォーム対応の基盤)
> - **フロントエンド(UI)**: React (将来的なReact Native/Tauri等への展開を見据えた構成)

## Proposed Changes

### 1. フォルダ構成の定義

マルチエージェントの役割分担を明確にし、モジュール間の依存を整理するためのフォルダ構成を以下のように構築します。

```text
KABU_analyzer/
├── docs/                           # 仕様書、ドキュメント類 (既存ファイル群)
│   └── multi_agent_app_development/# 本開発の計画・タスク管理用
├── src/
│   ├── agents/                     # エージェント群（今回のコア）
│   │   ├── technical_agent.py      # テクニカル分析ロジック
│   │   ├── fundamental_agent.py    # ファンダメンタル分析ロジック
│   │   ├── timing_agent.py         # タイミング分析ロジック
│   │   ├── integrator_agent.py     # 総合判定・説明生成ロジック
│   │   └── simulation_agent.py     # バックテスト・シミュレーション
│   ├── api/                        # API連携層 (フロントエンドとの通信)
│   │   ├── routes.py
│   │   └── schemas.py
│   ├── core/                       # 共通ロジック、設定、モデル
│   │   ├── config.py               # 環境変数や全体設定
│   │   ├── rules.py                # 04_rules_dictionary.md に準拠したルール定義
│   │   └── models.py               # データクラス、Pydanticモデルなど
│   ├── data/                       # 外部データ取得・前処理
│   │   ├── fetcher.py              # 株価・財務データの取得 (yfinance等)
│   │   └── preprocessor.py         # テクニカル指標の計算 (RSI, 移動平均等)
│   └── ui/                         # フロントエンドコード
├── tests/                          # 自動テスト
│   ├── test_agents/
│   └── test_core/
└── requirements.txt                # 依存パッケージ
```

### 2. 開発フェーズ

各エージェントが独立して機能し、かつ最後に統合できるよう、以下の順序で開発を進めます。

#### Phase 1: 基盤構築とデータ取得層の実装
- `src/core/` に共通のデータモデルとルール定義（スコア配分など）を実装。
- `src/data/` に株価データや財務データを取得し、RSI等の基本指標を計算する基盤を構築。

#### Phase 2: 各専門エージェントの実装
- `technical_agent.py`: ローソク足パターン（明けの明星など）の判定とスコアリング。
- `fundamental_agent.py`: 財務指標（PER, ROEなど）の判定とスコアリング。
- `timing_agent.py`: RSIや市場状況からのタイミング判定。

#### Phase 3: 統合エージェントの実装
- `integrator_agent.py`: Phase 2の3つのエージェントのスコアを集約し、総合判定（強い買い〜強い売り）を下す。
- ユーザー向けの「判定の根拠テキスト」の生成ロジック実装。

#### Phase 4: APIおよびUI層の開発 (MVP範囲)
- FastAPI等でのAPIエンドポイント作成（`src/api/`）。
- スクリーニング、銘柄詳細、チャートなどを表示するUIの構築（`src/ui/`）。

#### Phase 5: バックテストと検証
- `simulation_agent.py` の実装と過去データ検証。
- ユニットテストによるエッジケースの確認（`tests/`）。

## Verification Plan

### 自動テスト
- 各エージェントに対して、モックデータ（ダミーの株価や財務データ）を与え、期待されるスコアと判定が出力されるかを `pytest` を用いて検証します。
- ルール辞書（04_rules_dictionary.md）の閾値通りに動作しているかをテストコードで担保します。

### 手動検証
- 実際の銘柄（例: トヨタ自動車、任天堂など）を入力として与え、UI上でシグナル判定やチャート、根拠のテキストが正しく表示されるかを確認します。
