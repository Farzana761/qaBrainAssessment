from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class FromPage(BasePage):
    Name = (By.XPATH,"//input[@id='name']")
    Email = (By.XPATH, "//input[@id='email']")
    Contact = (By.XPATH,"//input[@id='contact']")
    Date = (By.XPATH,"//input[@id='date']")
    Upload_file = (By.XPATH,"//input[@id='file']")
    Color = (By.XPATH, "//label[@class='form-check bg-[#F9FAFB] p-3 flex items-center cursor-pointer gap-2']")
    Food = (By.XPATH, "//label[@for='Pizza']")
    Country = (By.XPATH, "//select[@id='country']")
    submit_butn = (By.XPATH, "//button[@type='submit']")
    Success_msg = (By.XPATH, "// span[contains(., 'Form submit successfully.')]")



    def fill_form(self,name,email,contact,date,file_path):
        self.type_text(self.Name,name)
        self.type_text(self.Email,email)
        self.type_text(self.Contact,contact)
        self.type_text(self.Date,date)
        self.find(self.Upload_file).send_keys(file_path)

    def select_color(self):
        self.click(self.Color)
    def select_food(self):
        self.click(self.Food)

    def select_country(self, country_name):
        from selenium.webdriver.support.ui import Select
        dropdown = Select(self.find(self.Country))
        dropdown.select_by_visible_text(country_name)

    def submit(self):
        self.click(self.submit_butn)
    def get_success_msg(self):
        return self.get_element_text(self.Success_msg)
    #def get_error_message(self):
      #  return self.get_element_text(self.Error_msg)



