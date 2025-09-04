from pages.login_page import LoginPage
import time


def test_invalid_login(setup):
    driver = setup
    page = LoginPage(driver)
    page.open("https://practice.qabrains.com/")

    page.enter_email("testers@qabrains.com")
    page.enter_password("Password123456")  # wrong password
    page.click_login()

    assert page.is_error_displayed()


def test_valid_login(setup):
    driver = setup
    page = LoginPage(driver)
    page.open("https://practice.qabrains.com/")

    page.enter_email("qa_testers@qabrains.com")
    page.enter_password("Password123")
    page.click_login()

    assert page.is_success_displayed()

    page.leave_feedback("hi this is feedback from my side")
    time.sleep(15)



