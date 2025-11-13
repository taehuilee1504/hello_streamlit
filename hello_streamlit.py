import streamlit as st

st.header('st.button')

if st.button('Say hello'):
    st.write('Why hello there')
    st.write('이태희')
else:
    st.write('Goodbye')
