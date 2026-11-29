import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from otp_reader import get_otp
from selenium.webdriver.common.keys import Keys
import os

# Test data: new values on every run
GMAIL_USER = os.environ["GMAIL_ADDRESS"].split("@")[0]   # the part before @gmail.com
stamp = str(int(time.time()))
EMAIL = f"{GMAIL_USER}+{stamp}@gmail.com"
PHONE = "98" + stamp[-8:]
PASSWORD = "Test@12345"

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 20)

def click(by, value):
    wait.until(EC.element_to_be_clickable((by, value))).click()

def type_into(css, text):
    wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, css))).send_keys(text)

def type_by_label(label, text):
    xpath = f"//label[normalize-space()='{label}']/..//input"
    wait.until(EC.visibility_of_element_located((By.XPATH, xpath))).send_keys(text)
try:
    # Page 1: accept the terms
    driver.get("https://authorized-partner.vercel.app/register")
    click(By.CSS_SELECTOR, "[role='checkbox'], input[type='checkbox']")
    click(By.XPATH, "//button[normalize-space()='Continue']")

    # Page 2: personal details
    type_into("input[name='firstName']", "Test")
    type_into("input[placeholder='Enter Your Last Name']", "User")
    type_into("input[placeholder='Enter Your Email Address']", EMAIL)
    type_into("input[placeholder='00-00000000']", PHONE)

    wait.until(lambda d: len(d.find_elements(By.CSS_SELECTOR, "input[type='password']")) == 2)
    for box in driver.find_elements(By.CSS_SELECTOR, "input[type='password']"):
        box.send_keys(PASSWORD)

    click(By.XPATH, "//button[normalize-space()='Next']")

    # OTP page
    otp_box = wait.until(EC.presence_of_element_located(
        (By.CSS_SELECTOR, "input[data-input-otp='true']")))
    otp_box.send_keys(get_otp(EMAIL))
    click(By.XPATH, "//button[contains(., 'Verify Code')]")

    # Confirm we left the OTP page
    wait.until(EC.invisibility_of_element_located(
        (By.CSS_SELECTOR, "input[data-input-otp='true']")))
    time.sleep(3)
    driver.save_screenshot("otp_done.png")
    print("OTP passed. Email used:", EMAIL)

    # Agency Details
    type_into("input[name='agency_name']", f"Test Agency {stamp}")
    type_by_label("Role in Agency", "Manager")
    type_by_label("Email Address", f"agency{stamp}@example.com")
    type_by_label("Website", f"agency{stamp}.example.com")
    type_by_label("Address", "Kathmandu")

    # Region of Operation dropdown
    click(By.XPATH, "//label[normalize-space()='Region of Operation']/..//button[@role='combobox']")
    type_into("div[role='dialog'] input", "Nepal")
    click(By.XPATH, "//div[@role='dialog']//*[normalize-space(text())='Nepal']")
    driver.switch_to.active_element.send_keys(Keys.ESCAPE)

    click(By.XPATH, "//button[normalize-space()='Next']")
    wait.until(EC.invisibility_of_element_located(
        (By.XPATH, "//h3[contains(., 'your Agency')]")))
    time.sleep(3)
    driver.save_screenshot("step3_done.png")
    print("Agency Details passed")

     # Professional Experience
    click(By.XPATH, "//label[normalize-space()='Years of Experience']/..//button[@role='combobox']")
    click(By.XPATH, "//*[@role='option'][normalize-space()='3 years']")

    type_into("input[name='number_of_students_recruited_annually']", "50")
    type_into("input[name='focus_area']", "Undergraduate admissions to Canada")
    type_by_label("Success Metrics", "90")

    for service in ["Career Counseling", "Admission Applications"]:
        click(By.XPATH, f"//label[normalize-space()='{service}']")

    click(By.XPATH, "//button[normalize-space()='Next']")
    wait.until(EC.invisibility_of_element_located(
        (By.XPATH, "//h3[contains(., 'Experience and Performance')]")))
    time.sleep(3)
    driver.save_screenshot("step4_done.png")
    print("Professional Experience passed")

        # Verification and Preferences
    type_by_label("Business Registration Number", f"REG{stamp}")

    click(By.XPATH, "//label[normalize-space()='Preferred Countries']/..//button[@role='combobox']")
    type_into("div[role='dialog'] input", "Australia")
    click(By.XPATH, "//div[@role='dialog']//*[normalize-space(text())='Australia']")
    driver.switch_to.active_element.send_keys(Keys.ESCAPE)

    click(By.XPATH, "//label[normalize-space()='Universities']")

    # Upload one dummy document
    document = os.path.abspath("company_registration.png")
    driver.save_screenshot(document)
    file_input = wait.until(EC.presence_of_element_located(
        (By.CSS_SELECTOR, "input[type='file']")))
    file_input.send_keys(document)
    print("File sent to upload box")
    time.sleep(8)  # give the upload time to finish
    driver.save_screenshot("step4_filled.png")

    click(By.XPATH, "//button[normalize-space()='Submit']")
    wait.until(EC.invisibility_of_element_located(
        (By.XPATH, "//button[normalize-space()='Submit']")))
    time.sleep(5)
    driver.save_screenshot("signup_complete.png")
    print("Signup submitted. Final URL:", driver.current_url)

except Exception as exc:
    print("Test failed:", exc)
    driver.save_screenshot("failure.png")
finally:
    driver.quit()