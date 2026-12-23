import re
from pathlib import Path

import streamlit as st
from sqlalchemy import text

st.set_page_config(page_title="IE Universe", page_icon="🪐", layout="wide")
st.html("<style>header{display:none}.stApp{background:#000;color:#fff}.block-container{padding:3.5rem 0 0;max-width:100%}"
        "[data-testid='stForm']{max-width:460px;margin:auto}[data-testid='stForm'] *{color:#fff}"
        "[data-testid='stForm'] input,[data-testid='stForm'] button{background:#111}</style>")

if "user" not in st.session_state:
    with st.form("signup"):
        st.subheader("IE Universe sign up")
        st.write("A student-made study site for President University students. "
                 "Your name and student email are saved so the site owner can see who uses it.")
        name = st.text_input("Full name", max_chars=80).strip()
        email = st.text_input("Student email (@student.president.ac.id)", max_chars=120).strip().lower()
        agree = st.checkbox("I agree to my details being saved")
        ok = st.form_submit_button("Sign up / Enter")
    if ok:
        if not (name and agree and re.fullmatch(r"[a-z0-9._+-]+@student\.president\.ac\.id", email)):
            st.error("Enter your name, a President University student email, and tick the box.")
        else:
            try:
                with st.connection("sql", type="sql").session as s:
                    s.execute(text("insert into users (name, email) values (:n, :e) "
                                   "on conflict (email) do update set last_seen = now()"),
                              {"n": name, "e": email})
                    s.commit()
                st.session_state.user = name
                st.rerun()
            except Exception as err:
                print(err)  # visible in Manage app > logs
                st.error("Could not reach the database. Check the Secrets setup and the users table.")
    st.stop()

st.iframe(Path(__file__).parent / "index.html", height=900)
