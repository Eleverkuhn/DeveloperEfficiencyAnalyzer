from decimal import Decimal
from pathlib import Path

from service.analyzer import EfficiencyAnalyzer
from data.file_reader import CSVReader, ReportDataConstructor

type ReportContent = dict[str, Decimal]


class ReportService:
    def __init__(self, report_title: str, files: list[Path]) -> None:
        self.report_title = report_title
        self.files = files

    def exec(self) -> ReportContent:
        if self.report_title == "performance":
            report = PerformanceReport(self.files).exec()
        return report


class PerformanceReport:
    def __init__(self, files: list[Path]) -> None:
        self.files = files
        self.report_data = {}

    def exec(self) -> ReportContent:
        self.consturct_data()
        report_content = EfficiencyAnalyzer(self.report_data).exec()
        return report_content

    def consturct_data(self) -> None:
        for file in self.files:
            self.get_report_data_from_a_file(file)

    def get_report_data_from_a_file(self, file: Path) -> None:
        csv_content = CSVReader(file).read_file()
        constructor = ReportDataConstructor(self.report_data, csv_content)
        self.report_data = constructor.exec()
