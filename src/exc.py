from typing import override


class CustomValueError(ValueError):
    default_message: str

    @override
    def __init__(self, message: str | None = None) -> None:
        super().__init__(message or self.default_message)


class IncorrectFileExtension(CustomValueError):
    default_message = "Provide a file with .csv extension"


class FileDoesNotExist(CustomValueError):  # TODO: Error message should contain file name
    default_message = "Provided file does not exist"


class ReportTypeNotSupported(CustomValueError):
    default_message = """
        Report type is not supported. Use 'main.py -h' to show valid input
    """
