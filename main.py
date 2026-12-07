from PyQt6.QtWidgets import QApplication
from logic import Logic


def main() -> None:
    #makes application show windows
    application = QApplication([])

    #starts teh controller and windows
    window = Logic()
    window.show()
    window.tv_window.show()

    application.exec()


if __name__ == '__main__':
    main()
    