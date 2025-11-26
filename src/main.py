from prettytable import PrettyTable

from cli.interface import Interface


def main() -> None:
    report = Interface.create_report()
    print(report)


if __name__ == "__main__":
    main()
