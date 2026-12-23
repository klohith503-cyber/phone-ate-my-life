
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
    color:white;
}
header, footer {visibility:hidden;}
.block-container {
    padding:1rem 0.5rem;
    max-width:1000px;
}
h1 {
    color:#ffe66d;
    text-align:center;
}
</style>
""", unsafe_allow_html=True)

st.markdown("# 📱 PHONE ATE MY LIFE!")
st.markdown(
    "<center>You bought a smartphone. Now the smartphone owns YOU! 😂</center>",
    unsafe_allow_html=True
)

game_file = Path(__file__).parent / "game" / "index.html"

if game_file.exists() and game_file.stat().st_size > 1000:
    html = game_file.read_text(encoding="utf-8")
    components.html(html, height=650, scrolling=False)
else:
    st.error("Game file missing or empty!")
    st.write("Expected:", str(game_file))

st.markdown(
    "<center>Made with madness 🤣 | Version 1.0</center>",
    unsafe_allow_html=True
)
