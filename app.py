import streamlit as st

# --- KONFIGURASI HALAMAN ---
st.set_page_config(
    page_title="Portofolio Sandi Zikrullah",
    page_icon="🚀",
    layout="wide",
)

# --- CSS MAGIC (GALAXY & GLASS EFFECT) ---
st.markdown("""
<style>
    /* 1. BACKGROUND GALAXY BERGERAK (FIXED) */
    .stApp {
        background-image: url("https://images.unsplash.com/photo-1534796636912-3b95b3ab5986?q=80&w=2072&auto=format&fit=crop");
        background-size: cover;
        background-attachment: fixed; /* Ini bikin efek parallax saat scroll */
        background-position: center;
    }

    /* 2. EFEK KACA (GLASSMORPHISM) UNTUK KONTAINER */
    
    div[data-testid="stVerticalBlock"] > div {
        background-color: rgba(18, 18, 18, 0.75); 
        border-radius: 20px;
        padding: 20px;
        backdrop-filter: blur(10px); 
        border: 1px solid rgba(255, 255, 255, 0.1);
        margin-bottom: 2rem;
    }
    
    /* 3. MENYEMBUNYIKAN HEADER BAWAAN STREAMLIT */
    header {visibility: hidden;}
    
    /* 4. TOMBOL GAYA KEREN */
    .stButton>button {
        background: linear-gradient(90deg, #6a11cb 0%, #2575fc 100%);
        color: white;
        border: none;
        border-radius: 12px;
        font-weight: bold;
        transition: transform 0.2s;
    }
    .stButton>button:hover {
        transform: scale(1.02);
    }
    
    /* 5. TEXT COLOR */
    h1, h2, h3, p, span, div {
        color: #ffffff !important;
        text-shadow: 0px 0px 10px rgba(0,0,0,0.8);
    }
    
    /* JARAK ANTAR HALAMAN (SPACER) */
    .spacer {
        height: 100px;
    }
</style>
""", unsafe_allow_html=True)

# --- SIDEBAR (Tetap Simpel) ---
with st.sidebar:
    st.image("https://github.com/sanzzsky.png", width=150)
    st.markdown("## Sandi Zikrullah")
    st.write("Mahasiswa Teknik Informatika")
    st.markdown("---")
    st.write("**Connect:**")
    st.link_button("GitHub", "https://github.com/sanzzsky")
    st.link_button("LinkedIn", "https://www.linkedin.com/in/sandi-zikrullah-7186a1253/")
    st.link_button("Email", "mailto:sandizikrullah.official@gmail.com")

# =========================================================================
# HALAMAN 1: HERO SECTION (INTRO)
# =========================================================================
with st.container():
    st.markdown("<div class='spacer'></div>", unsafe_allow_html=True) # Spacer atas
    
    col1, col2 = st.columns([1.5, 1])
    with col1:
        st.title("Hi, I'm Sandi Zikrullah! 🚀")
        st.markdown("### Informatics Student & Full Stack Developer")
        st.write(
            """
            Selamat datang di semesta kode saya! 🌌
            Saya mahasiswa Teknik Informatika yang menjelajahi dunia AI dan pengembangan aplikasi.
            
            **Misi Utama:**
            * 🤖 **AI & Data Science** (Deep Learning)
            * 📱 **App Development** (Android, Web)
            * 🎮 **Game Development**
            """
        )
    with col2:
        # GIF Coding (Kecil)
        st.image("https://media.giphy.com/media/qgQUggAC3Pfv687qPC/giphy.gif", width=300)

    st.markdown("<div class='spacer'></div>", unsafe_allow_html=True) 
    st.markdown("<center>👇 <i>Scroll ke bawah untuk melihat Project</i> 👇</center>", unsafe_allow_html=True)
    st.markdown("<div class='spacer'></div>", unsafe_allow_html=True) 

# =========================================================================
# HALAMAN 2: PROJECTS & RISET (GABUNGAN)
# =========================================================================
with st.container():
    st.header("✨ Projects & Research")
    st.write("Mulai dari aplikasi live hingga riset akademis.")

    # --- 2.1 LIVE APPS ---
    st.subheader("🌟 Live Applications")
    c1, c2 = st.columns(2)
    with c1:
        st.info("**💰 DompetKu - Financial App**")
        st.write("Manajemen keuangan pribadi dengan visualisasi data.")
        st.link_button("🚀 Buka Aplikasi", "https://dompetku-akukaya.streamlit.app/")
    with c2:
        st.info("**🍲 Food Recognition AI**")
        st.write("Deteksi makanan dengan Computer Vision (ResNet18).")
        st.link_button("🚀 Buka Aplikasi", "https://food-call.streamlit.app/")
    
    st.markdown("---")

    # --- 2.2 GITHUB REPOS ---
    st.subheader("📂 GitHub Repositories")
    c3, c4 = st.columns(2)
    with c3:
        st.write("**🎫 Vert2 (Tiket Konser)**")
        st.link_button("Repo GitHub", "https://github.com/sanzzsky/vert2")
        st.write("**🎮 Pentol-OY (Self Order)**")
        st.link_button("Repo GitHub", "https://github.com/sanzzsky/Pentol-OY")
    with c4:
        st.write("**📰 Web Artikel Cuminfo**")
        st.link_button("Repo GitHub", "https://github.com/sanzzsky/web-artikel-cuminfo-")
        st.write("**🔮 Project MAHA (Diabetes App)**")
        st.link_button("Repo GitHub", "https://github.com/sanzzsky/MAHA")

    st.markdown("---")

    # --- 2.3 RESEARCH ---
    st.subheader("📚 AI Code Quality Research")
    rc1, rc2 = st.columns([2, 1])
    with rc1:
        st.write("Systematic Literature Review tentang tantangan dan pendekatan dalam memverifikasi kualitas kode yang dihasilkan oleh Generative AI (LLM).")
        st.link_button("📄 Baca File PDF Riset", "https://drive.google.com/file/d/1mXbFhwDdfD9hfWeuCa-K4MUi7OEkHaBD/view?usp=sharing")
    with rc2:
        # GIF Brain kecil di samping riset
        st.image("https://media.giphy.com/media/f3iwJFOVOwuy7K6ytw/giphy.gif", width=150)

    st.markdown("<div class='spacer'></div>", unsafe_allow_html=True) 

# =========================================================================
# HALAMAN 3: GRAFIK & STATS
# =========================================================================
with st.container():
    st.header("📊 GitHub Stats & Skills")
    
    # Skills Icons
    st.write("#### 🛠 Tech Stack")
    sc1, sc2, sc3 = st.columns(3)
    with sc1:
        st.image("https://img.shields.io/badge/Python-FFD43B?style=for-the-badge&logo=python&logoColor=blue")
        st.image("https://img.shields.io/badge/Kotlin-7F52FF?style=for-the-badge&logo=kotlin&logoColor=white")
    with sc2:
        st.image("https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white")
        st.image("https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white")
    with sc3:
        st.image("https://img.shields.io/badge/Java-ED8B00?style=for-the-badge&logo=java&logoColor=white")
        st.image("https://img.shields.io/badge/Android_Studio-3DDC84?style=for-the-badge&logo=android-studio&logoColor=white")

    st.markdown("---")

    # GitHub Stats
    st.write("#### 📈 Activity Graph")
    col_stat1, col_stat2 = st.columns([1.5, 1])
    
    with col_stat1:
        # Stats GitHub (Rank C ditampilkan)
        st.image("https://github-readme-stats.vercel.app/api?username=sanzzsky&show_icons=true&theme=algolia&include_all_commits=true&count_private=true", use_container_width=True)
        st.write("")
        st.image("https://github-readme-stats.vercel.app/api/top-langs/?username=sanzzsky&layout=compact&theme=algolia&hide_progress=true", use_container_width=True)
    
    with col_stat2:
        # GIF Pindahan dari halaman riset
        st.write("")
        st.write("")
        st.image("https://media.giphy.com/media/v1.Y2lkPWVjZjA1ZTQ3NzEwZzk3Zjhjc2ozMnh6ZWFxeGFndWt3dnoydmVxcTYzdTEzYmFldCZlcD12MV9naWZzX3NlYXJjaCZjdD1n/li7H27JwLTBxeeXgJ8/giphy.gif", use_container_width=True)

# --- FOOTER ---
st.markdown(
    """
    <br><br>
    <div style="text-align: center; color: white;">
        <p>Made with 🌌 by Sandi Zikrullah in the Galaxy</p>
    </div>
    """,
    unsafe_allow_html=True
)