import streamlit as st
import joblib

# load the saved model
model = joblib.load('Linear_Regression_model.pkl')

#app title
st.title('student marks prediction')
st.write('predict marks based on study hours')

#user input
study_hours = st.number_input(
    "Enter StudyHours",
    min_value=0.0,
    max_value=50.0,
    value=1.0,
    step=0.5
)

#predict button
if st.button("Predict"):
    prediction = model.predict([[study_hours]])
    st.success(f"prediction Marks:{prediction[0]:.2}")