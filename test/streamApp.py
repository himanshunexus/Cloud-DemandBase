import streamlit as st
from google import genai
client = genai.Client(api_key="ApiKey")  # Replace with your actual API key
st.title("My AI App")
q = st.text_input("Ask something")
if st.button("Go") and q:
    r = client.models.generate_content(model="gemini-3.5-flash-lite", contents=q)
    st.write(r.text)