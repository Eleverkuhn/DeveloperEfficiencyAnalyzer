from csv import DictReader
from pathlib import Path

import pytest

from utils import TestCopy, get_all_files
from service.analyzer import ReportData
from data.file_reader import ReportDataConstructor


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
            self, csv_content: list[dict], report_data: ReportData
    ) -> None:
        content = ReportDataConstructor(csv_content).exec()
        for result, expected in zip(content.values(), report_data.values()):
            assert result.performance_score == expected.performance_score
            assert result.occurrence == expected.occurrence
