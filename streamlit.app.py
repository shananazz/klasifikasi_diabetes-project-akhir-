import streamlit as st
import pandas as pd
import joblib

# ================= CONFIG =================
st.set_page_config(
    page_title="Prediksi Diabetes",
    page_icon="🧪",
    layout="wide"
)

# ================= STYLE =================
st.markdown("""
<style>

/* ================= GLOBAL ================= */
html, body, [class*="css"] {
    font-family: 'Segoe UI', sans-serif;
}

/* ================= TAB ================= */
div[data-baseweb="tab-list"] {
    justify-content: center;
    gap: 25px;
    border-bottom: 1px solid #e5e7eb;
}

/* TAB NORMAL */
button[data-baseweb="tab"] {
    background: none !important;
    border: none;
    font-size: 16px;
    color: #6b7280;
    padding: 10px 5px;
    transition: 0.3s;
}

/* TAB HOVER */
button[data-baseweb="tab"]:hover {
    color: #8b5cf6;
}

/* TAB AKTIF */
button[data-baseweb="tab"][aria-selected="true"] {
    color: #8b5cf6;
    border-bottom: 3px solid #8b5cf6;
    font-weight: 600;
}

/* ================= HEADER ================= */
.header-box {
    background: transparent;
    padding: 10px;
    border-radius: 0;
    color: #111827;
    text-align: left;
    box-shadow: none;
}

/* ================= CARD ================= */
.card {
    background: #ffffff;
    padding: 18px;
    border-radius: 15px;
    text-align: center;
    color: #374151;
    font-weight: 500;
    box-shadow: 0 8px 20px rgba(0,0,0,0.08);
    transition: 0.3s;
}

.card:hover {
    transform: translateY(-5px);
    box-shadow: 0 12px 30px rgba(0,0,0,0.15);
}

/* ================= PERBAIKAN TEKS PUTIH & RECTANGLE GEJALA ================= */
.card-box {
    background: rgba(255, 255, 255, 0.05);
    padding: 20px;
    border-radius: 15px;
    border: 1px solid rgba(255, 255, 255, 0.1);
    margin-bottom: 15px;
    color: #cbd5e1;
}

.card-title {
    font-weight: bold;
    color: #8b5cf6;
    margin-bottom: 10px;
    font-size: 1.1rem;
}

.gejala-item {
    background: rgba(139, 92, 246, 0.15);
    padding: 12px;
    border-radius: 10px;
    border: 1px solid rgba(255, 255, 255, 0.1);
    margin-bottom: 10px;
    transition: 0.3s;
}

.gejala-item:hover {
    background: rgba(139, 92, 246, 0.25);
    transform: translateX(5px);
}

/* ================= BUTTON ================= */
.stButton>button {
    background: linear-gradient(135deg, #8b5cf6, #6366f1);
    color: white;
    border-radius: 10px;
    height: 45px;
    font-weight: bold;
    border: none;
    transition: 0.3s;
}

.stButton>button:hover {
    transform: scale(1.05);
    opacity: 0.9;
}

/* ================= INPUT ================= */
input, textarea {
    border-radius: 10px !important;
    border: 1px solid #d1d5db !important;
}

input:focus, textarea:focus {
    border: 1px solid #8b5cf6 !important;
    box-shadow: 0 0 5px #8b5cf6;
}

/* ================= SELECTBOX ================= */
div[data-baseweb="select"] > div {
    border-radius: 10px !important;
}

/* ================= SLIDER ================= */
.css-1cpxqw2, .css-14xtw13 {
    color: #8b5cf6 !important;
}

/* ================= BADGE / TAG ================= */
.tag {
    display: inline-block;
    background: #ede9fe;
    color: #5b21b6;
    padding: 5px 10px;
    border-radius: 8px;
    margin: 5px;
    font-size: 12px;
}

/* ================= SCROLLBAR ================= */
::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-thumb {
    background: #8b5cf6;
    border-radius: 10px;
}


/* ================= FOOTER ================= */
footer {visibility: hidden;}

/* ================= ANIMASI ================= */
.fade-in {
    animation: fadeIn 1s ease-in;
}

@keyframes fadeIn {
    from {opacity: 0; transform: translateY(10px);}
    to {opacity: 1; transform: translateY(0);}
}
            
/* ================= INFORMASI - PREMIUM UI ================= */

section.main {
    background: radial-gradient(circle at top, #0f172a, #020617);
}

section.main > div {
    background: rgba(17, 24, 39, 0.6);
    backdrop-filter: blur(14px);
    border-radius: 16px;
    padding: 20px;
    border: 1px solid rgba(255,255,255,0.05);
    box-shadow: 0 10px 40px rgba(0,0,0,0.4);
    margin-bottom: 20px;
    transition: all 0.3s ease;
}

section.main > div:hover {
    transform: translateY(-6px) scale(1.01);
    box-shadow: 0 20px 60px rgba(0,0,0,0.6);
}

h2 {
    font-size: 26px;
    font-weight: 700;
    background: linear-gradient(90deg, #8b5cf6, #22c55e);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

h3 {
    font-size: 18px;
    font-weight: 600;
    color: #e5e7eb;
    position: relative;
    padding-left: 12px;
}

h3::before {
    content: "";
    position: absolute;
    left: 0;
    top: 4px;
    height: 16px;
    width: 4px;
    background: linear-gradient(180deg, #8b5cf6, #6366f1);
    border-radius: 2px;
}

p {
    color: #cbd5e1;
    line-height: 1.7;
}

div[data-testid="column"] {
    padding: 12px;
}

div[data-testid="column"] p {
    background: rgba(255,255,255,0.03);
    padding: 10px 14px;
    border-radius: 10px;
    border: 1px solid rgba(255,255,255,0.05);
    margin-bottom: 8px;
    transition: 0.2s;
}

div[data-testid="column"] p:hover {
    background: rgba(139,92,246,0.1);
    transform: translateX(5px);
}

h2, h3 {
    display: flex;
    align-items: center;
    gap: 10px;
}

html {
    scroll-behavior: smooth;
}

/* ================= FOTO PROFIL LINGKARAN ================= */
.profil-lingkaran {
    display: block;
    margin-left: auto;
    margin-right: auto;
    width: 200px;
    height: 200px;
    border-radius: 50%;
    object-fit: cover;
    border: 3px solid #8b5cf6;
    box-shadow: 0 4px 15px rgba(0,0,0,0.3);
}

</style>
""", unsafe_allow_html=True)


# ================= SIDEBAR =================
with st.sidebar:
    st.markdown("""
    <style>
    section[data-testid="stSidebar"]{
        background: linear-gradient(180deg, #3B82F6, #8B5CF6);
        color: white;
    }

    .mini-box{
        background: rgba(255,255,255,0.15);
        backdrop-filter: blur(10px);
        padding:16px;
        border-radius:18px;
        box-shadow:0 8px 20px rgba(0,0,0,0.15);
        border:1px solid rgba(255,255,255,0.25);
        margin-bottom:16px;
    }

    .judul-side{
        font-size:18px;
        font-weight:800;
        text-align:center;
        margin-bottom:10px;
        color:white;
    }

    .sub-side{
        text-align:center;
        font-size:14px;
        margin-top:6px;
        color:#E0E7FF;
    }

    .nama-dev{
        text-align:center;
        font-weight:700;
        font-size:15px;
        color:white;
    }

    .title-main{
        text-align:center;
        font-size:26px;
        font-weight:900;
        margin-top:10px;
        color:white;
    }

    .desc-main{
        text-align:center;
        font-size:14px;
        margin-top:4px;
        margin-bottom:18px;
        color:#E0E7FF;
    }

    [data-testid="metric-container"] {
        background: rgba(255,255,255,0.15);
        border-radius:12px;
        padding:10px;
        text-align:center;
        color:white;
        border:1px solid rgba(255,255,255,0.2);
    }
    </style>
    """, unsafe_allow_html=True)

    try:
        st.image("logoAdel.png", width=120)
    except:
        pass

    st.markdown("""
        <div class="title-main">DIABETES PREDICT</div>
        <div class="desc-main">Machine Learning Classification App</div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="mini-box">
        <div class="judul-side">👩‍💻 Dibuat Oleh</div>
        <div class="nama-dev">Shahnaz Adelia Putri</div>
        <div class="sub-side">Student | Data Science Enthusiast</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="mini-box">
        <div class="judul-side">📊 Statistik Dataset</div>
    </div>
    """, unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    c1.metric("Data", "520")
    c2.metric("Positif", "34%")

    st.markdown("""
    <div class="mini-box">
        <div class="judul-side">🎯 Tujuan</div>
        <div class="sub-side">
        Memprediksi apakah seseorang berpotensi terkena diabetes 
        berdasarkan kondisi kesehatan dan gejala yang dimiliki.
        </div>
    </div>
    """, unsafe_allow_html=True)

# ================= HEADER =================
col_text, col_kanan = st.columns([11, 1])

with col_text:
    st.markdown("""
    <div class="header-box" style="text-align:center;">
        <h1>🧪 Sistem Prediksi Risiko Diabetes</h1>
        <p>Deteksi dini berbasis Machine Learning</p>
    </div>
    """, unsafe_allow_html=True)

with col_kanan:
    try:
        st.image("logoSmega.png", width=70)
    except:
        pass

# ================= LOAD DATA & MODEL =================
@st.cache_data
def load_data():
    try:
        df = pd.read_csv("diabetes.csv")
        df.columns = df.columns.str.strip()
        return df
    except:
        return pd.DataFrame()

@st.cache_resource
def load_model():
    try:
        return joblib.load("model_prediksi_diabetes.joblib")
    except:
        return None

df = load_data()
model = load_model()

# ================= NAVBAR =================
tab1, tab2, tab3, tab4 = st.tabs([
    "🧪 Prediksi",
    "📊 Informasi",
    "👨‍💻 About",
    "💻 Source Code"
])

st.markdown("<hr style='margin-top:10px;'>", unsafe_allow_html=True)

# ================= TAB 1: PREDIKSI =================
with tab1:
    st.title("🧪 Form Prediksi")
    if model is None:
        st.error("⚠️ File 'model_prediksi_diabetes.joblib' tidak ditemukan!")
    else:
        input_data = {}
        col1, col2 = st.columns(2)
        with col1:
            input_data["Umur"] = st.slider("Umur", 1, 100, 25)
        with col2:
            input_data["Jenis Kelamin"] = st.radio("Jenis Kelamin", ["Perempuan", "Laki-laki"])

        st.markdown("### 🧪 Gejala")
        gejala_cols = [
            "Sering buang air kecil", "Sering haus berlebihan", "Penurunan berat badan tiba-tiba",
            "Kelemahan", "Sering lapar berlebihan", "Infeksi jamur genital",
            "Penglihatan kabur", "Gatal-gatal", "Mudah marah", "Luka lama sembuh",
            "Kelumpuhan sebagian", "Kekakuan otot", "Kerontokan rambut", "Obesitas"
        ]
        cols = st.columns(2)
        for i, col in enumerate(gejala_cols):
            with cols[i % 2]:
                input_data[col] = st.selectbox(col, ["Tidak", "Ya"])

        if st.button("🔍 Analisis Sekarang"):
            input_df = pd.DataFrame([input_data])
            hasil = model.predict(input_df)[0]
            classes = list(model.classes_)
            prob_positif_idx = classes.index("Positif") if "Positif" in classes else 1
            prob = model.predict_proba(input_df)[0][prob_positif_idx]

            if hasil == "Positif":
                st.error(f"⚠️ Risiko Tinggi Terkena Diabetes (Keyakinan: {prob*100:.2f}%)")
            else:
                st.success(f"✅ Risiko Rendah Terkena Diabetes (Keamanan: {(1-prob)*100:.2f}%)")


# ================= TAB 2: INFORMASI =================
with tab2:
    st.title("📊 Informasi Aplikasi")
    st.markdown("""
    <div class="card-box">
        <div class="card-title">🧠 Tentang Sistem</div>
        Sistem ini menggunakan algoritma Machine Learning yang telah ditraining untuk memprediksi risiko diabetes.
    </div>
    <div class="card-box">
        <div class="card-title">🩺 Tentang Diabetes</div>
        Diabetes adalah penyakit kronis akibat gangguan insulin sehingga kadar gula darah meningkat.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 🧪 Gejala Diabetes")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="gejala-item"><b>Sering buang air kecil</b><br><small>→ Tubuh membuang kelebihan gula</small></div>
        <div class="gejala-item"><b>Sering haus berlebihan</b><br><small>→ Kehilangan cairan</small></div>
        <div class="gejala-item"><b>Penurunan berat badan tiba-tiba</b><br><small>→ Energi tidak terserap</small></div>
        <div class="gejala-item"><b>Kelemahan</b><br><small>→ Kurangnya energi</small></div>
        <div class="gejala-item"><b>Sering lapar berlebihan</b><br><small>→ Tubuh kekurangan energi</small></div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="gejala-item"><b>Gatal-gatal</b><br><small>→ Kulit kering/infeksi</small></div>
        <div class="gejala-item"><b>Mudah marah</b><br><small>→ Gula darah tidak stabil</small></div>
        <div class="gejala-item"><b>Luka lama sembuh</b><br><small>→ Proses penyembuhan terganggu</small></div>
        <div class="gejala-item"><b>Kelumpuhan sebagian</b><br><small>→ Gangguan saraf</small></div>
        <div class="gejala-item"><b>Kekakuan otot</b><br><small>→ Gangguan otot</small></div>
        """, unsafe_allow_html=True)

    if not df.empty:
        st.markdown('<div class="card-box">', unsafe_allow_html=True)
        st.subheader("📋 Dataset Training")
        st.dataframe(df)
        st.markdown('</div>', unsafe_allow_html=True)

# ================= TAB 3: ABOUT =================
# ================= TAB 3: ABOUT =================
with tab3:
    col_foto, col_info = st.columns([1, 2])
    
    with col_foto:
        # Menggunakan HTML agar bisa memakai class profil-lingkaran
        # Pastikan file profil_adel.png tersedia di folder yang sama
        import base64

        def get_image_base64(path):
            try:
                with open(path, "rb") as image_file:
                    return base64.b64encode(image_file.read()).decode()
            except:
                return None

        img_base64 = get_image_base64("Adel1.jpeg")
        
        if img_base64:
            st.markdown(f"""
                <img src="data:image/png;base64,{img_base64}" class="profil-lingkaran">
            """, unsafe_allow_html=True)
        else:
            st.warning("Tambahkan file 'profil_adel.png' untuk menampilkan foto profil.")
    
    with col_info:
        st.markdown("## 👨‍💻 About Me")
        st.markdown("### 👋 Halo! Aku **Adel**")
        st.markdown("""
        Aku adalah seorang pelajar yang memiliki ketertarikan besar di dunia **teknologi**,  
        khususnya pada bidang **Machine Learning** dan **Data Science**.
        
        Perjalanan belajarku dimulai dari kelas 11 SMK, dari rasa penasaran tentang bagaimana  
        data bisa diolah menjadi sesuatu yang **bermanfaat**.
        """)

    st.markdown("---")
    st.markdown("### 🚀 Apa yang aku kerjakan sekarang?")
    st.markdown("- 🧠 Sistem prediksi diabetes | - 📊 Analisis data | - 💻 Aplikasi Streamlit")
    
    st.markdown("""
    <div class="social-container">
        <a href="https://github.com/shananazz" target="_blank">💻 GitHub</a>
        <a href="https://www.instagram.com/shaahnaazza" target="_blank">📸 Instagram</a>
    </div>
    """, unsafe_allow_html=True)

# ================= TAB 4: SOURCE CODE =================
with tab4:
    st.markdown("## 💻 Source Code Aplikasi")
    st.markdown("Seluruh kode di bawah ini adalah logika yang menjalankan aplikasi ini.")
    try:
        with open("klasifikasi_diabetes.ipynb", "r", encoding="utf-8") as f:
            code_content = f.read()
        st.code(code_content, language="python")
    except Exception as e:
        st.error(f"Gagal memuat file source code: {e}")