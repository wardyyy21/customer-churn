import pandas as pd
import streamlit as st

DATA_PATH = "data/WA_Fn-UseC_-Telco-Customer-Churn.csv"


@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    return df



def render_dataset():
    st.title("📊 Dataset Overview")
    df = load_data()

    # allow the user to filter the dataset using sidebar controls
    st.sidebar.subheader("Data filters")
    churn_options = st.sidebar.multiselect(
        "Churn status",
        options=df["Churn"].unique(),
        default=list(df["Churn"].unique()),
    )
    contract_options = st.sidebar.multiselect(
        "Contract type",
        options=df["Contract"].unique(),
        default=list(df["Contract"].unique()),
    )
    filtered = df[df["Churn"].isin(churn_options) & df["Contract"].isin(contract_options)]

    c1, c2, c3 = st.columns(3)
    c1.metric("Rows (filtered)", f"{filtered.shape[0]:,}")
    c2.metric("Columns", df.shape[1])
    c3.metric("Missing TotalCharges", int(df["TotalCharges"].isna().sum()))

    st.subheader("Dataset Preview")
    st.dataframe(df.head(20), use_container_width=True)

    st.subheader("Churn Distribution")
    churn_counts = filtered["Churn"].value_counts()
    st.bar_chart(churn_counts)

    st.subheader("Contract Type Distribution")
    contract_counts = filtered["Contract"].value_counts()
    st.bar_chart(contract_counts)

    st.subheader("Monthly Charges Summary (filtered)")
    st.dataframe(filtered[["MonthlyCharges", "TotalCharges", "tenure"]].describe().T, use_container_width=True)
