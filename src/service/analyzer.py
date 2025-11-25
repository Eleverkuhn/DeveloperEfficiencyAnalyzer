from decimal import Decimal


class EfficiencyAnalyzer:
    def __init__(self, performance_score: Decimal, occurrence: int = 1) -> None:
        self.performance_score = performance_score
        self.occurrence = occurrence

    def __repr__(self) -> str:
        repr = (
            f"EfficiencyAnalyzer"
            f"(performance_score={self.performance_score},"
            f"occurrence={self.occurrence})"
        )
        return repr

    def update(self, performance_score: Decimal) -> None:
        self.performance_score += performance_score
        self.occurrence += 1
