from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure


class GraphWidget(FigureCanvasQTAgg):
    """Matplotlib graph embedded in a PySide6 widget"""

    def __init__(
            self, 
            graph_name: str,
            x_title: str = "X", 
            y_title: str = "Y", 
            x_values: list = [1, 2, 3, 4], 
            y_values: list = [1, 3, 2, 5]
        ):
        
        self.graph_name = graph_name
        self.x_title = x_title
        self.y_title = y_title
        self.x_values = x_values
        self.y_values = y_values
        
        self.figure = Figure(facecolor = '#222222')
        
        self.axes = self.figure.add_subplot(1, 1, 1)
        self.axes.set_facecolor('#222222')
        
        self.axes.set_title(self.graph_name, color = 'white')
        self.axes.set_xlabel(self.x_title, color = 'white')
        self.axes.set_ylabel(self.y_title, color = 'white')
        
        self.axes.tick_params(colors = 'white')
        self.axes.grid(color = '#555555')
        
        self.axes.plot(self.x_values, self.y_values, color = '#55aaff')

        super().__init__(self.figure)


    def update_graph(self): ...
    def plot_data(self): ...
    def set_labels(self): ...
    def clear(self): ...