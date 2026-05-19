#Nama   : Didy Ardiyanto
#NIM    : F1D02310046
#Kelas  : C

import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                               QHBoxLayout, QTableWidget, QTableWidgetItem, 
                               QComboBox, QPushButton, QLabel, QFileDialog, QMessageBox, QHeaderView)
from PySide6.QtCore import Qt
from data_loader import DataLoader
from chart_widget import MplCanvas

class DashboardWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Supermarket Sales Dashboard")
        self.resize(1200, 800)
        self.data_loader = DataLoader('supermarket_sales.csv')
        self.setup_ui()
        self.update_dashboard()

    def setup_ui(self):
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QVBoxLayout(main_widget)

        control_layout = QHBoxLayout()
        
        self.filter_label = QLabel("Filter Branch:")
        self.branch_combo = QComboBox()
        self.branch_combo.addItems(self.data_loader.get_branches())
        self.branch_combo.currentTextChanged.connect(self.update_dashboard)

        self.btn_refresh = QPushButton("Refresh Data")
        self.btn_refresh.clicked.connect(self.refresh_data)

        self.btn_export_bar = QPushButton("Export Bar Chart")
        self.btn_export_bar.clicked.connect(lambda: self.export_chart(self.bar_chart, "bar_chart.png"))

        self.btn_export_pie = QPushButton("Export Pie Chart")
        self.btn_export_pie.clicked.connect(lambda: self.export_chart(self.pie_chart, "pie_chart.png"))

        control_layout.addWidget(self.filter_label)
        control_layout.addWidget(self.branch_combo)
        control_layout.addStretch()
        control_layout.addWidget(self.btn_refresh)
        control_layout.addWidget(self.btn_export_bar)
        control_layout.addWidget(self.btn_export_pie)
        
        main_layout.addLayout(control_layout)

        chart_layout = QHBoxLayout()
        
        self.bar_chart = MplCanvas(self, width=5, height=4, dpi=100)
        self.pie_chart = MplCanvas(self, width=5, height=4, dpi=100)
        
        chart_layout.addWidget(self.bar_chart)
        chart_layout.addWidget(self.pie_chart)
        main_layout.addLayout(chart_layout)
        self.table_widget = QTableWidget()
        self.table_widget.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        main_layout.addWidget(self.table_widget)

    def update_dashboard(self):
        current_branch = self.branch_combo.currentText()
        
        df_filtered = self.data_loader.get_raw_data(current_branch)
        self.populate_table(df_filtered)

        sales_data = self.data_loader.get_sales_by_product_line(current_branch)
        self.bar_chart.draw_bar_chart(sales_data, f"Total Sales by Product Line ({current_branch})", "Product Line", "Total Sales ($)")

        payment_data = self.data_loader.get_payment_methods(current_branch)
        self.pie_chart.draw_pie_chart(payment_data, f"Payment Method Distribution ({current_branch})")

    def populate_table(self, df):
        self.table_widget.clear()
        if df.empty:
            self.table_widget.setRowCount(0)
            self.table_widget.setColumnCount(0)
            return

        display_columns = ['Invoice ID', 'Branch', 'City', 'Customer type', 'Product line', 'Sales', 'Payment', 'Rating']
        df_display = df[display_columns].head(100)

        self.table_widget.setColumnCount(len(display_columns))
        self.table_widget.setRowCount(len(df_display))
        self.table_widget.setHorizontalHeaderLabels(display_columns)

        for row_idx, row in enumerate(df_display.values):
            for col_idx, value in enumerate(row):
                item = QTableWidgetItem(str(value))
                item.setFlags(item.flags() ^ Qt.ItemIsEditable)
                self.table_widget.setItem(row_idx, col_idx, item)

    def refresh_data(self):
        self.data_loader.load_data()
        self.update_dashboard()
        QMessageBox.information(self, "Success", "Data has been refreshed!")

    def export_chart(self, chart_widget, default_name):
        file_path, _ = QFileDialog.getSaveFileName(self, "Save Chart", default_name, "PNG Images (*.png);;All Files (*)")
        if file_path:
            chart_widget.fig.savefig(file_path, bbox_inches='tight')
            QMessageBox.information(self, "Success", f"Chart exported to {file_path}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    window = DashboardWindow()
    window.show()
    sys.exit(app.exec())