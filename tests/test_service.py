from decimal import Decimal
from pathlib import Path

import pytest

from utils import BaseTest
from service.analyzer import Report, ReportData, PerformanceCalculator


@pytest.fixture
def expected_result(test_file: Path) -> dict[str, Decimal]:
    expected_result = {
        "copy_employees1": {
            "Backend Developer": Decimal("4.85"),
            "DevOps Engineer": Decimal("4.70"),
            "Data Engineer": Decimal("4.70"),
            "Data Scientist": Decimal("4.70"),
            "Mobile Developer": Decimal("4.60"),
            "Frontend Developer": Decimal("4.60"),
            "QA Engineer": Decimal("4.50"),
        },
        "copy_employees2": {
            "DevOps Engineer": Decimal("4.90"),
            "Backend Developer": Decimal("4.80"),
            "Frontend Developer": Decimal("4.70"),
            "Fullstack Developer": Decimal("4.70"),
            "Data Scientist": Decimal("4.6"),
            "QA Engineer": Decimal("4.5"),
        }
    }
    return expected_result[test_file.stem]


@pytest.fixture
def calculate_mean_test_data() -> ReportData:
    test_data = {
        "1": PerformanceCalculator(Decimal("5.0"), 5),
        "2": PerformanceCalculator(Decimal("10.4"), 3),
        "3": PerformanceCalculator(Decimal("3.9"), 2)
    }
    return test_data


@pytest.fixture
def calculate_mean_expected_result() -> dict[str, Decimal]:
    expected_result = {
        "1": Decimal("1.00"),
        "2": Decimal("3.47"),
        "3": Decimal("1.95")
    }
    return expected_result


@pytest.fixture
def mean_precision_wrong_results() -> list[Decimal]:
    wrong_results = [Decimal("3.4"), Decimal("3.466")]
    return wrong_results


class TestReport(BaseTest):
    @pytest.fixture(autouse=True)
    def setup(self, report_data: ReportData) -> None:
        self.report = Report(report_data)

    def test_exec_output_matches_expected_result(
            self, expected_result: dict[str, Decimal]
    ) -> None:
        report = self.report.exec()
        assert list(report.values()) == list(expected_result.values())

    def test_calculate_mean_output_matches_expected_result(
            self,
            calculate_mean_test_data: ReportData,
            calculate_mean_expected_result: dict[str, Decimal]
    ) -> None:
        report = Report(calculate_mean_test_data)
        report.calculate_mean()
        assert report.report_data == calculate_mean_expected_result


class TestPerformanceCalculator:
    def test_mean_precision(
            self,
            calculate_mean_test_data: dict[str, Decimal],
            mean_precision_wrong_results: list[Decimal]
    ) -> None:
        test_data = calculate_mean_test_data["2"]
        for elem in mean_precision_wrong_results:
            assert not test_data == elem
