import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from pages.login_page import LoginPage

class TestLogin:
    
    def setup_method(self):
        """Runs before each test - fresh browser"""
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service)
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)
        self.driver.get("https://the-internet.herokuapp.com/login")
        self.login_page = LoginPage(self.driver)
    
    def teardown_method(self):
        """Runs after each test - close browser"""
        if self.driver:
            self.driver.quit()
    
    def test_valid_login(self):
        """TC01: Valid username and password"""
        self.login_page.login("tomsmith", "SuperSecretPassword!")
        assert "secure" in self.driver.current_url
        print("✅ Valid login test passed")
    
    def test_invalid_login_wrong_password(self):
        """TC02: Wrong password"""
        self.login_page.login("tomsmith", "wrongpassword")
        message = self.login_page.get_flash_message()
        assert "invalid" in message.lower() or "Your password is invalid" in message
        print("✅ Invalid password test passed")
    
    def test_invalid_login_wrong_username(self):
        """TC03: Wrong username"""
        self.login_page.login("wronguser", "SuperSecretPassword!")
        # Wait a bit for error message
        import time
        time.sleep(1)
        message = self.login_page.get_flash_message()
        assert "invalid" in message.lower() or "username" in message.lower()
        print("✅ Invalid username test passed")
    
    def test_empty_username(self):
        """TC04: Empty username"""
        self.login_page.login("", "SuperSecretPassword!")
        import time
        time.sleep(1)
        message = self.login_page.get_flash_message()
        assert "invalid" in message.lower() or "username" in message.lower()
        print("✅ Empty username test passed")
    
    def test_empty_password(self):
        """TC05: Empty password"""
        self.login_page.login("tomsmith", "")
        import time
        time.sleep(1)
        message = self.login_page.get_flash_message()
        assert "invalid" in message.lower() or "password" in message.lower()
        print("✅ Empty password test passed")