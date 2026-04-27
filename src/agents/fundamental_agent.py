from src.core.models import FundamentalData, EvaluationResult
from src.core.rules import DEFAULT_RULESET

class FundamentalAgent:
    """
    企業の財務データ（PER、ROE、売上成長など）を評価し、
    ファンダメンタル面での売買スコアを判定するエージェント。
    """
    def __init__(self, ruleset: dict = DEFAULT_RULESET["fundamental"]):
        self.ruleset = ruleset

    def evaluate(self, data: FundamentalData) -> EvaluationResult:
        score = 0
        reasons = []

        # 1. 割安性 (PER, PBR)
        if data.per is not None:
            if self.ruleset["per_min"] <= data.per <= self.ruleset["per_max"]:
                bonus = self.ruleset["per_good_bonus"]
                score += bonus
                reasons.append(f"PERが適正水準 ({data.per:.1f}倍) (+{bonus}点)")
            elif data.per >= self.ruleset["per_overvalued_min"]:
                penalty = self.ruleset["per_overvalued_penalty"]
                score += penalty
                reasons.append(f"PERが割高水準 ({data.per:.1f}倍) ({penalty}点)")

        if data.pbr is not None and data.pbr < self.ruleset["pbr_max_for_undervalued"]:
            bonus = self.ruleset["pbr_undervalued_bonus"]
            score += bonus
            reasons.append(f"PBRが割安水準 ({data.pbr:.2f}倍) (+{bonus}点)")

        # 2. 収益性・稼ぐ力 (ROE, 営業利益率)
        if data.roe is not None and data.roe >= self.ruleset["roe_min"]:
            bonus = self.ruleset["roe_bonus"]
            score += bonus
            reasons.append(f"ROEが高水準 ({(data.roe*100):.1f}%) (+{bonus}点)")
            
        if data.operating_profit_margin is not None and data.operating_profit_margin >= self.ruleset["operating_profit_margin_min"]:
            bonus = self.ruleset["operating_margin_bonus"]
            score += bonus
            reasons.append(f"営業利益率が高水準 ({(data.operating_profit_margin*100):.1f}%) (+{bonus}点)")

        # 3. 成長性 (小型株ボーナス)
        if data.market_cap and data.market_cap <= self.ruleset["market_cap_max_for_small_cap_bonus"]:
            bonus = self.ruleset["small_cap_bonus"]
            score += bonus
            reasons.append(f"小型成長株候補 (+{bonus}点)")

        # 4. 安全性・キャッシュフロー
        if not data.is_cf_positive:
            penalty = self.ruleset["negative_cf_penalty"]
            score += penalty
            reasons.append(f"フリーキャッシュフローが赤字 ({penalty}点)")

        if not reasons:
            reasons.append("特筆すべきファンダメンタル要因はありませんでした")

        return EvaluationResult(score=score, reasons=reasons)
