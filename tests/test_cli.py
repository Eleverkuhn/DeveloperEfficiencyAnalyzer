import sys
import os

import pytest

from logger.setup import LoggingConfig
import exc
from cli.interface import InputHandler, FilesInputValidator, OutputHandler
from service.report import ReportContent


@pytest.fixture
def mock_file_name(request: pytest.FixtureRequest) -> str:
    file_names = [
        "unexisting",
        "multiple files",
        "unmatched.py",
        "matched.csv",
        "correct.csv input.csv"
    ]
    mock_file_name = file_names[request.param]
    return mock_file_name


@pytest.fixture
def mock_sys_args(mock_file_name: str) -> list[str]:
    sys_args = [
        "mockprogramm", "--files", mock_file_name, "--report", "report"
    ]
    return sys_args


@pytest.fixture
def parse_files_input_expected_result(mock_file_name: str) -> list[str]:
    expected_result = mock_file_name.split()
    return expected_result


class TestInputHandler:
    @pytest.fixture(autouse=True)
    def setup(self) -> None:
        self.input_parser = InputHandler()

    @pytest.mark.parametrize("mock_file_name", [4], indirect=True)
    def test_parse_files_output_matches_expected_result(
            self,
            monkeypatch,
            mock_sys_args: list[str],
            parse_files_input_expected_result: list[str],
            mock_file_name: str
    ) -> None:
        for file in parse_files_input_expected_result:
            open(file, "a").close()
        monkeypatch.setattr(sys, "argv", mock_sys_args)

        files = self.input_parser.parse_files_input(mock_file_name)

        assertion_data = zip(files, parse_files_input_expected_result)
        for file, expected_file_name in assertion_data:
            assert file.name == expected_file_name

        for file in parse_files_input_expected_result:
            os.remove(file)


class TestFilesInputValidator:
    @pytest.mark.parametrize("mock_file_name", [0], indirect=True)
    def test_validate_raises_incorrect_file_extension(
            self, mock_file_name: str
    ) -> None:
        with pytest.raises(exc.IncorrectFileExtension):
            FilesInputValidator(mock_file_name).validate()

    @pytest.mark.parametrize("mock_file_name", [3], indirect=True)
    def test_validate_raises_file_does_not_exist(
            self, mock_file_name: str
    ) -> None:
        with pytest.raises(exc.FileDoesNotExist):
            FilesInputValidator(mock_file_name).validate()

    def test_validation_passes_for_correct_input(self) -> None:
        test_file = "test.csv"
        open(test_file, "a").close()
        FilesInputValidator(test_file).validate()
        os.remove(test_file)


class TestOutput:  # REF: remove
    def test_print_report_works_as_expected(
            self, report_exec_expected_result: ReportContent
    ) -> None:
        # report = Report(title="", content=report_exec_expected_result)
        output_handler = OutputHandler(report_exec_expected_result)
        cli_output = output_handler.print_report()
        LoggingConfig().logger.debug(type(cli_output))

        # assert "position" in cli_output
        # assert "performance" in cli_output
        # for position, performance_score in report_exec_expected_result.items():
        #     assert position in cli_output
        #     assert str(performance_score) in cli_output
