import streamlit as st
import pickle
import pandas as pd
import numpy as np
import os
from prediction import generate_anaura_recommendations

# --- 1. Editorial Typography & Luxury Brand CSS Injection ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;0,700;1,400&family=Poppins:wght@300;400;500;600;700&display=swap');

    /* Premium Fluid Layout & Global Reset */
    .stApp {
        background: radial-gradient(circle at 10% 10%, #FCF8F5 0%, #F8F2FF 40%, #FDEBF3 70%, #F8E8C8 100%);
        font-family: 'Poppins', sans-serif;
        color: #2C2C2C;
    }
    
    /* Elegant Typography Hierarchy */
    h1, h2, h3 {
        font-family: 'Cormorant Garamond', serif !important;
        font-weight: 500 !important;
        color: #1A1A1A !important;
        letter-spacing: -0.5px !important;
    }

    /* Ambient Subtle Layered Background Blobs */
    .bg-gradient-blobs {
        position: fixed;
        top: 0; left: 0; width: 100vw; height: 100vh;
        z-index: 0;
        pointer-events: none;
    }
    .blob {
        position: absolute;
        border-radius: 50%;
        filter: blur(120px);
        opacity: 0.5;
    }
    .blob-1 { top: 10%; left: -5%; width: 500px; height: 500px; background: #FCF8F5; }
    .blob-2 { top: 40%; right: -10%; width: 600px; height: 600px; background: #F8F2FF; }
    .blob-3 { bottom: -5%; left: 20%; width: 550px; height: 550px; background: #FDEBF3; }

    /* Performance-Optimized Fade & Floating Animations */
    @keyframes subtleFadeIn {
        from { opacity: 0; transform: translateY(12px); }
        to { opacity: 1; transform: translateY(0); }
    }
    @keyframes premiumFloat {
        0%, 100% { transform: translateY(0px) cubic-bezier(0.45, 0, 0.55, 1); }
        50% { transform: translateY(-12px) cubic-bezier(0.45, 0, 0.55, 1); }
    }
    @keyframes shimmerEffect {
        0% { opacity: 0.3; }
        50% { opacity: 0.8; }
        100% { opacity: 0.3; }
    }

    /* Compact Luxury Hero Container with Tight Spacing */
    .hero-container {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 35px 0 10px 0;
        animation: subtleFadeIn 1s cubic-bezier(0.16, 1, 0.3, 1);
        z-index: 1;
        position: relative;
    }
    .hero-text-section {
        flex: 1.3;
        padding-right: 50px;
    }
    .brand-overline {
        font-family: 'Poppins', sans-serif;
        font-size: 0.8rem;
        font-weight: 600;
        letter-spacing: 5px;
        color: #C9A227;
        text-transform: uppercase;
        margin-bottom: 10px;
    }
    .hero-title {
        font-size: 3.2rem !important;
        line-height: 1.15 !important;
        margin-bottom: 5px !important;
        color: #1A1A1A !important;
    }
    .gold-accent-line {
        width: 90px;
        height: 1.5px;
        background: linear-gradient(90deg, #C9A227 0%, rgba(201, 162, 39, 0) 100%);
        margin: 15px 0 20px 0;
    }
    .hero-tagline {
        font-size: 1.1rem;
        color: #555555;
        line-height: 1.6;
        font-weight: 300;
    }
    
    /* Compact Multi-Product Campaign Preview Frame */
    .hero-illustration-showcase {
        flex: 0.8;
        display: flex;
        justify-content: center;
        align-items: center;
        position: relative;
        min-height: 360px;
        animation: premiumFloat 4s ease-in-out infinite;
    }
    .product-campaign-group {
        position: relative;
        width: 100%;
        height: 100%;
        display: flex;
        justify-content: center;
        align-items: center;
    }
    
    /* Layered Visual Element Map */
    .showcase-item {
        position: absolute;
        filter: drop-shadow(0 12px 20px rgba(108, 91, 123, 0.1));
        transition: all 0.4s ease;
    }
    .serum-bottle { font-size: 120px; z-index: 3; transform: translate(-20px, 15px); }
    .cream-jar { font-size: 95px; z-index: 4; transform: translate(50px, 40px); }
    .cleanser-tube { font-size: 110px; z-index: 2; transform: translate(-75px, -30px) rotate(-10deg); }
    .oil-dropper { font-size: 85px; z-index: 5; transform: translate(15px, -50px); }
    
    /* Environmental Embellishments */
    .botanical-leaf-1 { font-size: 38px; z-index: 1; transform: translate(-120px, 50px) rotate(45deg); opacity: 0.7; }
    .botanical-leaf-2 { font-size: 30px; z-index: 6; transform: translate(100px, -25px) rotate(-25deg); opacity: 0.8; }
    .lavender-petal { font-size: 24px; z-index: 6; transform: translate(-15px, 95px); animation: shimmerEffect 3s infinite alternate; }
    .water-drop { font-size: 20px; z-index: 6; transform: translate(75px, 80px); opacity: 0.6; }
    
    /* Core Backplate Lighting */
    .glow-backplate {
        position: absolute;
        width: 260px; height: 260px;
        background: radial-gradient(circle, rgba(248, 242, 255, 0.7) 0%, rgba(253, 235, 243, 0.5) 40%, rgba(248, 232, 200, 0.3) 70%, transparent 100%);
        filter: blur(25px);
        z-index: 0;
    }
    .sparkles-overlay {
        position: absolute;
        font-size: 18px;
        color: #C9A227;
        animation: shimmerEffect 2s infinite ease-in-out;
    }

    /* Luxury Unified Predictive Glassmorphism Engine Input Card applied natively */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(255, 255, 255, 0.4) !important;
        backdrop-filter: blur(25px) !important;
        -webkit-backdrop-filter: blur(25px) !important;
        border: 1px solid rgba(201, 162, 39, 0.22) !important;
        border-radius: 24px !important;
        padding: 30px 35px !important;
        box-shadow: 0 25px 55px rgba(165, 140, 185, 0.05),
                    inset 0 0 30px rgba(255, 255, 255, 0.5) !important;
        margin-top: 20px !important;
        animation: subtleFadeIn 1.2s cubic-bezier(0.16, 1, 0.3, 1);
    }
    
    .field-label {
        font-size: 0.92rem;
        font-weight: 500;
        color: #3D3D3D;
        margin-bottom: 10px;
        display: flex;
        align-items: center;
        gap: 8px;
        letter-spacing: 0.3px;
    }

    /* Signature Metallic-Lustre Gradient Form Button Override */
    div.stButton > button {
        background: linear-gradient(135deg, #D6C7E8 0%, #FDEBF3 60%, #F8E8C8 100%) !important;
        color: #4A3E56 !important;
        border: 1px solid rgba(201, 162, 39, 0.3) !important;
        border-radius: 30px !important;
        padding: 16px 40px !important;
        font-size: 1.05rem !important;
        font-weight: 500 !important;
        letter-spacing: 1.5px !important;
        text-transform: uppercase !important;
        box-shadow: 0 10px 30px rgba(214, 199, 232, 0.4), 
                    0 0 20px rgba(248, 232, 200, 0.2) !important;
        transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1) !important;
        margin-top: 20px;
        width: 100%;
    }
    div.stButton > button:hover {
        transform: translateY(-2px) !important;
        background: linear-gradient(135deg, #E2D7F2 0%, #FFF2F7 100%) !important;
        box-shadow: 0 15px 35px rgba(214, 199, 232, 0.6), 
                    0 0 25px rgba(201, 162, 39, 0.25) !important;
        color: #2C2235 !important;
    }

    /* Structural Clean Luxury Footer Element Frame */
    .editorial-luxury-footer {
        border-top: 1px solid rgba(201, 162, 39, 0.12);
        padding: 35px 0;
        text-align: center;
        margin-top: 50px;
        z-index: 1;
        position: relative;
    }
    .footer-brand-statement {
        font-family: 'Cormorant Garamond', serif;
        font-size: 1.35rem;
        font-style: italic;
        color: #3A3A3A;
        margin-bottom: 6px;
    }
    .footer-credits {
        font-size: 0.8rem;
        letter-spacing: 1px;
        text-transform: uppercase;
        color: #8E8E8E;
    }
</style>

<div class="bg-gradient-blobs">
    <div class="blob blob-1"></div>
    <div class="blob blob-2"></div>
    <div class="blob blob-3"></div>
</div>
""", unsafe_allow_html=True)

# --- 2. Model & Data Caching Infrastructure Layer ---
BASE_DIR = os.path.dirname(os.path.dirname(__file__)) 
MODEL_PATH = os.path.join(BASE_DIR, "cosmetic_model.pkl")

try:
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)
except Exception as e:
    model = None

df = st.session_state.dataset

available_categories = sorted(df['Label'].unique().tolist())
available_brands = ["Any Brand"] + sorted(df['Brand'].unique().tolist())

all_raw_ingredients = []
for entry in df['Ingredients'].dropna().tolist():
    all_raw_ingredients.extend([i.strip() for i in entry.split(",") if len(i.strip()) > 1])
unique_ingredients_list = sorted(list(set(all_raw_ingredients)))

# Synchronize automated skin diagnostics profile if mapped inside active memory state
default_skin_index = 0
if "predicted_skin_type" in st.session_state:
    skin_types_array = ["Combination", "Dry", "Normal", "Oily", "Sensitive"]
    if st.session_state.predicted_skin_type in skin_types_array:
        default_skin_index = skin_types_array.index(st.session_state.predicted_skin_type)

# --- 3. Compact Premium Predictive Hero Component ---
st.markdown("""
<div class="hero-container">
    <div class="hero-text-section">
        <div class="brand-overline">AnAura AI</div>
        <h1 class="hero-title">AI Cosmetic Product Prediction</h1>
        <div class="gold-accent-line"></div>
        <p class="hero-tagline">Configure your detailed biological metrics, ingredient selections, and budget below to calibrate our diagnostic prediction framework.</p>
    </div>
    <div class="hero-illustration-showcase">
        <div class="glow-backplate"></div>
        <div class="sparkles-overlay" style="top:25%; left:20%;">✨</div>
        <div class="sparkles-overlay" style="bottom:30%; right:22%; animation-delay: 1s;">✨</div>
        <div class="product-campaign-group">
            <div class="showcase-item cleanser-tube">🧼</div>
            <div class="showcase-item oil-dropper">💧</div>
            <div class="showcase-item serum-bottle">🧪</div>
            <div class="showcase-item cream-jar">🧴</div>
            <div class="showcase-item botanical-leaf-1">🌿</div>
            <div class="showcase-item botanical-leaf-2">🌱</div>
            <div class="showcase-item lavender-petal">🌸</div>
            <div class="showcase-item water-drop">💦</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# --- 4. Streamlined Glassmorphism Form Module ---
# Using native container with a border lets us wrap our fields securely inside a single CSS layout component
with st.container(border=True):
    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.markdown('<div class="field-label">🧬 Skin Type</div>', unsafe_allow_html=True)
        skin_type = st.selectbox("Skin Biological Profile Menu", ["Combination", "Dry", "Normal", "Oily", "Sensitive"], index=default_skin_index, label_visibility="collapsed")
        
        st.write("")
        st.markdown('<div class="field-label">🌿 Ingredients</div>', unsafe_allow_html=True)
        selected_ingredients = st.multiselect("Active Ingredients Filter Field", unique_ingredients_list, label_visibility="collapsed")

    with col2:
        st.markdown('<div class="field-label">🧴 Product Category</div>', unsafe_allow_html=True)
        category = st.selectbox("Desired Category Formulation Menu", available_categories, label_visibility="collapsed")
        
        st.write("")
        st.markdown('<div class="field-label">🏷 Preferred Brand</div>', unsafe_allow_html=True)
        brand = st.selectbox("Preferred Brand Line Menu", available_brands, label_visibility="collapsed")

    st.write("")
    min_price = float(df['Price'].min())
    max_price = float(df['Price'].max())
    st.markdown('<div class="field-label">💰 Budget ($)</div>', unsafe_allow_html=True)
    budget = st.slider("Maximum Price Allocation Slider Layout", min_price, max_price, 50.0, label_visibility="collapsed")

    st.write("")
    # ML Loop execution pipeline logic 
    if st.button("✨ Find My Perfect Match", use_container_width=True):
        with st.spinner("AnAura AI is evaluating chemical composition matrices..."):
            
            recommendations = generate_anaura_recommendations(
                skin_type=skin_type,
                category=category,
                selected_ingredients=selected_ingredients,
                brand=brand,
                max_budget=budget,
                dataset=df
            )
            
            st.session_state.prediction_results_df = recommendations
            st.session_state.selected_skin_profile = skin_type

            if model is not None:
                comp = 1 if skin_type == "Combination" else 0
                dry = 1 if skin_type == "Dry" else 0
                norm = 1 if skin_type == "Normal" else 0
                oil = 1 if skin_type == "Oily" else 0
                sens = 1 if skin_type == "Sensitive" else 0
                
                input_features = np.array([[budget, comp, dry, norm, oil, sens]])
                
                try:
                    prediction = model.predict(input_features)
                    st.session_state['prediction_result'] = prediction[0]
                    st.session_state['user_price'] = budget
                except Exception as e:
                    st.session_state['prediction_result'] = None

            st.switch_page("views/4_Prediction_Result.py")

# --- 5. Editorial Brand Footer ---
st.markdown("""
<div class="editorial-luxury-footer">
    <div class="footer-brand-statement">Your Beauty. Your Confidence. Powered by Intelligence.</div>
    <div class="footer-credits">Made with ❤️ by AnAura AI</div>
</div>
""", unsafe_allow_html=True)