# Financial Statement Generator

A comprehensive Python application for generating professional financial statements including Income Statements, Balance Sheets, Cash Flow Statements, and Financial Ratio Analysis.

## Features

- **Complete Financial Statements**: Generate Income Statement, Balance Sheet, and Cash Flow Statement
- **Financial Ratio Analysis**: Calculate key financial ratios automatically
- **Multiple Interfaces**: 
  - Command Line Interface (CLI)
  - Graphical User Interface (GUI)
  - Python API for programmatic use
- **Export Options**: 
  - Excel spreadsheets (.xlsx)
  - PDF reports
  - Financial charts and visualizations
- **Data Management**: Load/save data from/to JSON files
- **Sample Data**: Includes sample data for testing and learning

## Installation

1. **Clone or download this repository**

2. **Install required packages**:
   ```bash
   pip install pandas numpy matplotlib seaborn openpyxl reportlab jinja2
   ```

   Or use the requirements file (if created):
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### 1. Graphical User Interface (GUI)

The easiest way to use the application:

```bash
python gui_financial_app.py
```

**Features:**
- User-friendly tabbed interface
- Easy data entry forms
- Real-time statement generation
- Export to Excel and charts
- Load/save data functionality

### 2. Command Line Interface (CLI)

For users who prefer command-line interfaces:

```bash
python cli_financial_app.py
```

**Features:**
- Step-by-step data entry
- Load from JSON files
- Use sample data
- Export options

### 3. Python API

For programmatic use in your own applications:

```python
from financial_statement_generator import FinancialStatementGenerator

# Create generator
company = FinancialStatementGenerator("Your Company", "Year Ended Dec 31, 2024")

# Load data
financial_data = {
    'revenue': 1000000,
    'cost_of_goods_sold': 600000,
    # ... more data
}
company.load_data_from_dict(financial_data)

# Generate statements
company.print_summary()
company.export_to_excel()
company.create_visualizations()
```

## Data Structure

The application expects financial data in the following format:

```json
{
    "company_info": {
        "name": "Your Company Name",
        "period": "Year Ended December 31, 2024"
    },
    "financial_data": {
        "revenue": 1000000,
        "cost_of_goods_sold": 600000,
        "operating_expenses": 200000,
        "depreciation": 50000,
        "interest_expense": 25000,
        "tax_rate": 0.25,
        
        "cash": 100000,
        "accounts_receivable": 150000,
        "inventory": 200000,
        "prepaid_expenses": 25000,
        "property_plant_equipment": 800000,
        "accumulated_depreciation": 200000,
        
        "accounts_payable": 100000,
        "short_term_debt": 75000,
        "long_term_debt": 300000,
        "accrued_expenses": 50000,
        
        "common_stock": 500000,
        "retained_earnings": 250000,
        
        "capital_expenditures": 100000,
        "dividends_paid": 40000,
        "stock_issued": 0,
        "debt_issued": 50000,
        "debt_repaid": 25000
    }
}
```

## Financial Statements Generated

### 1. Income Statement
- Revenue
- Cost of Goods Sold
- Gross Profit
- Operating Expenses
- Depreciation
- Operating Income
- Interest Expense
- Income Before Tax
- Tax Expense
- Net Income

### 2. Balance Sheet
- **Assets**: Cash, Accounts Receivable, Inventory, Prepaid Expenses, Property Plant & Equipment
- **Liabilities**: Accounts Payable, Short-term Debt, Long-term Debt, Accrued Expenses
- **Equity**: Common Stock, Retained Earnings

### 3. Cash Flow Statement
- **Operating Activities**: Net Income, Depreciation adjustments
- **Investing Activities**: Capital Expenditures
- **Financing Activities**: Stock issued, Debt transactions, Dividends

### 4. Financial Ratios
- **Profitability**: Net Profit Margin, Return on Assets, Return on Equity
- **Liquidity**: Current Ratio, Quick Ratio
- **Leverage**: Debt-to-Assets, Debt-to-Equity

## Output Examples

### Console Output
```
============================================================
FINANCIAL STATEMENTS SUMMARY
Company: Tech Solutions Inc.
Period: Year Ended December 31, 2024
============================================================

INCOME STATEMENT
----------------------------------------
Revenue                   $1,000,000.00
Cost of Goods Sold         $-600,000.00
Gross Profit                $400,000.00
Operating Expenses          $-200,000.00
Depreciation                 $-50,000.00
Operating Income             $150,000.00
Interest Expense             $-25,000.00
Income Before Tax            $125,000.00
Tax Expense                  $-31,250.00
Net Income                    $93,750.00
```

### Excel Export
- Separate worksheets for each statement
- Professional formatting
- Easy to analyze and modify

### PDF Export
- Professional layout
- Print-ready format
- Complete financial package

### Charts and Visualizations
- Income Statement key items bar chart
- Balance Sheet capital structure pie chart
- Profitability ratios chart
- Cash flow by activity chart

## Sample Data

The application includes sample data that you can use to test the functionality:

```bash
python financial_statement_generator.py
```

This will run the main application with sample data and generate all outputs.

## File Structure

```
financial-statement-generator/
│
├── financial_statement_generator.py  # Main application engine
├── gui_financial_app.py             # GUI interface
├── cli_financial_app.py             # CLI interface
├── sample_data.json                 # Sample financial data
├── README.md                        # This file
└── requirements.txt                 # Python dependencies
```

## Customization

You can easily customize the application by:

1. **Adding new financial ratios** in the `calculate_financial_ratios()` method
2. **Modifying export formats** in the export methods
3. **Adding new visualizations** in the `create_visualizations()` method
4. **Extending the data model** by adding fields to the `FinancialData` class

## Error Handling

The application includes comprehensive error handling for:
- Invalid data inputs
- File operations
- Mathematical calculations (division by zero, etc.)
- Missing data fields

## Requirements

- Python 3.7+
- pandas
- numpy
- matplotlib
- seaborn
- openpyxl
- reportlab
- jinja2
- tkinter (usually included with Python)

## License

This project is open source. Feel free to modify and distribute as needed.

## Support

For questions or issues:
1. Check the error messages - they usually provide helpful guidance
2. Ensure all required packages are installed
3. Verify your data format matches the expected structure
4. Try the sample data first to ensure the application works correctly

## Future Enhancements

Potential future features:
- Multi-period comparative statements
- Industry benchmarking
- More advanced financial ratios
- Database connectivity
- Web interface
- Financial forecasting
- Audit trail functionality
