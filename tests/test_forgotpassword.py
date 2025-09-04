import pytest
from pages.forgot_password_page import ForgotPasswordPage
from selenium.webdriver.common.by import By

import time


def test_reset_password(setup):
    driver = setup
    page = ForgotPasswordPage(driver)
    page.open("https://practice.qabrains.com/forgot-password")
    time.sleep(10)


    page.fill_forgotpassword_form(

        email= "test@gmail.com"

    )

    time.sleep(10)

    page.submit()
    time.sleep(15)
    assert "Password is reset successfully." in page.get_success_msg()
    time.sleep(10)


def test_reset_form_fields_accessibility(setup):
    driver = setup
    page = ForgotPasswordPage(driver)
    driver.get("https://practice.qabrains.com/forgot-password")
    time.sleep(1)

    # Check if all fields are displayed and enabled

    assert page.find(page.Email).is_displayed()
    time.sleep(2)

    # Check labels
    name_label = driver.find_element(By.XPATH, "//label[@for='email']")
    assert name_label.text.strip().lower() == "name*"
    time.sleep(2)