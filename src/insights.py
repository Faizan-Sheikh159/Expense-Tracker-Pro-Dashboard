import pandas as pd
from src.analysis import (
    get_overall_summary,
    category_analysis,
    monthly_analysis,
    payment_account_analysis,
    monthly_top_spending_category,
)


def generate_insights(df: pd.DataFrame) -> list[str]:
    insights = []

    summary = get_overall_summary(df)
    category_df = category_analysis(df, "Expense")
    monthly_df = monthly_analysis(df)
    account_df = payment_account_analysis(df, "Expense")
    top_monthly_category_df = monthly_top_spending_category(df)

    insights.append(f"Total income recorded: {summary['total_income']:.2f}")
    insights.append(f"Total expenses recorded: {summary['total_expense']:.2f}")
    insights.append(f"Net savings: {summary['net_savings']:.2f}")
    insights.append(f"Savings rate: {summary['savings_rate']:.2f}%")

    if not category_df.empty:
        top_category = category_df.iloc[0]
        insights.append(
            f"Highest spending category is '{top_category['Category_Group']}' "
            f"with total spending of {top_category['Amount']:.2f}."
        )

    if not monthly_df.empty:
        highest_expense_month = monthly_df.sort_values("Expense", ascending=False).iloc[0]
        insights.append(
            f"Highest expense month is {highest_expense_month['Year_Month']} "
            f"with expenses of {highest_expense_month['Expense']:.2f}."
        )

        highest_income_month = monthly_df.sort_values("Income", ascending=False).iloc[0]
        insights.append(
            f"Highest income month is {highest_income_month['Year_Month']} "
            f"with income of {highest_income_month['Income']:.2f}."
        )

        negative_savings = monthly_df[monthly_df["Savings"] < 0]
        if not negative_savings.empty:
            bad_months = ", ".join(negative_savings["Year_Month"].astype(str).tolist())
            insights.append(f"Negative savings detected in these months: {bad_months}.")
        else:
            insights.append("No months with negative savings were detected.")

    if not account_df.empty:
        top_account = account_df.iloc[0]
        insights.append(
            f"Most expenses were made from '{top_account['Account']}' "
            f"with total spending of {top_account['Amount']:.2f}."
        )

    if not top_monthly_category_df.empty:
        sample = top_monthly_category_df.iloc[0]
        insights.append(
            f"For {sample['Year_Month']}, the top spending category was "
            f"'{sample['Category_Group']}' ({sample['Amount']:.2f})."
        )

    return insights


def save_insights_report(df: pd.DataFrame, output_path: str = "outputs/summary_report.txt") -> None:
    insights = generate_insights(df)

    with open(output_path, "w", encoding="utf-8") as file:
        file.write("Expense Tracker Summary Report\n")
        file.write("=" * 35 + "\n\n")
        for idx, line in enumerate(insights, start=1):
            file.write(f"{idx}. {line}\n")