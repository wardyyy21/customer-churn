import streamlit as st


def render_about_model():
    st.title("🤖 Model Information")

    st.markdown(
        """
        ### Training workflow used in the notebook
        - Loaded the Telco Customer Churn dataset (CSV included under `/data`)
        - Converted `TotalCharges` to numeric
        - Dropped `customerID`
        - Converted `Churn` into binary values: `Yes = 1`, `No = 0`
        - Split the data into training and testing sets
        - Applied preprocessing:
          - median imputation + scaling for numeric columns
          - most-frequent imputation + one-hot encoding for categorical columns
        - Trained:
          - Logistic Regression
          - Random Forest
        - Tuned Random Forest using `GridSearchCV`
        - Saved the best model as `final_churn_model.pkl`

        You can review the original notebook to see code samples and exploratory charts.
        """
    )

    st.markdown(
        "Dataset source: [Telco Customer Churn](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)"
    )

    st.info(
        "The deployed model should be loaded with `joblib.load()` and works best when "
        "the same `scikit-learn` version used during training is installed."
    )

    st.code(
        """import joblib
model = joblib.load('models/final_churn_model.pkl')""",
        language="python",
    )
