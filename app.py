import pandas as pd
import streamlit as st

st.title("Financial Analyst Copilot")
st.write("Upload annual financial data or explore the synthetic sample.")
st.caption("Use one company, currency and unit throughout.")

sample = pd.DataFrame({
    "year": [2022, 2023, 2024, 2025],
    "revenue": [100, 120, 135, 162],
    "ebitda": [20, 27, 32, 39],
    "net_profit": [10, 14, 17, 22],
    "total_debt": [50, 55, 52, 48],
    "cash": [10, 12, 14, 16],
})

st.download_button(
    "Download synthetic sample",
    sample.to_csv(index=False),
    "sample_financials.csv",
    "text/csv",
)

uploaded_file = st.file_uploader(
    "Upload CSV or Excel",
    type=["csv", "xlsx"],
)

try:
    if uploaded_file is None:
        financials = sample.copy()
        st.info("Showing synthetic sample data in USD millions.")
    elif uploaded_file.name.lower().endswith(".csv"):
        financials = pd.read_csv(uploaded_file)
    else:
        financials = pd.read_excel(uploaded_file, engine="openpyxl")
except Exception:
    st.error("Could not read this file. Please use the sample layout.")
    st.stop()

required_columns = list(sample.columns)

if not all(column in financials.columns for column in required_columns):
    st.error("Required columns: " + ", ".join(required_columns))
    st.stop()

try:
    financials = financials[required_columns].apply(
        pd.to_numeric, errors="raise"
    )
except (ValueError, TypeError):
    st.error("All financial inputs must be numbers.")
    st.stop()

if financials.empty or financials.isna().any().any():
    st.error("Please provide financial rows with no missing inputs.")
    st.stop()

if financials.isin([float("inf"), float("-inf")]).any().any():
    st.error("Inputs must contain finite numbers.")
    st.stop()

if (financials["year"] % 1 != 0).any():
    st.error("Years must be whole numbers.")
    st.stop()

financials["year"] = financials["year"].astype(int)
financials = financials.sort_values("year").copy()

if financials["year"].duplicated().any():
    st.error("Each year must appear only once.")
    st.stop()

if not financials["year"].diff().dropna().eq(1).all():
    st.error("Years must be consecutive for annual growth.")
    st.stop()

if (financials[["revenue", "total_debt", "cash"]] < 0).any().any():
    st.error("Revenue, debt and cash must be non-negative.")
    st.stop()

revenue = financials["revenue"]
usable_revenue = revenue.where(revenue != 0)
previous_revenue = revenue.shift(1)
positive_ebitda = financials["ebitda"].where(financials["ebitda"] > 0)

financials["revenue_growth"] = (
    revenue / previous_revenue.where(previous_revenue != 0) - 1
)
financials["ebitda_margin"] = financials["ebitda"] / usable_revenue
financials["net_profit_margin"] = financials["net_profit"] / usable_revenue
financials["net_debt"] = financials["total_debt"] - financials["cash"]
financials["debt_to_ebitda"] = financials["total_debt"] / positive_ebitda
financials["net_debt_to_ebitda"] = financials["net_debt"] / positive_ebitda

st.subheader("Financial results")
st.dataframe(
    financials.style.format({
        "year": "{:.0f}",
        "revenue_growth": "{:.1%}",
        "ebitda_margin": "{:.1%}",
        "net_profit_margin": "{:.1%}",
        "debt_to_ebitda": "{:.2f}x",
        "net_debt_to_ebitda": "{:.2f}x",
    }, na_rep="N/A")
)

history = financials.set_index("year")

st.subheader("Revenue and profit trends")
st.line_chart(history[["revenue", "ebitda", "net_profit"]])

st.subheader("Profit margins (%)")
st.line_chart(history[["ebitda_margin", "net_profit_margin"]] * 100)

st.subheader("Leverage (x)")
st.line_chart(history[["debt_to_ebitda", "net_debt_to_ebitda"]])

st.download_button(
    "Download calculated results",
    financials.to_csv(index=False),
    "financial_analysis.csv",
    "text/csv",
)

st.caption(
    "N/A means no preceding year or a zero revenue denominator. "
    "Leverage is N/A when EBITDA is zero or negative. "
    "Excel files must use the first worksheet with headings in row one. "
    "Educational prototype; no AI features yet."
)
