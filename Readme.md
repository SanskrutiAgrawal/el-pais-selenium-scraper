# El País Opinion Scraper

An automated web scraping and testing solution that extracts opinion articles from El País newspaper, translates them, and analyzes their content. The project uses Selenium for web automation and supports both local and cloud-based testing on BrowserStack.

## Features

- **Web Scraping**: Extracts opinion articles from El País website
- **Multi-Language Support**: Translates Spanish article titles to English using RapidAPI
- **Text Analysis**: Analyzes repeated words across article titles
- **Image Downloading**: Captures and saves article cover images
- **Cross-Browser Testing**: Run tests on multiple browsers and devices (Chrome, Edge, Safari, iOS)
- **BrowserStack Integration**: Automated testing across different OS and browser combinations
- **Mobile Support**: Automatically adapts to mobile and desktop layouts

## Prerequisites

Before running the project, ensure you have:

- **Python 3.x**: Download from [python.org](https://www.python.org/)
- **pip**: Python's package manager (included with Python 3.x)
- **BrowserStack account** (optional, for cloud testing): Get credentials from [BrowserStack](https://www.browserstack.com/)

## Installation

1. **Clone the repository:**

    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2. **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

    This installs:
    - `selenium` - Web automation framework
    - `requests` - HTTP library for API calls and image downloads
    - `browserstack-sdk` - BrowserStack integration

## Configuration

### BrowserStack Setup (Optional)

The project includes a pre-configured `browserstack.yml` file with multiple platform/browser combinations:
- Windows 10 (Chrome 120)
- Windows 11 (Edge latest)
- macOS Monterey (Safari 15.6)
- iOS devices (iPhone 12, iPhone 13)

No additional setup is required to use the existing configuration.

## Running the Tests

### Local Execution

Run the scraper locally using your installed Chrome browser:

```bash
python test_el_pais_scraper.py
```

This will:
1. Navigate to El País home page
2. Access the Opinion section
3. Scrape 5 opinion articles
4. Download article cover images
5. Translate titles from Spanish to English
6. Analyze word frequency in translated titles
7. Save results to the output directories

### Cloud Execution (BrowserStack)

Run the scraper across multiple browsers and devices on BrowserStack:

```bash
browserstack-sdk python test_el_pais_scraper.py
```

This command:
- Uses configurations from `browserstack.yml`
- Automatically runs on all defined platforms
- Reports test results to your BrowserStack dashboard
- Captures session videos and logs

## Project Structure

```
├── test_el_pais_scraper.py       # Main test script
├── translate_api.py              # Translation service using RapidAPI
├── helper_functions.py           # Utility functions (image download, etc.)
├── browserstack.yml              # BrowserStack configuration
├── requirements.txt              # Python dependencies
├── pages/                        # Selenium Page Object Model
│   ├── base_page.py             # Base page class with common methods
│   ├── home_page.py             # El País home page
│   ├── opinion_page.py          # Opinion section page
│   └── article_page.py          # Individual article page
├── images/                       # Downloaded article images
│   └── el_pais_opinion/         # Opinion article images
├── images_parallel/             # Images from parallel test runs
└── log/                         # Test logs and metrics
```

## Key Components

### Page Objects (`pages/`)
- **HomePage**: Handles navigation to Opinion section, cookie acceptance
- **OpinionPage**: Extracts article links from the opinion section
- **ArticlePage**: Scrapes individual article content and metadata
- **BasePage**: Base class with common Selenium operations

### Core Functions

**`test_scrape_and_analyze_articles()`**
- Main test function that orchestrates the entire scraping workflow
- Handles both local and BrowserStack execution
- Manages browser capabilities detection for mobile/desktop

**`translate_text(titles)`**
- Translates Spanish titles to English via RapidAPI
- Processes multiple titles in bulk

**`analyze_repeated_words(titles)`**
- Identifies words appearing more than twice across titles
- Provides word frequency analysis

**`detect_mobile(caps)`**
- Automatically detects if running on mobile device
- Adjusts page navigation strategy accordingly

## Output

### Article Data
The scraper captures:
- Article title (original Spanish)
- Translated title (English)
- Cover image path
- Metadata about the article

### Downloaded Files
- **images/el_pais_opinion/**: Article cover images from runs
- **images_parallel/el_pais_opinion/**: Images from BrowserStack runs
- **log/key-metrics.json**: Key metrics and test data

## Troubleshooting

**Chrome driver not found:**
- Ensure Chrome is installed locally
- For BrowserStack, the SDK handles remote browser provision

**Translation API failures:**
- Check your internet connection
- Verify RapidAPI key in `translate_api.py`

**Mobile detection issues:**
- The script automatically detects mobile vs desktop
- Manually adjust `detect_mobile()` if needed

**Cookie acceptance timeouts:**
- El País may update their cookie banner
- Update selectors in `home_page.py` if needed


## Environment variables

This project expects two env vars: `USERNAME` and `ACCESS_KEY`.

- Windows CMD:
  ```
  set USERNAME=your-username
  set ACCESS_KEY=your-access-key
  ```
- PowerShell:
  ```
  $env:USERNAME="your-username"
  $env:ACCESS_KEY="your-access-key"
  ```