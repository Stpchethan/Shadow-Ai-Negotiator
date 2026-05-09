"""
Email Prompts - Templates for email communications
"""

RENEWAL_ALERT_EMAIL = """
Subject: Subscription Renewal Alert - {service_name}

Your subscription to {service_name} will renew on {renewal_date}.

Current Details:
- Plan: {plan_type}
- Monthly Cost: ${monthly_cost}
- Usage Level: {usage_level}

Potential Savings: ${potential_savings}

We recommend reviewing this renewal with our negotiation team.
"""

NEGOTIATION_EMAIL = """
Subject: Subscription Renewal - {service_name} Negotiation

Dear {vendor_name},

Thank you for your continued service. We would like to discuss our renewal
options for {service_name}.

Proposed Terms:
- Price: ${proposed_price}
- Term: {proposed_term}
- Features: {proposed_features}

Please let us know your availability for discussion.

Best regards,
Shadow AI Negotiator
"""
