import pytest
from pages.form_page import FromPage
from selenium.webdriver.common.by import By

import time


def test_valid_from_submission(setup):
    driver = setup
    page = FromPage(driver)
    page.open("https://practice.qabrains.com/form-submission")
    time.sleep(10)


    page.fill_form(
        name = "Lubna",
        email= "test@gmail.com",
        contact= "01319538769",
        date = "12/25/2025",
        file_path = "C:/Users/Lubna/Desktop/test login updated.txt"

    )
    page.select_color()
    page.select_food()
    page.select_country("Andorra")
    time.sleep(30)

    page.submit()
    time.sleep(15)
    assert "Form submit successfully." in page.get_success_msg()
    time.sleep(10)

def test_form_fields_accessibility(setup):
        driver = setup
        page = FromPage(driver)
        driver.get("https://practice.qabrains.com/form-submission")
        time.sleep(1)

        # Check if all fields are displayed and enabled
        assert page.find(page.Name).is_displayed()
        time.sleep(2)
        assert page.find(page.Email).is_displayed()
        time.sleep(2)
        assert page.find(page.Contact).is_displayed()
        time.sleep(2)
        assert page.find(page.Date).is_displayed()
        time.sleep(2)
        assert page.find(page.Upload_file).is_displayed()
        time.sleep(2)
        assert page.find(page.Country).is_displayed()
        time.sleep(2)

        # Check labels
        name_label = driver.find_element(By.XPATH, "//label[@for='name']")
        assert name_label.text.strip().lower() == "name*"
        time.sleep(2)

def test_form_submission_with_empty_fields(setup):
    driver = setup
    page = FromPage(driver)
    driver.get("https://practice.qabrains.com/form-submission")
    time.sleep(2)

    # Submit without filling anything
    page.submit()
    time.sleep(2)

    # Assert error messages under each field
    name_error = driver.find_element(By.XPATH, "//p[contains(text(), 'Name is a required field')]")
    email_error = driver.find_element(By.XPATH, "//p[contains(text(), 'Email is a required field')]")
    contact_error = driver.find_element(By.XPATH, "//p[normalize-space()='Contact is a required field']")
    #date_error = driver.find_element(By.XPATH, "//p[contains(text(), 'Date is a required field')]")
    file_error = driver.find_element(By.XPATH, "//p[contains(text(), 'File is a required field')]")

    assert name_error.is_displayed()
    assert email_error.is_displayed()
    assert contact_error.is_displayed()
    #assert date_error.is_displayed()
    assert file_error.is_displayed()

