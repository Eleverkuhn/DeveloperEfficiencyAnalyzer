from typing import override


class CustomValueError(ValueError):
    default_message: str

    @override
    def __init__(self) -> None:
        super().__init__(self.default_message)


class EmptyInput(CustomValueError):
    default_message = "The input is empty. Please, provide a file"


class IncorrectFileExtension(CustomValueError):
    default_message = "Provide a file with .csv extension"


class FileDoesNotExist(ValueError):
    @override
    def __init__(self, file_name: str) -> None:
        super().__init__(self.construct_message(file_name))

    def construct_message(self, file_name: str) -> str:
        message = f"File {file_name} does not exist"
        return message


class ReportTypeNotSupported(CustomValueError):
    default_message = (
        "Report type is not supported. Use 'main.py -h' to show valid input"
    )
