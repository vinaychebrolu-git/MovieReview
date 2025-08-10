import streamlit as st
import requests as requests

st.title("Movie Review Classifier")

user_input = st.text_input("You can write a review here") 

# st.button("Submit")

if st.button("Submit"):
    data = {"Review": user_input}
    # print(data)

    response = requests.post("http://localhost:5000/predict", json = data)
    res = response.json()
    # print(res)

    st.title("Thank you for your review!")
    st.write(f"Prediction: {res['Prediction']}")
    st.write(f"Probability: {res['Probability']:.2f}")

col1, col2 = st.columns(2)

with col1:
    if st.button("Show Positive Reviews"):
        response = requests.get("http://localhost:5000/positive")
        reviews = response.json()
        st.write("Positive Reviews:")
        for review in reviews:
            st.write(f"- {review}")

with col2:
    if st.button("Show Negative Reviews"):
        response = requests.get("http://localhost:5000/negative")
        reviews = response.json()
        st.write("Negative Reviews:")
        for review in reviews:
            st.write(f"- {review}")