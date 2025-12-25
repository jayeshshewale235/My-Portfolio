import streamlit as st

st.set_page_config(page_title="Data Visualization", page_icon="📊", layout="wide")

# Apply Custom CSS
with open('assets/style.css') as f:
    st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

st.markdown("# 📊 Data Visualization Projects")
st.sidebar.header("Data Visualization")
st.write(
    """This page showcases my projects involving Data Visualization, SQL, and Excel."""
)

st.divider()

# Projects Data
projects = [
    {
        "title": "Pizza Sales Analysis",
        "desc": "Sales trends, best sellers, and revenue distribution using SQL & Tableau/Power BI.",
        "link": "https://github.com/jayeshshewale235/Pizza-Sales-Analysis"
    },
    {
        "title": "Manufacturing Dashboard",
        "desc": "Interactive Dashboard tracking KPIs for manufacturing efficiency (Excel/Power BI).",
        "link": "https://github.com/jayeshshewale235/Manufacturing-Dashboard"
    },
    {
        "title": "F1 Data Analysis",
        "desc": "Driver performance and team standings visualized from Formula 1 race data.",
        "link": "https://github.com/jayeshshewale235/F1-Data-Analysis"
    },
    {
        "title": "Healthcare Analysis",
        "desc": "Patient demographics and treatment outcomes analysis using T-SQL.",
        "link": "https://github.com/jayeshshewale235/Healthcare-Analysis-"
    }
]

# Grid Layout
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

