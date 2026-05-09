def analyze_subscription(data):
    inactive_users = data["total_users"] - data["active_users"]
    usage_efficiency = (data["active_users"] / data["total_users"]) * 100

    return f"""
### Subscription Analysis

**Tool:** {data['tool_name']}  
**Vendor:** {data['vendor_name']}  
**Plan:** {data['current_plan']}  

**Overspending Reason:**  
{data['tool_name']} has {inactive_users} inactive users out of {data['total_users']}.  
Usage efficiency is {usage_efficiency:.1f}%, which may indicate wasted SaaS spend.

**Business Impact:**  
The company may be paying for unused seats or a plan that is too advanced for current usage.

**Recommended Action:**  
Reduce inactive seats, negotiate before renewal, and ask for startup/flexible pricing.
"""