import streamlit as st
import time

# --- 1. Page Configuration ---
st.set_config = st.set_page_config(
    page_title="AnAura AI | Luxury Skincare",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# --- 2. Advanced CSS for Luxury Aesthetic & Animations ---
st.markdown("""
<style>
    /* Animated Gradient Background */
    .stApp {
        background: linear-gradient(135deg, #FFF9F2 0%, #EADCF8 50%, #FCE7F3 100%);
        background-size: 400% 400%;
        animation: gradientBG 15s ease infinite;
        font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
        color: #4A4A4A;
    }
    @keyframes gradientBG {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    /* Floating Particles and Sparkles */
    .stApp::before {
        content: '';
        position: fixed;
        top: 0; left: 0; width: 100%; height: 100%;
        background-image: 
            radial-gradient(circle at 20% 30%, rgba(255,255,255,0.8) 2px, transparent 4px),
            radial-gradient(circle at 80% 40%, rgba(255,255,255,0.6) 3px, transparent 6px),
            radial-gradient(circle at 40% 80%, rgba(255,255,255,0.9) 2px, transparent 5px);
        background-size: 200px 200px;
        animation: floatParticles 20s linear infinite;
        pointer-events: none;
        z-index: 0;
    }
    @keyframes floatParticles {
        0 { transform: translateY(0); }
        100% { transform: translateY(-200px); }
    }

    /* Glassmorphism Cards */
    .glass-card {
        background: rgba(255, 255, 255, 0.4);
        backdrop-filter: blur(24px);
        -webkit-backdrop-filter: blur(24px);
        border: 1px solid rgba(255, 255, 255, 0.7);
        border-radius: 24px;
        padding: 40px;
        box-shadow: 0 15px 35px rgba(165, 140, 185, 0.15), 
                    inset 0 0 20px rgba(255, 255, 255, 0.5);
        animation: slideUp 0.8s cubic-bezier(0.16, 1, 0.3, 1);
        z-index: 1;
        position: relative;
    }
    @keyframes slideUp {
        0% { opacity: 0; transform: translateY(30px); }
        100% { opacity: 1; transform: translateY(0); }
    }

    /* Stable Height & Centering for Quiz Cards to prevent jumping */
    .quiz-card {
        min-height: 280px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        text-align: center;
    }

    /* Streamlit Button Styling (Targeting Option Cards) */
    div.stButton > button {
        width: 100%;
        min-height: 85px; /* Keeps all option buttons identical in height */
        background: rgba(255, 255, 255, 0.6) !important;
        border: 2px solid transparent !important;
        border-radius: 20px !important;
        padding: 15px 20px !important;
        color: #4A4A4A !important;
        font-size: 1.1rem !important;
        font-weight: 500 !important;
        text-align: center !important;
        box-shadow: 0 4px 15px rgba(0,0,0,0.05) !important;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275) !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        white-space: pre-wrap !important; /* Allows line breaks gracefully */
    }
    div.stButton > button:hover {
        transform: translateY(-5px) scale(1.01) !important;
        background: rgba(255, 255, 255, 0.9) !important;
        border-color: rgba(212, 175, 55, 0.6) !important; /* Champagne Gold border */
        box-shadow: 0 15px 30px rgba(212, 175, 55, 0.2),
                    0 0 20px rgba(255, 255, 255, 0.8) !important;
    }
    
    /* Primary / Action Buttons (Start, Recommendations, etc.) */
    button[kind="primary"] {
        background: linear-gradient(135deg, #D4AF37 0%, #F3E5AB 100%) !important;
        color: white !important;
        border: none !important;
        text-align: center !important;
        font-weight: bold !important;
        min-height: 55px !important; /* Standardized action button height */
        box-shadow: 0 8px 20px rgba(212, 175, 55, 0.4) !important;
    }
    button[kind="primary"]:hover {
        transform: translateY(-3px) !important;
        box-shadow: 0 12px 25px rgba(212, 175, 55, 0.6) !important;
    }

    /* The Crystal Orb (Loading Screen) */
    .crystal-orb-container {
        display: flex;
        justify-content: center;
        align-items: center;
        margin: 40px 0;
    }
    .crystal-orb {
        width: 140px; height: 140px;
        border-radius: 50%;
        background: radial-gradient(circle at 30% 30%, #FFF, #EADCF8, #D4AF37);
        box-shadow: 0 0 60px rgba(212, 175, 55, 0.4),
                    inset 0 0 30px rgba(255,255,255,0.8);
        animation: levitate 3s ease-in-out infinite, glow 2s alternate infinite;
    }
    @keyframes levitate {
        0%, 100% { transform: translateY(0) rotate(0deg); }
        50% { transform: translateY(-20px) rotate(10deg); }
    }
    @keyframes glow {
        0% { box-shadow: 0 0 40px rgba(234, 220, 248, 0.4); }
        100% { box-shadow: 0 0 80px rgba(252, 231, 243, 0.8); }
    }

    /* Progress Ring Text */
    .progress-text {
        font-size: 0.9rem;
        color: #8C7A9E;
        text-transform: uppercase;
        letter-spacing: 2px;
        margin-bottom: 15px;
        text-align: center;
    }

    /* Result Stat Cards */
    .stat-card {
        background: rgba(255,255,255,0.5);
        border-radius: 16px;
        padding: 15px;
        text-align: center;
        box-shadow: 0 4px 10px rgba(0,0,0,0.03);
        margin-top: 10px;
        border: 1px solid rgba(255,255,255,0.8);
    }
    
    /* Premium Bobbing Animation for Emojis */
    .bobbing-stickers {
        font-size: 80px;
        text-align: center;
        margin: 30px 0;
        animation: smoothFloat 5s ease-in-out infinite;
    }
    @keyframes smoothFloat {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-25px); }
    }
    
    /* Header alignments */
    h1, h2, h3 { text-align: center; color: #3A3A3A; font-family: 'Georgia', serif; }
</style>
""", unsafe_allow_html=True)


# --- 3. State Management ---
if "step" not in st.session_state:
    st.session_state.step = 0


# --- Smart Skin Profile Calculation Logic ---
def calculate_skin_profile(answers):
    # Fallback default profile
    profile = {
        "type": "Normal Skin",
        "desc": "Your skin is well-balanced, feeling comfortable, soft, and clear. Keep it radiant with standard hydration and protection.",
        "hydration": "88%",
        "oil": "Balanced",
        "sensitivity": "Low",
        "barrier": "Healthy",
        "emojis": "👩🏼 ✨ 🧴 🌿"
    }
    
    if not answers:
        return profile
        
    q1 = answers.get("q1")
    q2 = answers.get("q2")
    q3 = answers.get("q3")
    q4 = answers.get("q4")
    
    # Initialize point system
    scores = {
        "Normal": 0,
        "Dry": 0,
        "Oily": 0,
        "Combination": 0,
        "Sensitive": 0
    }
    
    # --- Q1: Cleansing Baseline ---
    if q1 == "Tight & Stripped":
        scores["Dry"] += 3
    elif q1 == "Balanced & Soft":
        scores["Normal"] += 3
    elif q1 == "Refreshed":
        scores["Normal"] += 1
        scores["Combination"] += 1
    elif q1 == "Still Oily":
        scores["Oily"] += 3
        
    # --- Q2: Sebum Activity ---
    if q2 == "Never (Stays Matte)":
        scores["Dry"] += 2
    elif q2 == "By Afternoon (T-zone)":
        scores["Combination"] += 3
    elif q2 == "Within Hours":
        scores["Oily"] += 2
    elif q2 == "Constantly":
        scores["Oily"] += 3
        
    # --- Q3: Texture Check ---
    if q3 == "Rarely":
        scores["Normal"] += 2
    elif q3 == "Seasonally":
        scores["Combination"] += 1
        scores["Dry"] += 1
    elif q3 == "Frequently":
        scores["Dry"] += 2
    elif q3 == "Always":
        scores["Dry"] += 3
        
    # --- Q4: Sensitivity Index ---
    if q4 == "Very Resilient":
        scores["Normal"] += 1
        profile["sensitivity"] = "Low"
        profile["barrier"] = "Healthy"
    elif q4 == "Moderately Sensitive":
        scores["Sensitive"] += 1.5
        profile["sensitivity"] = "Mild"
        profile["barrier"] = "Healthy"
    elif q4 == "Sensitive":
        scores["Sensitive"] += 3
        profile["sensitivity"] = "Moderate"
        profile["barrier"] = "Vulnerable"
    elif q4 == "Highly Reactive":
        scores["Sensitive"] += 4
        profile["sensitivity"] = "High"
        profile["barrier"] = "Compromised"
        
    # --- Determine Skin Type Winner ---
    if scores["Sensitive"] >= 3:
        profile["type"] = "Sensitive Skin"
        profile["desc"] = "Your skin is highly reactive, easily irritated, and prone to redness. You need ultra-gentle, fragrance-free formulas that focus on soothing and barrier repair."
        profile["hydration"] = "60%"
        profile["oil"] = "Moderate" if scores["Combination"] > scores["Dry"] else "Low"
        profile["emojis"] = "👩🏼 🛡️ 🩹 ✨"
    else:
        base_types = ["Normal", "Dry", "Oily", "Combination"]
        winner = max(base_types, key=lambda t: scores[t])
        
        if winner == "Oily":
            profile["type"] = "Oily Skin"
            profile["desc"] = "Your skin produces excess sebum, particularly in the T-zone and cheeks. Look for lightweight, oil-balancing, and non-comedogenic formulas."
            profile["hydration"] = "74%"
            profile["oil"] = "High"
            profile["emojis"] = "👩🏼 🫧 🧴 ⚡"
        elif winner == "Dry":
            profile["type"] = "Dry Skin"
            profile["desc"] = "Your skin lacks natural moisture and lipids, causing tightness or flakiness. Rich creams, ceramides, and hydrating serums are your best friends."
            profile["hydration"] = "48%"
            profile["oil"] = "Low"
            profile["emojis"] = "👩🏼 🍂 🧴 💧"
        elif winner == "Combination":
            profile["type"] = "Combination Skin"
            profile["desc"] = "Your skin is oily in the T-zone and normal to dry on the cheeks. Your skin needs products that balance oil while maintaining deep hydration."
            profile["hydration"] = "82%"
            profile["oil"] = "Moderate"
            profile["emojis"] = "👩🏼 🌸 🧴 🌿"
        else: # Normal
            profile["type"] = "Normal Skin"
            profile["desc"] = "Your skin is perfectly balanced, feeling comfortable, soft, and clear. Keep it radiant with standard hydration and defense protection."
            profile["hydration"] = "88%"
            profile["oil"] = "Balanced"
            profile["emojis"] = "👩🏼 ✨ 🧴 🌿"
            
    return profile


# --- 4. Application Views ---

# ---------------- HERO SECTION ----------------
if st.session_state.step == 0:
    st.markdown("""
        <div class="glass-card" style="text-align: center;">
            <h1 style="font-size: 2.8rem; margin-bottom: 10px;">✨ Discover Your Unique Skin Profile</h1>
            <p style="font-size: 1.2rem; color: #666; margin-bottom: 20px;">
                Answer four quick questions and let AnAura AI analyze your skin to recommend products made just for you.
            </p>
            <p style="color:#8C7A9E; font-style: italic; font-size: 1rem;">
                You're one step closer to personalized skincare.
            </p>
            <div class="bobbing-stickers">
              🌸 🫧 🧴 ✨
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    st.write("")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("✨ Start Personal Consultation", type="primary", use_container_width=True):
            st.session_state.step = 1
            st.rerun()

# ---------------- QUESTION INTERFACE ----------------
elif 1 <= st.session_state.step <= 4:
    step = st.session_state.step
    
    quiz_data = {
        1: {
            "title": "💧 Cleansing Baseline",
            "question": "How does your skin usually feel after washing your face?",
            "options": ["Tight & Stripped", "Balanced & Soft", "Refreshed", "Still Oily"]
        },
        2: {
            "title": "⚖️ Sebum Activity",
            "question": "How often does your face become oily throughout the day?",
            "options": ["Never (Stays Matte)", "By Afternoon (T-zone)", "Within Hours", "Constantly"]
        },
        3: {
            "title": "☁️ Texture Check",
            "question": "How often do you experience dry patches or flaking?",
            "options": ["Rarely", "Seasonally", "Frequently", "Always"]
        },
        4: {
            "title": "🌿 Sensitivity Index",
            "question": "How sensitive is your skin to new ingredients?",
            "options": ["Very Resilient", "Moderately Sensitive", "Sensitive", "Highly Reactive"]
        }
    }

    current_q = quiz_data[step]
    
    # Wrapped in the new 'quiz-card' style to enforce height consistency
    st.markdown(f"""
        <div class="glass-card quiz-card">
            <div class="progress-text">Question {step} of 4</div>
            <h2 style="margin-top: 0; margin-bottom: 20px;">{current_q["title"]}</h2>
            <p style="font-size: 1.25rem; margin: 0; line-height: 1.5;">
                {current_q["question"]}
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    st.write("") 
    
    cols = st.columns(2)
    for i, option in enumerate(current_q["options"]):
        with cols[i % 2]:
            if st.button(option, key=f"q{step}_{i}"):
                if "answers" not in st.session_state: st.session_state.answers = {}
                st.session_state.answers[f"q{step}"] = option
                
                if step < 4:
                    st.session_state.step += 1
                else:
                    st.session_state.step = 5
                st.rerun()
            
    st.write("")
    
    nav_col1, nav_col2, nav_col3 = st.columns([1, 2, 1])
    with nav_col1:
        if step > 1 and st.button("⬅ Previous"):
            st.session_state.step -= 1
            st.rerun()

# ---------------- MAGICAL LOADING SCREEN ----------------
elif st.session_state.step == 5:
    st.markdown("""
        <div class="glass-card" style="text-align: center; min-height: 60vh; display: flex; flex-direction: column; justify-content: center;">
            <div class="crystal-orb-container">
                <div class="crystal-orb"></div>
            </div>
            <h2>🧴 Analyzing your answers...</h2>
            <p style="color: #666;">Finding your unique skin profile...</p>
        </div>
    """, unsafe_allow_html=True)
    
    status_text = st.empty()
    progress_bar = st.progress(0)
    
    messages = [
        "✨ Understanding your skin...",
        "💧 Checking hydration...",
        "🌿 Studying oil balance...",
        "🌸 Measuring sensitivity...",
        "💖 Creating your skincare profile..."
    ]
    
    total_steps = 100
    for i in range(total_steps):
        progress_bar.progress(i + 1)
        msg_idx = min(i // 20, len(messages) - 1)
        status_text.markdown(f"<h3 style='color: #D4AF37; animation: fadeIn 0.5s;'>{messages[msg_idx]}</h3>", unsafe_allow_html=True)
        time.sleep(0.03)
        
    time.sleep(0.5)
    st.session_state.step = 6
    st.rerun()

# ---------------- RESULT SCREEN ----------------
elif st.session_state.step == 6:
    user_answers = st.session_state.get("answers", {})
    profile = calculate_skin_profile(user_answers)
    
    st.markdown(f"""
    <div style="text-align: center; margin: 30px 0;">
        <span style="background: linear-gradient(135deg, #FFF9F2, #FCE7F3); 
                     padding: 15px 35px; 
                     border-radius: 50px; 
                     font-size: 1.5rem; 
                     font-weight: bold; 
                     color: #D4AF37;
                     border: 2px solid #D4AF37;
                     box-shadow: 0 0 20px rgba(212, 175, 55, 0.3);">
            ✨ {profile['type']}
        </span>
    </div>
    
    <p style="text-align: center; font-size: 1.2rem; color: #555; line-height: 1.6; padding: 0 20px;">
        {profile['desc']}
    </p>
    
    <div style="font-size: 60px; text-align: center; margin: 20px 0;">
        {profile['emojis']}
    </div>
""", unsafe_allow_html=True) 
    
    st.write("")
    sc1, sc2, sc3, sc4 = st.columns(4)
    with sc1: st.markdown(f"<div class='stat-card'><b>💧 Hydration</b><br>{profile['hydration']}</div>", unsafe_allow_html=True)
    with sc2: st.markdown(f"<div class='stat-card'><b>🌿 Oil Balance</b><br>{profile['oil']}</div>", unsafe_allow_html=True)
    with sc3: st.markdown(f"<div class='stat-card'><b>🛡️ Sensitivity</b><br>{profile['sensitivity']}</div>", unsafe_allow_html=True)
    with sc4: st.markdown(f"<div class='stat-card'><b>✨ Skin Barrier</b><br>{profile['barrier']}</div>", unsafe_allow_html=True)
    
    st.write("")
    st.write("")
    
    col_btn1, col_btn2 = st.columns(2)
    with col_btn1:
        if st.button("✨ View Personalized Recommendations", type="primary", use_container_width=True):
            st.switch_page("views/3_Product_Prediction.py")
    with col_btn2:
        if st.button("🔄 Retake Quiz", use_container_width=True):
            st.session_state.answers = {}
            st.session_state.step = 0
            st.rerun()