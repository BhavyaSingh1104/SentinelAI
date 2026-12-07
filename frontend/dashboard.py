import requests
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from ai.explain import explain_attack
from datetime import datetime

st.caption(
    f"Last Updated : {datetime.now().strftime('%d %b %Y %I:%M:%S %p')}"
)
st.set_page_config(
    page_title="SentinelAI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)
st.markdown("""
<style>
.stApp{
    background-color:#0B1120;
}
h1,h2,h3{
    color:white;
}
div[data-testid="metric-container"]{
    background:#111827;
    border:1px solid #374151;
    padding:15px;
    border-radius:12px;
}
div[data-testid="stDataFrame"]{
    border-radius:10px;
}
</style>
""",unsafe_allow_html=True)
API = "https://sentinelai-ykns.onrender.com/"
dashboard = requests.get(f"{API}/dashboard").json()
logs = requests.get(f"{API}/logs").json()
alerts = requests.get(f"{API}/alerts").json()
df = pd.DataFrame(logs)
attacks = pd.DataFrame(alerts)
st.title("🛡️ SentinelAI")
st.caption(
    "AI Powered Behavioral Threat Detection Platform"
)
st.markdown("---")
try:
    response = requests.get(
        f"{API}/dashboard",
        timeout=2
    )
    response.raise_for_status()
    st.success("🟢 Backend Connected")
except Exception:
    st.error("🔴 Backend Offline")
    st.stop()
c1, c2, c3, c4 = st.columns(4)
c1.metric("📄 Total Logs", dashboard["total_logs"])
c2.metric("👥 Users", dashboard["users"])
c3.metric("🚨 Attacks", dashboard["attacks"])
c4.metric("🤖 AI Risk Score", f"{dashboard['risk_score']}/100")
st.divider()
st.subheader("🎛 Dashboard Filters")
col1, col2, col3 = st.columns(3)
country_filter = col1.selectbox(
    "🌍 Country",
    ["All"] + sorted(df["country"].unique().tolist())
)
department_filter = col2.selectbox(
    "🏢 Department",
    ["All"] + sorted(df["department"].unique().tolist())
)
attack_filter = col3.selectbox(
    "🚨 Attack Type",
    ["All"] + sorted(attacks["label"].unique().tolist())
)
filtered = attacks.copy()
left, right = st.columns(2)
fig1 = px.pie(
    filtered,
    names="label",
    title="Attack Distribution"
)
if country_filter != "All":
    filtered = filtered[
        filtered["country"] == country_filter
    ]
if department_filter != "All":
    filtered = filtered[
        filtered["department"] == department_filter
    ]
if attack_filter != "All":
    filtered = filtered[
        filtered["label"] == attack_filter
    ]
left.plotly_chart(fig1, use_container_width=True)

fig2 = px.bar(
    filtered["country"].value_counts().reset_index(),
    x="country",
    y="count",
    title="Attacks by Country"
)

right.plotly_chart(fig2, use_container_width=True)

st.divider()
st.subheader("📊 Overall Risk Score")
fig = go.Figure(go.Indicator(
    mode="gauge+number",
    value=dashboard["risk_score"],
    title={'text':"Overall Risk Score"},
    gauge={
        'axis':{'range':[0,100]},
        'bar':{'color':'red'},
        'steps':[
            {'range':[0,30],'color':'green'},
            {'range':[30,60],'color':'yellow'},
            {'range':[60,100],'color':'red'}
        ]
    }
))
st.plotly_chart(fig,use_container_width=True)
left, right = st.columns(2)
fig3 = px.histogram(
    attacks,
    x="device",
    color="label",
    barmode="group",
    title="Device Wise Attack Distribution"
)
fig3.update_layout(
    xaxis_title="Device",
    yaxis_title="Number of Attacks"
)
left.plotly_chart(fig3, use_container_width=True)

fig4 = px.histogram(
    attacks,
    x="department",
    color="label",
    barmode="group",
    title="Department Wise Attack Distribution"
)
fig4.update_layout(
    xaxis_title="Department",
    yaxis_title="Number of Attacks"
)
right.plotly_chart(fig4, use_container_width=True)
st.divider()
st.subheader("🔍 Search User")
user = st.selectbox(
    "Select User",
    sorted(df["entity_id"].unique())
)
user_data = requests.get(
    f"{API}/user/{user}"
).json()
user_logs = pd.DataFrame(user_data["history"])
st.dataframe(user_logs)
timeline = (
    filtered.groupby("timestamp")
    .size()
    .reset_index(name="Attacks")
)
fig = px.line(
    timeline,
    x="timestamp",
    y="Attacks",
    title="Attack Timeline"
)
st.plotly_chart(fig,use_container_width=True)
st.subheader("⚠ User Alerts")
st.dataframe(user_logs[user_logs["label"] != "Normal"])
st.divider()
st.subheader(" AI Security Recommendation")
if dashboard["risk_score"] < 30:
    st.success(
        "System is operating normally. Continue monitoring."
    )
elif dashboard["risk_score"] < 60:
    st.warning(
        "Increase monitoring. Multiple suspicious login attempts detected."
    )
else:
    st.error(
        "Immediate investigation required. High-risk anomalous behaviour detected."
    )
st.subheader("🚨 Latest Security Alerts")

latest = filtered.sort_values("timestamp", ascending=False)
st.dataframe(
    latest[
        [
            "timestamp",
            "entity_id",
            "department",
            "country",
            "label"
        ]
    ].head(15),
    use_container_width=True
)
st.divider()
st.subheader("🤖 AI Explanation")
latest = latest.reset_index(drop=True)
latest["Alert"] = (
    latest["entity_id"]
    + " | "
    + latest["label"]
    + " | "
    + latest["timestamp"].astype(str)
)
selected = st.selectbox(
    "Select Alert",
    latest["Alert"]
)
row = latest[
    latest["Alert"] == selected
].iloc[0]
st.write("### Why was this flagged?")
for reason in explain_attack(row):
    st.success(reason)
    st.divider()
st.subheader("📄 Incident Report Generator")
selected_alert = st.selectbox(
    "Choose an Alert",
    latest["Alert"],
    key="report"
)

incident = latest[
    latest["Alert"] == selected_alert
].iloc[0]
report = f"""
    ===============================
      SENTINELAI INCIDENT REPORT
    ===============================
Timestamp      : {incident['timestamp']}

User           : {incident['entity_id']}

Department     : {incident['department']}

Country        : {incident['country']}

Device         : {incident['device']}

Resource       : {incident['resource']}

Attack Type    : {incident['label']}

Login Status   : {incident['login_status']}

Session Time   : {incident['session_duration']} minutes

===============================
AI EXPLANATION
===============================
"""

for reason in explain_attack(incident):
    report += f"\n• {reason}"

report += """

===============================
RECOMMENDED ACTION
===============================

• Investigate user activity
• Review authentication logs
• Verify device identity
• Enable MFA if required
• Notify Security Operations Center

===============================
Generated by SentinelAI
===============================
"""
st.text_area(
    "Generated Report",
    report,
    height=350
)
st.download_button(
    label="📥 Download Incident Report",
    data=report,
    file_name="SentinelAI_Incident_Report.txt",
    mime="text/plain"
)
st.markdown("---")
st.caption(
    "SentinelAI © 2026 | AI Powered Security Monitoring Platform"
)
