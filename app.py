import streamlit as st

st.set_page_config(page_title="Betinha002")
st.title("Betinha002")

nome = st.text_input("Seu nome")
if st.button("Entrar"):
    st.success(f"Olá, {nome}! O app funciona.")
