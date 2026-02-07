from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from helper_functions import download_image


class ArticlePage(BasePage):
    """Individual article page."""
    
    # Locators
    COOKIE_BTN = (By.ID, "didomi-notice-agree-button")
    TITLE = (By.TAG_NAME, "h1")
    PARAGRAPHS = (By.CSS_SELECTOR, "article p")
    COVER_IMAGE = (By.CSS_SELECTOR, "img._re.a_m-h")
    
    def load(self, url):
        """Load article page."""
        self.navigate(url)
        self.accept_cookies()
        self.find(self.TITLE)
    
    def accept_cookies(self, timeout=5):
        """Accept cookies if present."""
        try:
            self.click(self.COOKIE_BTN, timeout)
        except:
            pass
    
    def get_title(self):
        """Get article title."""
        try:
            title = self.get_text(self.TITLE)
            print(f"Title: {title}")
            return title
        except:
            print("No title found")
            return "N/A"
    
    def get_content(self, max_paras=5):
        """Get article content."""
        try:
            paras = self.driver.find_elements(*self.PARAGRAPHS)
            if not paras:
                WebDriverWait(self.driver, 8).until(
                    EC.presence_of_all_elements_located(self.PARAGRAPHS)
                )
                paras = self.driver.find_elements(*self.PARAGRAPHS)
            
            content = " ".join([p.text for p in paras[:max_paras]])
            print(f"Content: {content[:150]}...")
            return content
        except:
            print("No content found")
            return ""
    
    def get_image(self, img_dir, index, driver_name):
        """Download cover image."""
        try:
            img = self.find(self.COVER_IMAGE)
            img_src = img.get_attribute("src")
            return download_image(img_src, img_dir, index, driver_name)
        except Exception as e:
            print(f"Error downloading image: {e}")
            return "N/A"
    
    def scrape(self, url, img_dir, index, driver_name):
        """Scrape complete article."""
        self.load(url)
        
        return {
            "title": self.get_title(),
            "content": self.get_content(),
            "imgPath": self.get_image(img_dir, index, driver_name),
            "url": url
        }