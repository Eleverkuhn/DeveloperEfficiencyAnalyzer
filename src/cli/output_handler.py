from prettytable import PrettyTable

from logger.setup import LoggingConfig
from service.report import Report


class Output:
    def __init__(self, report: Report) -> None:
        self.report = report

    def print_report(self) -> str:
        table = PrettyTable()
        table.field_names = ["", "position", "performance"]
        table.add_rows(self.construct_output())
        return table

    def construct_output(self) -> None:
        output = [
            [number, position, f"{performance_score:.2f}"]
            for number, (position, performance_score)
            in enumerate(self.report.content.items(), start=1)
        ]
        LoggingConfig().logger.debug(output)
        return output
