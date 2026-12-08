import streamlit as st
import database1 as DB
import showedit as SE 

pid=st.text_input("Enter Product Id:")
btn=st.button("Search")
if(btn):
    record=DB.getById(f"Select category.*,subcategory.*,products.* from products,category,subcategory where category.categoryid=products.categoryid and subcategory.subcategoryid=products.subcategoryid and products.productid={pid}")
    if(record):
        SE.showDialog(record)
        st.success('Found')
    else:
        st.error('Not Found')