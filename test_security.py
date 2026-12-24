from checks import check_admin_mfa, check_inactive_accounts
from data_loader import load_users


def make_user(role, enabled, mfa, days):
    """Build one simulated account for a test."""
    return {
        "username": "test",
        "role": role,
        "enabled": enabled,
        "mfa_enabled": mfa,
        "days_since_login": days,
    }


def test_original_data():
    users = load_users("data/users.json")
    assert check_admin_mfa(users) == ["admin01"]
    assert check_inactive_accounts(users, 90) == ["erik"]


def test_admin_without_mfa_is_finding():
    assert check_admin_mfa([make_user("admin", True, False, 1)]) == ["test"]


def test_admin_with_mfa_is_ok():
    assert check_admin_mfa([make_user("admin", True, True, 1)]) == []


def test_inactive_boundary():
    day_89 = make_user("user", True, True, 89)
    day_90 = make_user("user", True, True, 90)
    day_91 = make_user("user", True, True, 91)
    assert check_inactive_accounts([day_89], 90) == []
    assert check_inactive_accounts([day_90], 90) == ["test"]
    assert check_inactive_accounts([day_91], 90) == ["test"]


def test_disabled_account_is_skipped():
    users = [make_user("admin", False, False, 200)]
    assert check_admin_mfa(users) == []
    assert check_inactive_accounts(users, 90) == []


test_original_data()
test_admin_without_mfa_is_finding()
test_admin_with_mfa_is_ok()
test_inactive_boundary()
test_disabled_account_is_skipped()
print("All tests passed")