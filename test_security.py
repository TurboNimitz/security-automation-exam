from main import (
    USERS_FILE,
    check_data,
    find_inactive_users,
    find_users_without_mfa,
    get_severity,
    load_users,
)

# Simulated users for the tests
admin = {"username": "vader", "role": "admin",
         "mfa_enabled": False, "days_since_login": 89}
user = {"username": "leia", "role": "user",
        "mfa_enabled": True, "days_since_login": 90}
old_user = {"username": "yoda", "role": "user",
            "mfa_enabled": True, "days_since_login": 91}
bad_role = {"username": "jarjar", "role": "Admin",
            "mfa_enabled": False, "days_since_login": 1}
bad_days = {"username": "maul", "role": "user",
            "mfa_enabled": True, "days_since_login": -5}
no_name = {"role": "user", "mfa_enabled": True, "days_since_login": 1}


def is_stopped(users):
    """Return True if check_data stops the users."""
    try:
        check_data(users)
    except AssertionError:
        return True
    return False


# Test 1: Normal case, the original file gives three findings
users = load_users(USERS_FILE)
assert len(find_users_without_mfa(users)) == 2
assert len(find_inactive_users(users, 90)) == 1

# Test 2: A user without MFA is a finding
assert find_users_without_mfa([admin]) == [admin]

# Test 3: A user with MFA is not a finding
assert find_users_without_mfa([user]) == []

# Test 4: Boundary, 89 days is OK but 90 and 91 are findings
assert find_inactive_users([admin], 90) == []
assert find_inactive_users([user], 90) == [user]
assert find_inactive_users([old_user], 90) == [old_user]

# Test 5: Admins are CRITICAL and other users are WARNING
assert get_severity(admin) == "CRITICAL"
assert get_severity(user) == "WARNING"

# Test 6: An invalid role is stopped
assert is_stopped([bad_role]) is True

# Test 7: Negative days are stopped
assert is_stopped([bad_days]) is True

# Test 8: A missing username is stopped
assert is_stopped([no_name]) is True

# Test 9: An empty list is stopped
assert is_stopped([]) is True

print("All tests passed")
