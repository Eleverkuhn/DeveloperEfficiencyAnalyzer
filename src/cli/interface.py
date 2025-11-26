import argparse
from pathlib import Path

from prettytable import PrettyTable

from logger.setup import LoggingConfig
import config
import exc
from service.report import ReportContent, ReportService


class Interface:
    @classmethod
    def create_report(cls) -> PrettyTable:
        files = InputHandler().exec()
        report = ReportService(files).exec()
        output = OutputHandler(report).print_report()
        return output


class InputHandler:
    def __init__(self) -> None:
        self.parser_config = ParserConfig()

    def exec(self) -> list[Path]:
        args = self.parser_config.parser.parse_args()
        files = self.parse_files_input(args.files)
        self.parse_report_input(args.report)
        return files

    def parse_files_input(self, files_input: str) -> list[Path]:
        file_names = files_input.split()
        files = self.validate_files_input(file_names)
        return files

    def validate_files_input(self, file_names: list[str]) -> list[Path]:
        validated_file_pathes = [
            FilesInputValidator(file_name).validate()
            for file_name
            in file_names
        ]
        return validated_file_pathes

    def parse_report_input(self, report_input: str) -> str:
        report_title = ReportInputValidator(report_input).validate()
        return report_title


class ParserConfig:
    def __init__(self) -> None:
        self.parser = argparse.ArgumentParser(
            prog=config.PROGRAMM_NAME,
            description=config.PROGRAMM_DESCRIPTION
        )
        self._add_arguments()

    def _add_arguments(self) -> None:
        self._add_files_flag()
        self._add_report_flag()

    def _add_files_flag(self) -> None:
        arg = "--files"
        help_msg = """
            Path to a file. For multiple files provide a file name with a
            single whitespace
        """
        self.parser.add_argument(arg, required=True, type=str, help=help_msg)

    def _add_report_flag(self) -> None:
        arg = "--report"
        help_msg = "Report title"
        self.parser.add_argument(arg, required=True, type=str, help=help_msg)


class FilesInputValidator:
    expected_extension = ".csv"

    def __init__(self, file_name: str) -> None:
        self.file_name = file_name

    @property
    def current_dir(self) -> Path:
        current_dir = Path.cwd()
        return current_dir

    @property
    def file(self) -> Path:
        file = self.current_dir.joinpath(self.file_name)
        return file

    @property
    def check_extension_matches(self) -> bool:
        statement = self.file.suffix == self.expected_extension
        LoggingConfig().logger.debug(statement)
        return statement

    @property
    def check_file_exists(self) -> bool:
        return self.file.exists()

    def validate(self) -> Path:
        if not self.check_extension_matches:
            raise exc.IncorrectFileExtension()
        if not self.check_file_exists:
            raise exc.FileDoesNotExist()
        return self.file


class ReportInputValidator:
    expected_input = ["performance"]

    def __init__(self, report_title: str) -> None:
        self.report_title = report_title.lower()

    @property
    def report_type_is_supported(self) -> bool:
        return self.report_title in self.expected_input

    def validate(self) -> str:
        if not self.report_type_is_supported:
            raise exc.ReportTypeNotSupported()
        return self.report_title


class OutputHandler:
    def __init__(self, report_content: ReportContent) -> None:
        self.report_content = report_content

    def print_report(self) -> PrettyTable:
        table = PrettyTable()
        table.field_names = ["", "position", "performance"]
        table.add_rows(self.construct_output())
        return table

    def construct_output(self) -> None:
        output = [
            [number, position, f"{performance_score:.2f}"]
            for number, (position, performance_score)
            in enumerate(self.report_content.items(), start=1)
        ]
        LoggingConfig().logger.debug(output)
        return output
