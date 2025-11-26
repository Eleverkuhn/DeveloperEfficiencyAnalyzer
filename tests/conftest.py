import os
from decimal import Decimal
from pathlib import Path

import pytest

import config
from utils import FileCopier, TestCopy
from service.report import ReportContent
from service.analyzer import PerformanceCalculator, ReportData


@pytest.fixture
def file_dir() -> Path:
    file_dir = config.FILES_DIR
    return file_dir


@pytest.fixture
def original_file(file_dir: Path, request: pytest.FixtureRequest) -> Path:
    file = file_dir.joinpath(request.param)
    return file


@pytest.fixture
def test_file(original_file: Path) -> TestCopy:
    test_file = FileCopier(original_file).create_test_file()
    yield test_file
    os.remove(test_file)


@pytest.fixture
def report_data(test_file: Path) -> ReportData:
    expected_result = {
        "copy_employees1": {
            "Mobile Developer": PerformanceCalculator(Decimal("9.2"), 2),
            "Backend Developer": PerformanceCalculator(Decimal("9.7"), 2),
            "DevOps Engineer": PerformanceCalculator(Decimal("4.7"), 1),
            "Frontend Developer": PerformanceCalculator(Decimal("4.6"), 1),
            "Data Engineer": PerformanceCalculator(Decimal("4.7"), 1),
            "QA Engineer": PerformanceCalculator(Decimal("4.5"), 1),
            "Data Scientist": PerformanceCalculator(Decimal("4.7"), 1)
        },
        "copy_employees2": {
            "Backend Developer": PerformanceCalculator(Decimal("4.8"), 1),
            "Frontend Developer": PerformanceCalculator(Decimal("4.7"), 1),
            "Data Scientist": PerformanceCalculator(Decimal("4.6"), 1),
            "DevOps Engineer": PerformanceCalculator(Decimal("4.9"), 1),
            "QA Engineer": PerformanceCalculator(Decimal("4.5"), 1),
            "Fullstack Developer": PerformanceCalculator(Decimal("4.7"), 1)
        }
    }
    return expected_result[test_file.stem]


@pytest.fixture
def report_exec_expected_result() -> ReportContent:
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
