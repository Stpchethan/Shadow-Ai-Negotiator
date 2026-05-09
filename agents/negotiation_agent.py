def generate_negotiation_email(data):
    return f"""
Subject: Request for Flexible Pricing on {data['tool_name']} {data['current_plan']} Plan

Hi {data['vendor_name']} Team,

We are currently using the {data['tool_name']} {data['current_plan']} plan.

After reviewing our usage, we noticed that only {data['active_users']} out of {data['total_users']} users are actively using the platform. Since we are optimizing our SaaS spending before renewal, we would like to explore better pricing options.

Could you please share any available startup discounts, flexible billing options, or a more suitable plan based on our current usage?

We value your platform and would like to continue using it in a cost-effective way.

Best regards,  
Shadow AI Negotiator Team
"""