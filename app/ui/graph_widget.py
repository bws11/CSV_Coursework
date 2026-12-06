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
        
        super().__init__(self.figure)
        
        self.update_graph()


    def update_graph(
            self, 
            graph_name: str | None = None,
            x_title: str | None = None, 
            y_title: str | None = None, 
            x_values: list | None = None, 
            y_values: list | None = None
        ) -> None:
        """Updates the graph according to parameters"""
        
        # Check if anything actually changed
        if graph_name is not None:
            self.graph_name = graph_name
        if x_title is not None:
            self.x_title = x_title
        if y_title is not None:
            self.y_title = y_title
        if x_values is not None:
            self.x_values = x_values
        if y_values is not None:
            self.y_values = y_values
        
        # re-draw
        self.clear()
        self.axes.set_facecolor('#222222')
                
        self.axes.set_title(self.graph_name, color = 'white')
        self.axes.set_xlabel(self.x_title, color = 'white')
        self.axes.set_ylabel(self.y_title, color = 'white')
        
        self.axes.plot(self.x_values, self.y_values, color = '#55aaff')
        self.axes.tick_params(colors = 'white')
        self.axes.grid(color = '#555555')
        
        self.draw()
        
    
    def clear(self) -> None:
        """Clears the axes"""
        self.axes.clear()
        # The reason we keep this is incase we want to clear
        # without replacing it instantly