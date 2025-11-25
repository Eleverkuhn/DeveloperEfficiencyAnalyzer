from pathlib import Path

from service.analyzer import ReportData
from data.file_reader import CSVReader, ReportDataConstructor


class Report:
    def __init__(self, files: list[Path], report_title: str) -> None:
        self.files = files
        self.report_title = report_title
        self.report_data = {}

    def exec(self) -> list[ReportData]:
        for file in self.files:
            csv_content = CSVReader(file).read_file()
            constructor = ReportDataConstructor(self.report_data, csv_content)
            self.report_data = constructor.exec()
        return self.report_data
