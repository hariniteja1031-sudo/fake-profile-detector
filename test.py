import streamlit as st
import re

st.title("🕵️ Fake Profile Detector + Identity Check")

username = st.text_input("Username")
name = st.text_input("Real Name")
followers = st.number_input("Followers", 0)
following = st.number_input("Following", 0)
bio = st.selectbox("Bio present?", ["Yes", "No"])

def identity_check(username, name):
    score = 0

    if len(re.findall(r'\d', username)) > 3:
        score += 20

    if any(char in username for char in ['x','z','q']) and any(char.isdigit() for char in username):
        score += 15

    if name and name.lower().replace(" ", "") not in username.lower():
        score += 25

    return score

if st.button("Analyze Profile"):
    score = 0

    if len(username) < 5:
        score += 20

    if following > 0:
        ratio = followers / following
        if ratio < 0.2:
            score += 30

    if bio == "No":
        score += 20

    id_score = identity_check(username, name)
    score += id_score

    st.subheader(f"⚠️ Fake Score: {score}/100")
    st.write(f"Identity Risk Score: {id_score}")

    if score < 30:
        st.success("✅ Real Profile Likely")
    elif score < 70:
        st.warning("⚠️ Suspicious Profile")
    else:
        st.error("🚨 High Chance Fake Profile!")