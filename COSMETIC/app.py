import streamlit as st
import pandas as pd
import os

# 1. Root Configuration Layout Matrix
st.set_page_config(
    page_title="AnAura AI | Premium Skincare Engine", 
    page_icon="🌸", 
    layout="wide",
    initial_sidebar_state="collapsed" # Added to prevent flashing on load
)

# 2. Global CSS Injection Routine
def inject_global_stylesheet():
    # Force-hide the sidebar container, toggle button, and default top header
    st.markdown(
        """
        <style>
        /* Hide the entire sidebar section, navigation container, and collapse arrow */
        section[data-testid="stSidebar"], 
        div[data-testid="stSidebar"], 
        [data-testid="stSidebarNav"], 
        [data-testid="collapsedControl"] {
            display: none !important;
            visibility: hidden !important;
            width: 0px !important;
        }
        
        /* Hide default top header decoration */
        [data-testid="stHeader"] { 
            display: none !important; 
        }
        
        /* Adjust top padding so content doesn't sit too low */
        .block-container { 
            padding-top: 2rem !important; 
        }
        </style>
        """,
        unsafe_allow_html=True
    )
    
    # Load your custom external CSS
    try:
        with open("style.css", "r") as f:
           st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        st.warning("style.css not found, skipping external styles.")

inject_global_stylesheet()

# 3. Dynamic Dataset Caching Layer
@st.cache_data
def bootstrap_dataset():
    base_path = os.path.dirname(__file__)
    
    # Smart check for either filename so it doesn't break
    primary_path = os.path.join(base_path, "dataset.csv")
    fallback_path = os.path.join(base_path, "cosmetics.csv")
    
    if os.path.exists(primary_path):
        csv_path = primary_path
    elif os.path.exists(fallback_path):
        csv_path = fallback_path
    else:
        raise FileNotFoundError("Could not find 'dataset.csv' or 'cosmetics.csv' in the project folder.")
    
    # Load the dataset using the detected path
    df = pd.read_csv(csv_path)
    
    # Clean tracking spaces or irregularities inside the column strings
    df['Brand'] = df['Brand'].str.strip()
    df['Label'] = df['Label'].str.strip()
    return df

try:
    st.session_state.dataset = bootstrap_dataset()
except Exception as e:
    st.error(f"Data Resource Initialization Failure: {e}")

# 4. Shared Premium Global Footer Function
def render_luxury_footer():
    st.markdown("---")
    st.markdown(
        """
        <div class='luxury-footer'>
            <p style='margin: 0; font-size: 14px; font-weight: 500; color: #4A4A4A;'>Developed with ❤️ by Anagha Krishna</p>
            <p style='margin: 5px 0 0 0; font-size: 12px; color: #8E8E8E;'>© 2026 AnAura. All Rights Reserved.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

st.session_state.render_footer = render_luxury_footer

# 5. Multipage Directory Router Definitions
pages = {
    "Navigation": [
        st.Page("views/1_Home.py", title="🌸 Home Landing", icon="🏠"),
        st.Page("views/2_Skin_Quiz.py", title="🧪 Skin Type Quiz", icon="🧴"),
        st.Page("views/3_Product_Prediction.py", title="✨ Product Prediction", icon="💄"),
        st.Page("views/4_Prediction_Result.py", title="🏆 Prediction Results", icon="🌟")
    ]
}

# Hides the sidebar layout visually while keeping multi-page architecture active
pg = st.navigation(pages, position="hidden")
pg.run()
