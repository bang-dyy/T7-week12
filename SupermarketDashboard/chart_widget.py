#Nama   : Didy Ardiyanto
#NIM    : F1D02310046
#Kelas  : C

import matplotlib
matplotlib.use('QtAgg')
from PySide6.QtWidgets import QSizePolicy
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

class MplCanvas(FigureCanvas):
    def __init__(self, parent=None, width=5, height=4, dpi=100):
        self.fig = Figure(figsize=(width, height), dpi=dpi)
        self.axes = self.fig.add_subplot(111)
        self.fig.tight_layout(pad=2.0)
        
        super(MplCanvas, self).__init__(self.fig)
        self.setParent(parent)
        
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.updateGeometry()

    def draw_bar_chart(self, data_series, title, xlabel, ylabel):
        self.axes.clear()
        if not data_series.empty:
            data_series.plot(kind='bar', ax=self.axes, color='#2980b9')
            self.axes.set_title(title)
            self.axes.set_xlabel(xlabel)
            self.axes.set_ylabel(ylabel)
            self.axes.tick_params(axis='x', rotation=45)
        self.fig.tight_layout()
        self.draw()

    def draw_pie_chart(self, data_series, title):
        self.axes.clear()
        if not data_series.empty:
            colors = ['#ff9999','#66b3ff','#99ff99','#ffcc99']
            self.axes.pie(data_series, labels=data_series.index, autopct='%1.1f%%', startangle=90, colors=colors)
            self.axes.set_title(title)
        self.fig.tight_layout()
        self.draw()