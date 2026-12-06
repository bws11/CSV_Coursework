import sys
from app.graph_widget import GraphWidget
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QMainWindow,
    QApplication,
    QWidget,
    QVBoxLayout,
    QPushButton,
    QLabel,
    QSplitter
)

class Section(QWidget):
    def __init__(self, title: str):
        super().__init__()
        
        self.content_layout: QVBoxLayout = QVBoxLayout(self)
        self.content_layout.addWidget(QLabel(title))
        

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
    
    
    def build_ui(self) -> None: 
        self.splitter = QSplitter(Qt.Orientation.Horizontal)
        
        self.graph_section: Section = Section("Example graph")
        
        self.graph = GraphWidget("Test graph")
        
        self.graph_section.content_layout.addWidget(self.graph)
        
        
        self.splitter.addWidget(self.graph_section)
        self.setCentralWidget(self.splitter)
    
    
    def connect_signals(self) -> None: ...

