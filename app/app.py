import json
import re
from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Fashion Retail AI", layout="wide")

# Hide Streamlit's own header/padding so the dashboard fills the screen
st.markdown("""
<style>
[data-testid="stHeader"], footer, #MainMenu {display:none !important}
.block-container {padding:0 !important; max-width:100% !important}
</style>""", unsafe_allow_html=True)

HERE = Path(__file__).parent   # works no matter where the app is started from

# 1. dashboard HTML
html = (HERE / "fashion_retail_ai_dashboard.html").read_text(encoding="utf-8")

# 2. put the latest project data (advisor_data.json) into the dashboard
try:
    d = json.loads((HERE / "advisor_data.json").read_text(encoding="utf-8"))
    new = json.dumps({"items": d["items"]}, separators=(",", ":"))
    html = re.sub(r"const D=\{.*?\};\nconst RATIO",
                  lambda m: f"const D={new};\nconst RATIO",
                  html, count=1, flags=re.S)
except FileNotFoundError:
    st.warning("advisor_data.json not found: the dashboard shows its built-in data.")

# 3. show the dashboard (st.iframe replaces the old components.html)
if hasattr(st, "iframe"):
    st.iframe(html, height=900)
else:  # older Streamlit versions
    import streamlit.components.v1 as components
    components.html(html, height=900, scrolling=True)
