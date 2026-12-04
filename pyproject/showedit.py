import streamlit as st
import database1 as DB 

def fillSubCategory():
    cid=st.session_state['category']['categoryid']
    records=DB.getAllData(f"select * from subcategory where categoryid={cid}")
    st.session_state['SC']=records

if('SC' not in st.session_state):
    st.session_state['SC']=[]
    SC=st.session_state['SC']
else:
    SC=st.session_state['SC']


@st.dialog("Edit Product")
def showDialog(record):
    records=DB.getAllData("select * from category")
    col1,col2=st.columns(2)
    with col1:
        st.selectbox('Categories',index=next((i for i,v in enumerate(records) if v['categoryname']==record['categoryname']), 0) ,options=records,format_func=lambda x:x['categoryname'],on_change=fillSubCategory,key='category')
        fillSubCategory()
    with col2:
        st.selectbox("Subcategory",index=next((i for i,v in enumerate(st.session_state['SC']) if v['subcategoryname']==record['subcategoryname']), 0),options=st.session_state['SC'],format_func=lambda x:x['subcategoryname'],key='subcategory')

    pn=st.text_input("Enter Product Name.",value=record['productname'])
    col1,col2=st.columns(2)
    with col1:
        pr=st.text_input("Enter Product Rate.",value=record['productrate'])
    with col2:
        op=st.text_input("Enter Product offer Price.",value=record['offerprice']) 

    stk=st.text_input("Enter Product stock.",value=record['stock'])

    col1,col2=st.columns(2)
    with col1:
        btn_edit=st.button("Edit")
    with col2:
        btn_delete=st.button("Delete")

    if(btn_edit):
        q=f"update products set categoryid={st.session_state['category']['categoryid']}, subcategoryid={st.session_state['subcategory']['subcategoryid']}, productname='{pn}', productrate={pr}, offerprice={op}, stock={stk} where productid={record['productid']}"
        print(q)
        response=DB.editRecord(q)
        if(response['status']):
            st.success(response['msg'])
        else:
            st.error(response['msg'])

    if(btn_delete):
            q=f"delete from products where productid={record['productid']}"
            print(q)
            response=DB.deleteRecord(q)
            if(response['status']):
                st.success(response['msg'])
            else:
                st.error(response['msg'])