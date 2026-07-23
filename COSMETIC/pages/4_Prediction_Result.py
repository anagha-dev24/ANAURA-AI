import streamlit as st
import pandas as pd
import numpy as np

# --- 1. Premium Editorial Skincare Consultation CSS Injection ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,600;0,700;1,400&family=Poppins:wght@300;400;500;600;700&display=swap');

    /* Global Luxury Ambient Canvas Background */
    .stApp {
        background: radial-gradient(circle at 10% 10%, #FCF8F5 0%, #F8F2FF 40%, #FDEBF3 70%, #F8E8C8 100%);
        font-family: 'Poppins', sans-serif;
        color: #2C2C2C;
    }
    
    /* Playfair Display Layout Headings Hierarchy */
    h1, h2, h3, .luxury-title {
        font-family: 'Playfair Display', serif !important;
        font-weight: 400 !important;
        color: #1A1A1A !important;
        letter-spacing: -0.3px !important;
    }

    /* Subtle Motion Graphics Performance Framework */
    @keyframes smoothFadeUp {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    @keyframes breathGlow {
        0%, 100% { opacity: 0.5; }
        50% { opacity: 0.9; }
    }

    /* Remove Streamlit's excessive bottom whitespace */
    .block-container {
        padding-bottom: 0rem !important;
    }
    footer {
        display: none !important;
    }

    /* Minimalist Luxury Brand Consultation Hero Canvas */
    .brand-hero-wrapper {
        padding: 45px 0 25px 0;
        animation: smoothFadeUp 1s cubic-bezier(0.16, 1, 0.3, 1);
        position: relative;
    }
    .brand-eyebrow {
        font-family: 'Poppins', sans-serif;
        font-size: 0.78rem;
        font-weight: 600;
        letter-spacing: 6px;
        color: #D4AF37;
        text-transform: uppercase;
        margin-bottom: 12px;
    }
    .consultation-main-title {
        font-size: 3rem !important;
        line-height: 1.2 !important;
        margin-bottom: 14px !important;
    }
    .consultation-subtitle {
        font-size: 1.05rem;
        color: #5A5A5A;
        line-height: 1.6;
        font-weight: 300;
        max-width: 780px;
        margin-bottom: 30px;
    }
    
    /* Elegant Clean Soft Glass Success Card */
    .luxury-success-banner {
        background: rgba(248, 242, 255, 0.45);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border: 1px solid rgba(214, 199, 232, 0.4);
        border-radius: 24px;
        padding: 22px 28px;
        display: inline-flex;
        align-items: center;
        gap: 18px;
        max-width: 100%;
        box-shadow: 0 15px 35px rgba(165, 140, 185, 0.03);
    }
    .sparkle-icon-glow {
        font-size: 26px;
        animation: breathGlow 2.5s infinite ease-in-out;
    }
    .success-banner-body h4 {
        margin: 0 0 4px 0 !important;
        font-family: 'Poppins', sans-serif !important;
        font-size: 0.98rem !important;
        font-weight: 600 !important;
        color: #2C2235 !important;
    }
    .success-banner-body p {
        margin: 0 !important;
        font-size: 0.9rem !important;
        color: #6C5B7B !important;
        font-weight: 300;
    }

    /* Premium Clean Diagnostic Message Backplate */
    .diagnostic-report-alert {
        background: rgba(255, 255, 255, 0.5);
        backdrop-filter: blur(20px);
        border-left: 2px solid #D4AF37;
        border-radius: 12px;
        padding: 16px 22px;
        margin: 25px 0 35px 0;
        box-shadow: 0 8px 30px rgba(0, 0, 0, 0.01);
        font-size: 0.92rem;
        color: #4A4A4A;
        line-height: 1.5;
    }

    /* Luxury Skincare Report Glassmorphism Product Card Design */
    .luxury-product-card {
        background: rgba(252, 248, 245, 0.45);
        backdrop-filter: blur(30px);
        -webkit-backdrop-filter: blur(30px);
        border: 1px solid rgba(212, 175, 55, 0.2);
        border-radius: 24px;
        padding: 35px;
        margin-bottom: 35px;
        box-shadow: 0 20px 45px rgba(165, 140, 185, 0.03), 
                    inset 0 0 30px rgba(255, 255, 255, 0.6);
        transition: all 0.45s cubic-bezier(0.16, 1, 0.3, 1);
        display: flex;
        gap: 35px;
        position: relative;
    }
    .luxury-product-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 30px 60px rgba(212, 175, 55, 0.08), 
                    0 15px 35px rgba(248, 242, 255, 0.5);
        border-color: rgba(212, 175, 55, 0.38);
    }
    
    /* Minimalist Premium Cosmetic Placeholder Artwork Frame */
    .cosmetic-artwork-frame {
        flex: 0 0 135px;
        height: 135px;
        background: linear-gradient(135deg, #FCF8F5 0%, #F8F2FF 50%, #FDEBF3 100%);
        border-radius: 20px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 52px;
        box-shadow: inset 0 0 20px rgba(255, 255, 255, 0.7);
        border: 1px solid rgba(255, 255, 255, 0.6);
    }
    
    /* Structural Details Wrapper */
    .product-report-body {
        flex: 1;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }
    .card-title-header-row {
        display: flex;
        justify-content: space-between;
        align-items: flex-start;
        margin-bottom: 6px;
    }
    .product-title-text {
        font-size: 1.55rem !important;
        margin: 0 !important;
        line-height: 1.3 !important;
    }
    .product-luxury-price {
        font-family: 'Poppins', sans-serif;
        font-size: 1.25rem;
        font-weight: 400;
        color: #1A1A1A;
        letter-spacing: -0.3px;
    }
    .product-brand-category-subtitle {
        font-size: 0.85rem;
        font-weight: 500;
        color: #D4AF37;
        letter-spacing: 1.2px;
        text-transform: uppercase;
        margin-bottom: 20px;
    }
    
    /* Premium Ranking Medallion Engine */
    .premium-badge-best {
        background: linear-gradient(135deg, #D4AF37 0%, #C49F27 100%);
        color: white;
        padding: 5px 15px;
        border-radius: 30px;
        font-size: 0.72rem;
        font-weight: 600;
        letter-spacing: 2px;
        display: inline-flex;
        align-items: center;
        gap: 6px;
        margin-bottom: 14px;
        box-shadow: 0 5px 15px rgba(212, 175, 55, 0.2);
    }
    .premium-badge-numeric {
        width: 34px;
        height: 34px;
        border: 1px solid rgba(212, 175, 55, 0.3);
        background: rgba(255, 255, 255, 0.7);
        border-radius: 50%;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-size: 0.8rem;
        font-weight: 500;
        color: #1A1A1A;
        margin-bottom: 14px;
    }

    /* High-End Skincare Ingredient Chips Grid Blueprint */
    .ingredients-matrix-box {
        margin: 18px 0;
    }
    .ingredients-section-label {
        font-size: 0.8rem;
        font-weight: 600;
        color: #5A5A5A;
        text-transform: uppercase;
        letter-spacing: 0.8px;
        margin-bottom: 12px;
    }
    .chips-inline-flex {
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
        align-items: center;
    }
    .ingredient-editorial-chip {
        background: rgba(255, 255, 255, 0.65);
        border: 1px solid rgba(214, 199, 232, 0.4);
        color: #4A4A4A;
        padding: 6px 15px;
        border-radius: 30px;
        font-size: 0.8rem;
        font-weight: 400;
        transition: all 0.3s ease;
    }
    .ingredient-editorial-chip:hover {
        background: #FFFFFF;
        border-color: rgba(212, 175, 55, 0.45);
        color: #1A1A1A;
    }

    /* Seamless Pure HTML Expansion Element Engine */
    .ingredients-disclosure-container {
        display: inline-block;
    }
    .ingredients-disclosure-container[open] {
        width: 100%;
    }
    .disclosure-trigger-chip {
        list-style: none;
        outline: none;
        cursor: pointer;
        background: rgba(248, 242, 255, 0.7);
        border: 1px dashed rgba(212, 175, 55, 0.5);
        color: #6C5B7B;
        padding: 5px 14px;
        border-radius: 30px;
        font-size: 0.78rem;
        font-weight: 500;
        transition: all 0.3s ease;
    }
    .disclosure-trigger-chip:hover {
        background: #F8F2FF;
        border-style: solid;
        color: #2C2235;
    }
    .disclosure-trigger-chip::-webkit-details-marker {
        display: none;
    }
    .expanded-chips-drawer {
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
        margin-top: 10px;
        padding: 12px;
        background: rgba(255, 255, 255, 0.3);
        border-radius: 16px;
        animation: smoothFadeUp 0.4s ease;
    }

    /* Card Bottom Boundary Metric Context */
    .card-report-footer-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-top: 20px;
        padding-top: 16px;
        border-top: 1px solid rgba(214, 199, 232, 0.25);
    }
    .biological-profile-tag {
        font-size: 0.8rem;
        background: rgba(248, 242, 255, 0.6);
        color: #4A3E56;
        padding: 5px 15px;
        border-radius: 30px;
        font-weight: 500;
        border: 1px solid rgba(214, 199, 232, 0.15);
    }
    .prediction-score-text {
        font-size: 0.82rem;
        font-weight: 500;
        color: #6C5B7B;
        letter-spacing: 0.2px;
    }

    /* Premium Sculpted Uniform Re-Navigation Form Controls Overrides */
    div.stButton > button {
        background: linear-gradient(135deg, #D6C7E8 0%, #FDEBF3 60%, #F8E8C8 100%) !important;
        color: #4A3E56 !important;
        border: 1px solid rgba(201, 162, 39, 0.22) !important;
        border-radius: 30px !important;
        padding: 14px 35px !important;
        font-size: 0.92rem !important;
        font-weight: 500 !important;
        letter-spacing: 1.5px !important;
        text-transform: uppercase !important;
        box-shadow: 0 8px 25px rgba(214, 199, 232, 0.3) !important;
        transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1) !important;
    }
    div.stButton > button:hover {
        transform: translateY(-2px) !important;
        background: linear-gradient(135deg, #E2D7F2 0%, #FFF2F7 100%) !important;
        box-shadow: 0 12px 30px rgba(214, 199, 232, 0.45), 
                    0 0 20px rgba(201, 162, 39, 0.18) !important;
    }

    /* New Completely Redesigned Minimalist Elegance Footer */
    .clean-luxury-footer {
        border-top: 1px solid rgba(212, 175, 55, 0.5); /* Thin Champagne Gold Divider */
        padding: 40px 0 30px 0; /* Reduced top/bottom padding */
        text-align: center;
        margin-top: 40px; /* Sits naturally under the buttons */
        margin-bottom: 0px; 
        animation: smoothFadeUp 1.2s cubic-bezier(0.16, 1, 0.3, 1); /* Subtle fade-in */
    }
    .footer-brand-philosophy {
        font-family: 'Playfair Display', serif;
        font-size: 1.4rem;
        font-style: italic;
        color: #2F2F2F; /* Dark Charcoal */
        line-height: 1.6;
        margin-bottom: 24px;
    }
    .footer-credits-container {
        font-family: 'Poppins', sans-serif;
        color: #2F2F2F; /* Dark Charcoal */
        display: flex;
        flex-direction: column;
        gap: 4px; /* Refined uniform spacing */
    }
    .footer-credits-brand {
        font-size: 0.85rem;
        font-weight: 400;
    }
    .footer-credits-role {
        font-size: 0.8rem;
        font-weight: 300;
        color: #5A5A5A;
    }
    .footer-credits-name {
        font-size: 0.9rem;
        font-weight: 500; /* Slightly bolder */
        letter-spacing: 1px;
        text-transform: uppercase;
        color: #2F2F2F;
    }
</style>
""", unsafe_allow_html=True)

# --- 2. State Mapping Validation & Graceful Fallback Verification ---
if ("prediction_results_df" not in st.session_state) or (st.session_state.prediction_results_df is None):
    st.markdown("<div style='padding: 25px 0;'></div>", unsafe_allow_html=True)
    st.warning("No matching profiles detected. Please ease constraint parameters or widen your budget parameters.")
    if st.button("🔄 Return to Setup Form"):
        st.switch_page("pages/3_Product_Prediction.py")
else:
    results_df = st.session_state.prediction_results_df
    target_skin = st.session_state.selected_skin_profile
    
    # --- 3. Compact Premium Skincare Consultation Hero Canvas Section ---
    st.markdown("""
    <div class="brand-hero-wrapper">
        <div class="brand-eyebrow">AnAura AI</div>
        <h1 class="consultation-main-title">AI Cosmetic Product Prediction</h1>
        <p class="consultation-subtitle">Your cosmetic prediction is complete. Based on your predicted skin type and selected preferences, AnAura AI has identified the five most suitable cosmetic products.</p>
        <div class="luxury-success-banner">
            <div class="sparkle-icon-glow">✨</div>
            <div class="success-banner-body">
                <h4>Prediction Completed Successfully</h4>
                <p>Your cosmetic profile has been analyzed. Scroll down to explore your Top 5 AI-Predicted Cosmetic Products.</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # --- 4. Refined Machine Learning Brain Core Diagnostic Banner ---
    if 'prediction_result' in st.session_state and st.session_state['prediction_result'] is not None:
        ml_verdict = st.session_state['prediction_result']
        if ml_verdict == 1:
            st.markdown("""
            <div class="diagnostic-report-alert">
                <strong>🤖 AnAura AI Core Diagnostic Matrix:</strong> Chemical composition matrices confirm this profile selection yields high compatibility and optimization success!
            </div>
            """, unsafe_allow_html=True)
            st.balloons()
        else:
            st.markdown("""
            <div class="diagnostic-report-alert" style="border-left-color: #6C5B7B;">
                <strong>🤖 AnAura AI Core Diagnostic Matrix:</strong> Profile formulation path confirmed. Displaying standard structural alignments below.
            </div>
            """, unsafe_allow_html=True)

    # --- 5. Clean Luxury Custom Product Report Display Loop ---
    # Smart structural maps associating categories with luxury minimalistic emblems
    premium_emblem_map = {
        "Cleanser": "🧼", "Serum": "🧪", "Cream": "🧴", "Oil": "💧", 
        "Moisturizer": "🧴", "Toner": "💦", "Mask": "🎭", "Sunscreen": "☀️"
    }

    for idx, row in enumerate(results_df.itertuples()):
        is_best_match = (idx == 0)
        
        # Assemble structural ranking medallions
        if is_best_match:
            rank_emblem_html = "<div class='premium-badge-best'>🏆 BEST MATCH</div>"
        else:
            rank_emblem_html = f"<div class='premium-badge-numeric'>#{idx + 1}</div>"
            
        # Parse corresponding luxury placeholder emoji element
        placeholder_emblem = premium_emblem_map.get(row.Label, "🧴")
        
        # Clean processing algorithm for list ingredients transformation into chips matrix
        ingredients_list = [ing.strip() for ing in row.Ingredients.split(",") if len(ing.strip()) > 0]
        max_visible = 6
        visible_items = ingredients_list[:max_visible]
        hidden_items = ingredients_list[max_visible:]
        
        chips_layout_html = "".join([f"<span class='ingredient-editorial-chip'>{ing}</span>" for ing in visible_items])
        
        if hidden_items:
            remainder_count = len(hidden_items)
            hidden_chips_layout = "".join([f"<span class='ingredient-editorial-chip'>{ing}</span>" for ing in hidden_items])
            # Render details inline with NO newlines to prevent Markdown disruption
            chips_layout_html += f"""<details class="ingredients-disclosure-container"><summary class="disclosure-trigger-chip">+{remainder_count} More</summary><div class="expanded-chips-drawer">{hidden_chips_layout}</div></details>"""
            
        # Safely extract prediction metric score if generated by the dataset algorithm
        score_layout_html = ""
        if hasattr(row, 'Prediction_Score'):
            score_layout_html = f"<span class='prediction-score-text'>AI Prediction Score: {row.Prediction_Score}%</span>"

        # Tightly packed HTML matrix block with ZERO empty lines inside to prevent Streamlit rendering breaks
        st.markdown(f"""
        <div class="luxury-product-card">
            <div class="cosmetic-artwork-frame">
                {placeholder_emblem}
            </div>
            <div class="product-report-body">
                <div>
                    {rank_emblem_html}
                    <div class="card-title-header-row">
                        <h3 class="product-title-text">{row.Name}</h3>
                        <span class="product-luxury-price">${row.Price:.2f}</span>
                    </div>
                    <div class="product-brand-category-subtitle">Brand: {row.Brand} &nbsp;|&nbsp; Formulation: {row.Label}</div>
                </div>
                <div class="ingredients-matrix-box">
                    <div class="ingredients-section-label">Composition Matrix</div>
                    <div class="chips-inline-flex">
                        {chips_layout_html}
                    </div>
                </div>
                <div class="card-report-footer-row">
                    <span class="biological-profile-tag">Skin Alignment: {target_skin}</span>
                    {score_layout_html}
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # --- 6. Navigation Control Interaction Grid Module ---
    st.markdown("<div style='margin-top: 30px;'></div>", unsafe_allow_html=True)
    c_b1, c_b2 = st.columns(2, gap="medium")
    with c_b1:
        if st.button("🔄 Predict Again", use_container_width=True):
            st.switch_page("pages/3_Product_Prediction.py")
    with c_b2:
        if st.button("🏠 Back to Home Hub", use_container_width=True):
            st.switch_page("pages/1_Home.py")

    # --- 7. Minimalist Luxury Skincare Brand Footer ---
    st.markdown("""
    <div class="clean-luxury-footer">
        <div class="footer-brand-philosophy">
            Your Beauty.<br>
            Your Confidence.<br>
            Powered by Intelligence.
        </div>
        <div class="footer-credits-container">
            <div class="footer-credits-brand">© 2026 AnAura AI</div>
            <div class="footer-credits-role">Designed & Developed by</div>
            <div class="footer-credits-name">Anagha Krishna</div>
        </div>
    </div>
    """, unsafe_allow_html=True)