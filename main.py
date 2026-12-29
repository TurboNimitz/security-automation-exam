import json
import sys
from datetime import datetime

USERS_FILE = "data/users.json"
LOG_FILE = "audit.log"
INACTIVE_DAYS = 90


def load_users(file_path):
    """Read user accounts from a JSON file and return them."""
    with open(file_path, encoding="utf-8") as file:
        return json.load(file)


def check_data(users):
    """Stop the program if the list or a value is missing or invalid."""
    assert type(users) is list and users, "No data found in JSON file"
    for user in users:
        assert user.get("username"), f"Invalid username: {user}"
        assert user.get("role") in ["admin", "user"], f"Invalid role: {user}"
        assert type(user.get("mfa_enabled")) is bool, f"Invalid MFA: {user}"
        days = user.get("days_since_login")
        assert type(days) is int and days >= 0, f"Invalid days: {user}"


def get_severity(user):
    """Return CRITICAL for admins and WARNING for other users."""
    if user["role"] == "admin":
        return "CRITICAL"
    return "WARNING"


def find_users_without_mfa(users):
    """Return the users without MFA."""
    findings = []
    for user in users:
        if not user["mfa_enabled"]:
            findings.append(user)
    return findings


def find_inactive_users(users, days_limit):
    """Return the users not logged in for days_limit days or more."""
    findings = []
    for user in users:
        if user["days_since_login"] >= days_limit:
            findings.append(user)
    return findings


def write_log(severity, event, username=""):
    """Add one event to the log file as a line of JSON."""
    time = datetime.now().astimezone()
    entry = {
        "timestamp": time.isoformat(timespec="seconds"),
        "severity": severity,
        "event": event,
        "username": username,
    }
    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(json.dumps(entry) + "\n")


def stop_audit(message):
    """Print and log an error, then stop the program."""
    print(f"ERROR: {message}. No checks were run.")
    write_log("ERROR", "audit_failed")
    sys.exit(1)


def main():
    """Run the audit, print the result and write it to the log."""
    try:
        users = load_users(USERS_FILE)
        check_data(users)
    except FileNotFoundError:
        stop_audit(f"{USERS_FILE} not found")
    except ValueError:
        stop_audit(f"{USERS_FILE} is not valid JSON")
    except AssertionError as error:
        stop_audit(error)

    no_mfa = find_users_without_mfa(users)
    inactive = find_inactive_users(users, INACTIVE_DAYS)

    print("USER ACCOUNT AUDIT")
    print(f"Accounts checked: {len(users)}")
    print(f"Checks: MFA enabled, inactive {INACTIVE_DAYS} days or more")
    for user in no_mfa:
        print(f"{get_severity(user)}: {user['username']} has no MFA")
        write_log(get_severity(user), "mfa_missing", user["username"])
    for user in inactive:
        print(f"{get_severity(user)}: {user['username']} is inactive")
        write_log(get_severity(user), "account_inactive", user["username"])
    print(f"Total findings: {len(no_mfa) + len(inactive)}")
    write_log("INFO", "audit_completed")


if __name__ == "__main__":
    main()
