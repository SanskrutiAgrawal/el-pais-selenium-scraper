import time
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class HomePage(BasePage):
    """El Pais home page."""
    
    # Locators
    COOKIE_BTN = (By.ID, "didomi-notice-agree-button")
    OPINION_LINK_DESKTOP = (By.XPATH, "//header//a[contains(@href, '/opinion/')]")
    MOBILE_MENU_BTN = (By.ID, "btn_open_hamburger")
    OPINION_LINK_MOBILE = (By.CSS_SELECTOR, "#hamburger_container > nav > div:nth-child(1) > ul > li:nth-child(2) > a")
    
    def __init__(self, driver, url="https://elpais.com"):
        super().__init__(driver)
        self.url = url
    
    def load(self):
        """Load home page."""
        self.navigate(self.url)
        # Use retry mechanism to handle page redirects and target loss
        self.find_with_retry((By.TAG_NAME, "body"))
        self.accept_cookies()
    
    def accept_cookies(self, timeout=5):
        """Accept cookies if present."""
        try:
            self.click(self.COOKIE_BTN, timeout)
            print("Cookie consent accepted")
        except:
            pass
    
    def go_to_opinion(self, is_mobile=False):
        """Navigate to Opinion section."""
        if is_mobile:
            time.sleep(3)
            print("Mode: MOBILE")
            self.click(self.MOBILE_MENU_BTN)
            print("Clicked Mobile Menu")
            self.click(self.OPINION_LINK_MOBILE)
            print("Navigated to Opinion via Mobile")
        else:
            print("Mode: DESKTOP")
            self.click(self.OPINION_LINK_DESKTOP)
            print("Navigated to Opinion via Desktop")
        
        time.sleep(1)
        self.accept_cookies(timeout=3)