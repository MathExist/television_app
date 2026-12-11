from logic import *
from PyQt6.QtWidgets import QApplication

def main() -> None:
    """
    Create the application and display the television window.
    """
    application = QApplication([])
    window = Logic()
    window.show()
    application.exec()

if __name__ == '__main__':
    main()