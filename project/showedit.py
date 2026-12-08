import streamlit as st
import dataBase as DB 

def fillSubCategory():
    cid=st.session_state['category']['categoryid']
    records=DB.getAllData(f"select * from subcategory where categoryid={cid}")
    st.session_state['SC']=records

if('SC' not in st.session_state):
    st.session_state['SC']=[]
    SC=st.session_state['SC']
else:
    SC=st.session_state['SC']


@st.dialog("Edit food item 🍝")
def showDialog(record):
    records=DB.getAllData("select * from category")
    col1,col2=st.columns(2)
    with col1:
        st.selectbox('Categories',index=next((i for i,v in enumerate(records) if v['categoryname']==record['categoryname']), 0) ,options=records,format_func=lambda x:x['categoryname'],on_change=fillSubCategory,key='category')
        fillSubCategory()
    with col2:
        st.selectbox("Subcategory",index=next((i for i,v in enumerate(st.session_state['SC']) if v['subcategoryname']==record['subcategoryname']), 0),options=st.session_state['SC'],format_func=lambda x:x['subcategoryname'],key='subcategory')

    pn=st.text_input("Enter food item.",value=record['fooditem'])
    col1,col2=st.columns(2)
    with col1:
        pr=st.text_input("Enter Rate.",value=record['rate'])
    with col2:
        op=st.text_input("Enter offer Price.",value=record['offer']) 

    stk=st.text_input("Enter food ingredients.",value=record['ingredients'])

    col1,col2=st.columns(2)
    with col1:
        btn_edit=st.button("Edit")
    with col2:
        btn_delete=st.button("Delete")

    if(btn_edit):
        q=f"update fooditems set categoryid={st.session_state['category']['categoryid']}, subcategoryid={st.session_state['subcategory']['subcategoryid']}, fooditem='{pn}', rate={pr}, offer={op}, ingredients={stk} where foodid={record['foodid']}"
        print(q)
        response=DB.editRecord(q)
        if(response['status']):
            st.success(response['msg'])
        else:
            st.error(response['msg'])

    if(btn_delete):
            q=f"delete from fooditems where foodid={record['foodid']}"
            print(q)
            response=DB.deleteRecord(q)
            if(response['status']):
                st.success(response['msg'])
            else:
                st.error(response['msg'])