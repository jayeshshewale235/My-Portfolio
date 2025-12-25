import streamlit as st

st.set_page_config(page_title="Machine Learning", page_icon="🤖", layout="wide")

# Apply Custom CSS
with open('assets/style.css') as f:
    st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

st.markdown("# 🤖 Machine Learning Projects")
st.sidebar.header("Machine Learning")
st.write(
    """Here you can find my Machine Learning projects."""
)
st.divider()

# Projects Data
projects = [
    {
        "title": "Car Sales Analysis/Prediction",
        "desc": "Predictive modeling and EDA on car sales data (Python/Sklearn).",
        "link": "https://github.com/jayeshshewale235/Car-Sales-"
    }
]

# Grid Layout (Even for one item, to maintain consistency)
cols = st.columns(2)

for i, project in enumerate(projects):
    with cols[i % 2]:
        st.markdown(
            f"""
            <div class="stContainer project-card">
                <h3>{project['title']}</h3>
                <p>{project['desc']}</p>
                <a href="{project['link']}" target="_blank">View on GitHub &gt;</a>
            </div>
            """,
            unsafe_allow_html=True
        )

