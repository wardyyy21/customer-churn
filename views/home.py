import streamlit as st


def render_home():
    # banner or hero image (update URL to your own asset if you have one)
    st.title("📉 Customer Churn Prediction System")
    st.subheader("Telco Customer Churn Final Project")

    st.markdown(
        """
        This system predicts whether a telecom customer is likely to **churn** or **stay**.

    
        """
    )

    col1, col2 = st.columns(2)

    with col1:
        st.info(
            "**Project Objective**\n\n"
            "Help identify customers with a high risk of churning so a company can "
            "take action earlier."
        )

    with col2:
        st.success(
            "**What this app can do**\n\n"
            "- Predict customer churn\n"
            "- Preview the dataset with filters\n"
            "- Show interactive charts\n"
            "- Explain the model used"
        )

    st.markdown("---")
    st.write(
        "Use the sidebar to open the prediction form, inspect the dataset, "
        "and review the model information."
    )
