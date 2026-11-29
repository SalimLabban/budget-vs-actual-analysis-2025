import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
df = pd.read_csv("fpa_budget_actual_enriched.csv")
print(df.head())

financial_data = df[["Budget", "Actual", "Variance", "VariancePct"]].copy()
print(financial_data.head()) 

Test = []

Test.extend(
    financial_data.apply(
        lambda x: round(x["Actual"] - x["Budget"], 2),
        axis=1
    )
)

def validate_variance(calculated, recorded):
    return calculated.round(2).eq(recorded.round(2))

calculated_variance = pd.Series(Test, index=financial_data.index)
matches = validate_variance(calculated_variance, financial_data["Variance"])

print("Rows to update:", (~matches).sum())

financial_data.loc[~matches, "Variance"] = calculated_variance.loc[~matches]  

matches_after = validate_variance(
    calculated_variance,
    financial_data["Variance"]
)

print("Remaining mismatches:", (~matches_after).sum())  

calculated_variance_pct = financial_data["Variance"] / financial_data["Budget"]

pct_matches = np.isclose(
    calculated_variance_pct,
    financial_data["VariancePct"],
    atol=0.00001,
    rtol=0
)

print("Percentage rows to update:", (~pct_matches).sum())

df[financial_data.columns] = financial_data 
fpa_budget_actual_enriched = df

print(fpa_budget_actual_enriched.head())

account_groups = {
    "Revenue": "Revenue",
    "COGS": "COGS",
    "Payroll": "Operating Expenses",
    "Software": "Operating Expenses",
    "Travel": "Operating Expenses",
    "Facilities": "Operating Expenses",
    "Other OpEx": "Operating Expenses"
}

df["Account_Group"] = df["Account"].map(account_groups)

print(df[["Account", "Account_Group"]].drop_duplicates().to_string(index=False))

annual_summary = df.groupby("Account_Group")[["Budget", "Actual"]].sum()

print(annual_summary.round(2))

annual_summary.loc["Operating Profit"] = (
    annual_summary.loc["Revenue"]
    - annual_summary.loc["COGS"]
    - annual_summary.loc["Operating Expenses"]
)

print(annual_summary.round(2))


profit_variance = (
    annual_summary.loc["Operating Profit", "Actual"]
    - annual_summary.loc["Operating Profit", "Budget"]
)

print(f"Operating profit variance: ${profit_variance:,.2f}")  

print("Actual operating profit was " + str(profit_variance) + " $ below budget") 


annual_summary["Variance"] = annual_summary["Actual"] - annual_summary["Budget"]

print(annual_summary.round(2))

operating_expenses = df[df["Account_Group"] == "Operating Expenses"]

print(operating_expenses.head())

expense_summary = (
    operating_expenses
    .groupby(["Department", "Account"])[["Budget", "Actual", "Variance"]]
    .sum()
    .sort_values("Variance", ascending=False)
)

print(expense_summary.head(5).round(2))


monthly_overruns = operating_expenses[operating_expenses["VariancePct"] >= 0.05]

months_over_budget = (
    monthly_overruns
    .groupby(["Department", "Account"])["Month"]
    .nunique()
    .sort_values(ascending=False)
)

print(months_over_budget[months_over_budget >= 2].head(5))  

rd_payroll = operating_expenses.loc[
    (operating_expenses["Department"] == "R&D")
    & (operating_expenses["Account"] == "Payroll")
].copy()

rd_payroll["Month"] = pd.to_datetime(rd_payroll["Month"])

sns.lineplot(data=rd_payroll, x="Month", y="Budget", label="Budget")
sns.lineplot(data=rd_payroll, x="Month", y="Actual", label="Actual")

plt.title("R&D Payroll: Monthly Budget vs. Actual, 2025")
plt.ylabel("Payroll ($)")
plt.xticks(rotation=45)
plt.tight_layout()

df.to_csv("budget_actual_cleaned.csv", index=False)
print("Saved budget_actual_cleaned.csv")

summary = df[["Budget", "Actual", "Variance"]].agg(
    ["mean", "median", "min", "max"]
).T

summary["range"] = summary["max"] - summary["min"]

print(summary.round(2))
print(f"Budget–Actual correlation: {df['Budget'].corr(df['Actual']):.3f}") 

plt.figure(figsize=(9, 5))
sns.histplot(data=df, x="Variance", bins=25, color="#1E3A5F")

plt.axvline(0, color="gray", linestyle="--")
plt.title("Distribution of Budget Variances, 2025")
plt.xlabel("Actual minus Budget ($)")
plt.ylabel("Number of records")
plt.tight_layout()


plt.show()