LOAN APPROVAL PREDICTION

Project Type:
Machine Learning Classification + Streamlit

Objective:
This project predicts whether a loan application will be Approved or Rejected based on applicant information.

Dataset Features:
- Gender
- Marital_Status
- Age
- Annual_Income
- Credit_Score
- Existing_Loans
- Loan_Amount

Target:
Loan_Status
- Approved = 1
- Rejected = 0

Data Processing:
1. Checked dataset information
2. Checked missing values
3. Checked duplicate values
4. Performed EDA
5. Created charts
6. Encoded categorical features

Machine Learning Algorithm:
Decision Tree Classifier

Model Evaluation:
- Accuracy
- Classification Report
- Confusion Matrix

User Interface:
Streamlit

How to Run:
1. Install required libraries:
   pip install streamlit pandas joblib

2. Run the application:
   streamlit run loan.py

Project Files:
- loan.py → Streamlit application
- loan_approval_model.pkl → Trained ML model
- Loan_Approval_ML.ipynb → Jupyter Notebook
- Loan_Approval.csv → Dataset
- README.txt → Project information