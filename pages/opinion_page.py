from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class OpinionPage(BasePage):
    """Opinion section page."""
    
    ARTICLE_LINKS = (By.CSS_SELECTOR, "article h2 a")
    
    def wait_for_articles(self):
        """Wait for articles to load."""
        self.find_all(self.ARTICLE_LINKS)
        print("Opinion articles loaded")
    
    def get_article_links(self, count=5):
        """Get unique article URLs."""
        elements = self.driver.find_elements(*self.ARTICLE_LINKS)
        links = []
        
        for elem in elements:
            href = elem.get_attribute("href")
            if href and href not in links:
                links.append(href)
            if len(links) >= count:
                break
        
        print(f"Found {len(links)} article links")
        return links