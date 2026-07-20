import streamlit as st
import joblib
import warnings

warnings.filterwarnings("ignore")

# ---------------- Page Configuration ----------------
st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="wide"
)

# ---------------- Custom CSS ----------------
st.markdown("""
<style>
.main{
    background-color:#F5F7FA;
}
h1{
    color:#2E86C1;
    text-align:center;
}
.stButton>button{
    width:100%;
    background-color:#2E86C1;
    color:white;
    font-size:18px;
    border-radius:10px;
    height:50px;
}
.stButton>button:hover{
    background-color:#1B4F72;
}
</style>
""", unsafe_allow_html=True)

# ---------------- Title ----------------
st.title("🏠 House Price Prediction System")

st.markdown(
"""
Predict the estimated value of a house using a Machine Learning model based on
different housing features.
"""
)

# ---------------- Sidebar ----------------
st.sidebar.title("📌 About Project")

st.sidebar.info("""
This application predicts house prices using a trained Machine Learning model.

**Technologies Used**
- Python
- Scikit-Learn
- Joblib
- Streamlit
""")

# ---------------- Input Section ----------------
st.subheader("Enter House Details")

col1, col2 = st.columns(2)

with col1:
    medInc = st.number_input("Median Income", min_value=0.0)
    houseage = st.number_input("House Age", min_value=0.0)
    avgrooms = st.number_input("Average Rooms", min_value=0.0)
    avgbed = st.number_input("Average Bedrooms", min_value=0.0)

with col2:
    population = st.number_input("Population", min_value=0.0)
    avgoccu = st.number_input("Average Occupancy", min_value=0.0)
    latitude = st.number_input("Latitude")
    longitude = st.number_input("Longitude")

st.write("")

# ---------------- Prediction ----------------
if st.button("🔍 Predict House Price"):

    model = joblib.load("hpp.pkl")

    prediction = model.predict([[
        medInc,
        houseage,
        avgrooms,
        avgbed,
        population,
        avgoccu,
        latitude,
        longitude
    ]])[0]

    price = prediction * 100000

    st.success("✅ Prediction Completed Successfully!")

    st.metric(
        label="Estimated House Price",
        value=f"${price:,.2f}"
    )

    st.balloons()

# ---------------- Footer ----------------
st.markdown("---")
st.markdown(
"<center>Developed using ❤️ Streamlit & Machine Learning</center>",
unsafe_allow_html=True
)