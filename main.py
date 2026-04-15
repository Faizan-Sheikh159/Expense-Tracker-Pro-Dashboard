from src.data_cleaning import load_and_clean_data
from src.analysis import (
    get_overall_summary,
    category_analysis,
    monthly_analysis,
    payment_account_analysis,
    weekday_spending_analysis,
)
from src.insights import save_insights_report, generate_insights
from src.visualizations import (
    plot_expense_by_category,
    plot_monthly_income_vs_expense,
    plot_expense_distribution,
    plot_account_wise_expense,
    plot_weekday_spending,
)


def main():
    print("Loading and cleaning dataset...")
    df = load_and_clean_data()

    print("\nDataset Preview:")
    print(df.head())

    print("\nGenerating summary...")
    summary = get_overall_summary(df)
    for key, value in summary.items():
        print(f"{key}: {value}")

    print("\nExpense by category:")
    print(category_analysis(df, "Expense"))

    monthly_df = monthly_analysis(df)
    print("\nMonthly analysis:")
    print(monthly_df)

    print("\nAccount-wise expense:")
    print(payment_account_analysis(df, "Expense"))

    weekday_df = weekday_spending_analysis(df)
    print("\nWeekday-wise expense:")
    print(weekday_df)

    print("\nGenerating insights...")
    insights = generate_insights(df)
    for line in insights:
        print("-", line)

    print("\nSaving charts...")
    plot_expense_by_category(df)
    plot_monthly_income_vs_expense(monthly_df)
    plot_expense_distribution(df)
    plot_account_wise_expense(df)
    plot_weekday_spending(weekday_df)

    print("Saving summary report...")
    save_insights_report(df)

    print("\nDone. Check 'images/' and 'outputs/' folders.")


if __name__ == "__main__":
    main()