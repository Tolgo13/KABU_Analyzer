import yfinance as yf
import pandas as pd
from typing import Optional, Dict, Any

class DataFetcher:
    """
    株価データおよび財務データを取得するクラス。
    """
    def __init__(self):
        pass

    def fetch_historical_data(self, ticker: str, period: str = "1y", interval: str = "1d") -> pd.DataFrame:
        """
        過去の株価データ（日足など）を取得する。
        """
        stock = yf.Ticker(ticker)
        df = stock.history(period=period, interval=interval)
        return df

    def fetch_fundamental_data(self, ticker: str) -> Dict[str, Any]:
        """
        財務データ（時価総額、PER、PBRなど）を取得する。
        注意: yfinanceから取得できるデータには欠損が含まれる可能性があるため、
        適宜デフォルト値やNoneを返すようにする。
        """
        stock = yf.Ticker(ticker)
        info = stock.info

        # yfinanceから主要な指標を抽出
        data = {
            "market_cap": info.get("marketCap"),
            "per": info.get("trailingPE"),
            "pbr": info.get("priceToBook"),
            "roe": info.get("returnOnEquity"),
            "operating_profit_margin": info.get("operatingMargins"),
            "equity_ratio": None, # yfinance単体では正確な自己資本比率は取得しづらいため一旦None
            "dividend_payout_ratio": info.get("payoutRatio"),
            
            # 以下は売上成長などを判定するために簡易的に取得
            "total_revenue": info.get("totalRevenue"),
            "free_cashflow": info.get("freeCashflow"),
        }
        return data

# シングルトンインスタンス
fetcher = DataFetcher()
