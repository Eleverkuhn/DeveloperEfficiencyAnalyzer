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
            self, report_data: ReportData, csv_content: list[dict]
    ) -> None:
        self.report_data = report_data
        self.csv_content = csv_content

    def exec(self) -> ReportData:
        self.iterate_csv_content()
        return self.report_data

    def iterate_csv_content(self) -> None:
        for file_row in self.csv_content:
            self.populate_report_data(file_row)

    def populate_report_data(self, file_row: dict[str, str]) -> None:
        self.file_row = file_row
        entry = self.report_data.get(self.file_row["position"])
        self.check_entry_exists(entry)

    def check_entry_exists(self, entry: PerformanceCalculator | None) -> None:
        if entry:
            self.update_entry()
        else:
            self.add_entry()

    def update_entry(self) -> None:
        performance_score = self.convert_to_decimal(self.file_row["performance"])
        entry_value = self.report_data[self.file_row["position"]]
        entry_value.update(performance_score)

    def add_entry(self) -> None:
        performance_score = self.convert_to_decimal(self.file_row["performance"])
        self.report_data[self.file_row["position"]] = PerformanceCalculator(
            performance_score
        )

    def convert_to_decimal(self, performance_score: str) -> Decimal:
        return Decimal(performance_score)
