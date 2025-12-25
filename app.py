import streamlit as st
import requests
from streamlit_lottie import st_lottie

st.set_page_config(
    page_title="Jayesh Shewale - Portfolio",
    page_icon="👋",
    layout="wide"
)

# Function to load Lottie animation
def load_lottieurl(url):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

# Load specific animation
lottie_coding = load_lottieurl("https://assets5.lottiefiles.com/packages/lf20_fcfjwiyb.json")

# Apply Custom CSS
with open('assets/style.css') as f:
    st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

st.sidebar.success("Select a page above.")

# Header Section
with st.container():
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.title("Hi, I'm Jayesh Shewale 👋")
        st.subheader("Data Scientist | Analyst | Problem Solver")
        st.write("""
        I am a passionate Data Scientist with experience in building data-driven solutions using:
        - **SQL** & **Excel** for data manipulation
        - **Power BI** for visualization
        - **Python** (Streamlit, Pandas, Plotly) for development
        
        Browse my portfolio to see my latest work in Data Visualization and Machine Learning.
        """)
        st.markdown("[Connect on GitHub >](https://github.com/jayeshshewale235)")

    with col2:
        if lottie_coding:
            st_lottie(lottie_coding, height=300, key="coding")

st.write("---")
st.write("### 👈 Choose a category from the sidebar to explore projects.")

