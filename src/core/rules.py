from typing import Dict, Any

# デフォルトのルールセット定義 (04_rules_dictionary.mdに基づく)

DEFAULT_RULESET = {
    "technical": {
        "patterns": {
            # 買いパターンスコア
            "morning_star": 25,
            "three_white_soldiers": 25,
            "rising_three_methods": 15,
            "piercing_line": 15,
            "double_bottom": 20,
            "inverse_head_and_shoulders": 30,
            # 売りパターンスコア
            "evening_star": -25,
            "three_black_crows": -25,
            "hanging_man": -20,
            "shooting_star": -15,
            "clustering_top": -25,
        }
    },
    "fundamental": {
        "market_cap_max_for_small_cap_bonus": 10000000000, # 100億円
        "small_cap_bonus": 5,
        
        "sales_growth_years_min": 3,
        "sales_growth_bonus": 10,
        
        "sales_decline_years_min": 3,
        "sales_decline_penalty": -15,
        
        "per_min": 10.0,
        "per_max": 15.0,
        "per_good_bonus": 10,
        "per_overvalued_min": 20.0,
        "per_overvalued_penalty": -10,
        
        "equity_ratio_min": 0.40, # 40%
        "equity_ratio_bonus": 5,
        
        "roe_min": 0.10, # 10%
        "roe_bonus": 10,
        
        "operating_profit_margin_min": 0.10, # 10%
        "operating_margin_bonus": 10,
        
        "pbr_max_for_undervalued": 1.0,
        "pbr_undervalued_bonus": 10,
        
        "negative_cf_penalty": -10,
        "progressive_dividend_bonus": 5,
    },
    "timing": {
        "rsi_oversold_max": 30.0,
        "rsi_oversold_bonus": 15,
        
        "rsi_overbought_min": 70.0,
        "rsi_overbought_penalty": -15,
        
        "is_overheated_penalty": -10,
        "is_ath_penalty": -10, # 利確推奨
        "temporary_drop_bonus": 10,
    },
    "signal_thresholds": {
        "strong_buy": 30,
        "buy": 10,
        "neutral_min": -9,
        "neutral_max": 9,
        "sell": -29, # -10 to -29
        "strong_sell": -30
    }
}
