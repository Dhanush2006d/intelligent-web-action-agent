def detect_intent(command):
    if "bill" in command or "electricity" in command:
        return "BILL_PAYMENT"

    if "gold" in command:
        return "BUY_GOLD"

    if "profile" in command or "update" in command:
        return "UPDATE_PROFILE"

    return "UNKNOWN"
