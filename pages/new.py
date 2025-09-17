import streamlit as st

st.page_link("main.py" , label="Home")

st.header("Login Page")
name = st.text_input("Enter username:" , placeholder="Username" , help="Your username.")
password = st.text_input("Enter password:" , placeholder="Passsword" , help="Your password." ,type="password")

st.markdown("Don't have an account? [Signup here](/)")

submit = st.button("Login")


if submit:
    if name == "":
        st.error("Error! Please Enter Username.")
    elif password == "":
        st.error("Error! Please Enter Password.")
    else:
        st.success("Login Successful!")
