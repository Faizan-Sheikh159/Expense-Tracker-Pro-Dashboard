import pandas as pd


def get_overall_summary(df: pd.DataFrame) -> dict:
    income_df = df[df["Type"] == "Income"]
    expense_df = df[df["Type"] == "Expense"]

    total_income = income_df["Amount"].sum()
    total_expense = expense_df["Amount"].sum()
    net_savings = total_income - total_expense
    savings_rate = (net_savings / total_income * 100) if total_income > 0 else 0

    return {
        "total_income": round(total_income, 2),
        "total_expense": round(total_expense, 2),
        "net_savings": round(net_savings, 2),
        "savings_rate": round(savings_rate, 2),
        "transaction_count": int(len(df)),
    }


def category_analysis(df: pd.DataFrame, transaction_type: str = "Expense") -> pd.DataFrame:
    filtered = df[df["Type"] == transaction_type].copy()

    result = (
        filtered.groupby("Category_Group", as_index=False)["Amount"]
        .sum()
        .sort_values(by="Amount", ascending=False)
    )
    return result


def raw_category_analysis(df: pd.DataFrame, transaction_type: str = "Expense") -> pd.DataFrame:
    filtered = df[df["Type"] == transaction_type].copy()

    result = (
        filtered.groupby("Category", as_index=False)["Amount"]
        .sum()
        .sort_values(by="Amount", ascending=False)
    )
    return result


def monthly_analysis(df: pd.DataFrame) -> pd.DataFrame:
    result = (
        df.groupby(["Year_Month", "Type"], as_index=False)["Amount"]
        .sum()
        .pivot(index="Year_Month", columns="Type", values="Amount")
        .fillna(0)
        .reset_index()
    )

    if "Income" not in result.columns:
        result["Income"] = 0
    if "Expense" not in result.columns:
        result["Expense"] = 0

    result["Savings"] = result["Income"] - result["Expense"]
    return result


def payment_account_analysis(df: pd.DataFrame, transaction_type: str = "Expense") -> pd.DataFrame:
    filtered = df[df["Type"] == transaction_type].copy()

    result = (
        filtered.groupby("Account", as_index=False)["Amount"]
        .sum()
        .sort_values(by="Amount", ascending=False)
    )
    return result


def currency_analysis(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby(["Currency", "Type"], as_index=False)["Amount"]
        .sum()
        .sort_values(by=["Currency", "Type"])
    )


def monthly_top_spending_category(df: pd.DataFrame) -> pd.DataFrame:
    expense_df = df[df["Type"] == "Expense"].copy()

    grouped = (
        expense_df.groupby(["Year_Month", "Category_Group"], as_index=False)["Amount"]
        .sum()
    )

    idx = grouped.groupby("Year_Month")["Amount"].idxmax()
    return grouped.loc[idx].sort_values(by="Year_Month").reset_index(drop=True)


def weekday_spending_analysis(df: pd.DataFrame) -> pd.DataFrame:
    expense_df = df[df["Type"] == "Expense"].copy()

    order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

    result = expense_df.groupby("Day_Name", as_index=False)["Amount"].sum()
    result["Day_Name"] = pd.Categorical(result["Day_Name"], categories=order, ordered=True)
    result = result.sort_values("Day_Name").reset_index(drop=True)
    return result