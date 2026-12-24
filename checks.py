def check_admin_mfa(users):
    """Return usernames of enabled admins without MFA."""
    findings = []
    for user in users:
        if not user["enabled"]:
            continue  # Disabled accounts cannot log in
        if user["role"] == "admin" and not user["mfa_enabled"]:
            findings.append(user["username"])
    return findings


def check_inactive_accounts(users, days_limit):
    """Return usernames of enabled accounts not used for days_limit days."""
    findings = []
    for user in users:
        if not user["enabled"]:
            continue  # Disabled accounts cannot log in
        if user["days_since_login"] >= days_limit:
            findings.append(user["username"])
    return findings