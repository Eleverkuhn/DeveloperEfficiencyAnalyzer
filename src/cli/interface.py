import argparse
from pathlib import Path

from prettytable import PrettyTable

from logger.setup import LoggingConfig
import config
import exc
from service.report import Report, ReportService


class Interface:
    @classmethod
    def create_report(cls) -> PrettyTable:
        files, report_title = InputHandler().exec()
        report = ReportService(files, report_title).exec()
        output = OutputHandler(report).print_report()
        return output


class InputHandler:
    def __init__(self) -> None:
        self.parser_config = ParserConfig()

    def exec(self) -> tuple[list[Path], str]:
        args = self.parser_config.parser.parse_args()
        files = self.parse_files_input(args.files)
        return files, args.report

    def parse_files_input(self, files_input: str) -> list[Path]:
        file_names = files_input.split()
        files = self.validate_input(file_names)
        return files

    def validate_input(self, file_names: list[str]) -> list[Path]:
        validated_file_pathes = [
            FilesInputValidator(file_name).validate()
            for file_name
            in file_names
        ]
        return validated_file_pathes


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


class OutputHandler:
    def __init__(self, report: Report) -> None:
        self.report = report

    def print_report(self) -> PrettyTable:
        table = PrettyTable()
        table.field_names = ["", "position", "performance"]
        table.add_rows(self.construct_output())
        return table

    def construct_output(self) -> None:
        output = [
            [number, position, f"{performance_score:.2f}"]
            for number, (position, performance_score)
            in enumerate(self.report.content.items(), start=1)
        ]
        LoggingConfig().logger.debug(output)
        return output
