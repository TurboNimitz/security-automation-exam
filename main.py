from checks import check_admin_mfa, check_inactive_accounts
from data_loader import load_users
from report import print_report

USERS_FILE = "data/users.json"
INACTIVE_DAYS_LIMIT = 90


def main():
    users = load_users(USERS_FILE)
    no_mfa = check_admin_mfa(users)
    inactive = check_inactive_accounts(users, INACTIVE_DAYS_LIMIT)
    print_report(users, no_mfa, inactive, INACTIVE_DAYS_LIMIT)


main()