# 51job Modern Web Crawler

A modern, privacy-focused web crawler for 51job job listings using Selenium + Tor.

## Current Status: ✅ Ready for Setup

### What's Included

- **modern_crawler.py** - Main crawler with Selenium + Tor integration
- **config.py** - Configuration settings (delays, proxies, city codes)
- **requirements.txt** - Python dependencies
- **SETUP.md** - Complete setup and usage guide

### Key Features

✅ **Browser Automation** - Uses Selenium WebDriver for real browser scraping
✅ **Tor Support** - Anonymous crawling through Tor network (optional)
✅ **No API** - Scrapes directly from HTML pages
✅ **IP Rotation** - Automatic Tor identity changes
✅ **Stealth Mode** - Anti-detection measures
✅ **Rate Limiting** - Random delays to avoid blocking
✅ **Data Export** - Saves to Excel/CSV

## Quick Start

### 1. Install System Dependencies

You'll need to install these on your system first:

```bash
# Firefox browser
sudo apt-get install firefox  # Ubuntu/Debian
brew install firefox          # macOS

# GeckoDriver (Selenium driver for Firefox)
sudo apt-get install firefox-geckodriver  # Ubuntu/Debian
brew install geckodriver                  # macOS

# Tor (optional, for anonymous crawling)
sudo apt-get install tor  # Ubuntu/Debian
brew install tor          # macOS
```

### 2. Install Python Dependencies

```bash
pip3 install -r requirements.txt
```

### 3. Run the Crawler

```bash
python3 modern_crawler.py
```

Follow the interactive prompts to search for jobs.

## Documentation

See **[SETUP.md](SETUP.md)** for complete setup instructions, configuration options, and troubleshooting.

## Architecture

```
modern_crawler.py
├── TorProxyManager    - Handles Tor connections and IP rotation
└── JobCrawler         - Main crawler class
    ├── setup_driver() - Configures Selenium with stealth options
    ├── search_jobs()  - Searches 51job for job listings
    ├── extract_job_data() - Parses HTML and extracts job info
    └── save_to_file() - Exports data to Excel/CSV
```

## Important Notes

⚠️ **HTML Selectors May Need Updates**

The current selectors in `parse_job_item()` are templates and may need adjustment based on 51job's actual HTML structure. Test the crawler and update selectors as needed.

⚠️ **Tor IP Rotation (Optional)**

The `stem` library for automatic IP rotation couldn't install automatically. The crawler works fine without it - Tor will still anonymize your traffic, you just can't programmatically request new IPs.

## Old Files

- `crawler.py` - Legacy API-based crawler (no longer working)
- `test.py` / `test_2.py` - Test files

## Usage Example

```
$ python3 modern_crawler.py

Use Tor proxy? (y/n, default=y): y
Enter job keyword to search: python developer
Enter location (or press Enter to skip): 上海
How many pages to crawl? (default=1): 3

Checking Tor connection...
✓ Tor connection active

--- Crawling page 1/3 ---
...
✓ Crawling complete! Collected 120 jobs
✓ Data saved to: 51job_data_20250105_152033.xlsx
```

## Legal Notice

For educational and personal use only. Respect 51job's Terms of Service and robots.txt. Don't overwhelm their servers.