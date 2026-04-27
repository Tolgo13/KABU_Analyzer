from pydantic import BaseModel
from typing import List, Optional
from datetime import date
from src.core.models import SignalType, IntegratedSignal

class AnalysisRequest(BaseModel):
    ticker: str

class AnalysisResponse(BaseModel):
    ticker: str
    company_name: str
    target_date: date
    signal: SignalType
    total_score: int
    technical_score: int
    fundamental_score: int
    timing_score: int
    technical_reasons: List[str]
    fundamental_reasons: List[str]
    timing_reasons: List[str]
    explanation: str

class SimulationResponse(BaseModel):
    ticker: str
    initial_cash: float
    final_value: float
    total_return_percent: float
    total_trades: int
    win_rate: float
