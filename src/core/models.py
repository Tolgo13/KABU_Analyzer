from enum import Enum
from typing import List, Optional, Dict
from pydantic import BaseModel
from datetime import date

class SignalType(str, Enum):
    STRONG_BUY = "STRONG_BUY"
    BUY = "BUY"
    NEUTRAL = "NEUTRAL"
    SELL = "SELL"
    STRONG_SELL = "STRONG_SELL"

class TechnicalPattern(str, Enum):
    # Buy Patterns
    MORNING_STAR = "morning_star"
    THREE_WHITE_SOLDIERS = "three_white_soldiers"
    # ... (Other patterns will be added later)
    # Sell Patterns
    EVENING_STAR = "evening_star"
    THREE_BLACK_CROWS = "three_black_crows"

class EvaluationResult(BaseModel):
    score: int
    reasons: List[str]

class FundamentalData(BaseModel):
    market_cap: float = 0.0
    per: Optional[float] = None
    pbr: Optional[float] = None
    roe: Optional[float] = None
    operating_profit_margin: Optional[float] = None
    equity_ratio: Optional[float] = None
    sales_growth_years: int = 0
    sales_decline_years: int = 0
    is_cf_positive: bool = True
    dividend_payout_ratio: Optional[float] = None
    is_progressive_dividend: bool = False

class TechnicalData(BaseModel):
    rsi: Optional[float] = None
    patterns_detected: List[TechnicalPattern] = []
    is_overheated: bool = False
    is_temporary_drop: bool = False
    is_ath: bool = False # All Time High

class IntegratedSignal(BaseModel):
    ticker: str
    company_name: str = ""
    target_date: date
    signal: SignalType
    total_score: int
    technical_score: int
    fundamental_score: int
    timing_score: int
    technical_reasons: List[str]
    fundamental_reasons: List[str]
    timing_reasons: List[str]
    explanation: str # 自然言語での説明
