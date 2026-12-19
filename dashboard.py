
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="UTM Campus Lost & Found",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Sidebar Styling
st.markdown("""
<style>
    /* Sidebar Background */
    [data-testid="stSidebar"] {
        background-color: #800020;
    }

    /* Sidebar Text */
    [data-testid="stSidebar"] * {
        color: white;
    }

    /* Navigation Options */
    [data-testid="stSidebar"] [role="radiogroup"] label {
        padding: 12px;
        border-radius: 8px;
    }

    /* Selected Navigation */
    [data-testid="stSidebar"] label:has(input:checked) {
        background-color: #A52A46;
    }

    /* Sidebar Divider */
    [data-testid="stSidebar"] hr {
        border-color: rgba(255, 255, 255, 0.3);
    }
</style>
""", unsafe_allow_html=True)


# Sidebar
with st.sidebar:

    logo_path = Path(__file__).parent / "assets" / "utm_logo.png"

    if logo_path.exists():
        st.image(str(logo_path), width=160)
    else:
        st.title("UTM KL")

    st.markdown("### CAMPUS LOST & FOUND")
    st.caption("MANAGEMENT SYSTEM")

    st.divider()

    page = st.radio(
        "Navigation",
        ["Dashboard", "Reports", "Possible Matches"],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("**Campus Support**")
    st.caption("Need help with a report?")
    st.caption("Contact UTM Student Affairs")


# Main Content
if page == "Dashboard":

    st.title("Dashboard Overview")
    st.write(
        "Monitor lost and found activity across UTM Kuala Lumpur."
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Lost", 0)

    with col2:
        st.metric("Total Found", 0)

    with col3:
        st.metric("Successfully Returned", 0)

    with col4:
        st.metric("Possible Matches", 0)

elif page == "Reports":

    st.title("Reports")
    st.write("Manage lost and found item reports.")

elif page == "Possible Matches":

    st.title("Possible Matches")
    st.write("Review possible matching items.")
