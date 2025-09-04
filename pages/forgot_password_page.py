from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ForgotPasswordPage(BasePage):

    Email = (By.XPATH, "//input[@id='email']")
    reset_butn = (By.XPATH, "//button[@type='submit']")
    Success_msg = (By.XPATH, "// span[contains(., 'Password is reset successfully.')]")

    def fill_forgotpassword_form(self, email):
        self.type_text(self.Email,email)
    def submit(self):
        self.click(self.reset_butn)

    def get_success_msg(self):
        return self.get_element_text(self.Success_msg)
