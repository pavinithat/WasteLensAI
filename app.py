import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt
from pathlib import Path
from datetime import datetime
import base64

# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "model" / "waste_category_model.pkl"
OUTPUT_DIR = BASE_DIR / "outputs"
ASSET_DIR = BASE_DIR / "assets"

OUTPUT_DIR.mkdir(exist_ok=True)

HISTORY_FILE = OUTPUT_DIR / "prediction_history.csv"
BACKGROUND_IMAGE = ASSET_DIR / "waste_background.jpg"

# ==========================================
# 2. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="WasteLensAI",
    page_icon="♻️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 3. COLOR THEMES
# ==========================================

PAGE_THEMES = {
    "Dashboard": "#176B4D",
    "Explore Categories": "#247A70",
    "Waste Prediction": "#2878A5",
    "Prediction History": "#8063A8"
}

# ==========================================
# 4. LOAD MODEL
# ==========================================

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

# ==========================================
# 5. LOAD HISTORY
# ==========================================

def load_history():

    columns = [
        "Timestamp",
        "Location",
        "Quantity",
        "Waste_Description",
        "Color",
        "Source",
        "Condition",
        "Predicted_Category"
    ]

    if HISTORY_FILE.exists():
        df = pd.read_csv(HISTORY_FILE)

        for col in columns:
            if col not in df.columns:
                df[col] = ""

        return df[columns]

    return pd.DataFrame(columns=columns)


# ==========================================
# 6. CUSTOM BACKGROUND AND UI DESIGN
# ==========================================

def get_background():

    if BACKGROUND_IMAGE.exists():

        with open(BACKGROUND_IMAGE, "rb") as image_file:
            encoded = base64.b64encode(
                image_file.read()
            ).decode()

        return (
            "linear-gradient(rgba(12,55,39,0.70), "
            "rgba(12,55,39,0.78)), "
            f"url(data:image/jpeg;base64,{encoded})"
        )

    return "linear-gradient(120deg, #124E3B, #267A59)"


def apply_design(theme):

    background = get_background()

    st.markdown(
        f"""
        <style>

        /* Main page */

        .stApp {{
            background-color: #F3F7F3;
            color: #18372B;
        }}

        /* Sidebar */

        section[data-testid="stSidebar"] {{
            background: linear-gradient(
                180deg,
                #123F32,
                #176B4D,
                #204F45
            );
        }}

        section[data-testid="stSidebar"] * {{
            color: #FFFFFF !important;
        }}

        section[data-testid="stSidebar"] div[role="radiogroup"] {{
            gap: 12px;
        }}

        section[data-testid="stSidebar"] label {{
            background: rgba(255,255,255,0.10);
            padding: 12px;
            border-radius: 10px;
        }}

        section[data-testid="stSidebar"] label:hover {{
            background: rgba(255,255,255,0.22);
        }}

        /* Hero banner */

        .hero {{
            background-image: {background};
            background-size: cover;
            background-position: center;
            padding: 45px 38px;
            border-radius: 20px;
            color: white;
            margin-bottom: 28px;
            min-height: 190px;
            box-shadow: 0 5px 18px rgba(0,0,0,0.12);
        }}

        .hero h1 {{
            color: white !important;
            font-size: 38px;
            font-weight: 800;
            margin-bottom: 8px;
        }}

        .hero p {{
            color: white !important;
            font-size: 17px;
        }}

        /* Headings */

        h1, h2, h3 {{
            color: #183F32 !important;
            font-weight: 750 !important;
        }}

        /* Metric cards */

        div[data-testid="stMetric"] {{
            background: white;
            padding: 20px;
            border-radius: 15px;
            border-left: 5px solid {theme};
            box-shadow: 0 3px 12px rgba(0,0,0,0.07);
        }}

        div[data-testid="stMetric"] label {{
            color: #426052 !important;
            font-weight: 650 !important;
        }}

        div[data-testid="stMetric"] [data-testid="stMetricValue"] {{
            color: #173F32 !important;
            font-weight: 800 !important;
        }}

        /* Category cards */

        .category-card {{
            background: white;
            padding: 22px 12px;
            border-radius: 15px;
            text-align: center;
            border-bottom: 5px solid {theme};
            min-height: 125px;
            box-shadow: 0 3px 12px rgba(0,0,0,0.06);
            margin-bottom: 12px;
        }}

        .category-card .emoji {{
            font-size: 32px;
        }}

        .category-card h4 {{
            color: #214A3A;
            margin-top: 8px;
        }}

        /* Buttons */

        .stButton > button,
        .stFormSubmitButton > button,
        .stDownloadButton > button {{
            background: {theme};
            color: white !important;
            border: none;
            border-radius: 9px;
            font-weight: 700;
            padding: 10px 22px;
        }}

        .stButton > button:hover,
        .stFormSubmitButton > button:hover,
        .stDownloadButton > button:hover {{
            background: #124E3B;
            border: none;
            color: white !important;
        }}

        /* Inputs */

        div[data-baseweb="input"],
        div[data-baseweb="select"] {{
            border-radius: 9px;
        }}

        /* Result card */

        .result-card {{
            background: #E2F4E9;
            border-left: 6px solid #238653;
            padding: 23px;
            border-radius: 13px;
            margin-top: 15px;
        }}

        .result-card h2 {{
            color: #176B4D !important;
        }}

        /* Section cards */

        .section-card {{
            background: white;
            border-radius: 15px;
            padding: 20px;
            box-shadow: 0 3px 12px rgba(0,0,0,0.06);
            margin-bottom: 15px;
        }}

        /* Dataframe */

        div[data-testid="stDataFrame"] {{
            border: 1px solid #DDE8DF;
            border-radius: 12px;
        }}

        /* Footer */

        .footer {{
            text-align: center;
            color: #60786B;
            padding: 20px;
            font-size: 13px;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# 7. SIDEBAR NAVIGATION
# ==========================================

st.sidebar.markdown(
    """
    <h1 style="color:white;">♻️ WasteLensAI</h1>
    <p style="color:#D8EDE2;">
    Smart Waste Management System
    </p>
    <hr>
    """,
    unsafe_allow_html=True
)

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Explore Categories",
        "Waste Prediction",
        "Prediction History"
    ]
)

theme = PAGE_THEMES[page]
apply_design(theme)

st.sidebar.markdown("---")
st.sidebar.caption("AI & Data Science Project")
st.sidebar.caption("WasteLensAI | 2026")


# ==========================================
# 8. COMMON HERO BANNER
# ==========================================

def show_hero():

    st.markdown(
        """
        <div class="hero">
            <h1>♻️ WasteLensAI</h1>
            <p><b>Smart Waste Classification and Management</b></p>
            <p>
            Monitor waste, explore categories and support
            a cleaner and greener environment.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# 9. WASTE CATEGORY INFORMATION
# ==========================================

categories = {
    "Plastic": {
        "emoji": "🧴",
        "description": "Plastic bottles, packaging and containers.",
        "color": "#2980B9"
    },
    "Paper": {
        "emoji": "📄",
        "description": "Newspapers, notebooks and cardboard.",
        "color": "#D4A017"
    },
    "Glass": {
        "emoji": "🍾",
        "description": "Glass bottles, jars and containers.",
        "color": "#269B78"
    },
    "Food Waste": {
        "emoji": "🍂",
        "description": "Food leftovers, fruit peels and vegetables.",
        "color": "#B7791F"
    },
    "Medical Waste": {
        "emoji": "🩺",
        "description": "Healthcare-related waste materials.",
        "color": "#D65A70"
    },
    "Electronic Waste": {
        "emoji": "💻",
        "description": "Discarded electronic devices and components.",
        "color": "#6956A5"
    },
    "Wire": {
        "emoji": "🔌",
        "description": "Electrical wires and cables.",
        "color": "#536B78"
    }
}


# ==========================================
# 10. DASHBOARD PAGE
# ==========================================

if page == "Dashboard":

    show_hero()

    st.header("📊 Waste Management Overview")

    dashboard_data = load_history()

    if not dashboard_data.empty:

        dashboard_data["Quantity"] = pd.to_numeric(
            dashboard_data["Quantity"],
            errors="coerce"
        ).fillna(0)

        total_predictions = len(dashboard_data)

        total_quantity = dashboard_data["Quantity"].sum()

        top_category = (
            dashboard_data["Predicted_Category"]
            .value_counts()
            .idxmax()
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "📋 Total Predictions",
            total_predictions
        )

        col2.metric(
            "♻️ Total Waste Quantity",
            f"{total_quantity:.2f}"
        )

        col3.metric(
            "🏆 Top Waste Category",
            top_category
        )

        st.markdown("---")

        left, right = st.columns(2)

        with left:

            st.subheader("Waste Category Distribution")

            counts = dashboard_data[
                "Predicted_Category"
            ].value_counts()

            fig, ax = plt.subplots(figsize=(8, 4))

            counts.plot(
                kind="bar",
                ax=ax,
                color="#269B78"
            )

            ax.set_xlabel("Waste Category")
            ax.set_ylabel("Number of Predictions")
            ax.tick_params(axis="x", rotation=35)
            fig.tight_layout()

            st.pyplot(fig)
            plt.close(fig)

        with right:

            st.subheader("Waste Category Percentage")

            fig, ax = plt.subplots(figsize=(7, 4))

            counts.plot(
                kind="pie",
                autopct="%1.1f%%",
                startangle=90,
                ax=ax
            )

            ax.set_ylabel("")
            fig.tight_layout()

            st.pyplot(fig)
            plt.close(fig)

        st.markdown("---")

        st.subheader("Waste Quantity by Category")

        quantity_data = dashboard_data.groupby(
            "Predicted_Category"
        )["Quantity"].sum()

        st.bar_chart(quantity_data)

        st.markdown("---")

        st.subheader("🕒 Recent Predictions")

        st.dataframe(
            dashboard_data.tail(5).iloc[::-1],
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "No predictions available yet. "
            "Visit Waste Prediction to get started."
        )

    st.markdown(
        '<div class="footer">WasteLensAI | Smart Waste Management</div>',
        unsafe_allow_html=True
    )


# ==========================================
# 11. EXPLORE CATEGORIES PAGE
# ==========================================

elif page == "Explore Categories":

    show_hero()

    st.header("🌿 Explore Waste Categories")

    st.write(
        "Learn about the seven waste categories "
        "supported by the WasteLensAI system."
    )

    category_list = list(categories.items())

    for start in range(0, len(category_list), 3):

        cols = st.columns(3)

        for col, item in zip(
            cols,
            category_list[start:start + 3]
        ):

            name, details = item

            with col:

                st.markdown(
                    f"""
                    <div class="category-card">
                        <div class="emoji">{details['emoji']}</div>
                        <h4>{name}</h4>
                        <p style="color:#52685D;">
                        {details['description']}
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

    st.markdown("---")

    st.subheader("Why Waste Classification Matters")

    col1, col2, col3 = st.columns(3)

    col1.info("♻️ Supports proper waste segregation.")
    col2.success("🌱 Encourages recycling and reuse.")
    col3.warning("🌍 Helps reduce environmental pollution.")


# ==========================================
# 12. WASTE PREDICTION PAGE
# ==========================================

elif page == "Waste Prediction":

    show_hero()

    st.header("🔍 Waste Classification")

    st.write(
        "Enter the waste details below to predict "
        "its category using the trained ML model."
    )

    try:

        model = load_model()

        with st.form("prediction_form"):

            st.subheader("Waste Information")

            col1, col2 = st.columns(2)

            with col1:

                location = st.text_input(
                    "📍 Location",
                    placeholder="Example: Coimbatore"
                )

                quantity = st.number_input(
                    "⚖️ Waste Quantity",
                    min_value=0.0,
                    value=10.0,
                    step=1.0
                )

                description = st.text_input(
                    "📝 Waste Description",
                    placeholder="Example: Plastic bottle"
                )

            with col2:

                color = st.selectbox(
                    "🎨 Waste Color",
                    [
                        "White", "Black", "Green", "Blue",
                        "Brown", "Red", "Transparent", "Other"
                    ]
                )

                source = st.selectbox(
                    "🏠 Waste Source",
                    [
                        "Household", "Office", "Shop",
                        "Restaurant", "Healthcare",
                        "School", "Industry", "Other"
                    ]
                )

                condition = st.selectbox(
                    "📦 Waste Condition",
                    [
                        "Used", "Dry", "Wet", "Broken",
                        "Damaged", "Rotten", "Reusable"
                    ]
                )

            submitted = st.form_submit_button(
                "♻️ Predict Waste Category",
                use_container_width=True
            )

        if submitted:

            if not location.strip() or not description.strip():

                st.warning(
                    "Please enter both Location and Waste Description."
                )

            else:

                input_data = pd.DataFrame([{
                    "Location": location.strip(),
                    "Quantity": quantity,
                    "Waste_Description": description.strip(),
                    "Color": color,
                    "Source": source,
                    "Condition": condition
                }])

                prediction = model.predict(input_data)[0]

                st.markdown(
                    f"""
                    <div class="result-card">
                        <h2>✅ Prediction Completed!</h2>
                        <h3>Predicted Waste Category</h3>
                        <h2>{prediction}</h2>
                        <p>Your waste details have been processed.</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                # Save history

                new_record = pd.DataFrame([{
                    "Timestamp": datetime.now().strftime(
                        "%Y-%m-%d %H:%M:%S"
                    ),
                    "Location": location.strip(),
                    "Quantity": quantity,
                    "Waste_Description": description.strip(),
                    "Color": color,
                    "Source": source,
                    "Condition": condition,
                    "Predicted_Category": prediction
                }])

                history = load_history()

                history = pd.concat(
                    [history, new_record],
                    ignore_index=True
                )

                history.to_csv(
                    HISTORY_FILE,
                    index=False
                )

                st.success(
                    "Prediction saved successfully in history!"
                )

                st.caption(
                    "Note: This is an ML model prediction, "
                    "not a verified waste inspection."
                )

    except FileNotFoundError:

        st.error(
            "Model file not found. Check "
            "model/waste_category_model.pkl"
        )

    except Exception as error:

        st.error(f"Application Error: {error}")


# ==========================================
# 13. PREDICTION HISTORY PAGE
# ==========================================

elif page == "Prediction History":

    show_hero()

    st.header("📚 Prediction History")

    history = load_history()

    if not history.empty:

        st.metric(
            "Total Saved Predictions",
            len(history)
        )

        st.markdown("---")

        search_category = st.selectbox(
            "Filter by Waste Category",
            ["All Categories"] + sorted(
                history["Predicted_Category"]
                .dropna()
                .astype(str)
                .unique()
                .tolist()
            )
        )

        filtered_data = history.copy()

        if search_category != "All Categories":

            filtered_data = filtered_data[
                filtered_data["Predicted_Category"]
                == search_category
            ]

        st.dataframe(
            filtered_data.iloc[::-1],
            use_container_width=True,
            hide_index=True
        )

        csv_data = filtered_data.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "⬇️ Download Prediction History",
            data=csv_data,
            file_name="wastelensai_prediction_history.csv",
            mime="text/csv"
        )

    else:

        st.info(
            "No prediction history found. "
            "Make a prediction first."
        )


# ==========================================
# 14. FOOTER
# ==========================================

st.markdown("---")

st.markdown(
    """
    <div class="footer">
        ♻️ <b>WasteLensAI</b><br>
        Smart Waste Classification and Management System<br>
        AI & Data Science Project | 2026
    </div>
    """,
    unsafe_allow_html=True
)