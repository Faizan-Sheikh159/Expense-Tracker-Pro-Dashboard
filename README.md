# 💳 Expense Tracker Pro Dashboard

## 📌 Overview

Expense Tracker Pro is a **data-driven financial analytics dashboard** built using Python and Streamlit.
It helps users analyze income, expenses, savings trends, and spending behavior using **real-world transaction data**.

This project simulates how modern fintech platforms like Google Pay, CRED, and Mint provide **financial insights and analytics**.

---

## 🚀 Key Features

* 📊 Real-time financial analysis dashboard
* 💰 Income, Expense & Savings tracking
* 📈 Monthly trend analysis
* 🧾 Category-wise spending insights
* 🏦 Account-wise transaction analysis
* 📅 Weekday spending patterns
* 🧠 Automated financial insights generation
* 🎯 Interactive filters (Type, Account, Currency, Year)

---

## 🧠 Problem Statement

Managing personal finances manually is difficult and inefficient.
Users often lack visibility into:

* where money is being spent
* how spending patterns change over time
* whether they are saving effectively

---

## 💡 Solution

This project provides a **centralized dashboard** that:

* processes raw financial data
* analyzes spending behavior
* visualizes trends
* generates actionable insights

---

## 🏗️ Project Architecture

```
Raw Data (CSV)
      ↓
Data Cleaning & Preprocessing
      ↓
Feature Engineering
      ↓
Data Analysis (Pandas)
      ↓
Visualization (Plotly / Seaborn)
      ↓
Insights Generation
      ↓
Streamlit Dashboard
```

---

## ⚙️ Tech Stack

* **Python**
* **Pandas & NumPy** → Data processing
* **Matplotlib & Seaborn** → Static visualization
* **Plotly** → Interactive charts
* **Streamlit** → Dashboard UI

---

## 📂 Project Structure

```
Expense-Tracker-App/
│
├── data/
│   ├── Expenses_clean.csv
│   └── Income_clean.csv
│
├── src/
│   ├── data_cleaning.py
│   ├── analysis.py
│   ├── insights.py
│   └── visualizations.py
│
├── images/
├── outputs/
│   └── summary_report.txt
│
├── app.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📊 Dataset

This project uses **real-world financial transaction data** from Kaggle.

* Expense & Income datasets
* Includes:

  * Date
  * Category
  * Account
  * Amount
  * Currency
  * Tags

---

## 🔄 Data Processing Steps

1. Load datasets
2. Clean missing values
3. Standardize categories
4. Merge income and expense data
5. Create new features:

   * Month
   * Year
   * Category groups
6. Perform analysis

---

## 📈 Dashboard Features

### 🔹 KPI Cards

* Total Income
* Total Expense
* Net Savings
* Savings Rate

### 🔹 Visualizations

* Monthly Income vs Expense vs Savings
* Expense distribution (Donut chart)
* Category-wise spending (Bar chart)
* Account-wise analysis
* Weekday spending trends

### 🔹 Insights

* Highest spending category
* Highest expense month
* Savings analysis
* Overspending detection

---

## ▶️ How to Run

### 1️⃣ Clone Repository

```bash
git clone <your-repo-link>
cd Expense-Tracker-App
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Run Dashboard

```bash
streamlit run app.py
```

---

## 📸 Screenshots

Add your dashboard screenshots here:

### Dashboard:
- ![Dashboard](./images/dashboard.png)

### Category_chart
- ![Charts](./images/category_chart.png)


---

## 📊 Sample Output

* Summary Report stored in:

```
outputs/summary_report.txt
```

* Charts saved in:

```
images/
```

---

## 🎯 Business Impact

This project demonstrates:

* Financial data analysis
* Data visualization
* Insight generation
* Real-world problem solving

Useful for roles:

* Data Analyst
* Business Analyst
* Financial Analyst

---

## 🧠 Interview Highlights

You can explain:

* Data cleaning pipeline
* Feature engineering
* Trend analysis
* Dashboard design
* Insight generation logic

---

## 🚀 Future Improvements

* 📱 Mobile app integration
* 🤖 AI-based expense prediction
* 🔔 Budget alerts
* 📊 Real-time tracking
* 💡 Recommendation system

---

## 🛠️ Troubleshooting

* ❌ Module not found → Install requirements
* ❌ Streamlit not opening → Check port
* ❌ Charts not showing → Verify dataset path

---

## 🤝 Acknowledgement

Special thanks to my mentor for guidance and support throughout this project.

---

## 📌 Author

**Faizan Sheikh**
Aspiring Data Analyst | AI Engineer

---

## ⭐ If you like this project

Give it a ⭐ on GitHub and share your feedback!
