import pandas as pd
from typing import Dict, Any, List
from src.agents.technical_agent import TechnicalAgent
from src.agents.timing_agent import TimingAgent
from src.core.models import TechnicalData

class SimulationAgent:
    """
    過去データを用いてテクニカルおよびタイミング分析の売買シミュレーションを行うエージェント。
    ファンダメンタル指標は過去の時系列取得が困難なため、ここではテクニカルとタイミングの合算スコアのみで判定します。
    """
    def __init__(self):
        self.tech_agent = TechnicalAgent()
        self.time_agent = TimingAgent()
        # シミュレーション用の専用閾値（ファンダメンタルがない分、閾値を調整）
        self.buy_threshold = 10
        self.sell_threshold = -10

    def run_simulation(self, df: pd.DataFrame, initial_cash: float = 1000000.0) -> Dict[str, Any]:
        if df is None or len(df) < 50:
            raise ValueError("データが少なすぎるためシミュレーションを実行できません（最低50日分必要）。")

        cash = initial_cash
        position_shares = 0
        total_trades = 0
        winning_trades = 0
        
        # 過去252営業日（約1年）をシミュレーション対象とする
        sim_days = min(252, len(df) - 50)
        target_df = df.iloc[-sim_days:]
        
        trade_history = []
        buy_price = 0.0

        for idx, date in enumerate(target_df.index):
            # その日までのデータを切り出し
            current_df_slice = df.loc[:date]
            
            # テクニカル評価
            tech_result = self.tech_agent.evaluate(current_df_slice)
            
            # タイミング評価
            latest_data = current_df_slice.iloc[-1]
            tech_data = TechnicalData(
                rsi=latest_data["RSI"] if "RSI" in latest_data else None,
                is_overheated=False,
                is_ath=False,
                is_temporary_drop=False
            )
            time_result = self.time_agent.evaluate(tech_data)

            # スコア合算
            total_score = tech_result.score + time_result.score
            current_price = latest_data["Close"]

            # 売買ロジック
            if position_shares == 0 and total_score >= self.buy_threshold:
                # 買い実行
                shares_to_buy = int(cash // current_price)
                if shares_to_buy > 0:
                    position_shares = shares_to_buy
                    cash -= position_shares * current_price
                    buy_price = current_price
                    trade_history.append({"type": "BUY", "date": date, "price": current_price, "shares": position_shares})
            
            elif position_shares > 0 and total_score <= self.sell_threshold:
                # 売り実行
                cash += position_shares * current_price
                profit = (current_price - buy_price) * position_shares
                if profit > 0:
                    winning_trades += 1
                total_trades += 1
                
                trade_history.append({"type": "SELL", "date": date, "price": current_price, "shares": position_shares, "profit": profit})
                position_shares = 0
                buy_price = 0.0

        # シミュレーション終了時の評価額
        final_price = target_df.iloc[-1]["Close"]
        final_value = cash + (position_shares * final_price)
        total_return_percent = ((final_value - initial_cash) / initial_cash) * 100
        win_rate = (winning_trades / total_trades * 100) if total_trades > 0 else 0.0

        return {
            "initial_cash": initial_cash,
            "final_value": final_value,
            "total_return_percent": round(total_return_percent, 2),
            "total_trades": total_trades,
            "win_rate": round(win_rate, 2),
            "trade_history": trade_history
        }
