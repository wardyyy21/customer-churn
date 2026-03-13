import pandas as pd
import streamlit as st
import joblib

MODEL_PATH = "models/final_churn_model.pkl"


@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)



def build_input_frame(inputs):
    df = pd.DataFrame([inputs])
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    return df



def render_predict():
    st.title("🧾 Churn Prediction")
    st.write("Enter customer information below to predict whether the customer will churn.")

    with st.form("prediction_form"):
        # group related fields inside expanders for clarity
        with st.expander("Personal / Account info", expanded=True):
            c1, c2 = st.columns(2)
            with c1:
                gender = st.selectbox("Gender", ["Female", "Male"], help="Customer's gender")
                senior = st.selectbox("Senior Citizen", [0, 1], help="1 = yes, 0 = no")
                partner = st.selectbox("Partner", ["Yes", "No"], help="Does the customer have a partner?")
                dependents = st.selectbox("Dependents", ["Yes", "No"], help="Does the customer have dependents?")
                tenure = st.number_input(
                    "Tenure (months)", min_value=0, max_value=100, value=12,
                    help="Number of months the customer has stayed with the company"
                )
            with c2:
                phone = st.selectbox("Phone Service", ["Yes", "No"], help="Primary phone service")
                lines = st.selectbox("Multiple Lines", ["No", "Yes", "No phone service"], help="Multiple phone line options")

        with st.expander("Internet & add‑ons", expanded=True):
            internet = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"], help="Type of internet service")
            online_security = st.selectbox("Online Security", ["Yes", "No", "No internet service"], help="Security add-on")
            online_backup = st.selectbox("Online Backup", ["Yes", "No", "No internet service"], help="Backup service")
            device_protection = st.selectbox("Device Protection", ["Yes", "No", "No internet service"], help="Protection plan")
            tech_support = st.selectbox("Tech Support", ["Yes", "No", "No internet service"], help="Technical support service")
            streaming_tv = st.selectbox("Streaming TV", ["Yes", "No", "No internet service"], help="TV streaming package")
            streaming_movies = st.selectbox("Streaming Movies", ["Yes", "No", "No internet service"], help="Movie streaming package")

        with st.expander("Billing", expanded=True):
            contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"], help="Duration of contract")
            paperless = st.selectbox("Paperless Billing", ["Yes", "No"], help="Paperless billing option")
            payment = st.selectbox(
                "Payment Method",
                [
                    "Electronic check",
                    "Mailed check",
                    "Bank transfer (automatic)",
                    "Credit card (automatic)",
                ],
                help="How the customer pays their bill"
            )
            monthly_charges = st.number_input("Monthly Charges", min_value=0.0, value=70.0, step=0.1)
            total_charges = st.number_input("Total Charges", min_value=0.0, value=850.0, step=0.1)

        submitted = st.form_submit_button("Predict")

    if submitted:
        input_data = {
            "gender": gender,
            "SeniorCitizen": senior,
            "Partner": partner,
            "Dependents": dependents,
            "tenure": tenure,
            "PhoneService": phone,
            "MultipleLines": lines,
            "InternetService": internet,
            "OnlineSecurity": online_security,
            "OnlineBackup": online_backup,
            "DeviceProtection": device_protection,
            "TechSupport": tech_support,
            "StreamingTV": streaming_tv,
            "StreamingMovies": streaming_movies,
            "Contract": contract,
            "PaperlessBilling": paperless,
            "PaymentMethod": payment,
            "MonthlyCharges": monthly_charges,
            "TotalCharges": total_charges,
        }

        try:
            model = load_model()
            features = build_input_frame(input_data)
            prediction = model.predict(features)[0]
            probabilities = model.predict_proba(features)[0]
            churn_probability = float(probabilities[1])
            stay_probability = float(probabilities[0])

            st.subheader("Prediction Result")
            colp, cols = st.columns(2)
            with colp:
                if prediction == 1:
                    st.error(f"This customer is likely to churn.")
                    churn_value = churn_probability
                else:
                    st.success(f"This customer is likely to stay.")
                    churn_value = churn_probability
            with cols:
                # show probabilities as metrics
                st.metric("Churn Probability", f"{churn_probability:.2%}")
                st.metric("Stay Probability", f"{stay_probability:.2%}")

            st.progress(churn_probability)
            st.dataframe(features, use_container_width=True)

        except Exception as exc:
            st.error(
                "The model could not be loaded or used for prediction. "
                "This usually happens when the installed scikit-learn version does not match the version used to create the `.pkl` file."
            )
            st.exception(exc)
