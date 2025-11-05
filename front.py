import streamlit as st
import requests

st.title("Cadastro de Usuário via API")

name = st.text_input("Nome")
email = st.text_input("Email")
password = st.text_input("Senha", type="password")

API_URL = "http://localhost:8080/cadastros/users/"

if st.button("Cadastrar"):
    user_data = {
        "name": name,
        "email": email,
        "password": password
    }

    try:
        response = requests.post(API_URL, json=user_data)
        if response.status_code == 200:

            st.success("Usuário cadastrado com sucesso!")
            st.json(response.json())
        else:
            st.error(f"Erro: {response.json()['detail']}")
    except Exception as e:
        st.error(f"Erro ao conectar com a API: {e}")
