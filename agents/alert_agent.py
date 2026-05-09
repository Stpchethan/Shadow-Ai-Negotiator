def renewal_alert(urgency):
    if urgency == "High":
        return "Renewal is very close. Immediate negotiation recommended."
    elif urgency == "Medium":
        return "Renewal is approaching. Start vendor discussion soon."
    elif urgency == "Low":
        return "Renewal is not urgent currently."
    return "Renewal date format is invalid or missing."


def generate_discount_alert_email(subscription, discount_result, savings):
    tool_name = subscription["tool_name"]
    vendor_name = subscription["vendor_name"]
    monthly_savings = savings["monthly_savings"]
    yearly_savings = savings["yearly_savings"]

    sources_text = ""

    for source in discount_result.get("sources", []):
        sources_text += f"- {source['title']}\n  {source['url']}\n"

    if not sources_text:
        sources_text = "No external sources available."

    email = f"""
Subject: Discount Alert for {tool_name} Subscription

Hi Team,

Shadow AI Negotiator detected a possible cost-saving opportunity for your {tool_name} subscription.

Subscription Details:
- Vendor: {vendor_name}
- Tool: {tool_name}
- Current Plan: {subscription["current_plan"]}
- Monthly Cost: ${subscription["monthly_cost"]}
- Total Users: {subscription["total_users"]}
- Active Users: {subscription["active_users"]}
- Renewal Date: {subscription["renewal_date"]}

Savings Estimate:
- Monthly Savings Opportunity: ${monthly_savings}
- Yearly Savings Opportunity: ${yearly_savings}

Online Discount Check:
Status: {discount_result["status"]}
Summary: {discount_result["summary"]}

Useful Sources:
{sources_text}

Recommended Action:
1. Contact the vendor before renewal.
2. Ask for startup discount or annual billing discount.
3. Remove inactive users.
4. Compare cheaper alternatives found online.

Best,
Shadow AI Negotiator
"""
    return email