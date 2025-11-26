from cli.interface import Interface


def app() -> None:
    report = Interface.create_report()
    print(report)


if __name__ == "__main__":
    app()
