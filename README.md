# Signup Automation

## What I did
I automated the agent signup on https://authorized-partner.vercel.app/ using Python and Selenium, including reading the email OTP from Gmail. The run ended at /admin/profile.

## Environment
Python [4.54.0], Selenium [4.54.0], Google Chrome [158.0.8127.38].
Driver handled by Selenium Manager.

## Prerequisites
Install these first:
1. **Python 3** from https://www.python.org/downloads/ (tick "Add Python to PATH")
2. **Google Chrome**
3. **Git** from https://git-scm.com/downloads

You also need a **Gmail account** for receiving the OTP:
1. Turn on 2-Step Verification in your Google Account.
2. Create an app password at https://myaccount.google.com/apppasswords

## How to run (Windows PowerShell)

1. Download the project:
```
git clone YOUR_REPO_URL
cd YOUR_REPO_FOLDER
```

2. Create and activate a virtual environment:
```
python -m venv venv
venv\Scripts\activate
```

3. Install Selenium and other dependencies:
```
```
Or install Selenium directly:
```
pip install selenium==4.54.0
```
The other libraries used for reading the OTP come with Python. ChromeDriver is handled by Selenium Manager.

4. Set your Gmail details (needed in each new terminal):
```
$env:GMAIL_ADDRESS="your@gmail.com"
$env:GMAIL_APP_PASSWORD="your app password"
```

5. Run the script:
```
python signup_automation_script.py
```

If activation is blocked in PowerShell, use Command Prompt instead. There, set the values with `set GMAIL_ADDRESS=your@gmail.com` and `set GMAIL_APP_PASSWORD=yourapppassword`, without quotes.

## How to run (Windows PowerShell)
```
python -m venv venv
venv\Scripts\activate
$env:GMAIL_ADDRESS="your@gmail.com"
$env:GMAIL_APP_PASSWORD="your app password"
python signup_automation_script.py
```
The two `$env:` values must be set again in each new terminal.

## Automated test cases

| ID | Section | Test case | Expected result | Status |
|---|---|---|---|---|
| AT01 | Terms and Conditions | Accept terms and continue | Account setup page opens | Pass |
| AT02 | Set up your Account | Submit valid personal details | OTP is emailed | Pass |
| AT03 | Set up your Account | Verify with correct OTP | Agency Details opens | Pass |
| AT04 | Agency Details | Submit valid agency details | Professional Experience opens | Pass |
| AT05 | Professional Experience | Submit valid experience details | Verification and Preferences opens | Pass |
| AT06 | Verification and Preferences | Submit details with one document | Profile page opens | Pass |

**Summary:** 6 test cases, 6 passed. All are positive (valid input) tests. Full details are in `test_report.pdf`.

## Test data
A unique email, phone and registration number are generated on each run.
Password: Test@12345 (test only). A screenshot is used as the dummy document.