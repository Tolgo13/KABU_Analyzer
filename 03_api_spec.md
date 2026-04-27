# 03. API一覧・入出力項目・バリデーション条件

## 1. API共通方針

- 通信方式: HTTPS
- 形式: REST + JSON
- 認証: Bearer Token / JWT
- 文字コード: UTF-8
- 日時: ISO 8601
- 日付: YYYY-MM-DD
- ページング: `page`, `pageSize`
- ソート: `sortBy`, `sortOrder`

## 2. 共通レスポンス形式

### 成功
```json
{
  "success": true,
  "data": {},
  "meta": {
    "page": 1,
    "pageSize": 20,
    "total": 135
  }
}
```

### 失敗
```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "perMin must be less than or equal to perMax",
    "fields": {
      "perMin": ["perMin must be <= perMax"]
    }
  }
}
```

## 3. 共通バリデーション

| 項目 | 型 | 条件 |
|---|---|---|
| symbol | string | `^[0-9A-Z.-]{1,12}$` |
| page | integer | 1以上 |
| pageSize | integer | 1〜100 |
| sortOrder | string | `asc` / `desc` |
| timeframe | string | `1d` / `1w` / `1m` |
| rulesetId | UUID | UUID形式 |
| score | number | -100〜100 |
| signalType | enum | `strong_buy / buy / hold / sell / strong_sell` |

## 4. 画面対応API一覧

| 画面ID | API | Method | 用途 |
|---|---|---|---|
| S01 | `/api/dashboard/summary` | GET | ダッシュボード要約 |
| S01 | `/api/signals/highlights` | GET | 新着シグナル表示 |
| S01 | `/api/rankings/top-signals` | GET | 上位/下位ランキング |
| S02 | `/api/stocks/search` | GET | 銘柄検索 |
| S02 | `/api/screeners/run` | POST | 条件検索実行 |
| S02 | `/api/screeners/save` | POST | 条件保存 |
| S02 | `/api/screeners/{id}` | GET | 保存条件取得 |
| S03 | `/api/stocks/{symbol}/overview` | GET | 基本情報 |
| S03 | `/api/stocks/{symbol}/signal` | GET | 総合判定 |
| S03 | `/api/stocks/{symbol}/fundamentals` | GET | 財務情報 |
| S03 | `/api/stocks/{symbol}/events` | GET | イベント一覧 |
| S04 | `/api/stocks/{symbol}/chart` | GET | OHLC取得 |
| S04 | `/api/stocks/{symbol}/patterns/detect` | POST | パターン検出 |
| S04 | `/api/stocks/{symbol}/patterns/history` | GET | パターン履歴 |
| S05 | `/api/signals` | GET | シグナル一覧 |
| S05 | `/api/signals/bulk-watchlist` | POST | 一括ウォッチ追加 |
| S06 | `/api/notifications` | GET | 通知一覧 |
| S06 | `/api/notifications/read` | PATCH | 既読化 |
| S06 | `/api/notification-settings` | GET/PUT | 通知設定 |
| S07 | `/api/watchlists` | GET/POST | 一覧/作成 |
| S07 | `/api/watchlists/{id}/items` | GET/POST | ウォッチ銘柄管理 |
| S07 | `/api/watchlists/{id}/items/{symbol}` | DELETE | ウォッチ削除 |
| S08 | `/api/rulesets` | GET/POST | ルール一覧/作成 |
| S08 | `/api/rulesets/{id}` | GET/PUT | ルール取得/更新 |
| S08 | `/api/rulesets/validate` | POST | ルール妥当性検証 |
| S09 | `/api/trade-actions/dca/simulate` | POST | DCA試算 |
| S09 | `/api/trade-actions/partial-sell/simulate` | POST | 一部利確試算 |
| S10 | `/api/dictionary/categories` | GET | 辞書カテゴリ |
| S10 | `/api/dictionary/items` | GET | 用語一覧 |
| S10 | `/api/dictionary/items/{slug}` | GET | 用語詳細 |
| S11 | `/api/backtests` | POST | バックテスト実行 |
| S11 | `/api/backtests/{id}` | GET | バックテスト結果 |
| S11 | `/api/backtests/{id}/trades` | GET | 取引明細 |
| S12 | `/api/me` | GET/PUT | プロフィール取得/更新 |
| S12 | `/api/me/preferences` | GET/PUT | 個人設定 |

## 5. 主要API詳細

## 5.1 `POST /api/screeners/run`

### リクエスト項目

| 項目 | 型 | 必須 | バリデーション |
|---|---|---|---|
| market | enum | 任意 | `JP`,`US`,`ALL` |
| marketCapMin | number | 任意 | 0以上 |
| marketCapMax | number | 任意 | `marketCapMin`以上 |
| perMin | number | 任意 | -100〜1000 |
| perMax | number | 任意 | `perMin`以上 |
| pbrMin | number | 任意 | 0〜100 |
| pbrMax | number | 任意 | `pbrMin`以上 |
| roeMin | number | 任意 | -100〜1000 |
| operatingMarginMin | number | 任意 | -100〜100 |
| equityRatioMin | number | 任意 | 0〜100 |
| revenueGrowthYearsMin | integer | 任意 | 0〜20 |
| revenueDeclineYearsMin | integer | 任意 | 0〜20 |
| cfPositive | boolean | 任意 | boolean |
| payoutRatioMin | number | 任意 | 0〜1000 |
| payoutRatioMax | number | 任意 | `payoutRatioMin`以上 |
| rsiMin | number | 任意 | 0〜100 |
| rsiMax | number | 任意 | `rsiMin`以上かつ0〜100 |
| patternsIncluded | array[string] | 任意 | 最大20件 |
| signalTypes | array[string] | 任意 | signal enum |
| sortBy | string | 任意 | predefined enum |
| sortOrder | string | 任意 | `asc` / `desc` |
| page | integer | 任意 | 1以上 |
| pageSize | integer | 任意 | 1〜100 |

### レスポンス項目

| 項目 | 型 | 内容 |
|---|---|---|
| items[].symbol | string | 銘柄コード |
| items[].companyName | string | 会社名 |
| items[].price | number | 現在値 |
| items[].per | number/null | PER |
| items[].pbr | number/null | PBR |
| items[].roe | number/null | ROE |
| items[].signalType | enum | 総合判定 |
| items[].score | number | 総合スコア |
| items[].matchedReasons[] | array[string] | 合致理由 |
| items[].matchedPatterns[] | array[string] | 該当パターン |

## 5.2 `GET /api/stocks/{symbol}/signal`

### リクエスト

| 項目 | 型 | 必須 | バリデーション |
|---|---|---|---|
| symbol | string(path) | 必須 | symbol形式 |
| rulesetId | UUID | 任意 | UUID |

### レスポンス

| 項目 | 型 | 内容 |
|---|---|---|
| signalType | enum | 総合判定 |
| score | number | 総合スコア |
| technicalScore | number | テクニカル内訳 |
| fundamentalScore | number | ファンダメンタル内訳 |
| timingScore | number | タイミング内訳 |
| reasons[] | array | 判定根拠 |
| reasons[].code | string | ルールコード |
| reasons[].label | string | 表示文言 |
| reasons[].value | string/number | 実測値 |
| reasons[].weight | number | 重み |
| suggestedAction | string | 補助提案 |

## 5.3 `GET /api/stocks/{symbol}/fundamentals`

| 項目 | 型 | 内容 | バリデーション |
|---|---|---|---|
| period | enum | `latest`,`annual`,`quarterly` | enum |
| per | number/null | PER | 数値/null |
| pbr | number/null | PBR | 数値/null |
| roe | number/null | ROE | 数値/null |
| operatingMargin | number/null | 営業利益率 | -100〜100 |
| equityRatio | number/null | 自己資本比率 | 0〜100 |
| cashFlowPositive | boolean/null | CF黒字 | boolean/null |
| revenueGrowthYears | integer/null | 連続成長年数 | 0〜50 |
| revenueDeclineYears | integer/null | 連続減収年数 | 0〜50 |
| payoutRatio | number/null | 配当性向 | 0〜1000 |
| shareholderReturnPolicy | string/null | 還元方針 | 0〜500文字 |

## 5.4 `GET /api/stocks/{symbol}/chart`

| 項目 | 型 | 必須 | バリデーション |
|---|---|---|---|
| timeframe | enum | 必須 | `1d`,`1w`,`1m` |
| dateFrom | date | 必須 | `dateTo`以下 |
| dateTo | date | 必須 | `dateFrom`以上 |
| adjusted | boolean | 任意 | boolean |

### レスポンス

| 項目 | 型 | 内容 |
|---|---|---|
| candles[].date | date | 日付 |
| candles[].open | number | 始値 |
| candles[].high | number | 高値 |
| candles[].low | number | 安値 |
| candles[].close | number | 終値 |
| candles[].volume | integer | 出来高 |
| indicators.rsi | array[number] | RSI系列 |

## 5.5 `POST /api/stocks/{symbol}/patterns/detect`

| 項目 | 型 | 必須 | バリデーション |
|---|---|---|---|
| timeframe | enum | 必須 | `1d`,`1w`,`1m` |
| dateFrom | date | 必須 | 範囲整合性 |
| dateTo | date | 必須 | 範囲整合性 |
| patterns | array[string] | 必須 | 1〜50件、enum |
| minConfidence | number | 任意 | 0〜1 |

### レスポンス

| 項目 | 型 | 内容 |
|---|---|---|
| detections[].patternName | string | パターン名 |
| detections[].date | date | 発生日 |
| detections[].direction | enum | `bullish/bearish/neutral` |
| detections[].confidence | number | 信頼度 |
| detections[].weight | number | 重み |

### パターンenum例
- morning_star
- evening_star
- three_white_soldiers
- three_black_crows
- rising_three_methods
- falling_three_methods
- double_bottom
- inverse_head_and_shoulders
- v_reversal
- spike_bottom
- spike_high
- hanging_man
- shooting_star
- piercing_line
- engulfing_bullish
- engulfing_bearish
- harami_bullish
- harami_bearish
- doji

## 5.6 `POST /api/rulesets`

### 主要項目

| 項目 | 型 | 必須 | バリデーション |
|---|---|---|---|
| name | string | 必須 | 1〜100文字 |
| description | string | 任意 | 0〜500文字 |
| technical | object | 必須 | 下位項目検証 |
| fundamental | object | 必須 | 下位項目検証 |
| timing | object | 必須 | 下位項目検証 |
| weights | object | 必須 | 各-100〜100 |

### 代表的な下位項目

| オブジェクト | 項目 | 型 | 条件 |
|---|---|---|---|
| technical | enabledPatterns | array[string] | 1〜50件 |
| technical | patternConfidenceMin | number | 0〜1 |
| fundamental | marketCapMax | number | 0以上 |
| fundamental | perMin / perMax | number | `perMin <= perMax` |
| fundamental | pbrMax | number | 0〜100 |
| fundamental | roeMin | number | -100〜1000 |
| fundamental | operatingMarginMin | number | -100〜100 |
| fundamental | equityRatioMin | number | 0〜100 |
| fundamental | payoutRatioMin / payoutRatioMax | number | `min <= max` |
| timing | rsiBuyMax | number | 0〜100 |
| timing | rsiSellMin | number | 0〜100 |
| weights | morningStar など | integer | -100〜100 |

## 6. 業務バリデーション

| ルール | 条件 |
|---|---|
| PER範囲 | `perMin <= perMax` |
| PBR範囲 | `pbrMin <= pbrMax` |
| 配当性向範囲 | `payoutRatioMin <= payoutRatioMax` |
| RSI範囲 | すべて 0〜100 |
| RSI論理 | 推奨: `rsiBuyMax < rsiSellMin` |
| 日付範囲 | `dateFrom <= dateTo` |
| DCA分割数 | 2〜24 |
| 一部利確比率 | `0 < sellRatio < 1` |
| パターン件数 | 最大50 |
| 一括登録銘柄数 | 最大100 |
| バックテスト銘柄数 | 最大500 |
| スコア範囲 | -100〜100に正規化 |

## 7. 重要な警告ルール

- 配当性向が100%超なら警告
- PBR負値は不正値として扱う
- OHLC不整合 (`low > high` 等) はデータ破棄
- 非 hold 判定なのに reasons が空なら不正
- ルールセットで主要項目が空なら警告
