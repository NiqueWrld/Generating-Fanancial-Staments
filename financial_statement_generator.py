"""
Financial Statement Generator
A comprehensive Python application for generating financial statements including:
- Income Statement
- Balance Sheet
- Cash Flow Statement
- Financial Ratios Analysis
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import json
from pathlib import Path
from dataclasses import dataclass
from typing import Dict, List, Optional
import openpyxl
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch


@dataclass
class FinancialData:
    """Data class to hold financial information"""
    # Income Statement Items
    revenue: float = 0.0
    cost_of_goods_sold: float = 0.0
    operating_expenses: float = 0.0
    depreciation: float = 0.0
    interest_expense: float = 0.0
    tax_rate: float = 0.25
    
    # Balance Sheet Items - Assets
    cash: float = 0.0
    accounts_receivable: float = 0.0
    inventory: float = 0.0
    prepaid_expenses: float = 0.0
    property_plant_equipment: float = 0.0
    accumulated_depreciation: float = 0.0
    
    # Balance Sheet Items - Liabilities
    accounts_payable: float = 0.0
    short_term_debt: float = 0.0
    long_term_debt: float = 0.0
    accrued_expenses: float = 0.0
    
    # Balance Sheet Items - Equity
    common_stock: float = 0.0
    retained_earnings: float = 0.0
    
    # Cash Flow Items
    capital_expenditures: float = 0.0
    dividends_paid: float = 0.0
    stock_issued: float = 0.0
    debt_issued: float = 0.0
    debt_repaid: float = 0.0


class FinancialStatementGenerator:
    """Main class for generating financial statements"""
    
    def __init__(self, company_name: str = "Sample Company", period: str = None):
        self.company_name = company_name
        self.period = period or f"Year Ended {datetime.now().year}"
        self.data = FinancialData()
        
    def load_data_from_dict(self, data_dict: Dict):
        """Load financial data from a dictionary"""
        for key, value in data_dict.items():
            if hasattr(self.data, key):
                setattr(self.data, key, float(value))
    
    def load_data_from_json(self, json_file: str):
        """Load financial data from a JSON file"""
        with open(json_file, 'r') as f:
            data_dict = json.load(f)
        self.load_data_from_dict(data_dict)
    
    def generate_income_statement(self) -> pd.DataFrame:
        """Generate Income Statement"""
        gross_profit = self.data.revenue - self.data.cost_of_goods_sold
        operating_income = gross_profit - self.data.operating_expenses - self.data.depreciation
        income_before_tax = operating_income - self.data.interest_expense
        tax_expense = income_before_tax * self.data.tax_rate if income_before_tax > 0 else 0
        net_income = income_before_tax - tax_expense
        
        income_statement = pd.DataFrame({
            'Item': [
                'Revenue',
                'Cost of Goods Sold',
                'Gross Profit',
                'Operating Expenses',
                'Depreciation',
                'Operating Income',
                'Interest Expense',
                'Income Before Tax',
                'Tax Expense',
                'Net Income'
            ],
            'Amount': [
                self.data.revenue,
                -self.data.cost_of_goods_sold,
                gross_profit,
                -self.data.operating_expenses,
                -self.data.depreciation,
                operating_income,
                -self.data.interest_expense,
                income_before_tax,
                -tax_expense,
                net_income
            ]
        })
        
        return income_statement
    
    def generate_balance_sheet(self) -> pd.DataFrame:
        """Generate Balance Sheet"""
        # Calculate totals
        current_assets = (self.data.cash + self.data.accounts_receivable + 
                         self.data.inventory + self.data.prepaid_expenses)
        net_ppe = self.data.property_plant_equipment - self.data.accumulated_depreciation
        total_assets = current_assets + net_ppe
        
        current_liabilities = (self.data.accounts_payable + self.data.short_term_debt + 
                              self.data.accrued_expenses)
        total_liabilities = current_liabilities + self.data.long_term_debt
        
        total_equity = self.data.common_stock + self.data.retained_earnings
        
        balance_sheet = pd.DataFrame({
            'Item': [
                'ASSETS',
                'Current Assets:',
                '  Cash',
                '  Accounts Receivable',
                '  Inventory',
                '  Prepaid Expenses',
                'Total Current Assets',
                '',
                'Property, Plant & Equipment',
                'Less: Accumulated Depreciation',
                'Net Property, Plant & Equipment',
                '',
                'TOTAL ASSETS',
                '',
                'LIABILITIES & EQUITY',
                'Current Liabilities:',
                '  Accounts Payable',
                '  Short-term Debt',
                '  Accrued Expenses',
                'Total Current Liabilities',
                '',
                'Long-term Debt',
                'Total Liabilities',
                '',
                'Shareholders\' Equity:',
                '  Common Stock',
                '  Retained Earnings',
                'Total Shareholders\' Equity',
                '',
                'TOTAL LIABILITIES & EQUITY'
            ],
            'Amount': [
                '',
                '',
                self.data.cash,
                self.data.accounts_receivable,
                self.data.inventory,
                self.data.prepaid_expenses,
                current_assets,
                '',
                self.data.property_plant_equipment,
                -self.data.accumulated_depreciation,
                net_ppe,
                '',
                total_assets,
                '',
                '',
                '',
                self.data.accounts_payable,
                self.data.short_term_debt,
                self.data.accrued_expenses,
                current_liabilities,
                '',
                self.data.long_term_debt,
                total_liabilities,
                '',
                '',
                self.data.common_stock,
                self.data.retained_earnings,
                total_equity,
                '',
                total_assets
            ]
        })
        
        return balance_sheet
    
    def generate_cash_flow_statement(self) -> pd.DataFrame:
        """Generate Cash Flow Statement"""
        # Calculate net income from income statement
        income_stmt = self.generate_income_statement()
        net_income = income_stmt[income_stmt['Item'] == 'Net Income']['Amount'].iloc[0]
        
        # Operating Activities
        operating_cash_flow = net_income + self.data.depreciation
        
        # Investing Activities
        investing_cash_flow = -self.data.capital_expenditures
        
        # Financing Activities
        financing_cash_flow = (self.data.stock_issued + self.data.debt_issued - 
                              self.data.debt_repaid - self.data.dividends_paid)
        
        net_change_in_cash = operating_cash_flow + investing_cash_flow + financing_cash_flow
        
        cash_flow_statement = pd.DataFrame({
            'Item': [
                'OPERATING ACTIVITIES',
                'Net Income',
                'Depreciation',
                'Net Cash from Operating Activities',
                '',
                'INVESTING ACTIVITIES',
                'Capital Expenditures',
                'Net Cash from Investing Activities',
                '',
                'FINANCING ACTIVITIES',
                'Stock Issued',
                'Debt Issued',
                'Debt Repaid',
                'Dividends Paid',
                'Net Cash from Financing Activities',
                '',
                'Net Change in Cash',
                'Cash at Beginning of Period',
                'Cash at End of Period'
            ],
            'Amount': [
                '',
                net_income,
                self.data.depreciation,
                operating_cash_flow,
                '',
                '',
                -self.data.capital_expenditures,
                investing_cash_flow,
                '',
                '',
                self.data.stock_issued,
                self.data.debt_issued,
                -self.data.debt_repaid,
                -self.data.dividends_paid,
                financing_cash_flow,
                '',
                net_change_in_cash,
                0,  # Assuming beginning cash is 0 for simplicity
                self.data.cash
            ]
        })
        
        return cash_flow_statement
    
    def calculate_financial_ratios(self) -> pd.DataFrame:
        """Calculate key financial ratios"""
        income_stmt = self.generate_income_statement()
        balance_sheet = self.generate_balance_sheet()
        
        # Get key figures
        revenue = self.data.revenue
        net_income = income_stmt[income_stmt['Item'] == 'Net Income']['Amount'].iloc[0]
        total_assets = balance_sheet[balance_sheet['Item'] == 'TOTAL ASSETS']['Amount'].iloc[0]
        current_assets = balance_sheet[balance_sheet['Item'] == 'Total Current Assets']['Amount'].iloc[0]
        current_liabilities = balance_sheet[balance_sheet['Item'] == 'Total Current Liabilities']['Amount'].iloc[0]
        total_equity = balance_sheet[balance_sheet['Item'] == 'Total Shareholders\' Equity']['Amount'].iloc[0]
        
        # Calculate ratios
        ratios = []
        
        # Profitability Ratios
        if revenue > 0:
            ratios.append(('Net Profit Margin (%)', (net_income / revenue) * 100))
        if total_assets > 0:
            ratios.append(('Return on Assets (%)', (net_income / total_assets) * 100))
        if total_equity > 0:
            ratios.append(('Return on Equity (%)', (net_income / total_equity) * 100))
        
        # Liquidity Ratios
        if current_liabilities > 0:
            ratios.append(('Current Ratio', current_assets / current_liabilities))
            quick_assets = current_assets - self.data.inventory
            ratios.append(('Quick Ratio', quick_assets / current_liabilities))
        
        # Leverage Ratios
        total_liabilities = balance_sheet[balance_sheet['Item'] == 'Total Liabilities']['Amount'].iloc[0]
        if total_assets > 0:
            ratios.append(('Debt-to-Assets Ratio', total_liabilities / total_assets))
        if total_equity > 0:
            ratios.append(('Debt-to-Equity Ratio', total_liabilities / total_equity))
        
        ratios_df = pd.DataFrame(ratios, columns=['Ratio', 'Value'])
        return ratios_df
    
    def export_to_excel(self, filename: str = None):
        """Export all financial statements to Excel"""
        if filename is None:
            filename = f"{self.company_name.replace(' ', '_')}_Financial_Statements.xlsx"
        
        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            # Income Statement
            income_stmt = self.generate_income_statement()
            income_stmt.to_excel(writer, sheet_name='Income Statement', index=False)
            
            # Balance Sheet
            balance_sheet = self.generate_balance_sheet()
            balance_sheet.to_excel(writer, sheet_name='Balance Sheet', index=False)
            
            # Cash Flow Statement
            cash_flow = self.generate_cash_flow_statement()
            cash_flow.to_excel(writer, sheet_name='Cash Flow', index=False)
            
            # Financial Ratios
            ratios = self.calculate_financial_ratios()
            ratios.to_excel(writer, sheet_name='Financial Ratios', index=False)
        
        print(f"Financial statements exported to {filename}")
    
    def export_to_pdf(self, filename: str = None):
        """Export financial statements to PDF"""
        if filename is None:
            filename = f"{self.company_name.replace(' ', '_')}_Financial_Statements.pdf"
        
        doc = SimpleDocTemplate(filename, pagesize=A4)
        styles = getSampleStyleSheet()
        story = []
        
        # Title
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=16,
            spaceAfter=30,
            alignment=1  # Center alignment
        )
        
        story.append(Paragraph(f"{self.company_name}", title_style))
        story.append(Paragraph(f"Financial Statements", title_style))
        story.append(Paragraph(f"{self.period}", styles['Normal']))
        story.append(Spacer(1, 20))
        
        # Income Statement
        story.append(Paragraph("Income Statement", styles['Heading2']))
        income_data = self.generate_income_statement().values.tolist()
        income_data.insert(0, ['Item', 'Amount ($)'])
        
        income_table = Table(income_data)
        income_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('ALIGN', (1, 0), (1, -1), 'RIGHT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        
        story.append(income_table)
        story.append(Spacer(1, 20))
        
        # Add other statements...
        
        doc.build(story)
        print(f"Financial statements exported to {filename}")
    
    def create_visualizations(self):
        """Create visualizations of financial data"""
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 12))
        
        # Income Statement Chart
        income_stmt = self.generate_income_statement()
        key_items = income_stmt[income_stmt['Item'].isin(['Revenue', 'Gross Profit', 'Operating Income', 'Net Income'])]
        ax1.bar(key_items['Item'], key_items['Amount'], color=['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728'])
        ax1.set_title('Income Statement Key Items')
        ax1.set_ylabel('Amount ($)')
        ax1.tick_params(axis='x', rotation=45)
        
        # Balance Sheet Assets vs Liabilities
        balance_sheet = self.generate_balance_sheet()
        total_assets = balance_sheet[balance_sheet['Item'] == 'TOTAL ASSETS']['Amount'].iloc[0]
        total_liabilities = balance_sheet[balance_sheet['Item'] == 'Total Liabilities']['Amount'].iloc[0]
        total_equity = balance_sheet[balance_sheet['Item'] == 'Total Shareholders\' Equity']['Amount'].iloc[0]
        
        ax2.pie([total_liabilities, total_equity], labels=['Liabilities', 'Equity'], autopct='%1.1f%%')
        ax2.set_title('Capital Structure')
        
        # Financial Ratios
        ratios = self.calculate_financial_ratios()
        profitability_ratios = ratios[ratios['Ratio'].str.contains('%')]
        if not profitability_ratios.empty:
            ax3.barh(profitability_ratios['Ratio'], profitability_ratios['Value'])
            ax3.set_title('Profitability Ratios (%)')
            ax3.set_xlabel('Percentage')
        
        # Cash Flow Components
        cash_flow = self.generate_cash_flow_statement()
        operating_cf = cash_flow[cash_flow['Item'] == 'Net Cash from Operating Activities']['Amount'].iloc[0]
        investing_cf = cash_flow[cash_flow['Item'] == 'Net Cash from Investing Activities']['Amount'].iloc[0]
        financing_cf = cash_flow[cash_flow['Item'] == 'Net Cash from Financing Activities']['Amount'].iloc[0]
        
        categories = ['Operating', 'Investing', 'Financing']
        values = [operating_cf, investing_cf, financing_cf]
        colors_list = ['green' if x >= 0 else 'red' for x in values]
        
        ax4.bar(categories, values, color=colors_list)
        ax4.set_title('Cash Flow by Activity')
        ax4.set_ylabel('Cash Flow ($)')
        ax4.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
        
        plt.tight_layout()
        plt.savefig(f'{self.company_name.replace(" ", "_")}_financial_charts.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    def print_summary(self):
        """Print a summary of all financial statements"""
        print(f"\n{'='*60}")
        print(f"FINANCIAL STATEMENTS SUMMARY")
        print(f"Company: {self.company_name}")
        print(f"Period: {self.period}")
        print(f"{'='*60}\n")
        
        # Income Statement
        print("INCOME STATEMENT")
        print("-" * 40)
        income_stmt = self.generate_income_statement()
        for _, row in income_stmt.iterrows():
            amount_str = f"${row['Amount']:,.2f}" if isinstance(row['Amount'], (int, float)) else ""
            print(f"{row['Item']:<25} {amount_str:>15}")
        
        print("\n" + "="*60 + "\n")
        
        # Balance Sheet
        print("BALANCE SHEET")
        print("-" * 40)
        balance_sheet = self.generate_balance_sheet()
        for _, row in balance_sheet.iterrows():
            if row['Amount'] == '':
                print(f"{row['Item']}")
            else:
                amount_str = f"${row['Amount']:,.2f}" if isinstance(row['Amount'], (int, float)) else ""
                print(f"{row['Item']:<35} {amount_str:>15}")
        
        print("\n" + "="*60 + "\n")
        
        # Financial Ratios
        print("KEY FINANCIAL RATIOS")
        print("-" * 40)
        ratios = self.calculate_financial_ratios()
        for _, row in ratios.iterrows():
            if '%' in row['Ratio']:
                value_str = f"{row['Value']:.2f}%"
            else:
                value_str = f"{row['Value']:.2f}"
            print(f"{row['Ratio']:<25} {value_str:>15}")


def create_sample_data():
    """Create sample financial data for demonstration"""
    return {
        # Income Statement
        'revenue': 1000000,
        'cost_of_goods_sold': 600000,
        'operating_expenses': 200000,
        'depreciation': 50000,
        'interest_expense': 25000,
        'tax_rate': 0.25,
        
        # Balance Sheet - Assets
        'cash': 100000,
        'accounts_receivable': 150000,
        'inventory': 200000,
        'prepaid_expenses': 25000,
        'property_plant_equipment': 800000,
        'accumulated_depreciation': 200000,
        
        # Balance Sheet - Liabilities
        'accounts_payable': 100000,
        'short_term_debt': 75000,
        'long_term_debt': 300000,
        'accrued_expenses': 50000,
        
        # Balance Sheet - Equity
        'common_stock': 500000,
        'retained_earnings': 250000,
        
        # Cash Flow
        'capital_expenditures': 100000,
        'dividends_paid': 40000,
        'stock_issued': 0,
        'debt_issued': 50000,
        'debt_repaid': 25000
    }


if __name__ == "__main__":
    # Create a sample financial statement
    company = FinancialStatementGenerator("Tech Solutions Inc.", "Year Ended December 31, 2024")
    
    # Load sample data
    sample_data = create_sample_data()
    company.load_data_from_dict(sample_data)
    
    # Generate and display financial statements
    company.print_summary()
    
    # Export to Excel and PDF
    company.export_to_excel()
    # company.export_to_pdf()  # Uncomment to generate PDF
    
    # Create visualizations
    company.create_visualizations()
    
    print("\nFinancial statement generation completed!")
    print("Check the generated Excel file and charts.")
