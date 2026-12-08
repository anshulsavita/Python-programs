
import streamlit as st

def home():
    st.header("🍽️ Food Management System")
    st.text("This application helps you manage your food records easily.")

    st.divider()

    st.subheader("✨ What You Can Do")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("🍳 Insert Food")
        st.write("Add new food items to your database.")

    with col2:
        st.info("🔍 Search Food")
        st.write("Find food items by their name.")

    with col3:
        st.info("📋 Food Items")
        st.write("View all available food records.")

    col4, col5 = st.columns(2)
    with col4:
        st.info("✏️ Edit Food")
        st.write("Update existing food details.")
    with col5:
        st.info("🗑️ Delete Food")
        st.write("Remove unwanted food records.")

    st.divider()

    st.caption("© 2026 Food Management System | Made with Python and Streamlit")
