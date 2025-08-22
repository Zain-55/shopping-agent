import streamlit as st
from agents import get_shopping_suggestion
from dotenv import load_dotenv
import os

load_dotenv()  # .env file se API keys load karega

st.title("🛒 Shopping Agent")

user_query = st.text_input("Aap kya kharidna chahte hain?")

if st.button("Get Suggestion") and user_query:
    with st.spinner("Soch raha hoon..."):
        suggestion = get_shopping_suggestion(user_query)
        st.success(suggestion)