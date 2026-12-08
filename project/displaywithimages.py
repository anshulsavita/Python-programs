
import streamlit as st
import dataBase as DB
import os

def Items():
    records = DB.getAllData("Select category.categoryname,subcategory.subcategoryname,fooditems.* from fooditems,category,subcategory where category.categoryid=fooditems.categoryid and subcategory.subcategoryid=fooditems.subcategoryid")

    col1,col2=st.columns([4,1])
    with col1:
        txt = st.text_input("Search:",placeholder="Search by name",label_visibility="collapsed")
    with col2:
        btn=st.button("Search🍳")
    if(btn):
        records=DB.getAllData(f"Select category.categoryname,subcategory.subcategoryname,fooditems.* from fooditems,category,subcategory where category.categoryid=fooditems.categoryid and subcategory.subcategoryid=fooditems.subcategoryid and fooditems.fooditem like '%{txt}%'")

    st.markdown(
        "<h1 style='text-align: center;'>🍔 Food Items! </h1>",
        unsafe_allow_html=True
    )
    st.divider()


    header = st.columns(7)
    header[0].write('**Food ID**')
    header[1].write('**Category**')
    header[2].write('**SubCategory**')
    header[3].write('**Fooditem**')
    header[4].write('**Price**')
    header[5].write('**OfferPrice**')
    header[6].write('**Picture**')

    st.divider()

    for i, record in enumerate(records):
        columns = st.columns(7)
        columns[0].write(record['foodid'])
        columns[1].write(record['categoryname'])
        columns[2].write(record['subcategoryname'])
        columns[3].write(record['fooditem'])
        columns[4].write(f"₹ {record['rate']}")
        columns[5].write(f"₹ {record['offer']}")

        filepath = f"C:/Users/Asus/Desktop/Python/project/images/{record['picture']}"

        if os.path.exists(filepath):
            columns[6].image(filepath, width=50)
        else:
            columns[6].write('⚠️ Image Not Found')
