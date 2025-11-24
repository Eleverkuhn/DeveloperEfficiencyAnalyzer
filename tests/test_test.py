import pytest

from logger.setup import LoggingConfig
from utils import TestCopy, get_all_files


@pytest.mark.parametrize("original_file", get_all_files(), indirect=True)
@pytest.mark.usefixtures("original_file")
def test_file_exists(test_file: TestCopy) -> None:
    assert test_file.exists()
