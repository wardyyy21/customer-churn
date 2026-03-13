# Customer Churn Prediction System

A Streamlit final project based on the Telco Customer Churn dataset.

## Project structure

```text
streamlit-app-customer-churn/
│── app.py
│── requirements.txt
│── README.md
│── data/
│   └── WA_Fn-UseC_-Telco-Customer-Churn.csv
│── models/
│   └── final_churn_model.pkl
│── views/
│   ├── home.py
│   ├── predict.py
│   ├── dataset.py
│   └── about_model.py
```

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

### Notes on the improved interface

* The sidebar now displays a placeholder logo and is expanded by default.
* Dataset page features interactive filters for churn status and contract type; charts and previews update accordingly.
* Prediction form is organized into collapsible sections with help text, and results are shown using metrics and progress bars.
* Custom styling is applied via `assets/style.css`, and a Streamlit theme is configured in `.streamlit/config.toml`.
* You can replace the placeholder images/links with your own assets for branding.

## Important note

The model file was saved with `joblib` and should be loaded using:

```python
import joblib
model = joblib.load("models/final_churn_model.pkl")
```

To avoid compatibility errors, install the same scikit-learn version used in training.
