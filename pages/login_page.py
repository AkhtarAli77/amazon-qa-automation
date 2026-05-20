from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.username_input = (By.ID, "username")
        self.password_input = (By.ID, "password")
        self.login_button = (By.CSS_SELECTOR, "button[type='submit']")
        self.flash_message = (By.ID, "flash")
    
    def enter_username(self, username):
        # Wait for element to be present
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.username_input)
        )
        element = self.driver.find_element(*self.username_input)
        element.clear()
        element.send_keys(username)
    
    def enter_password(self, password):
        element = self.driver.find_element(*self.password_input)
        element.clear()
        element.send_keys(password)
    
    def click_login(self):
        self.driver.find_element(*self.login_button).click()
    
    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
    
    def get_flash_message(self):
        WebDriverWait(self.driver, 5).until(
            EC.presence_of_element_located(self.flash_message)
        )
        return self.driver.find_element(*self.flash_message).text