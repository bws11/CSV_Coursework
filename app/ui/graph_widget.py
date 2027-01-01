from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure


class GraphWidget(FigureCanvasQTAgg):
    """Matplotlib graph embedded in a PySide6 widget"""

    def __init__(
            self, 
            graph_name: str,
            x_title: str = "X", 
            y_title: str = "Y", 
            x_values: list | None = [0, 1, 2, 3, 4], 
            y_values: list | None = [0, 1, 3, 2, 4],
            x_tick_labels: dict[int, str] | None = None
        ):
        
        self.graph_name = graph_name
        self.x_title = x_title
        self.y_title = y_title
        self.x_values = x_values
        self.y_values = y_values
        self.x_tick_labels = x_tick_labels
        
        self.figure = Figure(facecolor = "#222222")
        self.axes = self.figure.add_subplot(1, 1, 1)
        
        super().__init__(self.figure)
        
        self.update_graph()


    def update_graph(
            self,
            graph_name: str | None = None,
            x_title: str | None = None,
            y_title: str | None = None,
            x_values: list | None = None,
            y_values: list | None = None,
            x_tick_labels: dict[float, str] | None = None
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
        if x_tick_labels is not None:
            self.x_tick_labels = x_tick_labels


        if len(self.x_values) != len(self.y_values):
            raise ValueError("x_values and y_values must have the same number of items")

        self.axes.clear()
        self.axes.set_facecolor("#222222")

        self.axes.set_title(self.graph_name, color = "white")
        self.axes.set_xlabel(self.x_title, color = "white")
        self.axes.set_ylabel(self.y_title, color = "white")

        y_tick_values = sorted(set(self.y_values))
        y_positions = {value: position for position, value in enumerate(y_tick_values)}
        evenly_spaced_y_values = [y_positions[value] for value in self.y_values]
        self.axes.plot(self.x_values, evenly_spaced_y_values, color = "#55aaff")

        if self.x_tick_labels is not None:
            # An empty dictionary hides the x-axis ticks.
            tick_values = list(self.x_tick_labels.keys())
            tick_labels = list(self.x_tick_labels.values())
            self.axes.set_xticks(tick_values, labels=tick_labels)
            self.axes.tick_params(axis = "x", labelrotation=20, colors = "white")
        else:
            # None leaves tick placement and labels to Matplotlib.
            self.axes.tick_params(axis = "x", colors = "white")

        self.axes.set_yticks(
            range(len(y_tick_values)),
            labels=[str(value) for value in y_tick_values],
        )
        
        self.axes.tick_params(axis = "y", colors = "white")
        self.axes.grid(color = "#555555")

        self.figure.tight_layout()
        self.draw()


    def clear(self) -> None:
        """Clears the axes"""
        self.axes.clear()
        # The reason we keep this is incase we want to clear
        # without replacing it instantly