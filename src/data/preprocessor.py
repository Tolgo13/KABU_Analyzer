import pandas as pd
import numpy as np

class DataPreprocessor:
    """
    取得した株価データからテクニカル指標を計算するクラス。
    """

    def calculate_rsi(self, df: pd.DataFrame, window: int = 14) -> pd.DataFrame:
        """
        RSI (Relative Strength Index) を計算する。
        """
        if "Close" not in df.columns:
            raise ValueError("DataFrame must contain a 'Close' column")

        delta = df["Close"].diff()
        gain = (delta.where(delta > 0, 0)).fillna(0)
        loss = (-delta.where(delta < 0, 0)).fillna(0)

        avg_gain = gain.rolling(window=window, min_periods=1).mean()
        avg_loss = loss.rolling(window=window, min_periods=1).mean()

        rs = avg_gain / avg_loss
        df["RSI"] = 100 - (100 / (1 + rs))
        
        # 0除算対策
        df.loc[avg_loss == 0, "RSI"] = 100

        return df

    def calculate_moving_averages(self, df: pd.DataFrame, windows: list = [5, 25, 75]) -> pd.DataFrame:
        """
        単純移動平均線 (SMA) を計算する。
        """
        if "Close" not in df.columns:
            raise ValueError("DataFrame must contain a 'Close' column")
            
        for window in windows:
            df[f"SMA_{window}"] = df["Close"].rolling(window=window).mean()
            
        return df

    def prepare_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        分析に必要なすべての指標を一括で計算する。
        """
        if df.empty:
            return df
            
        df = self.calculate_rsi(df)
        df = self.calculate_moving_averages(df)
        return df

# シングルトンインスタンス
preprocessor = DataPreprocessor()
