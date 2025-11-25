from csv import DictReader
from pathlib import Path

import pytest

from utils import TestCopy, BaseTest
from service.analyzer import ReportData
from data.file_reader import ReportDataConstructor


@pytest.fixture
def csv_content(test_file: Path) -> list[dict]:
    with open(test_file) as csv_file:
        dict_reader = DictReader(csv_file)
        return list(dict_reader)


class TestSetup(BaseTest):
    def test_file_exists(self, test_file: TestCopy) -> None:
        assert test_file.exists()


class TestReportDataConstructor(BaseTest):
    def test_exec_output_matches_expected_result_for_single_file(
            self, csv_content: list[dict], report_data: ReportData
    ) -> None:
        content = ReportDataConstructor(csv_content).exec()
        for result, expected in zip(content.values(), report_data.values()):
            assert result.performance_score == expected.performance_score
            assert result.occurrence == expected.occurrence
