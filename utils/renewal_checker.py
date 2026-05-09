from datetime import datetime


def renewal_urgency(date_str):
    try:
        renewal_date = datetime.strptime(str(date_str), "%Y-%m-%d")
        today = datetime.today()

        days_left = (renewal_date - today).days

        if days_left <= 15:
            return "High"
        elif days_left <= 45:
            return "Medium"
        return "Low"

    except Exception:
        return "Unknown"