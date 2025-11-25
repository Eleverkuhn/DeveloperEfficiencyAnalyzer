from pathlib import Path

import pytest

from utils import TestCopy, BaseTest
from service.analyzer import ReportData
from data.file_reader import CSVReader, ReportDataConstructor


@pytest.fixture
def csv_content(test_file: Path) -> list[dict]:
    dict_reader = CSVReader(test_file).read_file()
    return dict_reader


class TestSetup(BaseTest):
    def test_file_exists(self, test_file: TestCopy) -> None:
        assert test_file.exists()


class TestReportDataConstructor(BaseTest):
    def test_exec_output_matches_expected_result_for_single_file(
            self, csv_content: list[dict], report_data: ReportData
    ) -> None:
        content = ReportDataConstructor(report_data, csv_content).exec()
        for result, expected in zip(content.values(), report_data.values()):
            assert result.performance_score == expected.performance_score
            assert result.occurrence == expected.occurrence
