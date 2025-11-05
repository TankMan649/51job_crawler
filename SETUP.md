# 51job Modern Web Crawler - Setup Guide

A modern, privacy-focused web crawler for 51job using Selenium, Tor, and advanced stealth techniques.

## Features

- ✅ **Browser Automation**: Uses Selenium for real browser interaction
- ✅ **Tor Integration**: Anonymous crawling through Tor network
- ✅ **No API**: Scrapes directly from HTML (bypasses API restrictions)
- ✅ **IP Rotation**: Automatic Tor identity rotation
- ✅ **Stealth Mode**: Anti-detection measures
- ✅ **Rate Limiting**: Random delays to avoid detection
- ✅ **Data Export**: Saves to Excel or CSV

## Prerequisites

### 1. Python 3.8+
```bash
python3 --version
```

### 2. Firefox Browser
Required for Selenium WebDriver:
```bash
# Ubuntu/Debian
sudo apt-get update
sudo apt-get install firefox

# macOS
brew install firefox

# Or download from: https://www.mozilla.org/firefox/
```

### 3. GeckoDriver
Selenium driver for Firefox:
```bash
# Ubuntu/Debian
sudo apt-get install firefox-geckodriver

# macOS
brew install geckodriver

# Or download from: https://github.com/mozilla/geckodriver/releases
```

### 4. Tor (Optional but Recommended)
For anonymous crawling:
```bash
# Ubuntu/Debian
sudo apt-get install tor

# macOS
brew install tor

# Start Tor service
sudo systemctl start tor  # Linux
brew services start tor   # macOS
```

## Installation

### Step 1: Clone Repository
```bash
cd 51job_crawler
```

### Step 2: Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/macOS
# or
venv\Scripts\activate  # Windows
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Configure Tor (if using)
Edit `/etc/tor/torrc` (Linux) or `/usr/local/etc/tor/torrc` (macOS):
```
SocksPort 9050
ControlPort 9051
CookieAuthentication 0
```

Restart Tor:
```bash
sudo systemctl restart tor  # Linux
brew services restart tor   # macOS
```

## Usage

### Basic Usage
```bash
python3 modern_crawler.py
```

Follow the interactive prompts:
- **Use Tor?** (y/n) - Enable anonymous crawling
- **Job keyword** - Search term (e.g., "python developer")
- **Location** - City/region (optional)
- **Pages** - Number of pages to crawl

### Example Session
```
Use Tor proxy? (y/n, default=y): y
Enter job keyword to search: python developer
Enter location (or press Enter to skip): 上海
How many pages to crawl? (default=1): 5

Checking Tor connection...
✓ Tor connection active - IP: 185.220.xxx.xxx

--- Crawling page 1/5 ---
Found 50 job listings...

--- Crawling page 2/5 ---
Found 50 job listings...
...

✓ Crawling complete! Collected 247 jobs
✓ Data saved to: 51job_data_20250105_143022.xlsx
```

## Configuration

Edit `config.py` to customize:

### Tor Settings
```python
TOR_ENABLED = True
TOR_PORT = 9050
TOR_CONTROL_PORT = 9051
ROTATE_IP_EVERY_N_PAGES = 3
```

### Crawling Speed
```python
MIN_DELAY = 2.0  # Delay between requests
MAX_DELAY = 5.0
PAGE_DELAY_MIN = 5.0  # Delay between pages
PAGE_DELAY_MAX = 10.0
```

### Browser Settings
```python
HEADLESS_MODE = True  # Run browser in background
PAGE_LOAD_TIMEOUT = 30
```

## Output

Data is saved in Excel format with columns:
- Job Title
- Company Name
- Salary
- Location
- Experience Required
- Education Required
- Company Type
- Job Tags
- Update Time
- Job Link
- Crawl Timestamp

## Troubleshooting

### Tor Connection Failed
```bash
# Check if Tor is running
sudo systemctl status tor  # Linux
brew services list | grep tor  # macOS

# Test Tor connection
curl --socks5 localhost:9050 https://check.torproject.org/api/ip
```

### GeckoDriver Not Found
```bash
# Download manually and add to PATH
wget https://github.com/mozilla/geckodriver/releases/download/v0.33.0/geckodriver-v0.33.0-linux64.tar.gz
tar -xvf geckodriver-v0.33.0-linux64.tar.gz
sudo mv geckodriver /usr/local/bin/
```

### 403 Forbidden Errors
- Increase delays in `config.py`
- Enable Tor proxy
- Rotate IP more frequently
- The crawler may need updated HTML selectors

### No Jobs Found
The HTML selectors may need updating based on 51job's current structure:
1. Visit https://we.51job.com/pc/search in browser
2. Inspect job listing elements
3. Update selectors in `parse_job_item()` method

## Performance Tips

### Speed vs. Stealth Trade-off
- **Faster**: Decrease delays, disable Tor, increase concurrent requests
- **Stealthier**: Increase delays, enable Tor, rotate IPs frequently

### Recommended Settings
- **Small jobs (< 100)**: Default settings work fine
- **Medium jobs (100-1000)**: Enable Tor, rotate every 3 pages
- **Large jobs (1000+)**: Enable Tor, increase delays, rotate every 2 pages

## Legal & Ethics

⚠️ **Important Reminders:**
- Respect robots.txt
- Don't overwhelm servers with requests
- Only collect publicly available data
- Follow 51job's Terms of Service
- Use for personal research/job hunting only

## Advanced Usage

### Programmatic Usage
```python
from modern_crawler import JobCrawler

crawler = JobCrawler(use_tor=True, headless=True)
crawler.setup_driver()

# Search jobs
crawler.search_jobs(keyword='python', location='020000', page=1)

# Save data
crawler.save_to_file('my_jobs.xlsx', format='excel')

# Cleanup
crawler.cleanup()
```

### Batch Processing
Create a script to crawl multiple keywords:
```python
keywords = ['python', 'java', 'javascript', 'data analyst']
for keyword in keywords:
    crawler.search_jobs(keyword=keyword, location='020000')
    crawler.save_to_file(f'{keyword}_jobs.xlsx')
```

## Support

Issues or questions? Check:
1. This setup guide
2. Error logs in console
3. 51job website structure (may have changed)

## License

For educational and personal use only.
