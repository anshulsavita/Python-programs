# Lecture 53***
import streamlit as st
import database1 as DB 

def clearValues():
    st.session_state['pn']=''
    st.session_state['rate']=''
    st.session_state['offerPrice']=''
    st.session_state['stock']=''



def fillSubCategory():
    cid=st.session_state['category']['categoryid']
    records=DB.getAllData(f"select * from subcategory where categoryid={cid}")
    st.session_state['SC']=records

if('SC' not in st.session_state):
    st.session_state['SC']=[]
    SC=st.session_state['SC']
else:
    SC=st.session_state['SC']

# -----------------------------------------------------------------------------------

records=DB.getAllData("select * from category")
col1,col2=st.columns(2)
with col1:
    st.selectbox('Categories',options=records,format_func=lambda x:x['categoryname'],on_change=fillSubCategory,key='category')
with col2:
    st.selectbox("Subcategory",options=SC,format_func=lambda x:x['subcategoryname'],key='subcategory')

if('pn' not in st.session_state):
    st.session_state['pn']=''
pn=st.text_input("Enter Product Name.",key='pn')
col1,col2,col3=st.columns(3)
with col1:
    if('rate' not in st.session_state):
        st.session_state['rate']=''
    pr=st.text_input("Enter Product Rate.",key='rate')
with col2:
    if('offerPrice' not in st.session_state):
            st.session_state['offerPrice']=''
    op=st.text_input("Enter Product offer Price.",key='offerPrice') 
with col3:
    if('stock' not in st.session_state):
                st.session_state['stock']=''
    stk=st.text_input("Enter Product stock.",key='stock')

col1,col2=st.columns(2)
with col1:
    pic=st.file_uploader("Product Picture",type=['jpg','png'])
with col2:
    if(pic):
        st.image(pic,width=130)

col1,col2=st.columns(2)
with col1:
    btn_submit=st.button("Submit")
with col2:
    btn_reset=st.button("Reset",on_click=clearValues)

if(btn_submit):
    q=f"insert into products(categoryid, subcategoryid, productname, productrate, offerprice, stock, picture) values({st.session_state['category']['categoryid']},{st.session_state['subcategory']['subcategoryid']},'{pn}',{pr},{op},{stk},'{pic.name}')"
    print(q)
    response=DB.saveRecord(q)
    if(pic):
        F=open(f"C:/Users/Asus/Desktop/Python/pyproject/images/{pic.name}","wb")
        F.write(pic.getbuffer()) #kisi bhi picture ke sare bytes getbuffer se mil jaate hai
        F.close()
            
    if(response['status']):
        st.success(response['msg'])
    else:
        st.error(response['msg'])
