
import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(
    page_title="Phone Ate My Life",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg,#17152e,#30204e);
    color: white;
}
header, footer {visibility:hidden;}
.block-container {
    padding: 1rem 0.5rem;
    max-width: 1000px;
}
h1 {
    text-align:center;
    color:#ffe66d;
}
.subtitle {
    text-align:center;
    color:#ddd;
    font-size:16px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("# 📱 PHONE ATE MY LIFE!")
st.markdown(
    '<p class="subtitle">You bought a smartphone. '
    'Now the smartphone owns YOU! 😂</p>',
    unsafe_allow_html=True
)

game_path = Path(__file__).parent / "game" / "index.html"

if game_path.exists():
    game_html = game_path.read_text(encoding="utf-8")
    components.html(game_html, height=650, scrolling=False)
else:
    st.error("Game file not found. Please check the game folder.")

st.markdown(
    "<center>Made with madness 😂 | Version 1.0</center>",
    unsafe_allow_html=True
)
