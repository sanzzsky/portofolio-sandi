import streamlit as st

# --- KONFIGURASI HALAMAN ---
st.set_page_config(
    page_title="Portofolio Sandi Zikrullah",
    page_icon="💻",
    layout="wide",
)

# --- CSS CUSTOM (BACKGROUND GALAXY + KACA GELAP) ---
st.markdown("""
<style>
    /* 1. BACKGROUND GALAXY */
    .stApp {
        background-image: url("https://images.unsplash.com/photo-1534796636912-3b95b3ab5986?q=80&w=2072&auto=format&fit=crop");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }

    /* 2. LAPISAN KACA GELAP (Agar tidak terlalu transparan) */
    /* Ini memberikan background hitam transparan di belakang semua konten utama */
    .block-container {
        background-color: rgba(0, 0, 0, 0.60); /* Hitam transparan 65% */
        border-radius: 20px;
        padding: 3rem !important;
        margin-top: 2rem;
        backdrop-filter: blur(5px); /* Efek blur sedikit */
        border: 1px solid rgba(255, 255, 255, 0.1);
    }

    /* 3. WARNA TEKS */
    h1, h2, h3, h4, p, li, .stMarkdown {
        color: #ffffff !important;
    }

    /* 4. TOMBOL KEREN */
    .stButton>button {
        width: 100%;
        background: linear-gradient(90deg, #FF4B2B, #FF416C);
        color: white;
        border: none;
        border-radius: 10px;
        font-weight: bold;
        transition: 0.3s;
    }
    .stButton>button:hover {
        transform: scale(1.02);
        box-shadow: 0 0 10px rgba(255, 65, 108, 0.7);
    }
    
    /* 5. SIDEBAR LEBIH JELAS */
    section[data-testid="stSidebar"] {
        background-color: rgba(0, 0, 0, 0.8);
    }
</style>
""", unsafe_allow_html=True)

# --- SIDEBAR ---
with st.sidebar:
    st.image("https://github.com/sanzzsky.png", width=150)
    
    st.markdown("## Sandi Zikrullah")
    st.write("Mahasiswa Teknik Informatika | Univ. Muhammadiyah Riau")
    
    st.markdown("---")
    st.write("**Connect with me:**")
    
    st.markdown(
        """
        <div style="display: flex; flex-direction: column; gap: 10px;">
            <a href="https://github.com/sanzzsky" target="_blank" style="text-decoration: none;">
                <img src="https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white" width="100%" />
            </a>
            <a href="https://www.linkedin.com/in/sandi-zikrullah-7186a1253/" target="_blank" style="text-decoration: none;">
                <img src="https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white" width="100%" />
            </a>
             <a href="mailto:sandizikrullah.official@gmail.com" target="_blank" style="text-decoration: none;">
                <img src="https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white" width="100%" />
            </a>
        </div>
        """,
        unsafe_allow_html=True
    )

# --- HERO SECTION ---
with st.container():
    col1, col2 = st.columns([1.5, 1])
    with col1:
        st.title("Hi, I'm Sandi Zikrullah! 👋")
        st.subheader("Informatics Student & Full Stack Developer")
        st.write(
            """
            Saya mahasiswa Teknik Informatika yang menguasai pengembangan aplikasi multi-platform dan AI.
            
            **Fokus Utama Saya:**
            * 🤖 **AI & Data Science** (Deep Learning, Python)
            * 📱 **App Development** (Android, Web)
            * 🎮 **Game Development**
            
            Saat ini aktif mengerjakan proyek berbasis Python, Java, dan Kotlin serta riset AI.
            """
        )
    with col2:
        # GIF 1: Coding (Sesuai kodemu)
        st.image("https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExM3Q4ZWR2aXA1NzBuZGRxN3VyMWtzbTNneGZ2dHF5bHJnejFueDY2aCZlcD12MV9naWZzX3NlYXJjaCZjdD1n/MT5UUV1d4CXE2A37Dg/giphy.gif", width=350)

st.write("---")

# --- SKILLS ---
with st.container():
    st.header("🛠 Skills & Tech Stack")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("**Core Languages**")
        st.image("https://img.shields.io/badge/Python-FFD43B?style=for-the-badge&logo=python&logoColor=blue")
        st.image("https://img.shields.io/badge/Java-ED8B00?style=for-the-badge&logo=java&logoColor=white")
        st.image("https://img.shields.io/badge/C%23-239120?style=for-the-badge&logo=c-sharp&logoColor=white")
    with col2:
        st.markdown("**Web & Mobile**")
        st.image("https://img.shields.io/badge/Kotlin-7F52FF?style=for-the-badge&logo=kotlin&logoColor=white")
        st.image("https://img.shields.io/badge/PHP-777BB4?style=for-the-badge&logo=php&logoColor=white")
        st.image("https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white")
    with col3:
        st.markdown("**AI & Tools**")
        st.image("https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white")
        st.image("https://img.shields.io/badge/Android_Studio-3DDC84?style=for-the-badge&logo=android-studio&logoColor=white")
        st.image("https://img.shields.io/badge/VS_Code-0078D4?style=for-the-badge&logo=visual%20studio%20code&logoColor=white")
    with col4:
        st.markdown("**Hobbies**")
        st.write("🎮 Gaming")
        st.write("📚 Manga & Novel")
        st.write("🎬 Anime & Action Movies")

st.write("---")

# --- PROJECTS ---
with st.container():
    st.header("🚀 Featured Projects")
    
    st.write("### 🌟 Live Applications")
    col_main1, col_main2 = st.columns(2)
    
    with col_main1:
        st.info("**💰 DompetKu - Financial App**")
        st.write("Aplikasi manajemen keuangan pribadi yang interaktif dengan visualisasi data.")
        st.link_button("👉 Buka Aplikasi (Live Demo)", "https://dompetku-akukaya.streamlit.app/")
    
    with col_main2:
        st.info("**🍲 Food Recognition AI**")
        st.write("Aplikasi deteksi makanan menggunakan Computer Vision (ResNet18).")
        st.link_button("👉 Coba Aplikasi (Live Demo)", "https://food-call.streamlit.app/")
        
    st.markdown("---")
    
    st.write("### 📂 GitHub Repositories")
    
    col_p1, col_p2 = st.columns(2)
    with col_p1:
        st.subheader("🎫 Vert2")
        st.write("Platform web untuk penjualan dan pemesanan tiket konser.")
        st.markdown("**Repo:** `sanzzsky/vert2`")
        st.link_button("Lihat di GitHub", "https://github.com/sanzzsky/vert2")
        
    with col_p2:
        st.subheader("📰 Web Artikel Cuminfo")
        st.write("Portal informasi dan artikel web.")
        st.markdown("**Repo:** `sanzzsky/web-artikel-cuminfo-`")
        st.link_button("Lihat di GitHub", "https://github.com/sanzzsky/web-artikel-cuminfo-")

    st.write("") 

    col_p3, col_p4 = st.columns(2)
    with col_p3:
        st.subheader("🎮 Pentol-OY")
        st.write("Aplikasi **Self-Order** untuk pemesanan mandiri di tempat penjualan pentol.")
        st.markdown("**Repo:** `sanzzsky/Pentol-OY`")
        st.link_button("Lihat di GitHub", "https://github.com/sanzzsky/Pentol-OY")

    with col_p4:
        st.subheader("🔮 Project MAHA")
        st.write("Aplikasi kesehatan untuk **penderita diabetes**, memberikan rekomendasi makanan dan olahraga.")
        st.markdown("**Repo:** `sanzzsky/MAHA`")
        st.link_button("Lihat di GitHub", "https://github.com/sanzzsky/MAHA")

    st.write("---")
    
    # --- RESEARCH ---
    with st.container():
        st.subheader("📚 AI Code Quality Research")
        st.write("Systematic Literature Review tentang tantangan dan pendekatan dalam memverifikasi kualitas kode yang dihasilkan oleh Generative AI (LLM).")
        
        link_pdf_riset = "https://drive.google.com/file/d/1mXbFhwDdfD9hfWeuCa-K4MUi7OEkHaBD/view?usp=sharing"
        st.link_button("📄 Baca File PDF Riset", link_pdf_riset)

st.write("---")

# --- GITHUB STATS ---
with st.container():
    st.header("📊 GitHub Activity")
    
    col_gh1, col_gh2 = st.columns([1.5, 1])
    
    with col_gh1:
        st.write("Statistik kontribusi saya sebagai **sanzzsky**:")
        try:
            # Rank C Tampil
            st.image("https://github-readme-stats.vercel.app/api?username=sanzzsky&show_icons=true&theme=algolia&include_all_commits=true&count_private=true", use_container_width=True)
            st.write("") 
            st.image("https://github-readme-stats.vercel.app/api/top-langs/?username=sanzzsky&layout=compact&theme=algolia&hide_progress=true", use_container_width=True)
        except:
            st.write("Gagal memuat statistik.")
            
    with col_gh2:
        # GIF 2: Anime (Sesuai kodemu)
        st.write("") 
        st.write("") 
        st.image("https://media.giphy.com/media/v1.Y2lkPWVjZjA1ZTQ3NzEwZzk3Zjhjc2ozMnh6ZWFxeGFndWt3dnoydmVxcTYzdTEzYmFldCZlcD12MV9naWZzX3NlYXJjaCZjdD1n/li7H27JwLTBxeeXgJ8/giphy.gif", use_container_width=True)

# --- FOOTER ---
st.markdown(
    """
    <br><br>
    <div style="text-align: center; color: #aaa;">
        <p>Made with ❤️ by Sandi Zikrullah</p>
    </div>
    """,
    unsafe_allow_html=True
)