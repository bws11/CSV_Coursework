import sys
from PySide6.QtWidgets import (
    QMainWindow,
    QApplication,
)
        

class MainWindow(QMainWindow):
    """The main window that is displayed when running the program"""
    def __init__(self):
        super().__init__() # Extends rather than overwrite init
                
        self.setup_window()
        self.build_ui()
        self.connect_signals()
    
    
    def setup_window(self) -> None:
        """Set up the windows information without any of the content of the window"""
        self.setWindowTitle("Delivery Analysis Tool")
        self.resize(1240, 700)
    
    
    def build_ui(self) -> None: ...
        
    
    def connect_signals(self) -> None: ...




if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec())
    