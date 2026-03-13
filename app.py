import streamlit as st
from views.home import render_home
from views.dataset import render_dataset
from views.predict import render_predict
from views.about_model import render_about_model

st.set_page_config(
    page_title="Customer Churn Prediction System",
    page_icon="📉",
    layout="wide",
    initial_sidebar_state="expanded",
)

# apply custom stylesheet from assets (adjust colors, widths, sidebar)
def local_css(file_name: str):
    with open(file_name) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# call immediately so styles are in effect
local_css("assets/style.css")

st.sidebar.title("Navigation")
# sidebar logo; prefer local file to avoid broken links when offline
import os
logo_path = "assets/logo/logo.png"
if os.path.exists(logo_path):
    st.sidebar.image(logo_path, use_column_width=True)
else:
    # fallback text if no image is present
    st.sidebar.markdown("**[Add a logo at assets/logo/logo.png]**")

page = st.sidebar.radio(
    "Go to",
    ["Home", "Predict", "Dataset", "Model Info"],
)

st.sidebar.markdown("---")
st.sidebar.caption("Final Project • Streamlit App")

if page == "Home":
    render_home()
elif page == "Predict":
    render_predict()
elif page == "Dataset":
    render_dataset()
else:
    render_about_model()
