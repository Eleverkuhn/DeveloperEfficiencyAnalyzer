from pathlib import Path

# Project metadata
PROGRAMM_NAME = "Developer Efficiency Analyzer"
PROGRAMM_DESCRIPTION = """
A python script. Read a given CSV file and creates a report on performance
across all positions
"""

# Directories
BASE_DIR = Path(__file__).parent
FILES_DIR = BASE_DIR.joinpath("data", "csv_files")
TEST_DATA_DIR = Path("tests")

SUPPORTED_REPORT_TYPES = ["performance"]
