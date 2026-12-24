def print_findings(title, findings):
    """Print one check and the accounts that broke its rule."""
    print(title)
    if not findings:
        print("  No findings")
    for username in findings:
        print(f"  WARNING: {username}")


def print_report(users, no_mfa, inactive, days_limit):
    """Print the result of all checks and a summary."""
    print("USER ACCOUNT SECURITY AUDIT")
    print("-" * 40)
    print_findings("Check 1: Admins without MFA", no_mfa)
    print_findings(f"Check 2: Inactive {days_limit} days or more", inactive)
    print("-" * 40)
    print(f"Accounts read: {len(users)}")
    print(f"Total findings: {len(no_mfa) + len(inactive)}")