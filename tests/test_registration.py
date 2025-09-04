import pytest
from pages.registration_page import RegistrationPage
from selenium.webdriver.common.by import By

import time


def test_valid_registration(setup):
    driver = setup
    page = RegistrationPage(driver)
    page.open("https://practice.qabrains.com/registration")
    time.sleep(10)


    page.fill_registration_form(
        name = "Lubna",
        email= "test@gmail.com",
        password= "1qazZAQ!",
        confirm_password = "1qazZAQ!",


    )
    page.select_country("Andorra")
    page.select_account_type("Engineer")
    time.sleep(30)

    page.submit()
    time.sleep(15)
    assert "Registration Successful" in page.get_success_msg()
    time.sleep(10)

def test_registration_form_fields_accessibility(setup):
    driver = setup
    page = RegistrationPage(driver)
    driver.get("https://practice.qabrains.com/registration")
    time.sleep(1)

    # Check if all fields are displayed and enabled
    assert page.find(page.Name).is_displayed()
    time.sleep(2)
    assert page.find(page.Country).is_displayed()
    time.sleep(2)
    assert page.find(page.Account_type).is_displayed()
    time.sleep(2)
    assert page.find(page.Email).is_displayed()
    time.sleep(2)
    assert page.find(page.Password).is_displayed()
    time.sleep(2)
    assert page.find(page.Confirm_password).is_displayed()
    time.sleep(2)

    # Check labels
    name_label = driver.find_element(By.XPATH, "//label[@for='name']")
    assert name_label.text.strip().lower() == "name*"
    time.sleep(2)