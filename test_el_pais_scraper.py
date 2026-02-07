from urllib.parse import urljoin
from translate_api import translate_text
from collections import Counter
import re
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import os
import json

# Import page objects
from pages.home_page import HomePage
from pages.opinion_page import OpinionPage
from pages.article_page import ArticlePage

BASE_URL = "https://elpais.com"


def get_driver():
    """Initialize driver - BrowserStack SDK will inject remote driver if configured."""
    chrome_options = Options()
    
    # Check if running on BrowserStack (SDK sets this environment variable)
    if os.environ.get('BROWSERSTACK_BUILD_NAME'):
        # BrowserStack SDK will automatically inject the remote driver
        driver = webdriver.Chrome(options=chrome_options)
        driver_name = "bs_remote"
    else:
        # Local execution
        driver = webdriver.Chrome(options=chrome_options)
        driver_name = "local"
    
    driver.maximize_window()
    return driver, driver_name


def set_browserstack_session_name(driver, test_name):
    """Set BrowserStack session name."""
    try:
        executor_object = {
            'action': 'setSessionName',
            'arguments': {
                'name': test_name
            }
        }
        browserstack_executor = 'browserstack_executor: {}'.format(json.dumps(executor_object))
        driver.execute_script(browserstack_executor)
    except Exception as e:
        print(f"Could not set BrowserStack session name: {e}")


def mark_browserstack_status(driver, status, reason=""):
    """Mark test status on BrowserStack (passed/failed)."""
    try:
        executor_object = {
            'action': 'setSessionStatus',
            'arguments': {
                'status': status,
                'reason': reason
            }
        }
        browserstack_executor = 'browserstack_executor: {}'.format(json.dumps(executor_object))
        driver.execute_script(browserstack_executor)
    except Exception as e:
        print(f"Could not set BrowserStack status: {e}")


def analyze_repeated_words(titles: list):
    """Analyzes repeated words across all translated titles."""
    print("\nAnalyzing repeated words in translated titles...")
    
    all_text = " ".join(titles).lower()
    words = [w for w in re.split(r'\W+', all_text) if len(w) > 3]
    counts = Counter(words)
    repeated = [(w, c) for w, c in counts.items() if c > 2]

    if repeated:
        print("\nWords appearing more than twice:")
        for w, c in repeated:
            print(f"{w}: {c}")
    else:
        print("No words appear more than twice.")


def detect_mobile(caps):
    """Detect if running on mobile device."""
    platform = str(caps.get("platformName", "")).lower()
    browser = str(caps.get("browserName", "")).lower()
    device = caps.get("deviceName") or caps.get("bstack:options", {}).get("deviceName")
    
    return (
        device is not None or 
        "ios" in platform or 
        "android" in platform or
        (browser == "safari" and "mac" not in platform)
    )


def test_scrape_and_analyze_articles():
    """Test to scrape and analyze El Pais opinion articles."""
    
    # Setup driver (BrowserStack SDK will inject remote driver if configured)
    driver, driver_name = get_driver()
    test_name = "El Pais Opinion Scraper Test"
    
    # Set BrowserStack session name
    set_browserstack_session_name(driver, test_name)
    
    try:
        # Get driver capabilities
        legacy_caps = driver.capabilities
        print(f"DEBUG: Driver Capabilities: {legacy_caps}")
        print(f"DEBUG: Driver Name: {driver_name}")
        
        is_mobile = detect_mobile(legacy_caps)
        print(f"DEBUG: Is Mobile: {is_mobile}")
        
        # Initialize pages
        home = HomePage(driver, BASE_URL)
        opinion = OpinionPage(driver)
        article = ArticlePage(driver)
        
        # Navigate to Opinion section
        home.load()
        
        try:
            home.go_to_opinion(is_mobile=is_mobile)
            opinion.wait_for_articles()
        except Exception as err:
            raise Exception(f"Error navigating to Opinion: {err}")
        
        # Get article links
        links = opinion.get_article_links(count=5)
        assert len(links) == 5, f"Expected 5 articles, found {len(links)}"
        
        # Scrape articles
        articles = []
        img_dir = "images/el_pais_opinion"
        
        for i, url in enumerate(links):
            full_url = urljoin(BASE_URL, url)
            print(f"\nProcessing Article {i + 1}: {full_url}")
            
            article_data = article.scrape(full_url, img_dir, i, driver_name)
            articles.append(article_data)
            
            article.go_back()
        
        # Translate titles
        titles = [a["title"] for a in articles]
        translated = translate_text(titles)
        
        for i, a in enumerate(articles):
            a["translatedTitle"] = translated[i]
        
        # Print summary
        print("\nArticle Summary:")
        for i, a in enumerate(articles):
            print(f"\n#{i + 1}")
            print(f"Original: {a['title']}")
            print(f"Translated: {a['translatedTitle']}")
            print(f"Image: {a['imgPath'] or 'N/A'}")
        
        analyze_repeated_words([a["translatedTitle"] for a in articles])
        
        print("\n✓ Test completed successfully!")
        
        # Mark test as passed on BrowserStack
        mark_browserstack_status(driver, "passed", "All articles scraped and analyzed successfully")
        
    except Exception as e:
        print(f"\n✗ Test failed: {e}")
        
        # Mark test as failed on BrowserStack
        mark_browserstack_status(driver, "failed", str(e))
        raise
    finally:
        driver.quit()


if __name__ == "__main__":
    test_scrape_and_analyze_articles()