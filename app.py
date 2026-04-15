import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from src.data_cleaning import load_and_clean_data
from src.analysis import (
    get_overall_summary,
    category_analysis,
    raw_category_analysis,
    monthly_analysis,
    payment_account_analysis,
    weekday_spending_analysis,
)
from src.insights import generate_insights

st.set_page_config(
    page_title="Expense Tracker Pro Dashboard",
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="expanded"
)


@st.cache_data
def get_data():
    return load_and_clean_data()


df = get_data()

# -----------------------------
# Custom CSS
# -----------------------------
st.markdown("""
<style>
    .main {
        background: linear-gradient(180deg, #081122 0%, #0b172a 100%);
    }

    .block-container {
        padding-top: 2.8rem;
        padding-bottom: 1rem;
        max-width: 95%;
    }

    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #07101f 0%, #0d1b2a 100%);
        border-right: 1px solid rgba(255,255,255,0.08);
    }

    .dashboard-title {
    font-size: 2.4rem;
    font-weight: 700;
    color: #f8fafc;
    margin-bottom: 0.4rem;
    line-height: 1.25;
    padding-top: 0.2rem;
}

    .dashboard-subtitle {
        font-size: 1rem;
        color: #94a3b8;
        margin-bottom: 1.5rem;
    }

    .metric-card {
        background: rgba(15, 23, 42, 0.95);
        border: 1px solid rgba(255,255,255,0.08);
        padding: 18px;
        border-radius: 18px;
        box-shadow: 0 8px 24px rgba(0,0,0,0.25);
    }

    .metric-label {
        color: #94a3b8;
        font-size: 0.9rem;
        margin-bottom: 6px;
    }

    .metric-value {
        color: #f8fafc;
        font-size: 1.8rem;
        font-weight: 700;
    }

    .section-card {
        background: rgba(15, 23, 42, 0.92);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 20px;
        padding: 18px;
        box-shadow: 0 8px 24px rgba(0,0,0,0.22);
        margin-top: 12px;
    }

    .section-title {
        color: #f8fafc;
        font-size: 1.1rem;
        font-weight: 600;
        margin-bottom: 10px;
    }

    .insight-box {
        background: linear-gradient(135deg, rgba(30,41,59,0.95), rgba(15,23,42,0.95));
        border-left: 4px solid #22c55e;
        padding: 14px 16px;
        border-radius: 14px;
        color: #e2e8f0;
        margin-bottom: 10px;
    }

    div[data-testid="stDataFrame"] {
        border-radius: 16px;
        overflow: hidden;
        border: 1px solid rgba(255,255,255,0.08);
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
    }

    .stTabs [data-baseweb="tab"] {
        background-color: rgba(15, 23, 42, 0.8);
        border-radius: 12px;
        padding: 10px 18px;
        color: #cbd5e1;
    }

    .stTabs [aria-selected="true"] {
        background-color: #1d4ed8 !important;
        color: white !important;
    }
</style>
""", unsafe_allow_html=True)

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.markdown("## 💳 Expense Tracker Pro")
st.sidebar.caption("Professional financial analytics dashboard")

type_filter = st.sidebar.multiselect(
    "Transaction Type",
    options=sorted(df["Type"].unique()),
    default=sorted(df["Type"].unique())
)

account_filter = st.sidebar.multiselect(
    "Account",
    options=sorted(df["Account"].unique()),
    default=sorted(df["Account"].unique())
)

currency_filter = st.sidebar.multiselect(
    "Currency",
    options=sorted(df["Currency"].unique()),
    default=sorted(df["Currency"].unique())
)

year_filter = st.sidebar.multiselect(
    "Year",
    options=sorted(df["Year"].dropna().unique()),
    default=sorted(df["Year"].dropna().unique())
)

filtered_df = df[
    (df["Type"].isin(type_filter)) &
    (df["Account"].isin(account_filter)) &
    (df["Currency"].isin(currency_filter)) &
    (df["Year"].isin(year_filter))
].copy()

summary = get_overall_summary(filtered_df)

# -----------------------------
# Header
# -----------------------------
st.markdown('<div class="dashboard-title">Expense Tracker Pro Dashboard</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="dashboard-subtitle">Track income, expenses, savings trends, category behavior, and financial insights from real transaction data.</div>',
    unsafe_allow_html=True
)

# -----------------------------
# KPI Cards
# -----------------------------
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Total Income</div>
            <div class="metric-value">{summary['total_income']:.2f}</div>
        </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Total Expense</div>
            <div class="metric-value">{summary['total_expense']:.2f}</div>
        </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Net Savings</div>
            <div class="metric-value">{summary['net_savings']:.2f}</div>
        </div>
    """, unsafe_allow_html=True)

with c4:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Savings Rate</div>
            <div class="metric-value">{summary['savings_rate']:.2f}%</div>
        </div>
    """, unsafe_allow_html=True)

# -----------------------------
# Tabs
# -----------------------------
tab1, tab2, tab3, tab4 = st.tabs(["📈 Overview", "📂 Category Analysis", "🏦 Accounts & Patterns", "🧠 Insights"])

# -----------------------------
# Tab 1: Overview
# -----------------------------
with tab1:
    monthly_df = monthly_analysis(filtered_df)

    left, right = st.columns([2, 1])

    with left:
        st.markdown('<div class="section-card"><div class="section-title">Monthly Income vs Expense vs Savings</div>', unsafe_allow_html=True)

        if not monthly_df.empty:
            fig_line = go.Figure()
            fig_line.add_trace(go.Scatter(
                x=monthly_df["Year_Month"], y=monthly_df["Income"],
                mode="lines+markers", name="Income"
            ))
            fig_line.add_trace(go.Scatter(
                x=monthly_df["Year_Month"], y=monthly_df["Expense"],
                mode="lines+markers", name="Expense"
            ))
            fig_line.add_trace(go.Scatter(
                x=monthly_df["Year_Month"], y=monthly_df["Savings"],
                mode="lines+markers", name="Savings"
            ))

            fig_line.update_layout(
                template="plotly_dark",
                height=420,
                margin=dict(l=20, r=20, t=20, b=20),
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                xaxis_title="Month",
                yaxis_title="Amount",
                legend_title=""
            )
            st.plotly_chart(fig_line, use_container_width=True)
        else:
            st.info("No monthly data available.")
        st.markdown("</div>", unsafe_allow_html=True)

    with right:
        st.markdown('<div class="section-card"><div class="section-title">Transaction Split</div>', unsafe_allow_html=True)
        type_summary = filtered_df.groupby("Type", as_index=False)["Amount"].sum()

        if not type_summary.empty:
            fig_donut = px.pie(
                type_summary,
                names="Type",
                values="Amount",
                hole=0.65
            )
            fig_donut.update_layout(
                template="plotly_dark",
                height=420,
                margin=dict(l=10, r=10, t=20, b=20),
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                showlegend=True
            )
            st.plotly_chart(fig_donut, use_container_width=True)
        else:
            st.info("No data available.")
        st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------
# Tab 2: Category Analysis
# -----------------------------
with tab2:
    col_a, col_b = st.columns(2)

    expense_category_df = category_analysis(filtered_df, "Expense")
    raw_expense_df = raw_category_analysis(filtered_df, "Expense")

    with col_a:
        st.markdown('<div class="section-card"><div class="section-title">Expense by Category Group</div>', unsafe_allow_html=True)
        if not expense_category_df.empty:
            fig_bar = px.bar(
                expense_category_df,
                x="Amount",
                y="Category_Group",
                orientation="h"
            )
            fig_bar.update_layout(
                template="plotly_dark",
                height=450,
                margin=dict(l=10, r=10, t=20, b=20),
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                yaxis_title="",
                xaxis_title="Amount"
            )
            st.plotly_chart(fig_bar, use_container_width=True)
        else:
            st.info("No expense category data available.")
        st.markdown("</div>", unsafe_allow_html=True)

    with col_b:
        st.markdown('<div class="section-card"><div class="section-title">Raw Expense Categories</div>', unsafe_allow_html=True)
        st.dataframe(raw_expense_df, use_container_width=True, height=450)
        st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------
# Tab 3: Accounts & Patterns
# -----------------------------
with tab3:
    col_c, col_d = st.columns(2)

    account_df = payment_account_analysis(filtered_df, "Expense")
    weekday_df = weekday_spending_analysis(filtered_df)

    with col_c:
        st.markdown('<div class="section-card"><div class="section-title">Account-wise Expense</div>', unsafe_allow_html=True)
        if not account_df.empty:
            fig_account = px.bar(account_df, x="Account", y="Amount")
            fig_account.update_layout(
                template="plotly_dark",
                height=420,
                margin=dict(l=10, r=10, t=20, b=20),
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)"
            )
            st.plotly_chart(fig_account, use_container_width=True)
        else:
            st.info("No account-wise expense data available.")
        st.markdown("</div>", unsafe_allow_html=True)

    with col_d:
        st.markdown('<div class="section-card"><div class="section-title">Weekday-wise Spending</div>', unsafe_allow_html=True)
        if not weekday_df.empty:
            fig_weekday = px.line(
                weekday_df,
                x="Day_Name",
                y="Amount",
                markers=True
            )
            fig_weekday.update_layout(
                template="plotly_dark",
                height=420,
                margin=dict(l=10, r=10, t=20, b=20),
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                xaxis_title="Day",
                yaxis_title="Amount"
            )
            st.plotly_chart(fig_weekday, use_container_width=True)
        else:
            st.info("No weekday spending data available.")
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="section-card"><div class="section-title">Filtered Dataset Preview</div>', unsafe_allow_html=True)
    st.dataframe(filtered_df, use_container_width=True, height=350)
    st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------
# Tab 4: Insights
# -----------------------------
with tab4:
    st.markdown('<div class="section-card"><div class="section-title">Generated Financial Insights</div>', unsafe_allow_html=True)

    insights = generate_insights(filtered_df)

    for item in insights:
        st.markdown(f'<div class="insight-box">• {item}</div>', unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)