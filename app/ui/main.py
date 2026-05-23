import streamlit as st
import json
from dotenv import load_dotenv

load_dotenv()

from app.services.client_service import get_all_clients
from app.rag.vectorstore import load_vector_store
from app.analysis.risk_engine import analyze_client_risk
from app.chat.chat_engine import chat_with_client


# -------------------------------
# Page Config
# -------------------------------
st.set_page_config(
    page_title="Churn Radar AI",
    layout="wide"
)

st.title("🚀 Churn Radar AI")
st.caption("Client Risk Intelligence System")


# -------------------------------
# Load Data
# -------------------------------
@st.cache_resource
def load_vs():
    return load_vector_store()


vectorstore = load_vs()
clients = get_all_clients()


# -------------------------------
# Sidebar (Client Selection)
# -------------------------------
st.sidebar.header("Select Client")

client_names = [c["client_name"] for c in clients]

selected_name = st.sidebar.selectbox("Client", client_names)

selected_client = next(
    c for c in clients if c["client_name"] == selected_name
)

client_id = selected_client["client_id"]
client_name = selected_client["client_name"]


# -------------------------------
# Session State (Chat + Risk)
# -------------------------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "risk_output" not in st.session_state:
    st.session_state.risk_output = None


# -------------------------------
# Risk Analysis Section
# -------------------------------
st.subheader("📊 Risk Analysis")

if st.button("Analyze Risk"):
    st.session_state.risk_output = analyze_client_risk(
        vectorstore,
        client_id,
        client_name
    )

# ✅ Show Risk Output (only if available)
if st.session_state.risk_output:
    try:
        raw = st.session_state.risk_output.strip()

        # Remove markdown if present
        if raw.startswith("```"):
            raw = raw.replace("```json", "").replace("```", "").strip()

        data = json.loads(raw)

        # 🎨 Color based on risk
        color = (
            "red" if data["risk_level"] == "High"
            else "orange" if data["risk_level"] == "Medium"
            else "green"
        )

        st.markdown(
            f"<h2 style='color:{color}'>🚨 Risk Level: {data['risk_level']}</h2>",
            unsafe_allow_html=True
        )

        st.markdown("### 📌 Reasons")
        for r in data.get("reasons", []):
            st.markdown(f"- {r}")

        st.markdown("### ✅ Recommended Actions")
        for a in data.get("actions", []):
            st.markdown(f"- {a}")

    except Exception as e:
        st.error("Error displaying risk output")


# -------------------------------
# Chat Section
# -------------------------------
st.subheader("💬 Chat with Client Data")

user_input = st.text_input("Ask a question")

if st.button("Send") and user_input:
    response = chat_with_client(
        vectorstore,
        client_id,
        user_input,
        st.session_state.chat_history,
        st.session_state.risk_output
    )

    st.session_state.chat_history.append({
        "role": "user",
        "content": user_input
    })

    st.session_state.chat_history.append({
        "role": "assistant",
        "content": response
    })


# -------------------------------
# Display Chat
# -------------------------------
for msg in st.session_state.chat_history:
    if msg["role"] == "user":
        st.markdown(f"**🧑 You:** {msg['content']}")
    else:
        st.markdown(f"**🤖 AI:** {msg['content']}")