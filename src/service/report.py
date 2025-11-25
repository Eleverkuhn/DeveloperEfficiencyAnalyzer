from pathlib import Path

from logger.setup import LoggingConfig
from service.analyzer import ReportData, EfficiencyAnalyzer
from data.file_reader import CSVReader, ReportDataConstructor


class Report:
    def __init__(self, files: list[Path], report_title: str) -> None:
        self.files = files
        self.report_title = report_title
        self.reader = CSVReader
        self.efficiency_analyzer = EfficiencyAnalyzer
        self.report_data = {}

    def exec(self) -> list[ReportData]:
        for file in self.files:
            dict_reader = self.reader(file).read_file()
            self.report_data = ReportDataConstructor(
                dict_reader, self.report_data
            ).exec()
        LoggingConfig().logger.debug(self.report_data)
        return self.report_data
