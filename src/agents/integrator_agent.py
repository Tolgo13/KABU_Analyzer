from typing import List
from datetime import date
from src.core.models import IntegratedSignal, SignalType, EvaluationResult
from src.core.rules import DEFAULT_RULESET

class IntegratorAgent:
    """
    テクニカル、ファンダメンタル、タイミングの各エージェントの
    スコアを集約し、最終的な売買判定と自然言語の解説を生成するエージェント。
    """
    def __init__(self, ruleset: dict = DEFAULT_RULESET):
        self.ruleset = ruleset

    def integrate(
        self, 
        ticker: str,
        company_name: str,
        target_date: date,
        tech_result: EvaluationResult, 
        fund_result: EvaluationResult, 
        time_result: EvaluationResult
    ) -> IntegratedSignal:
        
        total_score = tech_result.score + fund_result.score + time_result.score
        signal = self._determine_signal(total_score)
        explanation = self._generate_explanation(signal, tech_result, fund_result, time_result)

        return IntegratedSignal(
            ticker=ticker,
            company_name=company_name,
            target_date=target_date,
            signal=signal,
            total_score=total_score,
            technical_score=tech_result.score,
            fundamental_score=fund_result.score,
            timing_score=time_result.score,
            technical_reasons=tech_result.reasons,
            fundamental_reasons=fund_result.reasons,
            timing_reasons=time_result.reasons,
            explanation=explanation
        )

    def _determine_signal(self, total_score: int) -> SignalType:
        thresholds = self.ruleset["signal_thresholds"]
        
        if total_score >= thresholds["strong_buy"]:
            return SignalType.STRONG_BUY
        elif total_score >= thresholds["buy"]:
            return SignalType.BUY
        elif total_score <= thresholds["strong_sell"]:
            return SignalType.STRONG_SELL
        elif total_score <= thresholds["sell"]:
            return SignalType.SELL
        else:
            return SignalType.NEUTRAL

    def _generate_explanation(
        self, 
        signal: SignalType, 
        tech: EvaluationResult, 
        fund: EvaluationResult, 
        time: EvaluationResult
    ) -> str:
        """
        初心者向けの自然言語解説を生成する。
        """
        signal_text = {
            SignalType.STRONG_BUY: "「強い買い」シグナルが点灯しています。",
            SignalType.BUY: "「買い」を検討できる状態です。",
            SignalType.NEUTRAL: "方向感が定まらないため「様子見」が推奨されます。",
            SignalType.SELL: "「売り」を警戒すべき状態です。",
            SignalType.STRONG_SELL: "「強い売り」シグナルが点灯しています。早急な対応をご検討ください。"
        }
        
        lines = [f"現在の総合判定は{signal_text[signal]}"]
        lines.append("\n【判定の主な根拠】")
        
        # 理由を箇条書きで結合
        all_reasons = tech.reasons + fund.reasons + time.reasons
        for reason in all_reasons:
            lines.append(f"・{reason}")
            
        lines.append("\n※これはアルゴリズムによるルールベースの判定であり、将来の価格を保証するものではありません。")
        
        return "\n".join(lines)
