from csv import DictReader
from decimal import Decimal
from pathlib import Path

import pytest

from logger.setup import LoggingConfig
from utils import TestCopy, get_all_files
from service.analyzer import EfficiencyAnalyzer
from data.file_reader import ReportDataConstructor, ReportData


@pytest.fixture
def expected_result(test_file: Path) -> ReportData:
    expected_result = {
        "copy_employees1": {
            "Mobile Developer": EfficiencyAnalyzer(Decimal("9.2"), 2),
            "Backend Developer": EfficiencyAnalyzer(Decimal("9.7"), 2),
            "DevOps Engineer": EfficiencyAnalyzer(Decimal("4.7"), 1),
            "Frontend Developer": EfficiencyAnalyzer(Decimal("4.6"), 1),
            "Data Engineer": EfficiencyAnalyzer(Decimal("4.7"), 1),
            "QA Engineer": EfficiencyAnalyzer(Decimal("4.5"), 1),
            "Data Scientist": EfficiencyAnalyzer(Decimal("4.7"), 1)
        },
        "copy_employees2": {
            "Backend Developer": EfficiencyAnalyzer(Decimal("4.8"), 1),
            "Frontend Developer": EfficiencyAnalyzer(Decimal("4.7"), 1),
            "Data Scientist": EfficiencyAnalyzer(Decimal("4.6"), 1),
            "DevOps Engineer": EfficiencyAnalyzer(Decimal("4.9"), 1),
            "QA Engineer": EfficiencyAnalyzer(Decimal("4.5"), 1),
            "Fullstack Developer": EfficiencyAnalyzer(Decimal("4.7"), 1)
        }
    }
    return expected_result[test_file.stem]


@pytest.fixture
def csv_content(test_file: Path) -> list[dict]:
    with open(test_file) as csv_file:
        dict_reader = DictReader(csv_file)
        return list(dict_reader)


@pytest.mark.parametrize("original_file", get_all_files(), indirect=True)
@pytest.mark.usefixtures("original_file")
def test_file_exists(test_file: TestCopy) -> None:
    assert test_file.exists()


class TestReportDataConstructor:
    @pytest.mark.parametrize("original_file", get_all_files(), indirect=True)
    @pytest.mark.usefixtures("original_file", "test_file")
    def test_exec_output_matches_expected_result_for_single_file(
            self, csv_content: list[dict], expected_result: ReportData
    ) -> None:
        content = ReportDataConstructor(csv_content).exec()
        for result, expected in zip(content.values(), expected_result.values()):
            assert result.performance_score == expected.performance_score
            assert result.occurrence == expected.occurrence
