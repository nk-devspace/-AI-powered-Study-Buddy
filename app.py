import streamlit as st

st.set_page_config(page_title="AI Powered Study Buddy")

st.title("AI Powered Study Buddy")
st.write("Developed by Shinde Nikita")

notes = st.text_area("Paste your study notes")

if st.button("Generate Summary"):
    if notes:
        st.subheader("Summary")
        st.write(notes[:300])

if st.button("Generate Quiz"):
    st.subheader("Quiz")
    st.write("1. What is the main topic?")
    st.write("2. Explain the concept in your own words.")
    st.write("3. Write two important points.")
