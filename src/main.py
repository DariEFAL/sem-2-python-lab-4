from src.cli import CliTask


def main():
    """
    Является точкой входа в приложение
    :return: Данная функция ничего не возвращает
    """
    shell = CliTask()
    shell.start()


if __name__ == "__main__":
    main()