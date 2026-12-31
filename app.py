import streamlit as st
import json

from agents.intake_agent import intake_agent
from agents.profiling_agent import profiling_agent
from agents.planning_agent import planning_agent
from agents.validation_agent import validation_agent
from agents.explanation_agent import explanation_agent

# Memory
def load_memory():
    try:
        with open("memory.json", "r") as f:
            return json.load(f)
    except:
        return {}

def save_memory(data):
    with open("memory.json", "w") as f:
        json.dump(data, f, indent=4)

# UI Styling
st.markdown("""
<style>
.card {
    background-color: #111827;
    padding: 20px;
    border-radius: 15px;
    margin-bottom: 15px;
    box-shadow: 0px 4px 20px rgba(0,0,0,0.3);
}
.title {
    font-size: 20px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

st.title("💰 Baniya.AI – Money Mentor")
st.caption("Educational tool only. Not investment or financial advice.")

income = st.number_input("Monthly Income (₹)", value=50000)
expenses = st.number_input("Monthly Expenses (₹)", value=30000)
goal_amount = st.number_input("Goal Amount (₹)", value=100000)
months = st.number_input("Time (months)", value=10)

if st.button("Analyze My Finances"):
        if income <= 0 or goal_amount <= 0 or months < 1 or expenses < 0:
        st.error("Please enter a positive income and goal amount, and at least 1 month.")
        st.stop()

    data = intake_agent(income, expenses, goal_amount, months)
    data = profiling_agent(data)
    data = planning_agent(data)
    data = validation_agent(data)
    data = explanation_agent(data)

    st.subheader("📊 Financial Summary")

    st.markdown(f"<div class='card'><p class='title'>💰 Savings</p>₹{data['savings']}</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='card'><p class='title'>📈 Savings Rate</p>{data['savings_rate']}%</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='card'><p class='title'>🎯 Required Monthly Saving</p>₹{data['required_saving']}</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='card'><p class='title'>🛡 Emergency Fund</p>₹{data['emergency_fund_required']}</div>", unsafe_allow_html=True)

    # Health Score
    st.subheader("🧠 Money Health Score")
    st.progress(data["health_score"])

    if data["health_score"] >= 80:
        st.success(f"🔥 Excellent ({data['health_score']}/100)")
    elif data["health_score"] >= 60:
        st.info(f"👍 Good ({data['health_score']}/100)")
    else:
        st.warning(f"⚠️ Needs Improvement ({data['health_score']}/100)")

    # Goal Status
    if data["status"] == "achievable":
        st.success(data["message"])
    else:
        st.error(data["message"])

    st.subheader("🤖 AI Advice")
    st.write(data["ai_explanation"])
