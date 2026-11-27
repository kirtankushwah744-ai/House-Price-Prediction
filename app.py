import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# --------------------------------------------------
# Page setup
# --------------------------------------------------
st.set_page_config(
    page_title="HomeWise | House Price Prediction",
    page_icon="🏡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --------------------------------------------------
# Custom blue-white styling
# --------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap');

:root {
    --navy: #102A43;
    --blue: #1769E0;
    --blue-dark: #1154B8;
    --pale: #EAF3FF;
    --ink: #18324B;
    --muted: #62788D;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 8% 5%, rgba(23,105,224,.10), transparent 25%),
        linear-gradient(180deg, #F5F9FF 0%, #FFFFFF 55%, #F4F8FE 100%);
    color: var(--ink);
}

.block-container {
    max-width: 1160px;
    padding-top: 1.4rem;
    padding-bottom: 3rem;
}

#MainMenu, footer, header {visibility: hidden;}

.topbar {
    display:flex;
    align-items:center;
    justify-content:space-between;
    padding: 10px 2px 22px;
    border-bottom: 1px solid #DCE8F5;
    margin-bottom: 28px;
}
.brand {
    color: #102A43;
    font-family: 'Manrope', sans-serif;
    font-size: 1.35rem;
    font-weight: 800;
    letter-spacing: -.5px;
}
.brand span { color: #1769E0; }
.top-tag {
    background:#E8F1FF;
    color:#1769E0;
    border:1px solid #D4E5FF;
    border-radius:30px;
    padding:7px 13px;
    font-size:.78rem;
    font-weight:700;
}
.hero {
    background: linear-gradient(120deg, #0F3D83 0%, #1769E0 58%, #4D9BFA 100%);
    border-radius: 25px;
    padding: 36px 40px;
    color: white;
    position:relative;
    overflow:hidden;
    box-shadow: 0 18px 42px rgba(23,105,224,.18);
    margin-bottom: 28px;
}
.hero:after {
    content:"⌂";
    position:absolute;
    right:45px;
    top:-55px;
    font-size:240px;
    line-height:1;
    color:rgba(255,255,255,.09);
    font-weight:800;
}
.hero-kicker {
    color:#D6E8FF;
    font-size:.78rem;
    letter-spacing:2px;
    font-weight:800;
    text-transform:uppercase;
    margin-bottom:12px;
}
.hero h1 {
    color:white !important;
    font-family:'Manrope',sans-serif;
    font-size:clamp(2rem, 4vw, 3.15rem);
    line-height:1.12;
    letter-spacing:-1.5px;
    margin:0 0 12px 0;
    font-weight:800;
}
.hero p {
    color:#EAF3FF;
    font-size:1.02rem;
    max-width:650px;
    margin:0;
    line-height:1.65;
}
.section-heading {
    color:#102A43;
    font-family:'Manrope',sans-serif;
    font-size:1.55rem;
    font-weight:800;
    letter-spacing:-.5px;
    margin: 5px 0 4px;
}
.section-sub {
    color:#62788D;
    margin-bottom:20px;
    font-size:.94rem;
}
div[data-testid="stVerticalBlockBorderWrapper"] {
    background:rgba(255,255,255,.94);
    border:1px solid #E0EAF5;
    border-radius:20px;
    box-shadow:0 8px 26px rgba(31,74,125,.06);
}
div[data-testid="stWidgetLabel"] p,
div[data-testid="stWidgetLabel"] label,
div[data-testid="stWidgetLabel"] label p,
.stSelectbox label,
.stNumberInput label,
.stTextInput label {
    color:#183B5B !important;
    opacity:1 !important;
    font-weight:700 !important;
    font-size:.91rem !important;
}
div[data-baseweb="input"] > div,
div[data-baseweb="select"] > div {
    border-radius:11px !important;
    border:1px solid #C9DDF3 !important;
    background:#FFFFFF !important;
    color:#18324B !important;
}
div[data-baseweb="input"] input,
div[data-baseweb="select"] *,
div[data-baseweb="input"] * {
    color:#18324B !important;
}
div[data-baseweb="select"] svg {
    fill:#1769E0 !important;
}
div[data-baseweb="input"] > div:focus-within,
div[data-baseweb="select"] > div:focus-within {
    border-color:#1769E0 !important;
    box-shadow:0 0 0 2px rgba(23,105,224,.12) !important;
}
.stButton > button, .stFormSubmitButton > button {
    background:linear-gradient(100deg,#1769E0,#3287F4);
    color:white;
    border:0;
    border-radius:12px;
    padding:.72rem 1.35rem;
    min-height:48px;
    font-weight:800;
    box-shadow:0 8px 18px rgba(23,105,224,.20);
    transition:all .2s ease;
}
.stButton > button:hover, .stFormSubmitButton > button:hover {
    background:linear-gradient(100deg,#1154B8,#1769E0);
    color:white;
    transform:translateY(-1px);
    border:0;
}
.result-card {
    background:linear-gradient(120deg,#EAF4FF,#F7FBFF);
    border:1px solid #CFE2FF;
    border-radius:18px;
    padding:22px 24px;
    margin-top:18px;
}
.result-label {
    color:#42617F;
    font-weight:700;
    font-size:.88rem;
    margin-bottom:5px;
}
.result-price {
    color:#1154B8;
    font-family:'Manrope',sans-serif;
    font-weight:800;
    font-size:clamp(1.8rem,4vw,2.6rem);
    letter-spacing:-1px;
}
.result-note {
    color:#62788D;
    font-size:.82rem;
    margin-top:7px;
}
.info-card {
    background:#F5F9FF;
    border:1px solid #E0EAF5;
    border-radius:16px;
    padding:17px 18px;
    min-height:112px;
}
.info-title {
    color:#1769E0;
    font-size:.78rem;
    font-weight:800;
    letter-spacing:.8px;
    text-transform:uppercase;
    margin-bottom:7px;
}
.info-copy {
    color:#38546D;
    font-size:.9rem;
    line-height:1.5;
}
.footer {
    border-top:1px solid #DFE9F4;
    margin-top:36px;
    padding-top:18px;
    color:#71869A;
    font-size:.8rem;
    text-align:center;
}
@media (max-width: 700px) {
    .hero {padding:27px 23px; border-radius:18px;}
    .hero:after {right:5px; font-size:150px; top:-20px;}
    .block-container {padding-left:1rem; padding-right:1rem;}
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Load trained model
# --------------------------------------------------
model_path = Path(__file__).with_name("house_price_model.pkl")

try:
    model = joblib.load(model_path)
except FileNotFoundError:
    st.error(
        "Model file not found. Please keep house_price_model.pkl "
        "in the same folder as app.py."
    )
    st.stop()
except Exception as error:
    st.error(f"Could not load the trained model: {error}")
    st.stop()

# --------------------------------------------------
# Header and hero
# --------------------------------------------------
st.markdown("""
<div class="topbar">
    <div class="brand">Home<span>Wise</span> 🏡</div>
    <div class="top-tag">MACHINE LEARNING PROJECT</div>
</div>

<div class="hero">
    <div class="hero-kicker">Smart property insights</div>
    <h1>Find your home's<br>estimated value.</h1>
    <p>
        Enter a few details about your property and let our machine
        learning model estimate its price in seconds.
    </p>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Input form
# --------------------------------------------------
left, right = st.columns([1.65, 1], gap="large")

with left:
    st.markdown('<div class="section-heading">Property details</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-sub">Fill in the details below to get an estimated price.</div>',
        unsafe_allow_html=True
    )

    with st.container(border=True):
        with st.form("house_details_form"):
            st.markdown("**Basic information**")
            c1, c2 = st.columns(2)

            with c1:
                area = st.number_input(
                    "House area (sq. ft.)",
                    min_value=100,
                    value=1200,
                    step=50
                )
                bedrooms = st.selectbox("Bedrooms", [1, 2, 3, 4, 5, 6], index=1)

            with c2:
                bathrooms = st.selectbox("Bathrooms", [1, 2, 3, 4], index=0)
                stories = st.selectbox("Stories", [1, 2, 3, 4], index=0)

            st.divider()
            st.markdown("**Property features**")
            c3, c4 = st.columns(2)

            with c3:
                mainroad = st.selectbox("Main road access", ["yes", "no"])
                guestroom = st.selectbox("Guest room", ["yes", "no"])
                basement = st.selectbox("Basement", ["yes", "no"])
                hotwaterheating = st.selectbox("Hot water heating", ["yes", "no"])

            with c4:
                airconditioning = st.selectbox("Air conditioning", ["yes", "no"])
                parking = st.selectbox("Parking spaces", [0, 1, 2, 3])
                prefarea = st.selectbox("Preferred area", ["yes", "no"])
                furnishingstatus = st.selectbox(
                    "Furnishing status",
                    ["furnished", "semi-furnished", "unfurnished"]
                )

            submitted = st.form_submit_button(
                "✨  Predict house price",
                use_container_width=True
            )

with right:
    st.markdown('<div class="section-heading">How it works</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-sub">A simple, data-driven estimate.</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="info-card">
        <div class="info-title">01 · Add details</div>
        <div class="info-copy">Enter the area, rooms, facilities and furnishing status of the house.</div>
    </div>
    <br>
    <div class="info-card">
        <div class="info-title">02 · Machine learning</div>
        <div class="info-copy">The trained prediction model analyses the details you provide.</div>
    </div>
    <br>
    <div class="info-card">
        <div class="info-title">03 · Get estimate</div>
        <div class="info-copy">View the estimated house price instantly on this page.</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.caption("Model: Random Forest Regression")
    st.caption("Output: Estimated price based on the training dataset")

# --------------------------------------------------
# Prediction result
# --------------------------------------------------
if submitted:
    input_data = pd.DataFrame([{
        "area": area,
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "stories": stories,
        "mainroad": mainroad,
        "guestroom": guestroom,
        "basement": basement,
        "hotwaterheating": hotwaterheating,
        "airconditioning": airconditioning,
        "parking": parking,
        "prefarea": prefarea,
        "furnishingstatus": furnishingstatus
    }])

    try:
        prediction = float(model.predict(input_data)[0])
        st.markdown(f"""
        <div class="result-card">
            <div class="result-label">Your estimated house price</div>
            <div class="result-price">₹ {prediction:,.0f}</div>
            <div class="result-note">
                This is a machine-learning estimate, not an official property valuation.
            </div>
        </div>
        """, unsafe_allow_html=True)
    except Exception as error:
        st.error(f"Prediction could not be completed: {error}")

# --------------------------------------------------
# Footer
# --------------------------------------------------
st.markdown("""
<div class="footer">
    HomeWise · House Price Prediction · Built with Python, Streamlit and Machine Learning
</div>
""", unsafe_allow_html=True)
st.markdown("---")
st.markdown("---")
st.markdown("### 👨‍💻 Project Team")

st.markdown("""
- Goutam Patidar
- Kirtan Kushwah
- Gaurav Katkar
- Jatin Jaiswal
""")