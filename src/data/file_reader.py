import csv
from pathlib import Path
from typing import override

from utils import BaseFileUtility
from service.analyzer import EfficiencyAnalyzer

type ReportData = dict[str, EfficiencyAnalyzer]


class CSVReader(BaseFileUtility):
    @override
    def __init__(self, file: Path) -> None:
        super().__init__(file)
        self.constrctor = ReportDataConstructor

    def get_data(self) -> ReportData:
        data = self.read_file()
        return data

    def read_file(self) -> ReportData:
        with open(self.file) as csv_file:
            dict_reader = csv.DictReader(csv_file)
            report_content = self.constrctor(dict_reader).exec()
            return report_content


class ReportDataConstructor:
    def __init__(self, dict_reader: csv.DictReader) -> None:
        self.dict_reader = dict_reader
        self.content = {}

    def exec(self) -> ReportData:
        pass
