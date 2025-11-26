import sys
from pathlib import Path

import pytest

from logger.setup import LoggingConfig
import exc
from cli.interface import (
    Interface,
    FilesInputHandler,
    FilesInputValidator,
    FileNameValidator,
    ReportInputHandler,
    ReportInputValidator,
    OutputHandler
)
from service.report import ReportContent

raises_incorrect_file_extension = ["invalid.cs", "invalid.csvv"]
raises_file_does_not_exist = ["unexisting.csv", "employes1.csv"]
valid_report_input = ["PerfOrMance", "Performance", "performance"]
raises_value_error = ["unexisting.csv another.csv incorrect.cs"]
empty_input = ["", " "]
files_input_handler_test_data = [
    "unexisting.csv another.csv incorrect.cs",
    "              ",
    "unexisting.csv"
]


@pytest.fixture
def invalid_report_input() -> str:
    return "invalid"


@pytest.fixture
def user_input(request: pytest.FixtureRequest) -> list[str]:
    return request.param


@pytest.fixture
def exception(request: pytest.FixtureRequest) -> ValueError:
    return request.param


@pytest.fixture
def mock_sys_args(user_input: str) -> list[str]:
    sys_args = [
        "mockprogramm",
        "--files",
        user_input,
        "--report",
        "mock_report_title"
    ]
    return sys_args


@pytest.fixture
def test_file_with_parent_dir(test_file: Path) -> str:
    file = str(test_file.parent / test_file.name)
    return file


@pytest.fixture
def mock_sys_args_report(
        invalid_report_input: str, test_file_with_parent_dir: str
) -> list[str]:
    sys_args = [
        "mockprogramm",
        "--files",
        test_file_with_parent_dir,
        "--report",
        invalid_report_input,
    ]
    return sys_args


class TestInterface:
    @pytest.mark.parametrize("user_input", empty_input, indirect=True)
    def test_output_contains_empty_input_err_msg(
            self,
            monkeypatch,
            mock_sys_args: list[str],
    ) -> None:
        err = self._get_output_with_error_message(monkeypatch, mock_sys_args)
        assert err == exc.EmptyInput.default_message

    @pytest.mark.parametrize(
        "user_input", raises_incorrect_file_extension, indirect=True
    )
    def test_output_contains_incorrect_file_extension_err_msg(
            self, monkeypatch, mock_sys_args: list[str]
    ) -> None:
        err = self._get_output_with_error_message(monkeypatch, mock_sys_args)
        assert err == exc.IncorrectFileExtension.default_message

    @pytest.mark.parametrize(
        "user_input", raises_file_does_not_exist, indirect=True
    )
    def test_output_contains_file_does_not_exist_err_msg(
            self, monkeypatch, mock_sys_args: list[str], user_input: str
    ) -> None:
        err = self._get_output_with_error_message(monkeypatch, mock_sys_args)
        assert err == str(exc.FileDoesNotExist(user_input))

    @pytest.mark.parametrize("original_file", ["employees1.csv"], indirect=True)
    def test_output_contains_report_type_not_supported_err_msg(
            self, monkeypatch, mock_sys_args_report: list[str]
    ) -> None:
        err = self._get_output_with_error_message(
            monkeypatch, mock_sys_args_report
        )
        assert err == exc.ReportTypeNotSupported.default_message

    def _get_output_with_error_message(
            self, monkeypatch, sys_args: list[str]
    ) -> ValueError:
        monkeypatch.setattr(sys, "argv", sys_args)
        err = Interface.create_report()
        return err


class TestFilesInputHandler:
    @pytest.mark.parametrize(
        "user_input", files_input_handler_test_data, indirect=True
    )
    def test_raises_value_error_for_invalid_input(
            self, user_input: str
    ) -> None:
        with pytest.raises(ValueError):
            FilesInputHandler(user_input).parse()


class TestFilesInputValidator:
    def test_validate_raises_empty_input_for_empty_input(self) -> None:
        with pytest.raises(exc.EmptyInput):
            FilesInputValidator(empty_input).validate()


class TestFileNameValidator:
    def test_validate_raises_empty_input_error_for_empty_string(self) -> None:
        empty_input = files_input_handler_test_data[1]
        with pytest.raises(exc.EmptyInput):
            FileNameValidator(empty_input).validate()

    def test_validate_raises_incorrect_file_extension(
            self, invalid_report_input: str
    ) -> None:
        with pytest.raises(exc.IncorrectFileExtension):
            FileNameValidator(invalid_report_input).validate()

    def test_validate_raises_file_does_not_exist(self) -> None:
        unexisting_file = files_input_handler_test_data[2]
        with pytest.raises(exc.FileDoesNotExist):
            FileNameValidator(unexisting_file).validate()

    @pytest.mark.parametrize("original_file", ["employees1.csv"], indirect=True)
    def test_validation_passes_for_correct_input(
            self, test_file_with_parent_dir: str
    ) -> None:
        test_file_with_dir = test_file_with_parent_dir
        FileNameValidator(test_file_with_dir).validate()


class TestReportInputHandler:
    def test_raises_validation_error_for_unsupported_report_type(
            self, invalid_report_input: str
    ) -> None:
        with pytest.raises(ValueError):
            ReportInputHandler(invalid_report_input).parse()


class TestReportInputValidator:
    def test_validate_raises_type_not_supported_for_incorrect_input(
            self, invalid_report_input: str
    ) -> None:
        with pytest.raises(exc.ReportTypeNotSupported):
            self._validate(invalid_report_input)

    @pytest.mark.parametrize("user_input", valid_report_input, indirect=True)
    def test_validation_passes(self, user_input: str) -> None:
        report_title = self._validate(user_input)
        assert report_title == "performance"

    def _validate(self, user_input: str) -> str:
        report_title = ReportInputValidator(user_input).validate()
        return report_title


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
