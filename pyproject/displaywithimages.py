import streamlit as st
import database1 as DB
import os
records=DB.getAllData("Select category.categoryname,subcategory.subcategoryname,products.* from products,category,subcategory where category.categoryid=products.categoryid and subcategory.subcategoryid=products.subcategoryid")
header=st.columns(4)
header[0].write('Category')
header[1].write('SubCategory')
header[2].write('product')
header[3].write('piture')
st.divider()
for i,record in enumerate(records):
    cols=st.columns(4)
    cols[0].write(record['categoryname'])
    cols[1].write(record['subcategoryname'])
    cols[2].write(record['productname'])
    filepath=f"C:/Users/Asus/Desktop/Python/pyproject/images/{record['picture']}"
    if(os.path.exists(filepath)):
        cols[3].image(filepath,width=40)
    else:
        cols[3].write('⚠️')