#!/usr/bin/env python3
"""
51job Modern Web Crawler
Uses Selenium + Tor for anonymous job scraping
"""

import time
import random
import logging
from datetime import datetime
from typing import List, Dict, Optional
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from bs4 import BeautifulSoup

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class TorProxyManager:
    """Manages Tor proxy connections and IP rotation"""

    def __init__(self, tor_port: int = 9050, control_port: int = 9051):
        self.tor_port = tor_port
        self.control_port = control_port
        self.current_ip = None

    def get_proxy_config(self) -> Dict[str, str]:
        """Returns Tor proxy configuration"""
        return {
            'proxyType': 'MANUAL',
            'socksProxy': f'127.0.0.1:{self.tor_port}',
            'socksVersion': 5
        }

    def rotate_ip(self):
        """Request new Tor identity (new IP address)"""
        try:
            from stem import Signal
            from stem.control import Controller

            with Controller.from_port(port=self.control_port) as controller:
                controller.authenticate()
                controller.signal(Signal.NEWNYM)
                logger.info("Tor identity rotated - new IP requested")
                time.sleep(5)  # Wait for new circuit

        except ImportError:
            logger.warning("stem library not installed - IP rotation disabled")
        except Exception as e:
            logger.error(f"Failed to rotate Tor IP: {e}")

    def check_connection(self) -> bool:
        """Check if Tor connection is working"""
        try:
            import requests

            proxies = {
                'http': f'socks5h://127.0.0.1:{self.tor_port}',
                'https': f'socks5h://127.0.0.1:{self.tor_port}'
            }

            response = requests.get(
                'https://check.torproject.org/api/ip',
                proxies=proxies,
                timeout=10
            )

            data = response.json()
            self.current_ip = data.get('IP', 'unknown')
            is_tor = data.get('IsTor', False)

            if is_tor:
                logger.info(f"Connected via Tor - IP: {self.current_ip}")
                return True
            else:
                logger.warning(f"Not using Tor - IP: {self.current_ip}")
                return False

        except Exception as e:
            logger.error(f"Failed to check Tor connection: {e}")
            return False


class JobCrawler:
    """Main crawler class for 51job website"""

    def __init__(self, use_tor: bool = True, headless: bool = True):
        self.use_tor = use_tor
        self.headless = headless
        self.tor_manager = TorProxyManager() if use_tor else None
        self.driver = None
        self.jobs_data = []

    def setup_driver(self):
        """Configure and initialize Selenium WebDriver"""
        logger.info("Setting up WebDriver...")

        options = Options()

        # Headless mode
        if self.headless:
            options.add_argument('--headless')

        # Stealth options
        options.add_argument('--disable-blink-features=AutomationControlled')
        options.set_preference('dom.webdriver.enabled', False)
        options.set_preference('useAutomationExtension', False)

        # Random user agent
        user_agents = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:120.0) Gecko/20100101 Firefox/120.0',
            'Mozilla/5.0 (X11; Linux x86_64; rv:120.0) Gecko/20100101 Firefox/120.0',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:120.0) Gecko/20100101 Firefox/120.0'
        ]
        options.set_preference('general.useragent.override', random.choice(user_agents))

        # Configure Tor proxy if enabled
        if self.use_tor and self.tor_manager:
            proxy_config = self.tor_manager.get_proxy_config()
            options.set_preference('network.proxy.type', 1)
            options.set_preference('network.proxy.socks', '127.0.0.1')
            options.set_preference('network.proxy.socks_port', self.tor_manager.tor_port)
            options.set_preference('network.proxy.socks_version', 5)
            options.set_preference('network.proxy.socks_remote_dns', True)
            logger.info("Tor proxy configured")

        # Initialize driver
        self.driver = webdriver.Firefox(options=options)
        self.driver.set_page_load_timeout(30)

        logger.info("WebDriver ready")

    def random_delay(self, min_sec: float = 2.0, max_sec: float = 5.0):
        """Add random delay to mimic human behavior"""
        delay = random.uniform(min_sec, max_sec)
        logger.debug(f"Waiting {delay:.2f} seconds...")
        time.sleep(delay)

    def search_jobs(self, keyword: str, location: str = '', page: int = 1):
        """
        Search for jobs on 51job

        Args:
            keyword: Job search keyword
            location: Location/city to search in
            page: Page number to fetch
        """
        logger.info(f"Searching: keyword='{keyword}', location='{location}', page={page}")

        try:
            # Build search URL
            base_url = 'https://we.51job.com/pc/search'
            params = []

            if keyword:
                params.append(f'keyword={keyword}')
            if location:
                params.append(f'searchType=2&jobArea={location}')
            if page > 1:
                params.append(f'pageNum={page}')

            url = f"{base_url}?{'&'.join(params)}" if params else base_url

            logger.info(f"Loading URL: {url}")
            self.driver.get(url)

            # Wait for page to load
            self.random_delay(3, 6)

            # Wait for job listings to appear
            try:
                WebDriverWait(self.driver, 15).until(
                    EC.presence_of_element_located((By.CLASS_NAME, 'j_joblist'))
                )
                logger.info("Job listings loaded")
            except TimeoutException:
                logger.warning("Timeout waiting for job listings")

            # Extract job data
            self.extract_job_data()

        except Exception as e:
            logger.error(f"Error during job search: {e}")

    def extract_job_data(self):
        """Extract job information from current page"""
        logger.info("Extracting job data from page...")

        try:
            # Get page source and parse with BeautifulSoup
            html = self.driver.page_source
            soup = BeautifulSoup(html, 'html.parser')

            # Find job listing containers - will need to inspect actual HTML
            job_items = soup.find_all('div', class_='j_joblist')

            if not job_items:
                # Try alternative selectors
                job_items = soup.find_all('div', {'class': lambda x: x and 'job' in x.lower()})

            logger.info(f"Found {len(job_items)} job listings")

            for item in job_items:
                try:
                    job_data = self.parse_job_item(item)
                    if job_data:
                        self.jobs_data.append(job_data)
                except Exception as e:
                    logger.warning(f"Failed to parse job item: {e}")

            logger.info(f"Extracted {len(self.jobs_data)} total jobs so far")

        except Exception as e:
            logger.error(f"Error extracting job data: {e}")

    def parse_job_item(self, item) -> Optional[Dict]:
        """
        Parse individual job listing

        Args:
            item: BeautifulSoup element containing job info

        Returns:
            Dictionary with job data or None
        """
        try:
            # These selectors will need adjustment based on actual HTML structure
            job_data = {
                'job_title': self.safe_extract(item, ['h3', 'a'], get_text=True),
                'company_name': self.safe_extract(item, ['div', 'class', 'company'], get_text=True),
                'salary': self.safe_extract(item, ['span', 'class', 'salary'], get_text=True),
                'location': self.safe_extract(item, ['span', 'class', 'location'], get_text=True),
                'experience': self.safe_extract(item, ['span', 'class', 'experience'], get_text=True),
                'education': self.safe_extract(item, ['span', 'class', 'education'], get_text=True),
                'company_type': self.safe_extract(item, ['span', 'class', 'company-type'], get_text=True),
                'job_tags': self.safe_extract(item, ['div', 'class', 'tags'], get_text=True),
                'update_time': self.safe_extract(item, ['span', 'class', 'time'], get_text=True),
                'job_link': self.safe_extract(item, ['a'], attr='href'),
                'crawl_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }

            return job_data

        except Exception as e:
            logger.warning(f"Error parsing job item: {e}")
            return None

    def safe_extract(self, element, selector, get_text=False, attr=None):
        """Safely extract data from HTML element"""
        try:
            if isinstance(selector, list):
                if len(selector) >= 3 and selector[1] in ['class', 'id']:
                    result = element.find(selector[0], {selector[1]: selector[2]})
                else:
                    result = element.find(selector[0])
            else:
                result = element.find(selector)

            if result:
                if attr:
                    return result.get(attr, '').strip()
                elif get_text:
                    return result.get_text(strip=True)
                else:
                    return result
            return ''

        except Exception:
            return ''

    def save_to_file(self, filename: str = None, format: str = 'excel'):
        """
        Save collected job data to file

        Args:
            filename: Output filename (auto-generated if None)
            format: 'excel' or 'csv'
        """
        if not self.jobs_data:
            logger.warning("No job data to save")
            return

        # Generate filename if not provided
        if not filename:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f'51job_data_{timestamp}'

        # Create DataFrame
        df = pd.DataFrame(self.jobs_data)

        # Remove duplicates
        df.drop_duplicates(subset=['job_title', 'company_name'], keep='first', inplace=True)

        logger.info(f"Saving {len(df)} unique jobs...")

        # Save to file
        if format == 'excel':
            output_file = f'{filename}.xlsx'
            df.to_excel(output_file, index=False, engine='openpyxl')
        else:
            output_file = f'{filename}.csv'
            df.to_csv(output_file, index=False, encoding='utf-8-sig')

        logger.info(f"Data saved to: {output_file}")
        return output_file

    def rotate_tor_identity(self):
        """Rotate Tor IP address"""
        if self.use_tor and self.tor_manager:
            logger.info("Rotating Tor identity...")
            self.tor_manager.rotate_ip()

    def cleanup(self):
        """Clean up resources"""
        if self.driver:
            logger.info("Closing WebDriver...")
            self.driver.quit()


def main():
    """Main execution function"""
    print("=" * 60)
    print("51job Modern Web Crawler")
    print("Using: Selenium + Tor Proxy + BeautifulSoup")
    print("=" * 60)
    print()

    # Configuration
    use_tor = input("Use Tor proxy? (y/n, default=y): ").strip().lower()
    use_tor = use_tor != 'n'

    keyword = input("Enter job keyword to search: ").strip()
    location = input("Enter location (or press Enter to skip): ").strip()
    max_pages = input("How many pages to crawl? (default=1): ").strip()
    max_pages = int(max_pages) if max_pages.isdigit() else 1

    # Initialize crawler
    crawler = JobCrawler(use_tor=use_tor, headless=True)

    try:
        # Check Tor connection
        if use_tor:
            print("\nChecking Tor connection...")
            if crawler.tor_manager and crawler.tor_manager.check_connection():
                print("✓ Tor connection active")
            else:
                print("✗ Tor not available - continuing without proxy")
                crawler.use_tor = False

        # Setup browser
        crawler.setup_driver()

        # Crawl pages
        for page in range(1, max_pages + 1):
            print(f"\n--- Crawling page {page}/{max_pages} ---")

            crawler.search_jobs(keyword=keyword, location=location, page=page)

            # Rotate IP every 3 pages
            if use_tor and page % 3 == 0:
                crawler.rotate_tor_identity()

            # Delay between pages
            if page < max_pages:
                crawler.random_delay(5, 10)

        # Save results
        print(f"\n✓ Crawling complete! Collected {len(crawler.jobs_data)} jobs")
        output_file = crawler.save_to_file()
        print(f"✓ Data saved to: {output_file}")

    except KeyboardInterrupt:
        print("\n\nCrawling interrupted by user")
    except Exception as e:
        logger.error(f"Crawling failed: {e}")
    finally:
        crawler.cleanup()


if __name__ == '__main__':
    main()
