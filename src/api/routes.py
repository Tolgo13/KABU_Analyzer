from fastapi import APIRouter, HTTPException
from datetime import date
import logging

from src.api.schemas import AnalysisRequest, AnalysisResponse, SimulationResponse
from src.data.fetcher import fetcher
from src.data.preprocessor import preprocessor
from src.core.models import TechnicalData, FundamentalData
from src.agents.technical_agent import TechnicalAgent
from src.agents.fundamental_agent import FundamentalAgent
from src.agents.timing_agent import TimingAgent
from src.agents.integrator_agent import IntegratorAgent
from src.agents.simulation_agent import SimulationAgent

router = APIRouter()

# エージェントの初期化
tech_agent = TechnicalAgent()
fund_agent = FundamentalAgent()
time_agent = TimingAgent()
integrator_agent = IntegratorAgent()
sim_agent = SimulationAgent()

logger = logging.getLogger(__name__)

@router.post("/analyze", response_model=AnalysisResponse)
def analyze_stock(request: AnalysisRequest):
    ticker = request.ticker
    try:
        # 1. データ取得
        df = fetcher.fetch_historical_data(ticker)
        if df.empty:
            raise HTTPException(status_code=404, detail=f"Ticker {ticker} not found or no historical data.")
            
        fund_raw = fetcher.fetch_fundamental_data(ticker)
        
        # 銘柄名の取得
        import yfinance as yf
        stock_info = yf.Ticker(ticker).info
        company_name = stock_info.get("shortName") or stock_info.get("longName") or ticker

        # 2. データ前処理
        df = preprocessor.prepare_data(df)

        # 3. 各エージェント用データモデルに変換
        latest_data = df.iloc[-1] if not df.empty else None
        
        # Fundamental Model Mapping
        fund_data = FundamentalData(
            market_cap=fund_raw.get("market_cap") or 0,
            per=fund_raw.get("per"),
            pbr=fund_raw.get("pbr"),
            roe=fund_raw.get("roe"),
            operating_profit_margin=fund_raw.get("operating_profit_margin"),
            dividend_payout_ratio=fund_raw.get("dividend_payout_ratio"),
            # 以下は簡易計算（実際はfetcher側で時系列から判定する）
            sales_growth_years=1 if fund_raw.get("total_revenue") and fund_raw.get("total_revenue") > 0 else 0,
            is_cf_positive=(fund_raw.get("free_cashflow") or 0) > 0
        )

        # Technical Model Mapping
        tech_data = TechnicalData(
            rsi=latest_data["RSI"] if latest_data is not None and "RSI" in latest_data else None,
            is_overheated=False, # モック
            is_ath=False,        # モック
            is_temporary_drop=False # モック
        )

        # 4. 各エージェントによる評価
        tech_result = tech_agent.evaluate(df)
        fund_result = fund_agent.evaluate(fund_data)
        time_result = time_agent.evaluate(tech_data)

        # 5. 統合評価
        today = date.today()
        integrated = integrator_agent.integrate(
            ticker=ticker,
            company_name=company_name,
            target_date=today,
            tech_result=tech_result,
            fund_result=fund_result,
            time_result=time_result
        )

        return integrated

    except Exception as e:
        logger.error(f"Analysis failed for {ticker}: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/simulate", response_model=SimulationResponse)
def simulate_stock(request: AnalysisRequest):
    ticker = request.ticker
    try:
        # シミュレーション用に少し長めの過去データを取得
        df = fetcher.fetch_historical_data(ticker, period="2y")
        if df.empty or len(df) < 50:
            raise HTTPException(status_code=404, detail=f"Not enough data for simulation: {ticker}")
        
        df = preprocessor.prepare_data(df)
        result = sim_agent.run_simulation(df)
        
        return SimulationResponse(
            ticker=ticker,
            initial_cash=result["initial_cash"],
            final_value=result["final_value"],
            total_return_percent=result["total_return_percent"],
            total_trades=result["total_trades"],
            win_rate=result["win_rate"]
        )
    except Exception as e:
        logger.error(f"Simulation failed for {ticker}: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
