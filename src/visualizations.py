import os
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

sns.set_theme(style="whitegrid")


def ensure_folder(folder_path: str) -> None:
    os.makedirs(folder_path, exist_ok=True)


def plot_expense_by_category(df: pd.DataFrame, save_path: str = "images/expense_by_category.png") -> None:
    ensure_folder("images")
    expense_df = df[df["Type"] == "Expense"].copy()

    category_totals = (
        expense_df.groupby("Category_Group", as_index=False)["Amount"]
        .sum()
        .sort_values(by="Amount", ascending=False)
    )

    plt.figure(figsize=(10, 6))
    sns.barplot(data=category_totals, x="Amount", y="Category_Group")
    plt.title("Expense by Category")
    plt.xlabel("Amount")
    plt.ylabel("Category")
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()


def plot_monthly_income_vs_expense(monthly_df: pd.DataFrame, save_path: str = "images/monthly_income_vs_expense.png") -> None:
    ensure_folder("images")

    plt.figure(figsize=(11, 6))
    plt.plot(monthly_df["Year_Month"], monthly_df["Income"], marker="o", label="Income")
    plt.plot(monthly_df["Year_Month"], monthly_df["Expense"], marker="o", label="Expense")
    plt.plot(monthly_df["Year_Month"], monthly_df["Savings"], marker="o", label="Savings")
    plt.title("Monthly Income vs Expense vs Savings")
    plt.xlabel("Year-Month")
    plt.ylabel("Amount")
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()


def plot_expense_distribution(df: pd.DataFrame, save_path: str = "images/expense_distribution.png") -> None:
    ensure_folder("images")
    expense_df = df[df["Type"] == "Expense"].copy()

    category_totals = (
        expense_df.groupby("Category_Group", as_index=False)["Amount"]
        .sum()
        .sort_values(by="Amount", ascending=False)
    )

    plt.figure(figsize=(8, 8))
    plt.pie(
        category_totals["Amount"],
        labels=category_totals["Category_Group"],
        autopct="%1.1f%%",
        startangle=140,
    )
    plt.title("Expense Distribution by Category")
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()


def plot_account_wise_expense(df: pd.DataFrame, save_path: str = "images/account_wise_expense.png") -> None:
    ensure_folder("images")
    expense_df = df[df["Type"] == "Expense"].copy()

    account_totals = (
        expense_df.groupby("Account", as_index=False)["Amount"]
        .sum()
        .sort_values(by="Amount", ascending=False)
    )

    plt.figure(figsize=(8, 5))
    sns.barplot(data=account_totals, x="Account", y="Amount")
    plt.title("Account-wise Expense")
    plt.xlabel("Account")
    plt.ylabel("Amount")
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()


def plot_weekday_spending(weekday_df: pd.DataFrame, save_path: str = "images/weekday_spending.png") -> None:
    ensure_folder("images")

    plt.figure(figsize=(9, 5))
    sns.barplot(data=weekday_df, x="Day_Name", y="Amount")
    plt.title("Weekday-wise Spending")
    plt.xlabel("Day")
    plt.ylabel("Amount")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()