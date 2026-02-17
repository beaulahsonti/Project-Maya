import streamlit as st
import cv2
import numpy as np
from PIL import Image
import io
import stega_engine as se
from skimage.metrics import structural_similarity as ssim

# 1. VISUAL CONFIGURATION
st.set_page_config(
    layout="wide", 
    page_title="Project Maya | Secure Pipeline",
    page_icon="🛡️"
)

# Initialize Session State
if "stego_img_pil" not in st.session_state:
    st.session_state.stego_img_pil = None
if "extracted_img_pil" not in st.session_state:
    st.session_state.extracted_img_pil = None

# Custom CSS for Phone Frame Containers
st.markdown("""
    <style>
    .stApp {
        background-color: #0f172a;
        color: #f8fafc;
    }
    
    /* Target the bordered container to turn it into a phone */
    [data-testid="stVerticalBlockBordered"] {
        border: 4px solid #334155 !important;
        border-radius: 40px !important;
        background-color: #000000 !important;
        padding: 30px !important;
        min-height: 580px !important;
        box-shadow: 0 15px 35px rgba(0,0,0,0.7) !important;
    }

    /* Target the header and description inside the phone */
    .phone-title {
        color: #00ffcc;
        text-align: center;
        font-size: 12px;
        font-weight: bold;
        text-transform: uppercase;
        letter-spacing: 2px;
        margin-bottom: 20px;
        border-bottom: 1px solid #1e293b;
        padding-bottom: 10px;
    }

    /* Bridge Logic Box */
    .bridge-box {
        border: 1px dashed #00ffcc;
        border-radius: 15px;
        padding: 20px;
        background: rgba(30, 41, 59, 0.4);
        margin-top: 80px;
    }

    /* Column Spacing */
    [data-testid="column"] {
        padding: 0 15px !important;
    }

    /* Global Image Styling - Ensuring they look like they are inside a UI */
    img {
        border: 1px solid #1e293b;
        border-radius: 12px;
        max-height: 250px;
        object-fit: contain;
    }
    
    .block-container {
        padding-top: 1.5rem !important;
    }
    
    /* Flow arrow */
    .arrow {
        color: #00ffcc;
        font-size: 24px;
        text-align: center;
        margin: 10px 0;
    }
    </style>
    """, unsafe_allow_html=True)

# 2. HEADER
h_col1, h_col2 = st.columns([3, 1])
with h_col1:
    st.markdown("<h2 style='color: #00ffcc; margin: 0;'>🛡️ PROJECT MAYA: AEGIS</h2>", unsafe_allow_html=True)
with h_col2:
    cover_file = st.file_uploader("Upload Cover", type=['png', 'jpg', 'jpeg'], key="cover", label_visibility="collapsed")
    if not cover_file:
        st.caption("← Attach Baseline Cover Asset")

st.markdown("<hr style='border: 0.1px solid #334155; margin-bottom: 30px;'>", unsafe_allow_html=True)

# 3. OPERATION PIPELINE
col_sender, col_bridge, col_receiver = st.columns([1, 1.8, 1])

# --- SENDER MOBILE ---
with col_sender:
    # This container with border=True will be targeted by our CSS to look like a phone
    with st.container(border=True):
        st.markdown('<div class="phone-title">Sender Operative</div>', unsafe_allow_html=True)
        
        secret_file = st.file_uploader("Select Tactical Asset", type=['png', 'jpg', 'jpeg'], key="secret")
        
        if secret_file:
            st.markdown("<small style='color: #94a3b8;'>REAL IMAGE (MAP)</small>", unsafe_allow_html=True)
            st.image(secret_file, use_container_width=True)
        else:
            st.info("Awaiting field upload...")

# --- PROCESSING BRIDGE ---
with col_bridge:
    if cover_file and secret_file:
        st.markdown('<div class="bridge-box">', unsafe_allow_html=True)
        st.markdown('<div class="phone-title" style="border:none;">Logic Pipeline</div>', unsafe_allow_html=True)
        
        # PROCESSING
        c_np = cv2.cvtColor(np.array(Image.open(cover_file).convert("RGB")), cv2.COLOR_RGB2BGR)
        s_np = cv2.cvtColor(np.array(Image.open(secret_file).convert("RGB")), cv2.COLOR_RGB2BGR)
        
        stego_np = se.encode_image(c_np, s_np)
        st.session_state.stego_img_pil = Image.fromarray(cv2.cvtColor(stego_np, cv2.COLOR_BGR2RGB))
        st.session_state.stego_img_pil = se.scrub_metadata(st.session_state.stego_img_pil)
        
        st_np = cv2.cvtColor(np.array(st.session_state.stego_img_pil), cv2.COLOR_RGB2BGR)
        ext_np = se.decode_image(st_np)
        st.session_state.extracted_img_pil = Image.fromarray(cv2.cvtColor(ext_np, cv2.COLOR_BGR2RGB))
        
        # FLOW
        f1, a1, f2, a2, f3 = st.columns([1, 0.3, 1, 0.3, 1])
        with f1:
            st.markdown("<small>SECRET MAP</small>", unsafe_allow_html=True)
            st.image(secret_file, use_container_width=True)
        with a1:
            st.markdown('<div class="arrow">→</div>', unsafe_allow_html=True)
        with f2:
            st.markdown("<small>STEGO PACKET</small>", unsafe_allow_html=True)
            st.image(st.session_state.stego_img_pil, use_container_width=True)
        with a2:
            st.markdown('<div class="arrow">→</div>', unsafe_allow_html=True)
        with f3:
            st.markdown("<small>EXTRACTED INTEL</small>", unsafe_allow_html=True)
            st.image(st.session_state.extracted_img_pil, use_container_width=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="bridge-box" style="height:350px; display:flex; align-items:center; justify-content:center;">Awaiting Sync...</div>', unsafe_allow_html=True)

# --- RECEIVER MOBILE ---
with col_receiver:
    with st.container(border=True):
        st.markdown('<div class="phone-title">Command Center</div>', unsafe_allow_html=True)
        
        if st.session_state.extracted_img_pil:
            st.markdown("<small style='color: #94a3b8;'>RECONSTRUCTED MAP</small>", unsafe_allow_html=True)
            st.image(st.session_state.extracted_img_pil, use_container_width=True)
            st.markdown("<p style='color: #00ffcc; font-size: 10px; text-align: center; margin-top: 15px;'>ENCRYPTED CHANNEL SECURE</p>", unsafe_allow_html=True)
        else:
            st.markdown("<div style='height: 300px; display:flex; align-items:center; justify-content:center; color: #334155;'>Awaiting Stream...</div>", unsafe_allow_html=True)
