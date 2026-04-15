import streamlit as st

st.title("Fake Profile Detector")

followers = st.number_input("Followers")
following = st.number_input("Following")

if st.button("Check"):

    score = 100
    flags = []

    if following > 0 and followers / following < 0.1:
        flags.append("Fake follower ratio detected")
        score -= 25

    st.write("Score:", score)
    st.write("Flags:", flags)