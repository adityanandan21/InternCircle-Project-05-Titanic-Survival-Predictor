
import joblib
import pandas as pd
import streamlit as st

# Feature order must match Project 04
FEATURES = ["pclass", "sex", "age", "fare"]

# Load the trained model only once
@st.cache_resource
def load_model():
    return joblib.load("model.joblib")


# App heading
st.title("Titanic Survival Predictor 🚢")

st.write(
    "Enter passenger details below to estimate "
    "their chance of survival."
)

# User inputs
pclass = st.selectbox("Ticket Class", [1, 2, 3])

sex = st.radio("Sex", ["Female", "Male"])

age = st.slider("Age", 1, 80, 30)

fare = st.slider("Fare Paid", 0, 500, 30)

# Prediction button
if st.button("Predict Survival"):

    try:
        model = load_model()

        # Convert sex into the same numerical format as training
        sex_value = 1 if sex == "Female" else 0

        # Create input data in the correct feature order
        input_data = pd.DataFrame(
            [[pclass, sex_value, age, fare]],
            columns=FEATURES
        )

        # Predict survival probability
        probability = model.predict_proba(input_data)[0][1]

        st.metric(
            "Estimated Chance of Survival",
            f"{probability:.0%}"
        )

        st.caption(
            "Educational example based on historical Titanic data. "
            "This is not real-world advice."
        )

    except FileNotFoundError:
        st.error("Model file is missing. Please add model.joblib.")

    except Exception:
        st.error("Something went wrong. Please check your inputs and try again.")
