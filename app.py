import streamlit as st

st.set_page_config(page_title="Multipage App", layout="wide")

# Sidebar Menu
st.sidebar.title("📌 Navigation")

page = st.sidebar.radio(
    "Go to",
    ["Home", "Dashboard", "Analytics"]
)

# Routing Logic
if page == "Home":
    st.title("🏠 Home Page")
    st.write("Welcome to the app!")

elif page == "Dashboard":
    import page.dashboard as dashboard
    dashboard.show()

elif page == "Analytics":
    import page.analytics as analytics
    analytics.show()