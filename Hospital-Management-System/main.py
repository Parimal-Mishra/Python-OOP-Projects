from operations_manager import OperationsManager
from utility import generating_random_data


def main() -> None:
    app = OperationsManager()
    generating_random_data(app, seed=0, verbose=False)
    app.run()


if __name__ == '__main__':
    main()
