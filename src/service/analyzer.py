from decimal import Decimal


class EfficiencyAnalyzer:
    def __init__(self, performance_score: Decimal, occurrence: int) -> None:
        self.performance = performance_score
        self.occurrence = occurrence
