import streamlit as st
from streamlit_option_menu import option_menu
import insertFooditems as inf
import displaybyid as dsp
import displaywithimages as dspi
import Home as hm

st.markdown(
        "<h1 style='text-align: center;'> 🥗 Manage Your Food Easily!</h1>",
        unsafe_allow_html=True
)

st.divider()

selected = option_menu(
 menu_title=None,
 options=["Home", "Insert Food","Menu","Edit Food"],
 icons=["house", "plus-circle", "search-heart","pencil-square","basket2"],
 orientation="horizontal"
)
if selected == "Home":
 hm.home()
elif selected == "Insert Food":
 inf.insertfood()
elif selected == "Menu":
 dspi.Items()
elif selected == "Edit Food":
 dsp.Edit()
