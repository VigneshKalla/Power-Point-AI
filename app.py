import streamlit as st
import requests 
import subprocess
import sys
import os

# --- Page Configuration --------------------------------------------------------------------------
st.set_page_config(page_title="💫Power Point AI", layout="wide", initial_sidebar_state="expanded")

url = "https://vikramkalla.app.n8n.cloud/webhook/cffb95c6-431c-43b0-8f77-994949813890"

ppt_file_path = "C:\PowerPointAI\ppt_ai\Files Folder\powerpointai_ppt.pptx"

# Inject custom CSS for centering and coloring in "powerpoint ai" title --------------------------
st.markdown("""
<style>
.center-title {
    text-align: center;
    font-size: 4em;
    font-weight: bold;
    margin-bottom: 0.7em;
}
.powerpoint-black { color: black; }
.ai-blue { color: blue; }
</style>
""", unsafe_allow_html=True)

# Title Section 
st.markdown("""
<h1 style='text-align: center; font-family: "FK Grotesk", sans-serif;'>
    <span style='color: black;'>powerpoint</span> <span style='color: blue;'>ai</span>
</h1>
""", unsafe_allow_html=True)

# SPACE between title & search bar
st.markdown("<div style='height:50px'></div>", unsafe_allow_html=True)

# Search Bar (Centered Chat Input)
st.set_page_config(layout="centered") 
col1, col2, col3 = st.columns([1, 18, 1]) 
with col2: 
    prompt = st.chat_input(" ✨ Type your PowerPoint topic here...")
if prompt:
    st.write(f"User has sent the following prompt: {prompt}")

# Auto-generate PPT Immediately After User Enters Prompt
if prompt:
    st.info(f"⏳ Generating PowerPoint for: **{prompt}**")

    try:
        response = requests.post(url=url, json={"prompt": prompt})
        if response.status_code == 200:
            st.success("✔ PPT generation started...")

            # Save python code received from n8n
            with open("app2.py", "w", encoding="utf-8") as file:
                output = response.json().get("output", "")
                cleaned = output.replace("```python", "").replace("```", "").strip()
                file.write(cleaned)

            # Run code to generate PPT
            subprocess.run([sys.executable, "app2.py"])

        else:
            st.error(f"API Error: {response.status_code}")

    except Exception as e:
        st.error(f"Error: {e}")

# ===== SPACE BEFORE DOWNLOAD BUTTON =====
st.markdown("<div style='height:40px'></div>", unsafe_allow_html=True)

# ===== DOWNLOAD BUTTON ALWAYS BELOW SEARCH BAR =====
if os.path.exists(ppt_file_path):
    with open(ppt_file_path, "rb") as f:

        # Create 3 columns → center button in the middle column
        col1, col2, col3 = st.columns([1, 1, 1])

        with col2:
            st.download_button(
                label="Download Presentation ↓",
                data=f,
                file_name="ai_agentic_ppt.pptx",
                mime="application/vnd.openxmlformats-officedocument.presentationml.presentation",
                use_container_width=True
            )

# SPACE between title & search bar
st.markdown("<div style='height:50px'></div>", unsafe_allow_html=True)

# FOOTER
st.markdown("<br><hr>", unsafe_allow_html=True)
st.markdown(
    "<div style='text-align:center; color:#0000FF; font-weight:357;'>"
    "✰ Powered by AI — Build presentations in seconds"
    "</div>",
    unsafe_allow_html=True
)
