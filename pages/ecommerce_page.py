from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from pages.base_page import BasePage

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class EcommerceCheckoutPage(BasePage):
    # Login Page
    email_field = (By.XPATH, "//input[@id= 'email']")
    password_field = (By.ID, "//input[@id= 'password']")
    login_button = (By.XPATH, "//button[@type= 'submit']")

    # Product List Page
    add_to_cart_button = (By.XPATH, "//button[@type='button']")
    cart_icon = (By.CLASS_NAME, "cart-icon")  # Update if needed

    # Cart Page
    checkout_button = (By.XPATH, "//*[@id='cart']/div[2]/button[2]")

    # Checkout Info Page
    first_name = (By.XPATH, "//input[@placeholder='Ex. John']")
    last_name = (By.XPATH, "//input[@placeholder='Ex. Doe']")
    zip_code = (By.XPATH, "//input[@value='1207']")
    continue_button = (By.XPATH, "//*[@id='checkout-info']/div[2]/button[2]/span")
    finish_button = (By.XPATH, "//*[@id='checkout-overview']/div[3]/button[2]/span")

    # Confirmation Page
    #thank_you_message = (By.XPATH, "//h2[contains(text(), 'THANK YOU FOR YOUR ORDER')]")
    continue_shopping_button = (By.XPATH, "//*[@id='checkout-complete']/button/span")

    # Actions

    def login(self, email, password):
        self.type_text(self.email_field, email)
        self.type_text(self.password_field, password)
        self.click(self.login_button)

    def add_product_to_cart(self):
        self.click(self.add_to_cart_button)

    def go_to_cart_directly(self):
        self.driver.get("https://practice.qabrains.com/ecommerce/cart")



    def proceed_to_checkout(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.checkout_button)
        ).click()

    def fill_checkout_info(self, first, last, zip_code):
        self.type_text(self.first_name, first)
        self.type_text(self.last_name, last)
        self.type_text(self.zip_code, zip_code)
        self.click(self.continue_button)

    #def get_confirmation_message(self):
      # return self.get_element_text(self.thank_you_message)

    def click_continue_shopping(self):
        self.click(self.continue_shopping_button)
