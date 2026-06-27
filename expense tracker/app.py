import streamlit as st
import pandas as pd
import os
import datetime
import matplotlib.pyplot as plt

# ------------------ CONFIG ------------------
FILE = "data.csv"

# Create file if not exists
if not os.path.exists(FILE):
    df = pd.DataFrame(columns=["date", "type", "category", "amount"])
    df.to_csv(FILE, index=False)

st.title("💰 Expense Tracker App")

# ------------------ INPUT SECTION ------------------
st.header("Add Transaction")

date = st.date_input("Select Date", datetime.date.today())
type_ = st.selectbox("Type", ["Income", "Expense"])
category = st.text_input("Category")
amount = st.number_input("Amount", min_value=0.0)

if st.button("Add Transaction"):
    if category == "":
        st.error("Please enter category")
    else:
        new_data = pd.DataFrame([[date, type_, category, amount]],
                                columns=["date", "type", "category", "amount"])

        df = pd.read_csv(FILE)
        df = pd.concat([df, new_data], ignore_index=True)
        df.to_csv(FILE, index=False)

        st.success("Transaction Added!")

# ------------------ LOAD DATA ------------------
df = pd.read_csv(FILE)

st.header("All Transactions")
st.dataframe(df)

# ------------------ BALANCE ------------------
income = df[df["type"] == "Income"]["amount"].sum()
expense = df[df["type"] == "Expense"]["amount"].sum()
balance = income - expense

st.subheader("📊 Summary")
col1, col2, col3 = st.columns(3)

col1.metric("Income", income)
col2.metric("Expense", expense)
col3.metric("Balance", balance)

# ------------------ DELETE TRANSACTION ------------------
st.header("🗑️ Delete Transaction")

delete_index = st.number_input("Enter row index to delete", min_value=0, step=1)

if st.button("Delete Row"):
    if len(df) > 0 and delete_index < len(df):
        df = df.drop(delete_index)
        df.to_csv(FILE, index=False)
        st.success("Row deleted successfully!")
    else:
        st.error("Invalid index")

# ------------------ PIE CHART ------------------
st.header("📊 Income vs Expense Chart")

fig, ax = plt.subplots()

ax.pie(
    [income, expense],
    labels=["Income", "Expense"],
    autopct="%1.1f%%"
)

st.pyplot(fig)

# ------------------ CATEGORY WISE BAR CHART ------------------
st.header("📊 Category-wise Expense")

expense_df = df[df["type"] == "Expense"]

if not expense_df.empty:
    category_sum = expense_df.groupby("category")["amount"].sum()
    st.bar_chart(category_sum)
else:
    st.info("No expense data available")