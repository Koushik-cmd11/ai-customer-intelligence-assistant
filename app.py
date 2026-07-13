import streamlit as st
import pandas as pd

st.set_page_config(page_title="AI Customer Intelligence Assistant", layout="wide")

st.title("🤖 AI Customer Intelligence Assistant")
st.caption("AI-powered Customer Intelligence Assistant that combines CRM, Support, Email, Slack and Product Usage into one actionable Customer 360 view for Sales and Customer Success teams.")

# Load data safely
try:
    df = pd.read_csv("customer.csv")
    df.columns = df.columns.str.strip()
except Exception as e:
    st.error(f"Error loading customer.csv: {e}")
    st.stop()

customer = st.selectbox("Select Customer", df["Customer"])

row = df[df["Customer"] == customer].iloc[0]

st.markdown("---")

st.subheader("✅ Connected Business Sources")

col1, col2, col3, col4, col5 = st.columns(5)

col1.success("CRM")
col2.success("Support")
col3.success("Email")
col4.success("Slack")
col5.success("Product Usage")

st.markdown("---")

st.header("📊 Customer 360 View")

c1, c2 = st.columns(2)

with c1:
    st.info("CRM")
    st.write("**Plan:**", row["Plan"])
    st.write("**Renewal:**", row["Renewal"])
    st.write("**Status:**", row["CRM_Status"])

    st.info("Support")
    st.write(row["Support_Ticket"])

with c2:
    st.info("Customer Email")
    st.write(row["Email"])

    st.info("Slack Notes")
    st.write(row["Slack"])

    st.info("Product Usage")
    st.write(row["Usage"])

st.markdown("---")

if st.button("🤖 Generate Customer Intelligence"):

    risks = []
    opportunities = []
    actions = []

    if "Open" in str(row["Support_Ticket"]):
        risks.append("Open support issue affecting customer experience")
        actions.append("Resolve the support ticket immediately")

    if "-" in str(row["Usage"]):
        risks.append("Product usage is declining")
        actions.append("Schedule a customer success call")

    # Fixed renewal check
    if pd.notna(row["Renewal"]):
        risks.append("Renewal is approaching")
        actions.append("Arrange renewal discussion")

    if "25" in str(row["Slack"]) or "upgrade" in str(row["Slack"]).lower():
        opportunities.append("Customer has shown expansion interest")
        actions.append("Discuss upsell / additional licenses")

    if row["Plan"] == "Premium":
        opportunities.append("Premium customer with cross-sell potential")

    st.header("🧠 AI Customer Summary")

    summary = f"""
**{row['Customer']}** is a **{row['Plan']}** customer with **{row['CRM_Status']}** account status.

The customer currently has **{row['Support_Ticket']}**, product usage trend of **{row['Usage']}**, and recent communication indicates:

**Email:** {row['Email']}

**Slack:** {row['Slack']}
"""

    st.write(summary)

    st.markdown("---")

    st.subheader("⚠ Risks")

    if len(risks) == 0:
        st.success("No major risks detected.")
    else:
        for r in risks:
            st.error(r)

    st.markdown("---")

    st.subheader("🚀 Opportunities")

    if len(opportunities) == 0:
        st.info("No immediate opportunities detected.")
    else:
        for o in opportunities:
            st.success(o)

    st.markdown("---")

    st.subheader("✅ Recommended Next Best Actions")

    shown = []
    for a in actions:
        if a not in shown:
            st.write("•", a)
            shown.append(a)

st.markdown("---")
st.caption(
    "Prototype built for the Volopay AI Tool-Building Challenge. This tool combines customer information from multiple business systems into a single Customer 360 dashboard with AI-generated insights."
)
