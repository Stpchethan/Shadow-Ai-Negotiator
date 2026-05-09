def check_discount_alert(row):

    vendor = row["vendor"]
    renewal_days = row["renewal_days"]
    discount_available = str(
        row["discount_available"]
    ).lower()

    alerts = []

    if renewal_days <= 15:
        alerts.append(
            f"Urgent renewal alert: {vendor} renews in {renewal_days} days."
        )

    if discount_available == "yes":
        alerts.append(
            f"Discount alert: {vendor} may have an active discount or negotiation opportunity."
        )

    return alerts