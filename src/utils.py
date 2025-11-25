"""
The module provides various utilities (mostly for test purposes)
"""

import shutil
from pathlib import Path

import pytest

import config

type TestCopy = Path | str


class BaseFileUtility:
    def __init__(self, file: Path) -> None:
        self.file = file


class FileCopier(BaseFileUtility):
    source_dir = config.FILES_DIR
    output_dir = config.TEST_DATA_DIR
    prefix = "copy_"

    def create_test_file(self) -> TestCopy:
        """
        Creates copy of a given file for test purposes to ensure that no
        original data was damaged during the tests
        """
        test_file = shutil.copy(
            self.file,
            self._construct_path_of_copy_file()
        )
        return test_file

    def _construct_path_of_copy_file(self) -> Path:
        path = self.output_dir.joinpath(self._construct_copy_file_name())
        return path

    def _construct_copy_file_name(self) -> str:
        test_file_name = "".join(self._construct_parts_of_copy_file_name())
        return test_file_name

    def _construct_parts_of_copy_file_name(self) -> list[str]:
        test_file_name_parts = [
            self.prefix,
            self.file.stem,
            self.file.suffix
        ]
        return test_file_name_parts


def get_all_files() -> list[str]:
    files = [file.name for file in config.FILES_DIR.iterdir() if file.is_file()]
    return files


@pytest.mark.parametrize("original_file", get_all_files(), indirect=True)
@pytest.mark.usefixtures("original_file")
class BaseTest:
    pass
