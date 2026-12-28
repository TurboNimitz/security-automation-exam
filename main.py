import json

USERS_FILE = "data/users.json"


def load_users(file_path):
    """Read user accounts from a JSON file and return them."""
    with open(file_path, encoding="utf-8") as file:
        return json.load(file)


def check_data(user):
    """Stop the program if role or MFA has an invalid value."""
    assert user.get("role") in ["admin", "user"], f"Invalid role: {user}"
    assert type(user.get("mfa_enabled")) is bool, f"Invalid MFA: {user}"


def find_admins_without_mfa(users):
    """Return usernames of admins without MFA."""
    findings = []
    for user in users:
        check_data(user)
        if user["role"] == "admin" and not user["mfa_enabled"]:
            findings.append(user["username"])
    return findings


users = load_users(USERS_FILE)
findings = find_admins_without_mfa(users)

print("ADMIN MFA AUDIT")
for username in findings:
    print(f"WARNING: {username} has no MFA")
print(f"Total findings: {len(findings)}")
