def calculate_days_passed(current_day, last_watered_day):
    return current_day - last_watered_day


def check_priority(days_passed, water_interval):
    if days_passed > water_interval:
        return "High"
    elif days_passed == water_interval:
        return "Due Today"
    elif water_interval - days_passed == 1:
        return "Medium"
    else:
        return "Low"


