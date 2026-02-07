from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time


class BasePage:
    """Base page with common functionality."""
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
    
    def find(self, locator, timeout=None):
        """Find element with optional timeout."""
        wait = WebDriverWait(self.driver, timeout) if timeout else self.wait
        return wait.until(EC.presence_of_element_located(locator))
    
    def find_with_retry(self, locator, timeout=10, retries=3):
        """Find element with retry mechanism to handle target loss during page redirects.
        
        This method implements the RCA-recommended solution for handling 'Missing target' errors
        that occur when the page redirects and invalidates element targets during searches.
        
        Args:
            locator: Tuple of (By.TYPE, "selector")
            timeout: Timeout in seconds for each attempt
            retries: Number of retry attempts
            
        Returns:
            WebElement if found
            
        Raises:
            Exception if element not found after all retries
        """
        for attempt in range(retries):
            try:
                wait = WebDriverWait(self.driver, timeout)
                element = wait.until(EC.presence_of_element_located(locator))
                return element
            except Exception as e:
                if attempt == retries - 1:
                    # Last attempt failed, raise the exception
                    raise
                else:
                    # Retry after a short delay
                    print(f"Retrying element search (attempt {attempt + 1}/{retries}): {e}")
                    time.sleep(1)
    
    def find_all(self, locator):
        """Find all elements."""
        return self.wait.until(EC.presence_of_all_elements_located(locator))
    
    def click(self, locator, timeout=None):
        """Click element."""
        wait = WebDriverWait(self.driver, timeout) if timeout else self.wait
        element = wait.until(EC.element_to_be_clickable(locator))
        element.click()
    
    def get_text(self, locator):
        """Get element text."""
        return self.find(locator).text
    
    def navigate(self, url):
        """Navigate to URL with timeout handling."""
        self.driver.set_page_load_timeout(30)
        try:
            self.driver.get(url)
        except Exception as e:
            print(f"Page load timeout, continuing: {e}")
    
    def go_back(self):
        """Navigate back with timeout handling."""
        self.driver.set_page_load_timeout(30)
        try:
            self.driver.back()
        except TimeoutException as e:
            print(f"Back navigation timeout, continuing: {e}")
        except Exception as e:
            print(f"Back navigation error, continuing: {e}")