from pathlib import Path
import joblib
import streamlit as st
from src.preprocessing import preprocess_text

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "model_svm_tiktok_final.pkl"

st.set_page_config(page_title="TikTok Sentiment Analysis", page_icon="💬", layout="centered")

st.title("TikTok Sentiment Analysis")
st.caption("Klasifikasi ulasan menggunakan TF-IDF dan Support Vector Machine (SVM)")
st.write(
    "Masukkan ulasan aplikasi TikTok berbahasa Inggris untuk melihat prediksi "
    "sentimennya. Model ini merupakan hasil proyek akademik."
)

if not MODEL_PATH.exists():
    st.error(
        "File model belum ditemukan. Simpan model Pipeline dari Google Colab "
        "sebagai models/model_svm_tiktok_final.pkl terlebih dahulu."
    )
    st.stop()

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

model = load_model()
review = st.text_area("Masukkan ulasan:", placeholder="Example: I really love this application")

if st.button("Analisis Sentimen", type="primary"):
    if not review.strip():
        st.warning("Masukkan ulasan terlebih dahulu.")
    else:
        cleaned = preprocess_text(review)
        if not cleaned:
            st.warning("Teks tidak memiliki kata yang tersisa setelah preprocessing.")
        else:
            prediction = model.predict([cleaned])[0]
            st.subheader(f"Hasil prediksi: {prediction}")
            st.info(
                "Prediksi merupakan keluaran model dan tidak selalu sama dengan "
                "sentimen sebenarnya. Performa eksperimen saat ini memiliki "
                "akurasi pengujian 48,50%."
            )

st.divider()
st.caption("Project Artificial Intelligence • Ceszia Christmas F. Turnip • 2026")
