from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from openpyxl import load_workbook
import pytest

wb = load_workbook("data.xlsx")
login_sheet=wb["login"]
login_data=[]
for row in range(2,login_sheet.max_row+1):
    username=login_sheet.cell(row,1).value
    password=login_sheet.cell(row,2).value
    login_data.append([username,password])
user_sheet=wb["user_data"]
user_data=[]
for row in range(2,user_sheet.max_row+1):
    first_name=user_sheet.cell(row,1).value
    last_name=user_sheet.cell(row,2).value
    postal_code=user_sheet.cell(row,3).value
    user_data.append([first_name,last_name,postal_code])
wb.close() 

class saucedemo:
    def __init__(self,driver):
        self.driver =driver
        self.wait=WebDriverWait(driver,10)
    

    def enter_username(self,name):
        self.wait.until(EC.presence_of_element_located((By.ID,"user-name"))).send_keys(name)
    def enter_password(self,pwd):
        self.wait.until(EC.presence_of_element_located((By.ID,"password"))).send_keys(pwd)
    def enter_login_button(self):    
        self.wait.until(EC.element_to_be_clickable((By.ID,"login-button"))).click()
    def add_cart(self,productid):
        self.wait.until(EC.element_to_be_clickable((By.ID,productid))).click() 
    def check_cart_count(self, expected):
        count = self.wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))).text
        assert int(count) == expected, "Cart count mismatch"
        print("Product added to the cart:", count)
    def open_cart(self):
        self.wait.until(EC.element_to_be_clickable((By.ID,"shopping_cart_container"))).click() 
    def continue_shopping(self):
         self.wait.until(EC.element_to_be_clickable((By.ID,"continue-shopping"))).click()    
    def checkout(self):
        self.wait.until(EC.element_to_be_clickable((By.ID,"checkout"))).click()
    def user_data(self,first,last,Zipcode):
        self.wait.until(EC.visibility_of_element_located((By.ID,"first-name"))).send_keys(first)
        self.wait.until(EC.visibility_of_element_located((By.ID,"last-name"))).send_keys(last)
        self.wait.until(EC.visibility_of_element_located((By.ID,"postal-code"))).send_keys(Zipcode)
    def continue_btn(self):    
        self.driver.find_element(By.ID,"continue").click()   
    def finish(self):
        self.driver.find_element(By.ID,"finish").click()
    def back_home(self):
        self.driver.find_element(By.ID,"back-to-products").click() 
    def menu(self):
        self.driver.find_element(By.ID,"react-burger-menu-btn").click()
    def logout(self):   
        self.driver.find_element(By.ID,"logout_sidebar_link").click() 
    def menu(self):
        self.wait.until(EC.element_to_be_clickable((By.ID,"react-burger-menu-btn"))).click()
    def log_out(self):
        self.wait.until(EC.element_to_be_clickable((By.ID,"logout_sidebar_link"))).click()        



@pytest.mark.parametrize(
    "username,password",
    login_data
)
def test_login(username, password):

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()
        driver.get("https://www.saucedemo.com/")

        login = saucedemo(driver)

        login.enter_username(username)
        time.sleep(2)
        login.enter_password(password)
        time.sleep(2)
        login.enter_login_button()

        if "inventory.html" in driver.current_url:

            assert "inventory.html" in driver.current_url
            print(username, "LOGIN SUCCESS")

        else:

            error = driver.find_element(
                By.XPATH,
                '//*[@id="login_button_container"]/div/form/div[3]/h3'
            ).text

            assert error != ""
            print(username, "LOGIN FAILED:", error)

    finally:
        driver.quit()


@pytest.mark.parametrize(
    "first_name,last_name,postal_code",
    user_data
)
def test_customer(first_name, last_name, postal_code):

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()
        driver.get("https://www.saucedemo.com/")

        login = saucedemo(driver)

        # LOGIN
        login.enter_username("standard_user")
        time.sleep(2)
        login.enter_password("secret_sauce")
        time.sleep(2)
        login.enter_login_button()

        assert "inventory.html" in driver.current_url
        print("LOGIN SUCCESS")

        # ADD FIRST PRODUCT
        expected = 0

        login.add_cart("add-to-cart-sauce-labs-backpack")
        expected += 1
        time.sleep(2)
        login.check_cart_count(expected)
        time.sleep(2)


        # ADD SECOND PRODUCT
        login.open_cart()
        time.sleep(2)
        login.continue_shopping()

        login.add_cart("add-to-cart-sauce-labs-bike-light")
        expected += 1
        time.sleep(2)
        login.check_cart_count(expected)

        # CHECKOUT
        login.open_cart()
        time.sleep(2)
        login.checkout()

        # CUSTOMER DETAILS
        login.user_data(first_name,last_name,str(postal_code))
        time.sleep(2)
        login.continue_btn()
        time.sleep(2)

        # FINISH ORDER
        login.finish()
        time.sleep(2)

        message = driver.find_element(
            By.CLASS_NAME, "complete-header"
        ).text

        assert "Thank you for your order!" in message

        print("ORDER SUCCESSFUL")

        # LOGOUT
        login.back_home()
        time.sleep(2)
        login.menu()
        time.sleep(2)
        login.logout()

        print("LOGOUT SUCCESSFUL")

    finally:
        driver.quit()


