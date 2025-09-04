import time
from pages.ecommerce_page import EcommerceCheckoutPage

def test_full_checkout_flow_direct_cart(setup):
    driver = setup
    page = EcommerceCheckoutPage(driver)
    page.open("https://practice.qabrains.com/ecommerce/login")
    time.sleep(15)

    # Step 1: Login
    page.login("student@qabrains.com", "Password123")
    time.sleep(12)

    # Step 2: Add product to cart
    page.open("https://practice.qabrains.com/ecommerce/products")
    time.sleep(12)
    page.add_product_to_cart()
    time.sleep(12)

    # Step 3: Go directly to cart page
    page.go_to_cart_directly()
    time.sleep(2)
    page.proceed_to_checkout()
    time.sleep(2)

    # Step 4: Fill checkout info
    page.fill_checkout_info("Lubna", "Aktar", "1207")
    time.sleep(2)

    # Step 5: Verify confirmation
    #assert "THANK YOU FOR YOUR ORDER" in page.get_confirmation_message()
    page.click_continue_shopping()
    time.sleep(2)
