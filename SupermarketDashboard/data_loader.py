#Nama   : Didy Ardiyanto
#NIM    : F1D02310046
#Kelas  : C

import pandas as pd

class DataLoader:
    def __init__(self, filepath):
        self.filepath = filepath
        self.df = None
        self.load_data()

    def load_data(self):
        try:
            self.df = pd.read_csv(self.filepath)
        except Exception as e:
            print(f"Error loading dataset: {e}")
            self.df = pd.DataFrame({'Branch': [], 'Product line': [], 'Total': [], 'Payment': []})

    def get_raw_data(self, branch_filter="All"):
        if branch_filter == "All":
            return self.df
        return self.df[self.df['Branch'] == branch_filter]

    def get_sales_by_product_line(self, branch_filter="All"):
        df_filtered = self.get_raw_data(branch_filter)
        if df_filtered.empty:
            return pd.Series()
        return df_filtered.groupby('Product line')['Sales'].sum()

    def get_payment_methods(self, branch_filter="All"):
        df_filtered = self.get_raw_data(branch_filter)
        if df_filtered.empty:
            return pd.Series()
        return df_filtered['Payment'].value_counts()
    
    def get_branches(self):
        if self.df is not None and not self.df.empty:
            return ["All"] + sorted(self.df['Branch'].unique().tolist())
        return ["All"]