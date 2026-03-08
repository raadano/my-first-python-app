import streamlit as st

def show_login():
    st.title("Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("Login"):
        if username and password:
            st.success(f"Welcome, {username}!")
        else:
            st.error("Please enter username and password.")
