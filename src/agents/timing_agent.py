from src.core.models import TechnicalData, EvaluationResult
from src.core.rules import DEFAULT_RULESET

class TimingAgent:
    """
    RSIや市場の過熱感、外部要因などから、
    エントリー/エグジットのタイミングスコアを判定するエージェント。
    """
    def __init__(self, ruleset: dict = DEFAULT_RULESET["timing"]):
        self.ruleset = ruleset

    def evaluate(self, data: TechnicalData) -> EvaluationResult:
        score = 0
        reasons = []

        # RSI判定
        if data.rsi is not None:
            if data.rsi <= self.ruleset["rsi_oversold_max"]:
                bonus = self.ruleset["rsi_oversold_bonus"]
                score += bonus
                reasons.append(f"RSIが売られすぎ水準 ({data.rsi:.1f}) (+{bonus}点)")
            elif data.rsi >= self.ruleset["rsi_overbought_min"]:
                penalty = self.ruleset["rsi_overbought_penalty"]
                score += penalty
                reasons.append(f"RSIが買われすぎ水準 ({data.rsi:.1f}) ({penalty}点)")

        # 市場状況判定
        if data.is_overheated:
            penalty = self.ruleset["is_overheated_penalty"]
            score += penalty
            reasons.append(f"市場全体に過熱感あり ({penalty}点)")
            
        if data.is_ath:
            penalty = self.ruleset["is_ath_penalty"]
            score += penalty
            reasons.append(f"最高値更新中による利確警戒 ({penalty}点)")
            
        if data.is_temporary_drop:
            bonus = self.ruleset["temporary_drop_bonus"]
            score += bonus
            reasons.append(f"外部要因による一時的な下落候補 (+{bonus}点)")

        if not reasons:
            reasons.append("特筆すべきタイミング要因はありませんでした")

        return EvaluationResult(score=score, reasons=reasons)
