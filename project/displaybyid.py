import streamlit as st
import dataBase as DB
import showedit as SE 

def Edit():
    fid=st.text_input("🏷️Enter Food Id:", placeholder="Search here...")
    btn=st.button("Search")
    if(btn):
        record=DB.getById(f"Select category.*,subcategory.*,fooditems.* from fooditems,category,subcategory where category.categoryid=fooditems.categoryid and subcategory.subcategoryid=fooditems.subcategoryid and fooditems.foodid={fid} ")
        if(record):
            SE.showDialog(record)
            st.success('Found')
        else:
            st.error('Not Found')