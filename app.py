"""
GUI Financial Statement Generator
A user-friendly graphical interface for generating financial statements
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import json
from financial_statement_generator import FinancialStatementGenerator, FinancialData


class FinancialStatementGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Financial Statement Generator")
        self.root.geometry("900x700")
        self.root.configure(bg='#f0f0f0')
        
        # Initialize generator
        self.generator = FinancialStatementGenerator()
        
        self.create_widgets()
        
    def create_widgets(self):
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title
        title_label = ttk.Label(main_frame, text="Financial Statement Generator", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Company Information Frame
        company_frame = ttk.LabelFrame(main_frame, text="Company Information", padding="10")
        company_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        ttk.Label(company_frame, text="Company Name:").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        self.company_name = tk.StringVar(value="Sample Company Inc.")
        ttk.Entry(company_frame, textvariable=self.company_name, width=40).grid(row=0, column=1, sticky=(tk.W, tk.E))
        
        ttk.Label(company_frame, text="Period:").grid(row=1, column=0, sticky=tk.W, padx=(0, 10), pady=(5, 0))
        self.period = tk.StringVar(value="Year Ended December 31, 2024")
        ttk.Entry(company_frame, textvariable=self.period, width=40).grid(row=1, column=1, sticky=(tk.W, tk.E), pady=(5, 0))
        
        # Create notebook for different categories
        notebook = ttk.Notebook(main_frame)
        notebook.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(10, 0))
        
        # Income Statement Tab
        income_frame = ttk.Frame(notebook, padding="10")
        notebook.add(income_frame, text="Income Statement")
        self.create_income_statement_fields(income_frame)
        
        # Balance Sheet Assets Tab
        assets_frame = ttk.Frame(notebook, padding="10")
        notebook.add(assets_frame, text="Assets")
        self.create_assets_fields(assets_frame)
        
        # Balance Sheet Liabilities & Equity Tab
        liabilities_frame = ttk.Frame(notebook, padding="10")
        notebook.add(liabilities_frame, text="Liabilities & Equity")
        self.create_liabilities_equity_fields(liabilities_frame)
        
        # Cash Flow Tab
        cashflow_frame = ttk.Frame(notebook, padding="10")
        notebook.add(cashflow_frame, text="Cash Flow")
        self.create_cashflow_fields(cashflow_frame)
        
        # Buttons Frame
        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.grid(row=3, column=0, columnspan=2, pady=(20, 0))
        
        ttk.Button(buttons_frame, text="Load from JSON", command=self.load_from_json).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(buttons_frame, text="Save to JSON", command=self.save_to_json).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(buttons_frame, text="Generate Statements", command=self.generate_statements).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(buttons_frame, text="Export to Excel", command=self.export_excel).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(buttons_frame, text="Show Charts", command=self.show_charts).pack(side=tk.LEFT)
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
    def create_income_statement_fields(self, parent):
        fields = [
            ("Revenue", "revenue"),
            ("Cost of Goods Sold", "cost_of_goods_sold"),
            ("Operating Expenses", "operating_expenses"),
            ("Depreciation", "depreciation"),
            ("Interest Expense", "interest_expense"),
            ("Tax Rate (%)", "tax_rate")
        ]
        
        self.income_vars = {}
        for i, (label, var_name) in enumerate(fields):
            ttk.Label(parent, text=label + ":").grid(row=i, column=0, sticky=tk.W, padx=(0, 10), pady=2)
            var = tk.StringVar(value="0")
            self.income_vars[var_name] = var
            ttk.Entry(parent, textvariable=var, width=20).grid(row=i, column=1, sticky=(tk.W, tk.E), pady=2)
            
    def create_assets_fields(self, parent):
        fields = [
            ("Cash", "cash"),
            ("Accounts Receivable", "accounts_receivable"),
            ("Inventory", "inventory"),
            ("Prepaid Expenses", "prepaid_expenses"),
            ("Property, Plant & Equipment", "property_plant_equipment"),
            ("Accumulated Depreciation", "accumulated_depreciation")
        ]
        
        self.assets_vars = {}
        for i, (label, var_name) in enumerate(fields):
            ttk.Label(parent, text=label + ":").grid(row=i, column=0, sticky=tk.W, padx=(0, 10), pady=2)
            var = tk.StringVar(value="0")
            self.assets_vars[var_name] = var
            ttk.Entry(parent, textvariable=var, width=20).grid(row=i, column=1, sticky=(tk.W, tk.E), pady=2)
            
    def create_liabilities_equity_fields(self, parent):
        fields = [
            ("Accounts Payable", "accounts_payable"),
            ("Short-term Debt", "short_term_debt"),
            ("Long-term Debt", "long_term_debt"),
            ("Accrued Expenses", "accrued_expenses"),
            ("Common Stock", "common_stock"),
            ("Retained Earnings", "retained_earnings")
        ]
        
        self.liabilities_vars = {}
        for i, (label, var_name) in enumerate(fields):
            ttk.Label(parent, text=label + ":").grid(row=i, column=0, sticky=tk.W, padx=(0, 10), pady=2)
            var = tk.StringVar(value="0")
            self.liabilities_vars[var_name] = var
            ttk.Entry(parent, textvariable=var, width=20).grid(row=i, column=1, sticky=(tk.W, tk.E), pady=2)
            
    def create_cashflow_fields(self, parent):
        fields = [
            ("Capital Expenditures", "capital_expenditures"),
            ("Dividends Paid", "dividends_paid"),
            ("Stock Issued", "stock_issued"),
            ("Debt Issued", "debt_issued"),
            ("Debt Repaid", "debt_repaid")
        ]
        
        self.cashflow_vars = {}
        for i, (label, var_name) in enumerate(fields):
            ttk.Label(parent, text=label + ":").grid(row=i, column=0, sticky=tk.W, padx=(0, 10), pady=2)
            var = tk.StringVar(value="0")
            self.cashflow_vars[var_name] = var
            ttk.Entry(parent, textvariable=var, width=20).grid(row=i, column=1, sticky=(tk.W, tk.E), pady=2)
    
    def get_data_dict(self):
        """Get all data from the GUI fields"""
        data = {}
        
        # Combine all variable dictionaries
        all_vars = {**self.income_vars, **self.assets_vars, **self.liabilities_vars, **self.cashflow_vars}
        
        for key, var in all_vars.items():
            try:
                value = float(var.get()) if var.get() else 0.0
                if key == "tax_rate" and value > 1:  # Convert percentage to decimal
                    value = value / 100
                data[key] = value
            except ValueError:
                messagebox.showerror("Error", f"Invalid value for {key}. Please enter a number.")
                return None
                
        return data
    
    def load_from_json(self):
        """Load data from JSON file"""
        filename = filedialog.askopenfilename(
            title="Load Financial Data",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'r') as f:
                    data = json.load(f)
                
                # Load company info if available
                if 'company_info' in data:
                    self.company_name.set(data['company_info'].get('name', ''))
                    self.period.set(data['company_info'].get('period', ''))
                
                # Load financial data
                financial_data = data.get('financial_data', data)
                
                all_vars = {**self.income_vars, **self.assets_vars, **self.liabilities_vars, **self.cashflow_vars}
                
                for key, var in all_vars.items():
                    if key in financial_data:
                        value = financial_data[key]
                        if key == "tax_rate" and value < 1:  # Convert decimal to percentage for display
                            value = value * 100
                        var.set(str(value))
                        
                messagebox.showinfo("Success", "Data loaded successfully!")
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load data: {str(e)}")
    
    def save_to_json(self):
        """Save current data to JSON file"""
        data_dict = self.get_data_dict()
        if data_dict is None:
            return
        
        filename = filedialog.asksaveasfilename(
            title="Save Financial Data",
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                save_data = {
                    "company_info": {
                        "name": self.company_name.get(),
                        "period": self.period.get()
                    },
                    "financial_data": data_dict
                }
                
                with open(filename, 'w') as f:
                    json.dump(save_data, f, indent=4)
                    
                messagebox.showinfo("Success", "Data saved successfully!")
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save data: {str(e)}")
    
    def generate_statements(self):
        """Generate and display financial statements"""
        data_dict = self.get_data_dict()
        if data_dict is None:
            return
        
        try:
            # Create generator with current data
            self.generator = FinancialStatementGenerator(
                self.company_name.get(),
                self.period.get()
            )
            self.generator.load_data_from_dict(data_dict)
            
            # Create a new window to display results
            result_window = tk.Toplevel(self.root)
            result_window.title("Financial Statements")
            result_window.geometry("800x600")
            
            # Create text widget with scrollbar
            text_frame = ttk.Frame(result_window)
            text_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            text_widget = tk.Text(text_frame, wrap=tk.NONE, font=('Courier', 10))
            scrollbar_y = ttk.Scrollbar(text_frame, orient=tk.VERTICAL, command=text_widget.yview)
            scrollbar_x = ttk.Scrollbar(text_frame, orient=tk.HORIZONTAL, command=text_widget.xview)
            text_widget.configure(yscrollcommand=scrollbar_y.set, xscrollcommand=scrollbar_x.set)
            
            text_widget.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
            scrollbar_y.grid(row=0, column=1, sticky=(tk.N, tk.S))
            scrollbar_x.grid(row=1, column=0, sticky=(tk.W, tk.E))
            
            text_frame.columnconfigure(0, weight=1)
            text_frame.rowconfigure(0, weight=1)
            
            # Generate statements text
            statements_text = self.generate_statements_text()
            text_widget.insert(tk.END, statements_text)
            text_widget.configure(state='disabled')
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate statements: {str(e)}")
    
    def generate_statements_text(self):
        """Generate formatted text for all financial statements"""
        output = []
        
        # Header
        output.append("=" * 80)
        output.append(f"FINANCIAL STATEMENTS")
        output.append(f"Company: {self.generator.company_name}")
        output.append(f"Period: {self.generator.period}")
        output.append("=" * 80)
        output.append("")
        
        # Income Statement
        output.append("INCOME STATEMENT")
        output.append("-" * 50)
        income_stmt = self.generator.generate_income_statement()
        for _, row in income_stmt.iterrows():
            amount_str = f"R{row['Amount']:,.2f}" if isinstance(row['Amount'], (int, float)) else ""
            output.append(f"{row['Item']:<35} {amount_str:>15}")
        output.append("")
        
        # Balance Sheet
        output.append("BALANCE SHEET")
        output.append("-" * 50)
        balance_sheet = self.generator.generate_balance_sheet()
        for _, row in balance_sheet.iterrows():
            if row['Amount'] == '':
                output.append(f"{row['Item']}")
            else:
                amount_str = f"R{row['Amount']:,.2f}" if isinstance(row['Amount'], (int, float)) else ""
                output.append(f"{row['Item']:<45} {amount_str:>15}")
        output.append("")
        
        # Cash Flow Statement
        output.append("CASH FLOW STATEMENT")
        output.append("-" * 50)
        cash_flow = self.generator.generate_cash_flow_statement()
        for _, row in cash_flow.iterrows():
            if row['Amount'] == '':
                output.append(f"{row['Item']}")
            else:
                amount_str = f"R{row['Amount']:,.2f}" if isinstance(row['Amount'], (int, float)) else ""
                output.append(f"{row['Item']:<45} {amount_str:>15}")
        output.append("")
        
        # Financial Ratios
        output.append("KEY FINANCIAL RATIOS")
        output.append("-" * 50)
        ratios = self.generator.calculate_financial_ratios()
        for _, row in ratios.iterrows():
            if '%' in row['Ratio']:
                value_str = f"{row['Value']:.2f}%"
            else:
                value_str = f"{row['Value']:.2f}"
            output.append(f"{row['Ratio']:<35} {value_str:>15}")
        
        return "\n".join(output)
    
    def export_excel(self):
        """Export financial statements to Excel"""
        data_dict = self.get_data_dict()
        if data_dict is None:
            return
        
        try:
            # Update generator with current data
            self.generator = FinancialStatementGenerator(
                self.company_name.get(),
                self.period.get()
            )
            self.generator.load_data_from_dict(data_dict)
            
            # Get filename
            filename = filedialog.asksaveasfilename(
                title="Export to Excel",
                defaultextension=".xlsx",
                filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")]
            )
            
            if filename:
                self.generator.export_to_excel(filename)
                messagebox.showinfo("Success", f"Financial statements exported to {filename}")
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export to Excel: {str(e)}")
    
    def show_charts(self):
        """Show financial charts"""
        data_dict = self.get_data_dict()
        if data_dict is None:
            return
        
        try:
            # Update generator with current data
            self.generator = FinancialStatementGenerator(
                self.company_name.get(),
                self.period.get()
            )
            self.generator.load_data_from_dict(data_dict)
            
            # Generate visualizations
            self.generator.create_visualizations()
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate charts: {str(e)}")


def main():
    root = tk.Tk()
    app = FinancialStatementGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
