# Signup Automation

## What I did
I automated the agent signup on https://authorized-partner.vercel.app/ using Python and Selenium, including reading the email OTP from Gmail. The run ended at /admin/profile.

## Environment
Python [4.54.0], Selenium [4.54.0], Google Chrome [158.0.8127.38].
Driver handled by Selenium Manager.

## Prerequisites
A Gmail account with 2-Step Verification and an app password.

## How to run (Windows PowerShell)
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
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