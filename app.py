import os
import streamlit as st
import pandas as pd
import plotly.express as px
from dotenv import load_dotenv

from utils.savings_calculator import calculate_savings
from utils.risk_calculator import calculate_risk
from utils.renewal_checker import renewal_urgency
from agents.optimizer_agent import optimization_suggestions
from agents.alert_agent import renewal_alert, generate_discount_alert_email
from tools.discount_checker import check_online_discounts

load_dotenv()

st.set_page_config(
    page_title="Shadow AI Negotiator",
    
    layout="wide"
)

# ================= CSS =================
st.markdown("""
<style>
.stApp {
    background: radial-gradient(circle at top left, #1E1B4B 0%, #050816 35%, #0B1120 100%);
    color: #F9FAFB;
}

[data-testid="stSidebar"] {
    background: rgba(5, 8, 22, 0.97);
    border-right: 1px solid rgba(59,130,246,0.35);
}

h1, h2, h3 {
    color: #F9FAFB;
}

p, label, span {
    color: #D1D5DB !important;
}

.hero {
    background: linear-gradient(135deg, rgba(59,130,246,0.30), rgba(139,92,246,0.22), rgba(6,182,212,0.16));
    border: 1px solid rgba(139,92,246,0.45);
    border-radius: 28px;
    padding: 30px;
    margin-bottom: 24px;
    box-shadow: 0 0 45px rgba(139,92,246,0.25);
}

.metric-card {
    background: rgba(17,24,39,0.88);
    border: 1px solid rgba(6,182,212,0.35);
    border-radius: 22px;
    padding: 22px;
    box-shadow: 0 0 28px rgba(6,182,212,0.15);
}

.metric-title {
    color: #9CA3AF;
    font-size: 14px;
}

.metric-value {
    color: white;
    font-size: 30px;
    font-weight: 800;
}

.metric-trend {
    color: #34D399;
    font-size: 13px;
}

.glass-card {
    background: rgba(17,24,39,0.84);
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 24px;
    padding: 24px;
    margin-bottom: 20px;
    box-shadow: 0 0 30px rgba(59,130,246,0.14);
}

.ai-card {
    background: linear-gradient(135deg, rgba(59,130,246,0.22), rgba(139,92,246,0.18));
    border: 1px solid rgba(139,92,246,0.55);
    border-radius: 24px;
    padding: 24px;
    box-shadow: 0 0 40px rgba(139,92,246,0.28);
}

.email-box {
    background: rgba(5,8,22,0.96);
    border: 1px solid rgba(6,182,212,0.45);
    border-radius: 22px;
    padding: 24px;
    line-height: 1.7;
    color: #E5E7EB;
}

.badge-high, .badge-medium, .badge-low {
    padding: 7px 14px;
    border-radius: 999px;
    font-weight: 800;
}

.badge-high {
    color: #FCA5A5;
    background: rgba(239,68,68,0.18);
    border: 1px solid #EF4444;
}

.badge-medium {
    color: #FCD34D;
    background: rgba(245,158,11,0.18);
    border: 1px solid #F59E0B;
}

.badge-low {
    color: #6EE7B7;
    background: rgba(16,185,129,0.18);
    border: 1px solid #10B981;
}

.stButton > button {
    background: linear-gradient(135deg, #3B82F6, #8B5CF6, #06B6D4);
    color: white;
    border: none;
    border-radius: 14px;
    padding: 12px 24px;
    font-weight: 800;
    box-shadow: 0 0 25px rgba(139,92,246,0.45);
}

.stButton > button:hover {
    box-shadow: 0 0 38px rgba(6,182,212,0.65);
    transform: scale(1.02);
}

.footer {
    text-align: center;
    color: #9CA3AF;
    padding: 30px;
    font-size: 14px;
}
</style>
""", unsafe_allow_html=True)

# ================= SIDEBAR =================
with st.sidebar:
    st.markdown("## 💼 Shadow AI")
    st.markdown("### Negotiator")
    st.divider()

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Online Discount Alerts",
            "AI Negotiator",
            "Reports"
        ]
    )

    st.divider()
    st.subheader("📧 Alert Email Settings")

    default_alert_email = os.getenv("ALERT_EMAIL_TO", "startup@example.com")

    alert_email_to = st.text_input(
        "Alert Email Receiver",
        value=st.session_state.get("ALERT_EMAIL_TO", default_alert_email),
        placeholder="startup@example.com"
    )

    if st.button("💾 Update Alert Email"):
        st.session_state["ALERT_EMAIL_TO"] = alert_email_to
        st.success(f"Updated: {alert_email_to}")

    st.divider()
    st.caption("AI Procurement Assistant")
    st.caption("SaaS Cost Optimization")

# ================= HEADER =================
st.markdown("""
<div class="hero">
    <h1> Shadow AI Negotiator</h1>
    <p>
    AI procurement assistant that checks SaaS subscriptions online,
    detects discount opportunities, estimates savings, and generates vendor alert emails.
    </p>
</div>
""", unsafe_allow_html=True)

# ================= DEFAULT DATA =================
default_df = pd.DataFrame({
    "tool_name": ["Slack", "Notion", "Canva"],
    "vendor_name": ["Slack Technologies", "Notion Labs", "Canva Inc"],
    "current_plan": ["Pro", "Business", "Enterprise"],
    "monthly_cost": [500, 300, 200],
    "total_users": [25, 10, 15],
    "active_users": [14, 4, 5],
    "usage_level": ["Medium", "Low", "Low"],
    "renewal_date": ["2026-05-20", "2026-06-01", "2026-05-15"],
    "contract_type": ["Monthly", "Annual", "Annual"],
    "business_priority": ["High", "Medium", "Low"]
})

# ================= CSV LOAD =================
uploaded_file = st.file_uploader("📤 Upload SaaS Subscription CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.success("CSV uploaded successfully.")
else:
    df = default_df.copy()

# ================= NORMALIZE CSV =================
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

df = df.rename(columns={
    "vendor": "tool_name",
    "tool": "tool_name",
    "toolname": "tool_name",
    "vendorname": "vendor_name",
    "plan": "current_plan",
    "currentplan": "current_plan",
    "monthly_cost_($)": "monthly_cost",
    "monthlycost": "monthly_cost",
    "cost": "monthly_cost",
    "team_size": "total_users",
    "users": "total_users",
    "number_of_users": "total_users",
    "activeusers": "active_users",
    "usage": "usage_level",
    "renewal": "renewal_date",
    "renewaldate": "renewal_date",
    "contract": "contract_type",
    "priority": "business_priority"
})

if "vendor_name" not in df.columns and "tool_name" in df.columns:
    df["vendor_name"] = df["tool_name"]

if "contract_type" not in df.columns:
    df["contract_type"] = "Monthly"

if "business_priority" not in df.columns:
    df["business_priority"] = "Medium"

if "usage_level" not in df.columns:
    df["usage_level"] = "Medium"

required_cols = [
    "tool_name",
    "vendor_name",
    "current_plan",
    "monthly_cost",
    "total_users",
    "active_users",
    "usage_level",
    "renewal_date",
    "contract_type",
    "business_priority"
]

missing = [c for c in required_cols if c not in df.columns]

if missing:
    st.error(f"CSV missing columns: {missing}")
    st.info("""
Your CSV can use either:

tool_name, vendor_name, current_plan, monthly_cost, total_users, active_users, usage_level, renewal_date, contract_type, business_priority

OR:

Vendor, Plan, Monthly Cost, Team Size, Active Users, Renewal Date, Usage Level
""")
    st.stop()

# ================= DATA CLEANING =================
df["monthly_cost"] = pd.to_numeric(df["monthly_cost"], errors="coerce").fillna(0)
df["total_users"] = pd.to_numeric(df["total_users"], errors="coerce").fillna(1).astype(int)
df["active_users"] = pd.to_numeric(df["active_users"], errors="coerce").fillna(0).astype(int)

df["total_users"] = df["total_users"].replace(0, 1)
df["active_users"] = df["active_users"].clip(lower=0)

df["inactive_users"] = (df["total_users"] - df["active_users"]).clip(lower=0)
df["usage_efficiency"] = ((df["active_users"] / df["total_users"]) * 100).round(1)
df["monthly_savings"] = ((df["monthly_cost"] / df["total_users"]) * df["inactive_users"]).round(2)
df["yearly_savings"] = (df["monthly_savings"] * 12).round(2)

# ================= COMMON METRICS =================
total_spend = df["monthly_cost"].sum()
total_savings = df["monthly_savings"].sum()
subscriptions = len(df)
risky_subs = len(df[df["usage_efficiency"] < 60])

# ================= DASHBOARD PAGE =================

if page == "Dashboard":
    st.markdown("## 📊 Dashboard Overview")

    c1, c2, c3, c4 = st.columns(4)

    metrics = [
        ("Monthly SaaS Burn", f"${total_spend:.0f}", "Current spend"),
        ("Potential Savings", f"${total_savings:.0f}", "AI detected"),
        ("Subscriptions", subscriptions, "Tracked"),
        ("Risky Tools", risky_subs, "Need action")
    ]

    for col, item in zip([c1, c2, c3, c4], metrics):
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">{item[0]}</div>
                <div class="metric-value">{item[1]}</div>
                <div class="metric-trend">{item[2]}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    chart1, chart2 = st.columns(2)

    with chart1:
        fig = px.bar(
            df,
            x="tool_name",
            y="monthly_cost",
            color="tool_name",
            title="Monthly SaaS Spend"
        )
        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#050816",
            plot_bgcolor="#050816",
            font_color="#F9FAFB"
        )
        st.plotly_chart(fig, use_container_width=True)

    with chart2:
        fig2 = px.line(
            df,
            x="tool_name",
            y="monthly_savings",
            markers=True,
            title="AI Savings Opportunity"
        )
        fig2.update_layout(
            template="plotly_dark",
            paper_bgcolor="#050816",
            plot_bgcolor="#050816",
            font_color="#F9FAFB"
        )
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("## 🧾 Uploaded Subscription Table")
    st.dataframe(df, use_container_width=True, hide_index=True)

# ================= ONLINE DISCOUNT ALERTS PAGE =================
elif page == "Online Discount Alerts":
    st.markdown("## 🌐 Online Discount Alerts")

    selected_tool = st.selectbox(
        "🔍 Select Subscription",
        df["tool_name"].astype(str).tolist()
    )

    row = df[df["tool_name"].astype(str) == selected_tool].iloc[0]

    subscription = {
        "tool_name": str(row["tool_name"]),
        "vendor_name": str(row["vendor_name"]),
        "current_plan": str(row["current_plan"]),
        "monthly_cost": float(row["monthly_cost"]),
        "total_users": int(row["total_users"]),
        "active_users": int(row["active_users"]),
        "usage_level": str(row["usage_level"]),
        "renewal_date": str(row["renewal_date"]),
        "contract_type": str(row["contract_type"]),
        "business_priority": str(row["business_priority"]),
    }

    left, right = st.columns([1, 1.4])

    with left:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.subheader("📄 Subscription Details")
        st.write(f"**Tool:** {subscription['tool_name']}")
        st.write(f"**Vendor:** {subscription['vendor_name']}")
        st.write(f"**Plan:** {subscription['current_plan']}")
        st.write(f"**Monthly Cost:** ${subscription['monthly_cost']}")
        st.write(f"**Users:** {subscription['active_users']} / {subscription['total_users']}")
        st.write(f"**Renewal:** {subscription['renewal_date']}")

        check_online = st.button("🚨 Check Online Discounts")
        check_all = st.button("🔎 Check All Subscriptions")
        st.markdown("</div>", unsafe_allow_html=True)

    savings = calculate_savings(
        subscription["monthly_cost"],
        subscription["total_users"],
        subscription["active_users"]
    )

    risk = calculate_risk(
        subscription["monthly_cost"],
        subscription["active_users"],
        subscription["total_users"]
    )

    urgency = renewal_urgency(subscription["renewal_date"])
    alert_message = renewal_alert(urgency)
    suggestions = optimization_suggestions(risk)

    badge = "badge-high" if risk == "High" else "badge-medium" if risk == "Medium" else "badge-low"

    with right:
        if check_online:
            with st.spinner("Checking online pricing and discount opportunities..."):
                discount_result = check_online_discounts(
                    subscription["tool_name"],
                    subscription["vendor_name"]
                )

            alert_email = generate_discount_alert_email(
                subscription,
                discount_result,
                savings
            )

            alert_email_receiver = st.session_state.get(
                "ALERT_EMAIL_TO",
                os.getenv("ALERT_EMAIL_TO", "startup@example.com")
            )

            st.markdown('<div class="ai-card">', unsafe_allow_html=True)
            st.subheader("🤖 AI Discount Alert")

            st.markdown(f"""
            <span class="{badge}">Risk Level: {risk}</span>
            <br><br>

            <b>Renewal Urgency:</b> {urgency}<br>
            <b>Alert:</b> {alert_message}<br><br>

            <b>Online Discount Status:</b> {discount_result["status"]}<br>
            <b>Summary:</b> {discount_result["summary"]}<br><br>

            <b>Monthly Savings:</b> ${savings["monthly_savings"]}<br>
            <b>Yearly Savings:</b> ${savings["yearly_savings"]}<br><br>

            <b>Email Receiver:</b> {alert_email_receiver}<br><br>

            <b>Optimization Suggestions:</b>
            <ul>
            {''.join([f"<li>{item}</li>" for item in suggestions])}
            </ul>
            """, unsafe_allow_html=True)

            st.markdown("</div>", unsafe_allow_html=True)

            st.markdown("### 🔗 Online Sources")
            for source in discount_result.get("sources", []):
                st.markdown(f"- [{source['title']}]({source['url']})")

            st.markdown("### 📧 Generated Alert Email")

            st.markdown(
                f"<div class='email-box'>{alert_email.replace(chr(10), '<br>')}</div>",
                unsafe_allow_html=True
            )

            edited_email = st.text_area(
                "✏️ Edit Alert Email",
                value=alert_email,
                height=350
            )

            st.download_button(
                "📩 Download Updated Alert Email",
                edited_email,
                file_name=f"{subscription['tool_name']}_alert_email.txt"
            )

        elif check_all:
            st.markdown("### 🚨 All Subscription Discount Scan")

            all_alerts = []

            with st.spinner("Checking all subscriptions online..."):
                for _, item in df.iterrows():
                    sub = {
                        "tool_name": str(item["tool_name"]),
                        "vendor_name": str(item["vendor_name"]),
                        "current_plan": str(item["current_plan"]),
                        "monthly_cost": float(item["monthly_cost"]),
                        "total_users": int(item["total_users"]),
                        "active_users": int(item["active_users"]),
                        "usage_level": str(item["usage_level"]),
                        "renewal_date": str(item["renewal_date"]),
                        "contract_type": str(item["contract_type"]),
                        "business_priority": str(item["business_priority"]),
                    }

                    sub_savings = calculate_savings(
                        sub["monthly_cost"],
                        sub["total_users"],
                        sub["active_users"]
                    )

                    discount = check_online_discounts(
                        sub["tool_name"],
                        sub["vendor_name"]
                    )

                    email = generate_discount_alert_email(
                        sub,
                        discount,
                        sub_savings
                    )

                    all_alerts.append({
                        "tool_name": sub["tool_name"],
                        "vendor_name": sub["vendor_name"],
                        "discount_status": discount["status"],
                        "monthly_savings": sub_savings["monthly_savings"],
                        "yearly_savings": sub_savings["yearly_savings"],
                        "alert_email": email
                    })

            alert_df = pd.DataFrame(all_alerts)
            st.dataframe(alert_df.drop(columns=["alert_email"]), use_container_width=True, hide_index=True)

            combined_email = "\n\n==============================\n\n".join(alert_df["alert_email"].tolist())

            st.download_button(
                "📩 Download All Alert Emails",
                combined_email,
                file_name="all_discount_alert_emails.txt"
            )

        else:
            st.markdown("""
            <div class="glass-card">
                <h3>🌐 Online Discount Agent</h3>
                <p>Select a subscription and click <b>Check Online Discounts</b>.</p>
                <p>This agent checks online for discounts, startup offers, pricing opportunities, and cheaper alternatives.</p>
            </div>
            """, unsafe_allow_html=True)

# ================= AI NEGOTIATOR PAGE =================


elif page == "AI Negotiator":
    st.markdown("## 🤖 AI Negotiator")

    selected_tool = st.selectbox(
        "Choose subscription for negotiation email",
        df["tool_name"].astype(str).tolist()
    )

    row = df[df["tool_name"].astype(str) == selected_tool].iloc[0]

    email_text = f"""
Subject: Request for Flexible Pricing on {row['tool_name']} {row['current_plan']} Plan

Hi {row['vendor_name']} Team,

We are currently reviewing our SaaS spending and noticed that only {row['active_users']} out of {row['total_users']} users are actively using {row['tool_name']}.

Since we are optimizing our software subscriptions before renewal, we would like to explore better pricing options, startup discounts, flexible billing, or a more suitable plan based on our current usage.

We value your platform and would like to continue using it in a cost-effective way.

Best regards,
Shadow AI Negotiator Team
"""

    st.markdown("<div class='email-box'>" + email_text.replace("\n", "<br>") + "</div>", unsafe_allow_html=True)

    edited = st.text_area("✏️ Edit Negotiation Email", value=email_text, height=300)

    st.download_button(
        "📩 Download Negotiation Email",
        edited,
        file_name=f"{row['tool_name']}_negotiation_email.txt"
    )

# ================= REPORTS PAGE =================
elif page == "Reports":
    st.markdown("## 📄 Reports")

    st.markdown("### Uploaded Subscription Dataset")
    st.dataframe(df, use_container_width=True, hide_index=True)

    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇️ Download Processed Report CSV",
        csv_data,
        file_name="shadow_ai_subscription_report.csv",
        mime="text/csv"
    )

st.markdown("""
<div class="footer">
    Built with Streamlit • Shadow AI Negotiator • AI SaaS Cost Optimization Dashboard
</div>
""", unsafe_allow_html=True)