import streamlit as st
import textwrap
import streamlit.components.v1 as components

# ==========================================
# 1. PAGE SETUP
# ==========================================
st.set_page_config(
    page_title="AnAura AI | Home", 
    page_icon="🌸", 
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# 2. THE DESIGNER (CSS STYLES)
# ==========================================
st.markdown(
    textwrap.dedent("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,600;0,700;1,400&family=Montserrat:wght@300;400;500;600&family=Playfair+Display:wght@400;600&family=Poppins:wght@300;400;500&display=swap');

    /* =========================================
       AGGRESSIVELY HIDE STREAMLIT SIDEBAR
       ========================================= */
    section[data-testid="stSidebar"] { display: none !important; width: 0px !important; }
    [data-testid="stSidebarNav"] { display: none !important; }
    div[data-testid="collapsedControl"] { display: none !important; }
    button[kind="header"] { display: none !important; }

    /* =========================================
       BASE LAYOUT & BACKGROUND
       ========================================= */
    .stApp {
        background: linear-gradient(135deg, #FFFDF9 0%, #F9F1FF 40%, #EEE6FF 80%, #FFFDF9 100%) !important;
        background-size: 400% 400% !important;
        animation: slowFlow 20s ease infinite !important;
        font-family: 'Montserrat', sans-serif !important;
    }

    @keyframes slowFlow {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    /* =========================================
       SPLASH SCREEN
       ========================================= */
    .splash-container {
        position: fixed; top: 0; left: 0; width: 100vw; height: 100vh;
        background: linear-gradient(135deg, #FFFDF9 0%, #F9F1FF 50%, #EEE6FF 100%);
        display: flex; justify-content: center; align-items: center; z-index: 999999;
        animation: fadeOutSplash 3.5s cubic-bezier(0.85, 0, 0.15, 1) forwards;
        pointer-events: none;
    }

    .splash-text {
        font-family: 'Cormorant Garamond', serif; font-size: 32px; font-style: italic;
        font-weight: 500; color: #6F42C1; letter-spacing: 2px; text-align: center; padding: 20px;
        animation: pulseSplashText 2.5s ease-in-out infinite alternate;
    }

    @keyframes fadeOutSplash {
        0% { opacity: 1; visibility: visible; }
        80% { opacity: 1; }
        100% { opacity: 0; visibility: hidden; }
    }

    @keyframes pulseSplashText {
        0% { transform: scale(0.98); }
        100% { transform: scale(1.02); filter: drop-shadow(0 0 12px rgba(111,66,193,0.3)); }
    }

    /* =========================================
       NAVIGATION BAR
       ========================================= */
    .luxury-nav {
        display: flex; justify-content: space-between; align-items: center; padding: 15px 30px;
        background: rgba(255, 255, 255, 0.5); backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px);
        border-bottom: 1px solid rgba(111, 66, 193, 0.1); border-radius: 12px; margin-bottom: 30px;
    }

    .nav-logo {
        font-family: 'Cormorant Garamond', serif; font-weight: 700; font-size: 24px;
        background: linear-gradient(135deg, #D4AF37 0%, #6F42C1 100%);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
        letter-spacing: 2px; text-decoration: none !important;
    }

    .nav-links { display: flex; gap: 25px; font-size: 13px; font-weight: 500; letter-spacing: 1px; }
    .nav-links a { color: #6F42C1 !important; text-decoration: none !important; transition: color 0.3s ease; }
    .nav-links a:hover { color: #D4AF37 !important; }

    /* =========================================
       HERO TEXT SECTION
       ========================================= */
    .brand-title-box { text-align: left; margin-bottom: 20px; }
    .brand-logo-main {
        font-family: 'Cormorant Garamond', serif; font-weight: 700; font-size: 72px; letter-spacing: 6px;
        background: linear-gradient(90deg, #D4AF37 0%, #FFFDF9 25%, #D4AF37 50%, #6F42C1 75%, #D4AF37 100%);
        background-size: 200% auto; -webkit-background-clip: text; -webkit-text-fill-color: transparent;
        animation: logoShimmer 8s linear infinite, breathingGlow 3s ease-in-out infinite alternate;
        display: inline-block; margin: 0;
    }

    @keyframes logoShimmer { 0% { background-position: 0% center; } 100% { background-position: 200% center; } }
    @keyframes breathingGlow {
        0% { filter: drop-shadow(0 0 4px rgba(212,175,55,0.2)); }
        100% { filter: drop-shadow(0 0 16px rgba(212,175,55,0.4)); }
    }

    .hero-subtitle { font-family: 'Cormorant Garamond', serif; font-size: 24px; font-style: italic; color: #6F42C1; margin-top: 5px; margin-bottom: 20px; letter-spacing: 1px; }
    .hero-description { font-size: 14px; line-height: 1.8; color: #555555; margin-bottom: 30px; }
    
    /* =========================================
       INTERACTIVE FEATURE CARDS (GLASSMORPHISM)
       ========================================= */
    .glass-feature-card-label {
        display: block; cursor: pointer; height: 100%; text-decoration: none;
    }

    .glass-feature-card {
        background: rgba(255, 255, 255, 0.45) !important;
        backdrop-filter: blur(16px) !important; -webkit-backdrop-filter: blur(16px) !important;
        border: 1.5px solid rgba(111, 66, 193, 0.15) !important; border-radius: 24px !important;
        padding: 30px 24px 45px 24px !important; /* Extra bottom padding for hover text */
        box-shadow: 0 10px 30px rgba(111, 66, 193, 0.05) !important;
        transition: all 0.4s cubic-bezier(0.25, 0.8, 0.25, 1) !important;
        text-align: center; height: 100%; position: relative;
    }

    .glass-feature-card:hover {
        transform: translateY(-6px) !important;
        border-color: #D4AF37 !important;
        box-shadow: 0 15px 35px rgba(111, 66, 193, 0.2), 0 0 25px rgba(248, 242, 255, 0.9) !important;
    }

    .feature-icon { font-size: 36px; margin-bottom: 15px; transition: transform 0.3s ease; }
    .glass-feature-card:hover .feature-icon { transform: scale(1.1); }

    .learn-more-text {
        position: absolute; bottom: 15px; left: 0; width: 100%; text-align: center;
        font-size: 12px; color: #D4AF37; font-weight: 600; letter-spacing: 1px;
        opacity: 0; transition: opacity 0.3s ease;
    }
    .glass-feature-card:hover .learn-more-text { opacity: 1; }

    /* =========================================
       MODAL SYSTEM (PURE CSS)
       ========================================= */
    .modal-checkbox { display: none; }
    
    .modal-overlay {
        position: fixed; top: 0; left: 0; width: 100vw; height: 100vh;
        background: rgba(0, 0, 0, 0.5); backdrop-filter: blur(8px); -webkit-backdrop-filter: blur(8px);
        z-index: 9999999; display: flex; justify-content: center; align-items: center;
        opacity: 0; visibility: hidden; transition: all 0.4s ease;
    }
    
    .modal-checkbox:checked ~ .modal-overlay { opacity: 1; visibility: visible; }
    
    .modal-close-area {
        position: absolute; top: 0; left: 0; width: 100%; height: 100%; cursor: default;
    }

    .modal-content {
        background: rgba(255, 255, 255, 0.85); backdrop-filter: blur(20px); -webkit-backdrop-filter: blur(20px);
        border: 1px solid #D4AF37; border-radius: 24px; padding: 40px;
        width: 90%; max-width: 550px; position: relative;
        box-shadow: 0 20px 40px rgba(0,0,0,0.15), 0 0 40px rgba(248, 242, 255, 0.8);
        transform: scale(0.9); transition: all 0.4s cubic-bezier(0.34, 1.56, 0.64, 1);
        text-align: left;
    }
    
    .modal-checkbox:checked ~ .modal-overlay .modal-content { transform: scale(1); }

    .modal-close-btn {
        position: absolute; top: 20px; right: 25px; cursor: pointer; font-size: 28px; 
        color: #6F42C1; transition: color 0.3s ease; line-height: 1; font-weight: 300;
    }
    .modal-close-btn:hover { color: #D4AF37; }

    .modal-title { font-family: 'Playfair Display', serif; color: #6F42C1; font-size: 26px; margin-top: 0; margin-bottom: 15px; }
    .modal-desc { font-family: 'Poppins', sans-serif; color: #555; font-size: 14px; line-height: 1.8; margin-bottom: 15px; }
    .modal-bullets { font-family: 'Poppins', sans-serif; color: #555; font-size: 14px; line-height: 1.8; margin-left: 20px; margin-bottom: 15px; padding-left: 10px; }
    .modal-bullets li { margin-bottom: 6px; }

    /* =========================================
       MISC LAYOUT STYLES
       ========================================= */
    .timeline-container { display: flex; justify-content: space-between; align-items: flex-start; margin: 40px 0; gap: 15px; }
    .timeline-step { flex: 1; background: rgba(255, 255, 255, 0.4); border: 1px solid rgba(111,66,193,0.1); border-radius: 20px; padding: 25px 15px; text-align: center; transition: all 0.3s ease; }
    .timeline-step:hover { background: rgba(255, 255, 255, 0.7); border-color: #D4AF37; }
    .timeline-number { font-size: 11px; font-weight: 700; color: #D4AF37; text-transform: uppercase; letter-spacing: 2px; margin-bottom: 8px; }
    .gold-divider { height: 1px; background: linear-gradient(90deg, transparent, #D4AF37 50%, transparent); margin: 50px auto; width: 60%; }
    .scroll-indicator { text-align: center; font-size: 11px; color: #D4AF37; font-weight: 600; letter-spacing: 2px; margin-top: 30px; }
    </style>
    """),
    unsafe_allow_html=True
)

# ==========================================
# 3. INTRO SPLASH SCREEN
# ==========================================
if "has_shown_splash" not in st.session_state:
    st.markdown("""<div class="splash-container"><div class="splash-text">✨ "Every skin has a story. Let's discover yours."</div></div>""", unsafe_allow_html=True)
    st.session_state.has_shown_splash = True

# ==========================================
# 4. CUSTOM CLICKABLE NAVIGATION BAR
# ==========================================
st.markdown(
    """
    <div class="luxury-nav">
        <a href="/" target="_self" class="nav-logo">🌸 AnAura</a>
        <div class="nav-links">
            <a href="/" target="_self">HOME</a>
            <a href="/Skin_Quiz" target="_self">SKIN QUIZ</a>
            <a href="/Product_Prediction" target="_self">PRODUCT PREDICTION</a>
            <a href="#about-section" target="_self">ABOUT</a>
            <a href="#contact-section" target="_self">CONTACT</a>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

# ==========================================
# 5. HERO COLUMN LAYOUT
# ==========================================
col_left, col_right = st.columns([1.1, 0.9], gap="large")

with col_left:
    st.markdown(
        textwrap.dedent("""
        <div class="brand-title-box">
            <h1 class="brand-logo-main">AnAura</h1>
            <div class="hero-subtitle">"Where Your Skin Meets Its Perfect Aura."</div>
            <p class="hero-description">
                Discover personalized skincare powered by Artificial Intelligence. Answer a few simple questions 
                and let AnAura analyze your skin to recommend products tailored specifically for you.
            </p>
        </div>
        """),
        unsafe_allow_html=True
    )
    
    c_btn1, c_btn2 = st.columns(2)
    with c_btn1:
        if st.button("✨ Start Skin Analysis", use_container_width=True, type="primary"):
            st.switch_page("pages/2_Skin_Quiz.py")    
    with c_btn2:
        st.markdown("""<a href="#features-section" target="_self" style="display: flex; justify-content: center; align-items: center; width: 100%; height: 38px; border: 1px solid rgba(111, 66, 193, 0.4); border-radius: 8px; color: #6F42C1; background-color: rgba(255,255,255,0.4); text-decoration: none; font-size: 14px; font-weight: 500; transition: all 0.2s;">🌸 Explore Features</a>""", unsafe_allow_html=True)

    st.markdown("""<div class="scroll-indicator">EXPLORE THE EXPERIENCE <br><span style="font-size: 16px;">↓</span></div>""", unsafe_allow_html=True)

with col_right:
    # 6. FLAT SVG ILLUSTRATION
    st.markdown(
        """<div style="text-align: center; position: relative;"><svg viewBox="0 0 500 500" width="100%" height="450" style="filter: drop-shadow(0px 15px 30px rgba(111,66,193,0.15));"><defs><radialGradient id="auraGlow" cx="50%" cy="50%" r="50%"><stop offset="0%" style="stop-color:#FCE7F3;stop-opacity:1" /><stop offset="70%" style="stop-color:#EADCF8;stop-opacity:0.6" /><stop offset="100%" style="stop-color:#FFFDF9;stop-opacity:0" /></radialGradient><linearGradient id="goldMoon" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" style="stop-color:#D4AF37;stop-opacity:1" /><stop offset="100%" style="stop-color:#FFFDF9;stop-opacity:0.4" /></linearGradient><linearGradient id="glassGrad" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" style="stop-color:#FFF;stop-opacity:0.7" /><stop offset="50%" style="stop-color:#EEE;stop-opacity:0.2" /><stop offset="100%" style="stop-color:#6F42C1;stop-opacity:0.4" /></linearGradient></defs><circle cx="250" cy="250" r="220" fill="url(#auraGlow)" /><path d="M 270,100 A 130,130 0 1,0 380,310 A 115,115 0 1,1 270,100 Z" fill="url(#goldMoon)" opacity="0.85" /><rect x="200" y="240" width="100" height="120" rx="20" fill="url(#glassGrad)" stroke="rgba(255,255,255,0.8)" stroke-width="2" /><rect x="220" y="210" width="60" height="30" rx="8" fill="#D4AF37" /><line x1="220" y1="280" x2="280" y2="280" stroke="rgba(111,66,193,0.3)" stroke-width="2" /><text x="250" y="315" font-family="'Cormorant Garamond', serif" font-size="12" fill="#6F42C1" text-anchor="middle" font-weight="bold">AnAura</text><path d="M 120,380 Q 140,280 180,240" fill="none" stroke="#6F42C1" stroke-width="3" opacity="0.7" /><circle cx="180" cy="240" r="6" fill="#EEE6FF" /><circle cx="170" cy="260" r="8" fill="#EEE6FF" /><circle cx="160" cy="280" r="7" fill="#EEE6FF" /><path d="M 330,350 Q 380,300 370,250 C 350,280 320,310 330,350" fill="#D4AF37" opacity="0.8" /><path d="M 300,380 Q 340,350 350,310 C 330,330 310,350 300,380" fill="#D4AF37" opacity="0.6" stroke="#FFF" stroke-width="1"/><circle cx="150" cy="150" r="4" fill="#FFF" /><circle cx="340" cy="180" r="6" fill="#FFF" /><path d="M 150,130 L 153,137 L 160,140 L 153,143 L 150,150 L 147,143 L 140,140 L 147,137 Z" fill="#D4AF37" /><path d="M 360,220 L 362,225 L 368,227 L 362,229 L 360,234 L 358,229 L 352,227 L 358,225 Z" fill="#D4AF37" /><line x1="120" y1="320" x2="160" y2="350" stroke="#D4AF37" stroke-width="4" /><circle cx="115" cy="315" r="12" fill="#F9F1FF" stroke="#6F42C1" stroke-width="2" /><circle cx="165" cy="355" r="8" fill="#F9F1FF" stroke="#6F42C1" stroke-width="2" /></svg></div>""",
        unsafe_allow_html=True
    )

st.markdown('<div class="gold-divider"></div>', unsafe_allow_html=True)

# ==========================================
# 7. INTERACTIVE FEATURES DISPLAY
# ==========================================
st.markdown("<div id='features-section' style='padding-top: 50px;'><h2 style='text-align: center; font-family: \"Cormorant Garamond\", serif; color: #6F42C1; font-size: 34px; margin-bottom: 30px;'>🌸 Intelligent Skincare Features</h2></div>", unsafe_allow_html=True)

f_col1, f_col2, f_col3, f_col4 = st.columns(4, gap="medium")

with f_col1:
    st.markdown("""
        <input type="checkbox" id="modal-1" class="modal-checkbox">
        <label for="modal-1" class="glass-feature-card-label">
            <div class="glass-feature-card">
                <div class="feature-icon">🧴</div>
                <h4 style="color: #6F42C1; font-size: 15px; margin-bottom: 10px;">Smart Skin Type Detection</h4>
                <p style="color: #666; font-size: 13px; line-height: 1.6;">Analyze your skin through an intelligent, conversational four-question assessment.</p>
                <div class="learn-more-text">Click to learn more →</div>
            </div>
        </label>
        <div class="modal-overlay">
            <label for="modal-1" class="modal-close-area"></label>
            <div class="modal-content">
                <label for="modal-1" class="modal-close-btn">×</label>
                <h2 class="modal-title">🧴 Smart Skin Type Detection</h2>
                <p class="modal-desc">AnAura AI analyzes the answers provided during the skin assessment and predicts the user's skin type using a machine learning model. The prediction identifies one of the following skin types:</p>
                <ul class="modal-bullets">
                    <li>Normal</li><li>Dry</li><li>Oily</li><li>Combination</li><li>Sensitive</li>
                </ul>
                <p class="modal-desc">This prediction becomes the foundation for cosmetic product prediction.</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

with f_col2:
    st.markdown("""
        <input type="checkbox" id="modal-2" class="modal-checkbox">
        <label for="modal-2" class="glass-feature-card-label">
            <div class="glass-feature-card">
                <div class="feature-icon">🤖</div>
                <h4 style="color: #6F42C1; font-size: 15px; margin-bottom: 10px;">AI Cosmetic Prediction</h4>
                <p style="color: #666; font-size: 13px; line-height: 1.6;">Receive verified product regimens carefully formulated for your distinct layers.</p>
                <div class="learn-more-text">Click to learn more →</div>
            </div>
        </label>
        <div class="modal-overlay">
            <label for="modal-2" class="modal-close-area"></label>
            <div class="modal-content">
                <label for="modal-2" class="modal-close-btn">×</label>
                <h2 class="modal-title">✨ AI Cosmetic Prediction</h2>
                <p class="modal-desc">After the skin type has been predicted, users can personalize their cosmetic prediction by selecting:</p>
                <ul class="modal-bullets">
                    <li>Product Category</li><li>Preferred Brand</li><li>Ingredients</li><li>Budget</li>
                </ul>
                <p class="modal-desc">AnAura AI then predicts the most suitable cosmetic products based on these selections.</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

with f_col3:
    st.markdown("""
        <input type="checkbox" id="modal-3" class="modal-checkbox">
        <label for="modal-3" class="glass-feature-card-label">
            <div class="glass-feature-card">
                <div class="feature-icon">🌿</div>
                <h4 style="color: #6F42C1; font-size: 15px; margin-bottom: 10px;">Ingredient Intelligence</h4>
                <p style="color: #666; font-size: 13px; line-height: 1.6;">Discover botanical components and actives that align with your profile.</p>
                <div class="learn-more-text">Click to learn more →</div>
            </div>
        </label>
        <div class="modal-overlay">
            <label for="modal-3" class="modal-close-area"></label>
            <div class="modal-content">
                <label for="modal-3" class="modal-close-btn">×</label>
                <h2 class="modal-title">🌿 Ingredient Intelligence</h2>
                <p class="modal-desc">Explore the active ingredients contained in cosmetic products. Ingredient information helps users better understand the composition of each predicted product and supports informed skincare decisions.</p>
                <p class="modal-desc">Ingredients displayed in the prediction results come directly from the dataset.</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

with f_col4:
    st.markdown("""
        <input type="checkbox" id="modal-4" class="modal-checkbox">
        <label for="modal-4" class="glass-feature-card-label">
            <div class="glass-feature-card">
                <div class="feature-icon">💎</div>
                <h4 style="color: #6F42C1; font-size: 15px; margin-bottom: 10px;">Personalized Experience</h4>
                <p style="color: #666; font-size: 13px; line-height: 1.6;">A completely customized interface tailored to your diagnostic profile progress.</p>
                <div class="learn-more-text">Click to learn more →</div>
            </div>
        </label>
        <div class="modal-overlay">
            <label for="modal-4" class="modal-close-area"></label>
            <div class="modal-content">
                <label for="modal-4" class="modal-close-btn">×</label>
                <h2 class="modal-title">💎 Personalized Experience</h2>
                <p class="modal-desc">Every prediction is personalized according to the user's unique selections. AnAura AI combines:</p>
                <ul class="modal-bullets">
                    <li>Predicted Skin Type</li><li>Product Category</li><li>Preferred Brand</li><li>Ingredient Preferences</li><li>Budget</li>
                </ul>
                <p class="modal-desc">to generate a customized cosmetic prediction experience.</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="gold-divider"></div>', unsafe_allow_html=True)

# ==========================================
# 8. HOW IT WORKS GRID
# ==========================================
st.markdown("<h2 style='text-align: center; font-family: \"Cormorant Garamond\", serif; color: #6F42C1; font-size: 34px;'>✨ How It Works</h2>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 14px; color: #8E8E8E; margin-bottom: 40px;'>Four elegant steps to dynamic skin transformation</p>", unsafe_allow_html=True)

st.markdown(
    textwrap.dedent("""
    <div class="timeline-container">
        <div class="timeline-step">
            <div class="timeline-number">Step 1</div>
            <div style="font-size: 28px; margin-bottom: 10px;">📋</div>
            <h5 style="color: #6F42C1; margin: 0 0 10px 0; font-size: 14px;">Skin Assessment</h5>
            <p style="color: #777; font-size: 12px; margin: 0; line-height: 1.5;">Answer 4 simple, high-fidelity diagnostic questions.</p>
        </div>
        <div style="align-self: center; color: #D4AF37; font-size: 20px; font-weight: bold;">➔</div>
        <div class="timeline-step">
            <div class="timeline-number">Step 2</div>
            <div style="font-size: 28px; margin-bottom: 10px;">🧠</div>
            <h5 style="color: #6F42C1; margin: 0 0 10px 0; font-size: 14px;">AI Profiling</h5>
            <p style="color: #777; font-size: 12px; margin: 0; line-height: 1.5;">Our algorithms evaluate oil, moisture, and sensitivity scales.</p>
        </div>
        <div style="align-self: center; color: #D4AF37; font-size: 20px; font-weight: bold;">➔</div>
        <div class="timeline-step">
            <div class="timeline-number">Step 3</div>
            <div style="font-size: 28px; margin-bottom: 10px;">🌸</div>
            <h5 style="color: #6F42C1; margin: 0 0 10px 0; font-size: 14px;">Classification</h5>
            <p style="color: #777; font-size: 12px; margin: 0; line-height: 1.5;">Identify your structural skin type immediately.</p>
        </div>
        <div style="align-self: center; color: #D4AF37; font-size: 20px; font-weight: bold;">➔</div>
        <div class="timeline-step">
            <div class="timeline-number">Step 4</div>
            <div style="font-size: 28px; margin-bottom: 10px;">🎁</div>
            <h5 style="color: #6F42C1; margin: 0 0 10px 0; font-size: 14px;">Luxury Regimen</h5>
            <p style="color: #777; font-size: 12px; margin: 0; line-height: 1.5;">Unveil personalized, premium product suggestions.</p>
        </div>
    </div>
    """),
    unsafe_allow_html=True
)

# ==========================================
# 9. DYNAMIC ANCHOR SECTIONS (For About & Contact Links)
# ==========================================
st.markdown(
    """<div id="about-section" style="padding-top: 60px; margin-top: 40px;"><h2 style='text-align: center; font-family: "Cormorant Garamond", serif; color: #6F42C1; font-size: 34px;'>🌸 About AnAura AI</h2><p style='text-align: center; max-width: 700px; margin: 0 auto; color: #555; line-height: 1.8;'>Your skin deserves care that's made just for you. AnAura uses Artificial Intelligence to understand your skin through a simple quiz and provides personalized skincare recommendations based on your unique skin profile. Experience a smarter, easier, and more beautiful way to care for your skin..</p></div>""",
    unsafe_allow_html=True
)

st.markdown('<div class="gold-divider"></div>', unsafe_allow_html=True)

st.markdown(
    """<div id="contact-section" style="padding-top: 60px; margin-bottom: 60px;"><h2 style='text-align: center; font-family: "Cormorant Garamond", serif; color: #6F42C1; font-size: 34px;'>✨ Connect With Us</h2><p style='text-align: center; color: #777; font-size: 14px;'>Have questions about your skin report? Reach our concierge specialists.</p><p style='text-align: center;'><a href="mailto:anaghasaura@gmail.com" style="color: #D4AF37; text-decoration: none; font-weight: 600; letter-spacing: 1px;">anaghasaura@gmail.com</a></p></div>""",
    unsafe_allow_html=True
)

# ==========================================
# 10. MODAL ESCAPE KEY LISTENER HANDLER
# ==========================================
components.html(
    """
    <script>
        const parentDoc = window.parent.document;
        parentDoc.addEventListener('keydown', function(event) {
            if (event.key === 'Escape') {
                const checkboxes = parentDoc.querySelectorAll('.modal-checkbox');
                checkboxes.forEach(cb => cb.checked = false);
            }
        });
    </script>
    """,
    height=0,
    width=0
)