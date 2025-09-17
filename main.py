import streamlit as st
import pandas as pd

st.header( "Signup Page" )

with st.form("signupform"):
    user = st.text_input("Enter username:"  , placeholder="Username" , help="Your unique username.")
    password = st.text_input("Enter password:"  , placeholder="Password"  , type="password" , help="Your secure password.")
    confirmpass = st.text_input("Confirm password:"  , placeholder="Confirm Password"  , type="password" , help="Your secure password.")

    submit = st.form_submit_button("signup")

if submit:
    if user == "":
        st.error("Error! Please Enter username." )
    elif password =="":
        st.error("Error! Please Enter password." )
    elif confirmpass == "" :
        st.error("Error! Please Enter confirm password.")
    elif password != confirmpass:
        st.error("Password and confirm password not matched!")
    else:
        st.success(f"Your account has been created succcessfully!")  

# st.error("Error! Please try again."  )


# data = pd.read_csv("dataset/Flipkart_Mobiles.csv")
# st.write(data) 

# # st.line_chart(data['Original Price'] ) 

# st.page_link("main.py" , label="Home")
# st.page_link("pages/new.py" , label="New Page")
