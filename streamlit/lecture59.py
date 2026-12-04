import streamlit as st
# py=st.button("Python")
# cpp=st.button("CPP")
# jv=st.button("Java")
# if(py):
#     st.success("Python Selected")
# if(cpp):
#     st.success("CPP Selected")
# if(jv):
#     st.success("Java Selected")
# -------------------------------------------

# if "py" not in st.session_state:
#     st.session_state['py']=False
# if "cp" not in st.session_state:
#     st.session_state['cp']=False
# if "jv" not in st.session_state:
#     st.session_state['jv']=False

# def py_function():
#     st.session_state['py']=True
# def cpp_function():
#     st.session_state['cp']=True
# def jv_function():
#     st.session_state['jv']=True

# st.button("Python",on_click=py_function)
# st.button("CPP",on_click=cpp_function)
# st.button("Java",on_click=jv_function)

# if(st.session_state['jv']):
#     st.success("Java Selected")
# if(st.session_state['cp']):
#     st.success("CPP Selected")
# if(st.session_state['py']):
#     st.success("Python Selected")

# ---------------------------------------
# **SideBar Navigation**

# st.sidebar.title("Navigation")
# sh=st.sidebar.text_input("🔍Search product Here...")
# page = st.sidebar.radio(
#  "Go To",
#  ["Home", "Courses", "Students", "About"]
# )
# if page == "Home":
#  st.title("Home Page")
# elif page == "Courses":
#  st.title("Courses Page")
# elif page == "Students":
#  st.title("Students Page")
# elif page == "About":
#  st.title("About Us")

# -------------------------------------
# Horizontal Navigation Bar

# tab1, tab2, tab3 = st.tabs(
#     ["Home", "Employee", "Product"]
# )
# with tab1:
#     st.header("Home")
# with tab2:
#     st.header("Employee")
# with tab3:
#     st.header("Product")

# --------------------------------------
# **Option Menu**

# import streamlit as st
# from streamlit_option_menu import option_menu
 
# selected = option_menu(
#  menu_title=None,
#  options=["Home", "Employee", "Product", "Contact"],
#  icons=["house", "people", "box", "telephone"],
#  orientation="horizontal"
# )
# if selected == "Home":
#  st.title("Home Page")
# elif selected == "Employee":
#  st.title("Employee Page")
# elif selected == "Product":
#  st.title("Product Page")
# elif selected == "Contact":
#  st.title("Contact Page")

# ----------------------------------------
# **Pill**

# page = st.pills(
#  "Select Page",
#  ["Home", "Employee", "Student", "Reports"]
# )
# st.write(page)

# -------------------------------------
