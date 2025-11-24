"""
The module provides various utilities (mostly for test purposes)
"""

import shutil

from pathlib import Path

import config

type TestCopy = Path | str


class FileCopier:
    def __init__(self, original_file: Path) -> None:
        self.original_file = original_file
        self.dir = config.FILES_DIR
        self.prefix = "copy_"

    def create_test_file(self) -> TestCopy:
        """
        Creates copy of a given file for test purposes to ensure that no
        original data was damaged during the tests
        """
        test_file = shutil.copy(
            self.original_file,
            self._construct_path_of_copy_file()
        )
        return test_file

    def _construct_path_of_copy_file(self) -> Path:
        path = self.dir.joinpath(self._construct_copy_file_name())
        return path

    def _construct_copy_file_name(self) -> str:
        test_file_name = "".join(self._construct_parts_of_copy_file_name())
        return test_file_name

    def _construct_parts_of_copy_file_name(self) -> list[str]:
        test_file_name_parts = [
            self.prefix,
            self.original_file.stem,
            self.original_file.suffix
        ]
        return test_file_name_parts


def get_all_files() -> list[str]:
    files = [file.name for file in config.FILES_DIR.iterdir() if file.is_file()]
    return files
