import os
from decimal import Decimal
from pathlib import Path

import pytest

from logger.setup import LoggingConfig
import config
from utils import BaseTest, FileCopier
from service.report import ReportService, ReportContent
from service.analyzer import (
    ReportData, EfficiencyAnalyzer, PerformanceCalculator
)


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


@pytest.fixture
def test_data() -> list[Path]:  # REF: merge this with alike method in utils.py
    files = [
        FileCopier(file).create_test_file()
        for file
        in config.FILES_DIR.iterdir()
        if file.is_file()
    ]
    yield files
    for file in files:
        os.remove(file)


@pytest.fixture
def construct_data_expected_result() -> ReportData:
    expected_result = {
        "Mobile Developer": PerformanceCalculator(Decimal("9.2"), 2),
        "Backend Developer": PerformanceCalculator(Decimal("14.5"), 3),
        "DevOps Engineer": PerformanceCalculator(Decimal("9.6"), 2),
        "Frontend Developer": PerformanceCalculator(Decimal("9.3"), 2),
        "Data Engineer": PerformanceCalculator(Decimal("4.7"), 1),
        "QA Engineer": PerformanceCalculator(Decimal("9.0"), 2),
        "Data Scientist": PerformanceCalculator(Decimal("9.3"), 2),
        "Fullstack Developer": PerformanceCalculator(Decimal("4.7"), 1)
    }
    return expected_result


@pytest.fixture
def exec_expected_result() -> ReportContent:
    expected_result = {
        "Mobile Developer": Decimal("4.60"),
        "Backend Developer": Decimal("4.83"),
        "DevOps Engineer": Decimal("4.8"),
        "Frontend Developer": Decimal("4.65"),
        "Data Engineer": Decimal("4.7"),
        "QA Engineer": Decimal("4.50"),
        "Data Scientist": Decimal("4.65"),
        "Fullstack Developer": Decimal("4.7")
    }
    return expected_result


class TestReport:
    @pytest.fixture(autouse=True)
    def setup(self, test_data: list[Path]) -> None:
        self.report_service = ReportService(test_data, "performance")

    def test_exec_creates_report_object_with_valid_content(
            self,
            exec_expected_result: ReportContent
    ) -> None:
        report = self.report_service.exec()
        assert report.content == exec_expected_result
        LoggingConfig().logger.debug(report.content)

    def test_construct_data_constructs_valid_report_content_for_multiple_files(
            self,
            construct_data_expected_result: ReportData
    ) -> None:
        self.report_service.consturct_data()
        for key in construct_data_expected_result.keys():
            result = self.report_service.report_data[key]
            expected = construct_data_expected_result[key]
            assert result.performance_score == expected.performance_score
            assert result.occurrence == expected.occurrence
        LoggingConfig().logger.debug(self.report_service.report_data)


class TestEfficiencyAnalyzer(BaseTest):
    @pytest.fixture(autouse=True)
    def setup(self, report_data: ReportData) -> None:
        self.report = EfficiencyAnalyzer(report_data)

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
        report = EfficiencyAnalyzer(calculate_mean_test_data)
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
