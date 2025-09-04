from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class LoginPage(BasePage):
    Email = (By.XPATH, "//input[@id='email']")
    Password = (By.XPATH, "//input[@id='password']")
    Login_btn = (By.XPATH, "//button[text()='Login']")

    Feedback = (By.XPATH, "//textarea[@placeholder='Write Comment...']")
    Feedback_btn = (By.XPATH, "//button[normalize-space()='Submit']")

    Error_msg = (By.XPATH, "//span[contains(.,'Your email and password both are invalid!')]")
    Success_msg = (By.XPATH, "//span[contains(.,'Login Successful')]")

    def enter_email(self, email):
        self.type_text(self.Email, email)

    def enter_password(self, password):
        self.type_text(self.Password, password)

    def click_login(self):
        self.click(self.Login_btn)

    def leave_feedback(self, text):
        self.type_text(self.Feedback, text)
        self.click(self.Feedback_btn)

    def is_error_displayed(self):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.Error_msg)
        ).is_displayed()

    def is_success_displayed(self):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.Success_msg)
        ).is_displayed()


