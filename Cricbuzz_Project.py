import streamlit as st
import cricbuzzHOMEPAGE
import Live1
import PLAYERSTAT
import SQLAnalysis
import CURD1


# Set background color using HTML/CSS
page_bg = """
<style>
[data-testid="stAppViewContainer"] {
    background-color: #ffe6f2;  /* Light blue shade */
}

[data-testid="stSidebar"] {
    background-color: #003366;  /* Deep blue sidebar */
}

[data-testid="stSidebar"] * {
    color: white;
}
</style>
"""
st.markdown(page_bg, unsafe_allow_html=True)


# ===== CUSTOM SIDEBAR STYLE =====
st.markdown("""
    <style>
    
    /* Sidebar entire background */
    section[data-testid="stSidebar"] {
        background: #003366;
    }

    /* Sidebar title */
    .sidebar-title {
        font-size: 30px !important;
        font-weight: 900 !important;
        color: white !important;
        margin-bottom: 25px;
    }

    /* Radio Label Text */
    div[role="radiogroup"] label {
        font-size: 20px !important;
        font-weight: 600 !important;
        color: white !important;
        margin-bottom: 12px;
    }

    </style>
""", unsafe_allow_html=True)


# ===== SIDEBAR TITLE ======
st.sidebar.markdown(
    "<div class='sidebar-title'>🏏 CrickBuzz<br>Dashboard</div>",
    unsafe_allow_html=True
)

# ===== MENU =====
menu = st.sidebar.radio(
    "",
    ["🏠 Home Page", "📊 Live Score", "👤 Player Stats", "📈 SQL Analysis", "🛠️ CRUD Operations"]
)


if menu == "🏠 Home Page":
    cricbuzzHOMEPAGE.show()
elif menu == "📊 Live Score":
    Live1.show()
elif menu == "👤 Player Stats":
    PLAYERSTAT.show()
elif menu == "📈 SQL Analysis":
    SQLAnalysis.show()
elif menu == "🛠️ CRUD Operations":
    CURD1.show()

    
