import streamlit as st
import pandas as pd
from access_control import users, resources, check_access

st.set_page_config(page_title="Secure Data Access", page_icon="🔐", layout="wide")

st.title("🔐 Secure Data Access Layer")
st.caption("Attribute-Based Access Control (ABAC) Dashboard")

st.subheader("User Access Management")

username = st.selectbox("Select User", list(users.keys()))

resource_name = st.selectbox("Select Data Resource", list(resources.keys()))

action = st.selectbox("Select Action", ["read", "write"])

environment = st.selectbox(
    "Select Environment",
    ["trusted", "untrusted"]
)

if st.button("Check Access"):
    decision, reason = check_access(
        username,
        resource_name,
        action,
        environment
    )

    if decision == "ALLOW":
        st.success("ACCESS GRANTED")
    else:
        st.error("ACCESS DENIED")

    st.write("Reason:", reason)

st.divider()

st.subheader("User Attributes")
st.dataframe(pd.DataFrame(users).T, use_container_width=True)

st.subheader("Protected Data Resources")
st.dataframe(pd.DataFrame(resources).T, use_container_width=True)

st.subheader("Audit Logs")

try:
    with open("access_audit.log", "r") as file:
        logs = file.read()
    st.text_area("Access Decision History", logs, height=250)
except FileNotFoundError:
    st.info("No access decisions recorded yet. Test an access request first.")
