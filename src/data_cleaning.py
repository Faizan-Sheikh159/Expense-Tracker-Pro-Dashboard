import pandas as pd


def _standardize_category(category: str) -> str:
    """
    Maps raw dataset categories into cleaner portfolio-friendly groups.
    """
    if pd.isna(category):
        return "Other"

    category = str(category).strip()

    mapping = {
        "Cafe": "Food & Dining",
        "Food": "Food & Dining",
        "Groceries": "Food & Dining",
        "Restaurants": "Food & Dining",
        "Public transport": "Transport",
        "Taxi": "Transport",
        "Fuel": "Transport",
        "Car": "Transport",
        "Rent": "Housing",
        "Utilities": "Bills & Utilities",
        "Internet": "Bills & Utilities",
        "Mobile": "Bills & Utilities",
        "Health": "Healthcare",
        "Medicine": "Healthcare",
        "Entertainment": "Entertainment",
        "Shopping": "Shopping",
        "Clothes": "Shopping",
        "Salary": "Salary",
        "Freelance": "Freelance",
        "Investments": "Investments",
        "Gift": "Other Income",
        "Other": "Other",
    }

    return mapping.get(category, category)


def load_and_clean_data(
    expenses_path: str = "data/Expenses_clean.csv",
    income_path: str = "data/Income_clean.csv"
) -> pd.DataFrame:
    """
    Loads expense and income CSVs, standardizes columns, merges them,
    and creates extra features for analysis.
    """
    expenses = pd.read_csv(expenses_path)
    income = pd.read_csv(income_path)

    required_columns = ["date_time", "category", "account", "amount", "currency", "tags"]

    for col in required_columns:
        if col not in expenses.columns:
            raise ValueError(f"Missing column '{col}' in expenses dataset")
        if col not in income.columns:
            raise ValueError(f"Missing column '{col}' in income dataset")

    expenses = expenses.copy()
    income = income.copy()

    expenses["date_time"] = pd.to_datetime(expenses["date_time"], errors="coerce")
    income["date_time"] = pd.to_datetime(income["date_time"], errors="coerce")

    expenses["Type"] = "Expense"
    income["Type"] = "Income"

    expenses.rename(
        columns={
            "date_time": "Date",
            "category": "Category",
            "account": "Account",
            "amount": "Amount",
            "currency": "Currency",
            "tags": "Tags",
        },
        inplace=True,
    )

    income.rename(
        columns={
            "date_time": "Date",
            "category": "Category",
            "account": "Account",
            "amount": "Amount",
            "currency": "Currency",
            "tags": "Tags",
        },
        inplace=True,
    )

    df = pd.concat([expenses, income], ignore_index=True)

    df.dropna(subset=["Date", "Category", "Amount"], inplace=True)
    df.drop_duplicates(inplace=True)

    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")
    df.dropna(subset=["Amount"], inplace=True)
    df = df[df["Amount"] >= 0].copy()

    df["Category"] = df["Category"].astype(str).str.strip()
    df["Account"] = df["Account"].astype(str).str.strip()
    df["Currency"] = df["Currency"].astype(str).str.strip()
    df["Tags"] = df["Tags"].fillna("No Tag").astype(str).str.strip()

    df["Category_Group"] = df["Category"].apply(_standardize_category)
    df["Year"] = df["Date"].dt.year
    df["Month"] = df["Date"].dt.month
    df["Month_Name"] = df["Date"].dt.strftime("%b")
    df["Year_Month"] = df["Date"].dt.to_period("M").astype(str)
    df["Day_Name"] = df["Date"].dt.strftime("%A")

    df.sort_values(by="Date", inplace=True)
    df.reset_index(drop=True, inplace=True)

    return df