import streamlit as st
import requests
import time

st.set_page_config(
    page_title="Breast Cancer Prediction",
    page_icon="🩺",
    layout="wide"
)

# ===================== CSS =====================
st.markdown("""
<style>
.main {
    background-color: #f5f7fa;
}

.title {
    text-align:center;
    color:#0E76A8;
    font-size:40px;
    font-weight:bold;
}

.card {
    background-color:white;
    padding:20px;
    border-radius:15px;
    box-shadow:0px 0px 15px rgba(0,0,0,0.1);
}
</style>
""", unsafe_allow_html=True)

# ===================== Sidebar =====================
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2966/2966486.png", width=120)
    st.title("Breast Cancer")
    st.info("""
    Aplikasi ini menggunakan model **Support Vector Machine (SVM)**
    untuk memprediksi kanker payudara berdasarkan 30 fitur.
    """)

# ===================== Title =====================
st.markdown("<p class='title'>🩺 Breast Cancer Prediction</p>", unsafe_allow_html=True)

st.write("---")

st.subheader("Masukkan 30 Feature")

inputs = []

col1, col2 = st.columns(2)

for i in range(15):
    with col1:
        value = st.number_input(f"Feature {i+1}", value=0.0)
        inputs.append(value)

for i in range(15,30):
    with col2:
        value = st.number_input(f"Feature {i+1}", value=0.0)
        inputs.append(value)

st.write("")

# ===================== Button =====================
if st.button("🔍 Predict", use_container_width=True):

    progress = st.progress(0)

    for i in range(100):
        time.sleep(0.01)
        progress.progress(i+1)

    url = " https://pry-grievous-illusive.ngrok-free.dev/predict"

    response = requests.post(
        url,
        json={"features": inputs}
    )

    hasil = response.json()

    st.write("")

    st.markdown('<div class="card">', unsafe_allow_html=True)

    if hasil["prediction"] == 1:
        st.error("## 🔴 Malignant (Terindikasi Kanker)")
    else:
        st.success("## 🟢 Benign (Tidak Terindikasi Kanker)")

    st.metric(
        label="Confidence",
        value=f"{hasil['probability']:.2%}"
    )

    st.markdown("</div>", unsafe_allow_html=True)