import streamlit as st
import pandas as pd
import joblib 

##load trained model..
model=joblib.load("loan_approval_model.pkl")

## page title....
st.title("Loan Approval Prediction.")
st.write("Enter applicant details to predict loan approval.")

## Take User input....
gender=st.selectbox(
    "Gender",["Male","Female"])

m_s=st.selectbox(
    "Marital Status",["married","Single"])

age=st.number_input(
    "Age",min_value=18,value=30
)


a_i=st.number_input(
    "Annual Income",min_value=0,value=50000)

c_s=st.number_input(
    "Credit Score",min_value=300,max_value=900,value=650)

e_l=st.number_input(
    "Existing Loans",min_value=0,value=100000)

l_a=st.number_input(
    "Loan Amount",min_value=0,value=100000)

## prediction button.......
if st.button("Predict Loan Approval"):
    #encoding
    gender_value=1 if gender=="Male" else 0
    marital_value=1 if m_s=="Marride" else 0

    ## Create input Datafraame.....
    user_data=pd.DataFrame([{
        "Gender":gender_value,
        "Marital_Status":marital_value,
        "Age":age,
        "Annual_Income":a_i,
        "Credit_Score":c_s,
        "Existing_Loans":e_l,
        "Loan_Amount":l_a
}])


    ###prediction.....
    prediction=model.predict(user_data)

    ###display result....
    if prediction[0]==1:
        st.success(" Congratulation your Loan Approved!")
    else:
        st.error("Sorry,your loan is rejected.")    