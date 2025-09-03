
# ---------------- Streamlit App ----------------
import streamlit as st
from main import Bank

st.set_page_config(page_title="Simple Bank App", layout="centered")
st.title("🏦 Streamlit Bank System")

menu = st.sidebar.selectbox("Choose Action", [
    "Create Account", "Deposit", "Withdraw", "Show Details", "Update Info", "Delete Account"
])

bank = Bank()

if menu == "Create Account":
    st.subheader("➕ Create New Account")
    name = st.text_input("Name")
    age = st.number_input("Age", min_value=1, step=1)
    email = st.text_input("Email")
    pin = st.text_input("PIN (4 digits)", type="password")

    if st.button("Create"):
        if name and email and pin:
            result = bank.Createaccount(name, age, email, pin)
            if isinstance(result, dict):
                st.success("✅ Account created successfully!")
                st.json(result)
            else:
                st.error(result)
        else:
            st.warning("Please fill all fields.")

elif menu == "Deposit":
    st.subheader("💰 Deposit Money")
    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1, step=1)

    if st.button("Deposit"):
        if acc and pin:
            st.info(bank.depositmoney(acc, int(pin), amount))

elif menu == "Withdraw":
    st.subheader("💸 Withdraw Money")
    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1, step=1)

    if st.button("Withdraw"):
        if acc and pin:
            st.info(bank.withdrawmoney(acc, int(pin), amount))

elif menu == "Show Details":
    st.subheader("📋 Account Details")
    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Show"):
        details = bank.showdetails(acc, int(pin))
        if isinstance(details, dict):
            st.json(details)
        else:
            st.error(details)

elif menu == "Update Info":
    st.subheader("✏️ Update Account Info")
    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    new_name = st.text_input("New Name (leave empty if no change)")
    new_email = st.text_input("New Email (leave empty if no change)")
    new_pin = st.text_input("New PIN (4 digits, leave empty if no change)", type="password")

    if st.button("Update"):
        st.info(bank.updatedetails(acc, int(pin), new_name, new_email, new_pin))

elif menu == "Delete Account":
    st.subheader("🗑️ Delete Account")
    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Delete"):
        st.warning(bank.Delete(acc, int(pin)))