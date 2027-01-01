from app.ui.graph_widget import GraphWidget
from app.data_handling.calculations import Calculations
from app.data_handling.data_loader import DataLoader
from pathlib import Path
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QPushButton,
    QLabel,
    QSplitter,
    QTabWidget,
    QComboBox,
    QLineEdit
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
                background-color: #191919;
            }}
            
            QPushButton {{
                background-color: #201f21;
                color: #f3f6fc;
                padding: 8px 12px;
            }}
            
            QPushButton:hover {{
                background-color: #161616;
            }}
            
            QLabel#section-title {{
                background-color: #000000;
                border-radius: 3px;
                padding: 3px;
                margin: 0;
            }}
            """
        )
        
        self.content_layout: QVBoxLayout = QVBoxLayout(self)
        self.section_title = QLabel(title)
        self.section_title.setObjectName("section-title")
        font = self.section_title.font()
        font.setBold(True)
        
        self.section_title.setFont(font) 
        self.content_layout.addWidget(self.section_title)
        

class MainWindow(QMainWindow):
    """The main window that is displayed when running the program"""
    def __init__(self):
        super().__init__() # Extends rather than overwrite init
        
        # Open the data
        csv_path: Path = Path(__file__).resolve().parents[2] / "data" / "deliveries.csv"
        self.data_loader = DataLoader(csv_path)
        self.calculations = Calculations(self.data_loader.get_all_data())
        
        self.setup_window()
        self.build_ui()
        self.connect_signals()
    
    
    def setup_window(self):
        """Set up the window information"""
        self.setWindowTitle("Delivery Analysis Tool")
        self.resize(1240, 700)
        self.setMinimumSize(930, 475)
    
    
    def build_ui(self): 
        """Adds the elements to the window"""
        self.tabs = QTabWidget()
        
        # Statistics Tab
        self.statistics_section = Section("Statistics Page")
        
        self.on_time_delivery_rate = QLabel(f"On time delivery rate: {round(self.calculations.get_on_time_delivery_rate() * 100, 2)}%")
        self.get_success_rate = QLabel(f"Delivery Success Rate: {round(self.calculations.get_success_rate() * 100, 2)}%")
        self.average_delivery_cost = QLabel(f"Average delivery cost: £{self.calculations.get_average_delivery_cost()}")
        self.average_delivery_time = QLabel(f"Average delivery time: {self.calculations.get_average_delivery_time()} minutes")
        self.min_delivery_time = QLabel(f"Shortest Delivery Time: {self.calculations.get_min_delivery_time()} minutes")
        self.max_delivery_time = QLabel(f"Longest Delivert Time: {self.calculations.get_max_delivery_time()} minutes")
        self.total_deliveries = QLabel(f"Total number of deliveries: {self.calculations.get_total_delivieries()}")
        self.average_delivery_distance = QLabel(f"Average Delivery Distance: {self.calculations.average_delivery_distance()}km")
        
        
        self.statistics_section.content_layout.addWidget(self.on_time_delivery_rate)
        self.statistics_section.content_layout.addWidget(self.get_success_rate)
        self.statistics_section.content_layout.addWidget(self.average_delivery_cost)
        self.statistics_section.content_layout.addWidget(self.average_delivery_time)
        self.statistics_section.content_layout.addWidget(self.min_delivery_time)
        self.statistics_section.content_layout.addWidget(self.max_delivery_time)
        self.statistics_section.content_layout.addWidget(self.total_deliveries)
        self.statistics_section.content_layout.addWidget(self.average_delivery_distance)
        
        self.statistics_section.content_layout.addStretch()

        # Graph Tab
        self.graph_splitter = QSplitter(Qt.Orientation.Horizontal)
        
        
        # Graph Tab -> Graph Options
        self.graph_options = Section("Graph Options")
        
        self.graph_combobox = QComboBox()
        self.graph_combobox.addItems(["Data Options", "Delivery Status Count"])
        
        self.graph_x_axis_title = QLineEdit(placeholderText = "X-axis Title")
        self.graph_y_axis_title = QLineEdit(placeholderText = "Y-axis Title")
        self.graph_title = QLineEdit(placeholderText = "Graph Title")
        
        self.clear_settings_button = QPushButton("Clear Settings")
        self.graph_apply_button = QPushButton("Apply")

        self.graph_options.content_layout.addWidget(self.graph_combobox)
        self.graph_options.content_layout.addWidget(self.graph_x_axis_title)
        self.graph_options.content_layout.addWidget(self.graph_y_axis_title)
        self.graph_options.content_layout.addWidget(self.graph_title)
        self.graph_options.content_layout.addStretch() # Push apply button to the bottom
        self.graph_options.content_layout.addWidget(self.clear_settings_button)
        self.graph_options.content_layout.addWidget(self.graph_apply_button)
        
        
        # Graph Tab -> Graph View
        self.graph_view = Section("Graph Viewer")
        
        self.graph_view.content_layout.addStretch()
        
        self.graph_view_graph = GraphWidget("Example Name")        
        self.graph_view.content_layout.addWidget(
            self.graph_view_graph, 
            alignment = Qt.AlignmentFlag.AlignCenter # align center so the ratio isnt distorted
        )
        self.graph_view.content_layout.addStretch() # Add stretch twice so it's centered
        
        self.graph_splitter.addWidget(self.graph_options)
        self.graph_splitter.addWidget(self.graph_view)
        
        self.graph_splitter.setSizes([300, 700])
        
        
        # Table Tab
        self.data_table = Section("Data Set")
        self.data_table.content_layout.addStretch()
        
        
        
        # Put everything together
        self.tabs.addTab(self.statistics_section, "Stats")
        self.tabs.addTab(self.graph_splitter, "Graphs")
        self.tabs.addTab(self.data_table, "Data Set")
        self.setCentralWidget(self.tabs)
    
    
    def connect_signals(self): 
        """Connects buttons to their methods so they actually function"""
        self.graph_combobox.currentTextChanged.connect(self.update_axis_from_combobox)
        self.graph_apply_button.clicked.connect(self.update_graph)
        self.clear_settings_button.clicked.connect(self.clear_settings)


    def clear_settings(self):
        """Resets the settings fields"""
        self.graph_combobox.setCurrentIndex(0)
        self.graph_x_axis_title.setText('')
        self.graph_y_axis_title.setText('')
        self.graph_title.setText('')


    def update_axis_from_combobox(self, text: str):
        """When a new combobox option is selected update the x and y axis line edits"""
        if text == "Data Options":
            return
        
        update_dict: dict[str, list[str, str]] = {
            "Delivery Status Count": ["Delivery Status", "Count"]
        }
        
        # dict[combo_text][x_or_y_axis]
        self.graph_x_axis_title.setText(update_dict[text][0])
        self.graph_y_axis_title.setText(update_dict[text][1])
        self.graph_title.setText(text)
        

    def update_graph(self):
        # get_delivery_status_count
        """Updates the graph according to the inputs"""
        
        graph_title: str | None = self.graph_title.text() if self.graph_title.text() != '' else None
        x_axis_title: str | None = self.graph_x_axis_title.text() if self.graph_x_axis_title.text() != '' else None
        y_axis_title: str| None = self.graph_y_axis_title.text() if self.graph_y_axis_title.text() != '' else None
        data_type: str | None = self.graph_combobox.currentText() if self.graph_combobox.currentText() != 'Data Options' else None
        
        x_tick_labels = None
        y_values = None
        x_values = None
        
        x_axis_ticks: dict[str, dict[int, str]] = {
            "Delivery Status Count": {
                1: "Delivered", 
                2: "Late",
                3: "Cancelled",
                4: "Failed"
            }
        }
        
        if data_type == "Delivery Status Count":
            data = self.calculations.get_delivery_status_count()
            x_values = list(x_axis_ticks[data_type].keys()) if data_type in x_axis_ticks.keys() else None
            y_values = list(data.values())
            x_tick_labels = x_axis_ticks[data_type] if data_type in x_axis_ticks.keys() else None
        
        
        self.graph_view_graph.update_graph(
            graph_name = graph_title,
            x_title = x_axis_title,
            y_title = y_axis_title,
            x_tick_labels = x_tick_labels,
            y_values = y_values,
            x_values = x_values
        )