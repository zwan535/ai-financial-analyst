# Financial Analyst Copilot

A Python portfolio project applying financial analysis experience
to historical company financial data.

## Current features

- Upload CSV or Excel financial data in Google Colab.
- Process financial statements using Pandas.
- Calculate revenue growth, EBITDA margin and net profit margin.
- Calculate total debt / EBITDA and net debt / EBITDA.
- Visualise historical revenue and EBITDA.
- Check required columns, numeric inputs, missing values and years.
- Verify selected sample calculations using assertions.

## Run the project

1. Open financial_analysis.ipynb on GitHub.
2. Click the Open in Colab link.
3. Run the notebook cells in order.
4. When prompted, upload sample_financials.csv.

## Sample data

All sample figures are synthetic and expressed in USD millions.
The input columns are:

year, revenue, ebitda, net_profit, total_debt, cash

## Tools

Python, Pandas, Matplotlib, openpyxl and Google Colab.

## Project status

Initial notebook prototype. Planned additions include a Streamlit
interface, consolidated validation and automated tests.

AI features are implemented with Gemini API Key. This is an educational project
and requires further validation before use in investment decisions.
