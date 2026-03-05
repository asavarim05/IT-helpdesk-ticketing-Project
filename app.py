import streamlit as st
import pandas as pd

st.title("IT Helpdesk Ticket System")

# create session state for tickets
if "tickets" not in st.session_state:
    st.session_state.tickets = []

st.header("Submit IT Support Ticket")

name = st.text_input("Employee Name")
issue = st.text_input("Describe your IT issue")
priority = st.selectbox("Priority", ["Low", "Medium", "High"])

if st.button("Submit Ticket"):
    if name and issue:
        ticket = {
            "Name": name,
            "Issue": issue,
            "Priority": priority,
            "Status": "Open"
        }
        st.session_state.tickets.append(ticket)
        st.success("Ticket submitted successfully!")

st.header("Open Tickets")

if st.session_state.tickets:
    df = pd.DataFrame(st.session_state.tickets)
    st.table(df)
else:
    st.write("No tickets submitted yet.")