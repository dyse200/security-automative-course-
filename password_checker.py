"""Local educational password policy checker; never stores passwords."""
from getpass import getpass
from datetime import datetime


def assess(password):
    """Return a policy rating and missing requirements."""
    checks = {
        'Use at least 12 characters.': len(password) >= 12,
        'Add an uppercase letter.': any(c.isupper() for c in password),
        'Add a lowercase letter.': any(c.islower() for c in password),
        'Add a number.': any(c.isdigit() for c in password),
        'Add a special character.': any(
            not c.isalnum() and not c.isspace() for c in password
        ),
    }
    missing = [tip for tip, passed in checks.items() if not passed]
    score = len(checks) - len(missing)
    if score == 5:
        rating = 'Strong'
    elif score >= 3 and len(password) >= 8:
        rating = 'Moderate'
    else:
        rating = 'Weak'
    return rating, missing


def main():
    """Prompt privately and display only the assessment."""
    print('Password Strength Checker')
    print(datetime.now().astimezone().isoformat(timespec='seconds'))
    try:
        password = getpass('Enter a fictional test password: ')
        rating, missing = assess(password)
        print('Policy rating:', rating)
        for tip in missing:
            print('-', tip)
        print('Use unique passwords; this rating is not a security guarantee.')
    except (KeyboardInterrupt, EOFError):
        print('\nInput cancelled.')


if __name__ == '__main__':
    main()
