from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class RegistrationPage(BasePage):
    Name = (By.XPATH,"//input[@id='name']")
    Country = (By.XPATH, "//select[@id='country']")
    Account_type = (By.XPATH, "//select[@id='account']")
    Email = (By.XPATH, "//input[@id='email']")
    Password = (By.XPATH, "//input[@id='password']")
    Confirm_password = (By.XPATH, "//input[@id='confirm_password']")
    signup_butn = (By.XPATH, "//button[@type='submit']")
    Success_msg = (By.XPATH, "// span[contains(., 'Registration Successful')]")

    def fill_registration_form(self,name,email,password,confirm_password):
        self.type_text(self.Name,name)
        self.type_text(self.Email,email)
        self.type_text(self.Password,password)
        self.type_text(self.Confirm_password,confirm_password)


    def select_country(self, country_name):
        from selenium.webdriver.support.ui import Select
        dropdown = Select(self.find(self.Country))
        dropdown.select_by_visible_text(country_name)

    def select_account_type(self, account_type):
        from selenium.webdriver.support.ui import Select
        dropdown = Select(self.find(self.Account_type))
        dropdown.select_by_visible_text(account_type)

    def submit(self):
        self.click(self.signup_butn)

    def get_success_msg(self):
        return self.get_element_text(self.Success_msg)
