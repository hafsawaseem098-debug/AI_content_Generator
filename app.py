import streamlit as st
from google import genai
import os

client = genai.Client(
api_key=st.secrets["GEMINI_API_KEY"]
)

st.title("AI Content Generator")
st.write("Generate creative content with AI!")

topic = st.text_input("Enter Your Topic")

content_type = st.selectbox(
    "Select Content Type",
    ["Social Media Post", "Blog", "Caption", "Advertisement"]
)

tone = st.selectbox(
    "Select Tone",
    ["Professional", "Friendly", "Creative", "Informative"]
)

if st.button("Generate Content"):
    if topic:
        prompt = f"""
        Create a {content_type} about {topic}.
        Use a {tone} tone.
        """

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        st.subheader("Generated Content")
        st.write(response.text)
    else:
        st.warning("Please enter a topic!")
