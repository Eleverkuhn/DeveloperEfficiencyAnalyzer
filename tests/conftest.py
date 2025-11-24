import os
from pathlib import Path

import pytest

import config
from utils import FileCopier, TestCopy


@pytest.fixture
def file_dir() -> Path:
    file_dir = config.FILES_DIR
    return file_dir


@pytest.fixture
def original_file(file_dir: Path, request: pytest.FixtureRequest) -> Path:
    file = file_dir.joinpath(request.param)
    return file


@pytest.fixture
def test_file(original_file: Path) -> TestCopy:
    test_file = FileCopier(original_file).create_test_file()
    yield test_file
    os.remove(test_file)
