import csv
from decimal import Decimal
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
        self.service = EfficiencyAnalyzer
        self.content = {}

    def exec(self) -> ReportData:
        self.seed_content()
        return self.content

    def seed_content(self) -> None:
        for row in self.dict_reader:
            ReportDataSeeder(self, row).exec()


class ReportDataSeeder:
    def __init__(
            self, constructor: ReportDataConstructor, file_row: dict[str, str]
    ) -> None:
        self.constructor = constructor
        self.file_row = file_row

    def exec(self) -> None:
        entry = self.constructor.content.get(self.file_row["position"])
        self.check_entry_exists(entry)

    def check_entry_exists(self, entry: EfficiencyAnalyzer | None) -> None:
        if entry:
            self.update_entry()
        else:
            self.add_entry()

    def update_entry(self) -> None:
        performance_score = self.convert_to_decimal(self.file_row["performance"])
        entry_value = self.constructor.content[self.file_row["position"]]
        entry_value.update(performance_score)

    def add_entry(self) -> None:
        performance_score = self.convert_to_decimal(self.file_row["performance"])
        self.constructor.content[self.file_row["position"]] = EfficiencyAnalyzer(
            performance_score
        )

    def convert_to_decimal(self, performance_score: str) -> Decimal:
        return Decimal(performance_score)
