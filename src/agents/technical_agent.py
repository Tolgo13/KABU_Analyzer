import pandas as pd
from typing import List, Tuple
from src.core.models import TechnicalPattern, EvaluationResult
from src.core.rules import DEFAULT_RULESET

class TechnicalAgent:
    """
    株価チャートからローソク足パターンを検出し、
    テクニカル面での売買スコアを判定するエージェント。
    """
    def __init__(self, ruleset: dict = DEFAULT_RULESET["technical"]):
        self.ruleset = ruleset

    def evaluate(self, df: pd.DataFrame) -> EvaluationResult:
        if df.empty or len(df) < 5:
            return EvaluationResult(score=0, reasons=["データ不足のためテクニカル判定不可"])

        score = 0
        reasons = []
        patterns = self._detect_patterns(df)

        for pattern in patterns:
            # パターンに応じたスコアを加算/減算
            pattern_score = self.ruleset["patterns"].get(pattern.value, 0)
            score += pattern_score
            
            if pattern_score > 0:
                reasons.append(f"買いパターン「{pattern.value}」を検出 (+{pattern_score}点)")
            elif pattern_score < 0:
                reasons.append(f"売りパターン「{pattern.value}」を検出 ({pattern_score}点)")

        if not patterns:
            reasons.append("特筆すべきローソク足パターンは検出されませんでした")

        return EvaluationResult(score=score, reasons=reasons)

    def _detect_patterns(self, df: pd.DataFrame) -> List[TechnicalPattern]:
        """
        最新のローソク足から主要なパターンを検出する（簡易実装）
        本来はta-libなどを用いて正確に検出する。
        """
        patterns = []
        # ここではモックとして、条件を満たした場合のロジックの枠組みだけを実装
        # 実際には df の Open, High, Low, Close を用いて計算する
        
        # 例: 直近3日間の終値が連続して上昇している場合「赤三兵」と仮定
        if len(df) >= 3:
            recent_3 = df.tail(3)
            if all(recent_3["Close"].diff().dropna() > 0) and all(recent_3["Open"] < recent_3["Close"]):
                patterns.append(TechnicalPattern.THREE_WHITE_SOLDIERS)
                
        return patterns
