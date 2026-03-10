import streamlit as st
import requests
import pandas as pd

st.set_page_config(
    page_title="Monday BI Agent",
    page_icon="",
    layout="wide"
)

st.title("Monday.com Business Intelligence Agent")
st.write("AI assistant for analyzing deals and work orders.")

# Sidebar
with st.sidebar:
    st.header("Agent Info")
    st.write("This agent analyzes Monday.com board data to generate business insights.")
    
    st.subheader("Example Questions")
    st.write("• How is our pipeline?")
    st.write("• How many work orders exist?")
    st.write("• Give me a leadership summary")

# Top Metrics (demo values for UI)
col1, col2, col3 = st.columns(3)

col1.metric("Total Deals", "18")
col2.metric("Work Orders", "42")
col3.metric("Revenue", "₹4.3M")

st.divider()

# Chat Section
st.subheader(" Ask the Business Intelligence Agent")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input box
if prompt := st.chat_input("Ask a business question..."):

    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        response = requests.get(
            "http://127.0.0.1:8000/query",
            params={"question": prompt}
        )

        result = response.json()["response"]

    except:
        result = "⚠️ Backend not reachable."

    with st.chat_message("assistant"):
        st.markdown(result)

    st.session_state.messages.append({"role": "assistant", "content": result})

st.divider()

# Charts Section
st.subheader(" Pipeline Visualization")

data = pd.DataFrame({
    "Stage": ["Deals", "Work Orders", "Closed"],
    "Count": [18, 42, 15]
})

st.bar_chart(data.set_index("Stage"))