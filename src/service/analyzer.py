from decimal import Decimal, ROUND_HALF_UP

type ReportData = dict[str, PerformanceCalculator]


class EfficiencyAnalyzer:
    def __init__(self, report_data: ReportData) -> None:
        self.report_data = report_data

    def exec(self) -> dict[str, Decimal]:
        self.calculate_mean()
        self.sort_by_mean_desc()
        return self.report_data

    def calculate_mean(self) -> None:
        self.report_data = {
            key: value.mean
            for key, value
            in self.report_data.items()
        }

    def sort_by_mean_desc(self) -> None:
        sorting = sorted(
            self.report_data.items(),
            key=lambda item: item[1],
            reverse=True
        )
        self.report_data = dict(sorting)


class PerformanceCalculator:
    precision = Decimal("0.00")

    def __init__(self, performance_score: Decimal, occurrence: int = 1) -> None:
        self.performance_score = performance_score
        self.occurrence = occurrence

    def __repr__(self) -> str:
        repr = (
            f"PerformanceCalculator"
            f"(performance_score={self.performance_score},"
            f"occurrence={self.occurrence})"
        )
        return repr

    @property
    def mean(self) -> Decimal:
        mean = self.performance_score / self.occurrence
        rounded_mean = mean.quantize(self.precision, rounding=ROUND_HALF_UP)
        return rounded_mean

    def update(self, performance_score: Decimal) -> None:
        self.performance_score += performance_score
        self.occurrence += 1
