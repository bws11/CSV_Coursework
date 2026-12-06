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
    def __init__(self, title: str, colour: str = '#111111'):
        super().__init__()
        
        self.setStyleSheet(
            f"""
            QWidget {{
                background-color: {colour};
                border: none;
                padding: 3px;
                border-radius: 5px;
            }}
            
            QLabel {{
                background-color: #0b0e14;
            }}
            
            QPushButton {{
                background-color: #293246;
                color: #f3f6fc;
                padding: 8px 12px;
            }}
            
            QPushButton:hover {{
                background-color: #394965;
            }}
            """
        )
        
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
        """Set up the window information"""
        self.setWindowTitle("Delivery Analysis Tool")
        self.resize(1240, 700)
        self.setMinimumSize(930, 475)
    
    
    def build_ui(self) -> None: 
        """Adds the elements to the window"""
        # Top Section
        self.splitter_top = QSplitter(Qt.Orientation.Horizontal)
        
        self.graph_section_one: Section = Section("Example graph 1")
        self.graph_section_two: Section = Section("Example graph 2")
        self.graph_section_three: Section = Section("Example graph 3")
        
        self.splitter_top.addWidget(self.graph_section_one)
        self.splitter_top.addWidget(self.graph_section_two)
        self.splitter_top.addWidget(self.graph_section_three)
        
        self.graph_section_one.content_layout.addStretch()
        self.graph_section_two.content_layout.addStretch()
        self.graph_section_three.content_layout.addStretch()
        
        self.splitter_top.setSizes([100, 100, 100]) # how much space each section takes up (as a ratio)
        
        # Bottom Section
        self.splitter_bottom = QSplitter(Qt.Orientation.Horizontal)
        
        self.graph_section_four: Section = Section("Example graph 4")
        self.graph_section_five: Section = Section("Example graph 5")
        self.graph_section_six: Section = Section("Example graph 6")
        
        self.splitter_bottom.addWidget(self.graph_section_four)
        self.splitter_bottom.addWidget(self.graph_section_five)
        self.splitter_bottom.addWidget(self.graph_section_six)
        
        self.graph_section_four.content_layout.addStretch()
        self.graph_section_five.content_layout.addStretch()
        self.graph_section_six.content_layout.addStretch()
        
        self.splitter_bottom.setSizes([100, 100, 100])
        
        
        # Using another splitter to format the other splitters
        self.general_splitter = QSplitter(Qt.Orientation.Vertical)
        
        self.general_splitter.addWidget(self.splitter_top)
        self.general_splitter.addWidget(self.splitter_bottom)
        self.general_splitter.setSizes([50, 50])
        
        self.setCentralWidget(self.general_splitter)
    
    
    def connect_signals(self) -> None: 
        """Connects buttons to their methods so they actually function"""
