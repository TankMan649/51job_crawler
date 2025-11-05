#!/usr/bin/env python3
"""
Setup validation script for 51job crawler
Tests if all dependencies and tools are available
"""

import sys
import importlib

def test_python_version():
    """Check Python version"""
    version = sys.version_info
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")

    if version.major == 3 and version.minor >= 8:
        print("✓ Python version is compatible (3.8+)")
        return True
    else:
        print("✗ Python 3.8+ required")
        return False

def test_dependencies():
    """Check if required Python packages are installed"""
    packages = [
        ('selenium', 'Selenium WebDriver'),
        ('bs4', 'BeautifulSoup4'),
        ('pandas', 'Pandas'),
        ('requests', 'Requests'),
        ('socks', 'PySocks'),
        ('openpyxl', 'OpenPyXL'),
    ]

    all_installed = True

    for package, name in packages:
        try:
            importlib.import_module(package)
            print(f"✓ {name} installed")
        except ImportError:
            print(f"✗ {name} NOT installed")
            all_installed = False

    # Check optional packages
    try:
        importlib.import_module('stem')
        print(f"✓ stem (Tor IP rotation) installed")
    except ImportError:
        print(f"⚠ stem NOT installed (optional - for Tor IP rotation)")

    return all_installed

def test_selenium():
    """Test if Selenium can initialize"""
    try:
        from selenium import webdriver
        from selenium.webdriver.firefox.options import Options

        print("\nTesting Selenium setup...")

        options = Options()
        options.add_argument('--headless')

        try:
            driver = webdriver.Firefox(options=options)
            driver.quit()
            print("✓ Selenium + GeckoDriver working!")
            return True
        except Exception as e:
            print(f"✗ Selenium test failed: {e}")
            print("  Make sure Firefox and GeckoDriver are installed")
            return False

    except ImportError:
        print("✗ Selenium not installed")
        return False

def test_tor():
    """Test if Tor is available"""
    try:
        import requests

        print("\nTesting Tor connection...")

        proxies = {
            'http': 'socks5h://127.0.0.1:9050',
            'https': 'socks5h://127.0.0.1:9050'
        }

        response = requests.get(
            'https://check.torproject.org/api/ip',
            proxies=proxies,
            timeout=10
        )

        data = response.json()
        ip = data.get('IP', 'unknown')
        is_tor = data.get('IsTor', False)

        if is_tor:
            print(f"✓ Tor is running - IP: {ip}")
            return True
        else:
            print(f"✗ Connected but NOT using Tor - IP: {ip}")
            return False

    except requests.exceptions.ProxyError:
        print("✗ Tor not running (connection refused)")
        print("  Start Tor: sudo systemctl start tor")
        return False
    except Exception as e:
        print(f"✗ Tor test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("=" * 60)
    print("51job Crawler - Setup Validation")
    print("=" * 60)
    print()

    results = []

    # Python version
    results.append(("Python Version", test_python_version()))
    print()

    # Dependencies
    results.append(("Python Packages", test_dependencies()))
    print()

    # Selenium
    results.append(("Selenium + Browser", test_selenium()))
    print()

    # Tor (optional)
    tor_result = test_tor()
    results.append(("Tor (optional)", tor_result))

    # Summary
    print()
    print("=" * 60)
    print("SUMMARY")
    print("=" * 60)

    for name, passed in results:
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{status} - {name}")

    # Check critical components
    critical = [r for r in results[:3]]  # Python, packages, Selenium
    all_critical_passed = all(r[1] for r in critical)

    print()
    if all_critical_passed:
        print("✓ All critical components ready!")
        print("  You can now run: python3 modern_crawler.py")

        if not results[-1][1]:  # Tor not working
            print("\n⚠ Note: Tor is optional but recommended for anonymity")
            print("  Install with: sudo apt-get install tor")
    else:
        print("✗ Some critical components are missing")
        print("  Please install missing components and run this test again")
        print("\nInstallation commands:")
        print("  pip3 install -r requirements.txt")
        print("  sudo apt-get install firefox firefox-geckodriver tor")

    return 0 if all_critical_passed else 1

if __name__ == '__main__':
    sys.exit(main())
