import sys

import pytest

from logger.setup import LoggingConfig
import config
from utils import get_all_files
from main import app

expected_output_data = [
    [
        ["1", "DevOps Engineer", "4.90"],
        ["2", "Backend Developer", "4.80"],
        ["3", "Frontend Developer", "4.70"],
        ["4", "Fullstack Developer", "4.70"],
        ["5", "Data Scientist", "4.60"],
        ["6", "QA Engineer", "4.50"]
    ],
    [
        ["1", "Backend Developer", "4.85"],
        ["2", "DevOps Engineer", "4.70"],
        ["3", "Data Engineer", "4.70"],
        ["4", "Data Scientist", "4.70"],
        ["5", "Mobile Developer", "4.60"],
        ["6", "Frontend Developer", "4.60"],
        ["7", "QA Engineer", "4.50"]
    ],
    [
        ["1", "Backend Developer", "4.83"],
        ["2", "DevOps Engineer", "4.80"],
        ["3", "Fullstack Developer", "4.70"],
        ["4", "Data Engineer", "4.70"],
        ["5", "Frontend Developer", "4.65"],
        ["6", "Data Scientist", "4.65"],
        ["7", "Mobile Developer", "4.60"],
        ["8", "QA Engineer", "4.50"],
    ]
]


def get_example_files() -> list[str]:
    example_files = [
        str(config.FILES_DIR / file)
        for file
        in get_all_files()
    ]
    example_files.append(" ".join(example_files))
    return example_files


@pytest.fixture
def sys_args(request: pytest.FixtureRequest) -> list[str]:
    sys_args = [
        "main.py",
        "--files",
        request.param,
        "--report",
        "performance"
    ]
    return sys_args


@pytest.fixture
def expected_output(request: pytest.FixtureRequest) -> list[str]:
    LoggingConfig().logger.debug(request.param)
    return request.param


class TestEndToEnd:
    @pytest.mark.parametrize(
        "sys_args,expected_output",
        zip(get_example_files(), expected_output_data),
        indirect=["sys_args", "expected_output"]
    )
    def test_for_employees1_csv(
            self,
            monkeypatch,
            capsys,
            sys_args: list[str],
            expected_output: list[list[str]]
    ) -> None:
        LoggingConfig().logger.debug(expected_output)
        monkeypatch.setattr(sys, "argv", sys_args)
        app()
        output = capsys.readouterr().out
        for row in expected_output:
            for cell in row:
                assert cell in output
        assert "position" in output
        assert "performance" in output
