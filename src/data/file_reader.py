import csv
from decimal import Decimal

from utils import BaseFileUtility
from service.analyzer import PerformanceCalculator, ReportData


class CSVReader(BaseFileUtility):
    def read_file(self) -> list[dict]:
        with open(self.file) as csv_file:
            dict_reader = csv.DictReader(csv_file)
            return list(dict_reader)


class ReportDataConstructor:
    def __init__(
            self,
            dict_reader: csv.DictReader,
            report_data: ReportData
    ) -> None:
        self.dict_reader = dict_reader
        self.service = PerformanceCalculator
        self.report_data = report_data

    def exec(self) -> ReportData:
        self.seed_content()
        return self.report_data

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
        entry = self.constructor.report_data.get(self.file_row["position"])
        self.check_entry_exists(entry)

    def check_entry_exists(self, entry: PerformanceCalculator | None) -> None:
        if entry:
            self.update_entry()
        else:
            self.add_entry()

    def update_entry(self) -> None:
        performance_score = self.convert_to_decimal(self.file_row["performance"])
        entry_value = self.constructor.report_data[self.file_row["position"]]
        entry_value.update(performance_score)

    def add_entry(self) -> None:
        performance_score = self.convert_to_decimal(self.file_row["performance"])
        self.constructor.report_data[self.file_row["position"]] = PerformanceCalculator(
            performance_score
        )

    def convert_to_decimal(self, performance_score: str) -> Decimal:
        return Decimal(performance_score)
