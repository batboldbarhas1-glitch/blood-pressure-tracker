import streamlit as st
import pandas as pd
import plotly.express as px
from database import (
    create_tables, add_user, get_users,
    save_reading, get_readings, delete_user
)
from translations import TEXT

st.set_page_config(
    page_title="Blood Pressure Tracker",
    page_icon="❤️",
    layout="wide"
)

create_tables()

# Language
lang = st.sidebar.selectbox(
    "Language / Хэл",
    ["mn", "en"],
    format_func=lambda x: "Монгол" if x == "mn" else "English"
)

t = TEXT[lang]

# CSS
try:
    with open("style.css", encoding="utf-8") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )
except FileNotFoundError:
    pass

st.title("❤️ " + t["title"])
st.write(t["subtitle"])

st.info(t["warning"])

# Add new user
st.sidebar.subheader(t["add_person"])

with st.sidebar.form("user_form"):
    new_name = st.text_input(t["name"])
    add_clicked = st.form_submit_button(t["save_person"])

    if add_clicked:
        if new_name.strip():
            add_user(new_name.strip())
            st.sidebar.success(t["success"])
            st.rerun()
        else:
            st.sidebar.error("Нэр оруулна уу.")

# Get users
users = get_users()

if not users:
    st.warning(t["no_data"])
    st.stop()

# Select user
selected = st.selectbox(
    t["person"],
    users,
    format_func=lambda x: x[1]
)

user_id = selected[0]
user_name = selected[1]

st.subheader(f"👤 {user_name}")

# Record blood pressure
st.subheader(t["record"])

with st.form("reading_form"):
    col1, col2, col3 = st.columns(3)

    with col1:
        systolic = st.number_input(
            t["systolic"], 50, 300, 120
        )

    with col2:
        diastolic = st.number_input(
            t["diastolic"], 30, 200, 80
        )

    with col3:
        pulse = st.number_input(
            t["pulse"], 20, 250, 75
        )

    submitted = st.form_submit_button(t["save"])

    if submitted:
        if systolic <= diastolic:
            st.error("Дээд даралт доод даралтаас их байх ёстой.")
        else:
            save_reading(
                user_id,
                systolic,
                diastolic,
                pulse
            )
            st.success(t["success"])
            st.rerun()

# History
st.divider()
st.subheader("📋 " + t["history"])

readings = get_readings(user_id)

if readings:
    df = pd.DataFrame(
        readings,
        columns=[
            t["date"],
            t["systolic"],
            t["diastolic"],
            t["pulse"]
        ]
    )

    st.dataframe(df, use_container_width=True)

    # Chart
    st.subheader("📈 " + t["chart"])

    chart_df = df.sort_values(t["date"])

    fig = px.line(
        chart_df,
        x=t["date"],
        y=[t["systolic"], t["diastolic"]],
        markers=True,
        title=t["chart"]
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("❤️ " + t["pulse"])

    pulse_fig = px.line(
        chart_df,
        x=t["date"],
        y=t["pulse"],
        markers=True
    )

    st.plotly_chart(pulse_fig, use_container_width=True)

else:
    st.info(t["no_data"])

# Delete user
st.divider()

with st.expander(t["delete"]):
    st.warning(
        "Хэрэглэгчийг устгавал тухайн хүний бүртгэлүүд мөн устна."
    )

    confirm = st.checkbox(
        "Устгахыг баталгаажуулна уу."
    )

    if st.button(t["delete"], disabled=not confirm):
        delete_user(user_id)
        st.success("Устгалаа.")
        st.rerun()