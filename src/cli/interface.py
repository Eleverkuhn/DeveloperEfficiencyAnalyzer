import argparse
from pathlib import Path

from prettytable import PrettyTable

from logger.setup import LoggingConfig
import config
import exc
from service.report import ReportContent, ReportService

type ValidatedInput = dict[str, list[str] | str]


class Interface:
    @classmethod
    def create_report(cls) -> PrettyTable:
        try:
            validated_input = InputHandler().exec()
        except ValueError as err:
            output = str(err)
        else:
            report = ReportService(**validated_input).exec()
            output = OutputHandler(report).print_report()
        return output


class InputHandler:
    def __init__(self) -> None:
        self.parser_config = ParserConfig()

    def exec(self) -> ValidatedInput:
        args = self.parser_config.parser.parse_args()
        validated_input = self.get_validated_input(args)
        return validated_input

    def get_validated_input(self, args) -> ValidatedInput:
        validated_input = {
            "files": FilesInputHandler(args.files).parse(),
            "report_title": ReportInputHandler(args.report).parse()
        }
        return validated_input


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
        help_msg = "Supported report types: 'performance'"
        self.parser.add_argument(arg, required=True, type=str, help=help_msg)


class FilesInputHandler:
    def __init__(self, input: str) -> None:
        self.input = input.split()

    def parse(self) -> list[Path]:
        try:
            files = FilesInputValidator(self.input).validate()
        except exc.EmptyInput as err:
            raise ValueError(err)
        except exc.IncorrectFileExtension as err:
            raise ValueError(err)
        except exc.FileDoesNotExist as err:
            raise ValueError(err)
        else:
            return files


class FilesInputValidator:
    def __init__(self, files: list[str]) -> None:
        self.files = files
        print(self.files)

    @property
    def check_is_empty(self) -> bool:
        if not self.files:
            return True
        return False

    def validate(self) -> list[Path]:
        if self.check_is_empty:
            raise exc.EmptyInput()
        validated_files = self._validate_file_names()
        return validated_files

    def _validate_file_names(self) -> list[Path]:
        validated_file_pathes = [
            FileNameValidator(file).validate() for file in self.files
        ]
        return validated_file_pathes


class FileNameValidator:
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
    def check_is_empty(self) -> bool:
        return not self.file_name.strip()

    @property
    def check_extension_matches(self) -> bool:
        return self.file.suffix == self.expected_extension

    @property
    def check_file_exists(self) -> bool:
        return self.file.exists()

    def validate(self) -> Path:
        if self.check_is_empty:
            raise exc.EmptyInput()
        if not self.check_extension_matches:
            raise exc.IncorrectFileExtension()
        if not self.check_file_exists:
            raise exc.FileDoesNotExist(self.file_name)
        return self.file


class ReportInputHandler:
    def __init__(self, input: str) -> None:
        self.input = input

    def parse(self) -> str:
        try:
            report_title = ReportInputValidator(self.input).validate()
        except exc.ReportTypeNotSupported as err:
            raise ValueError(err)
        else:
            return report_title


class ReportInputValidator:
    expected_input = config.SUPPORTED_REPORT_TYPES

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
