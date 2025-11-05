"""
Configuration file for 51job crawler
"""

# Tor Configuration
TOR_ENABLED = True
TOR_PORT = 9050  # SOCKS proxy port
TOR_CONTROL_PORT = 9051  # Control port for IP rotation

# Browser Configuration
HEADLESS_MODE = True
PAGE_LOAD_TIMEOUT = 30

# Crawling Settings
MIN_DELAY = 2.0  # Minimum delay between requests (seconds)
MAX_DELAY = 5.0  # Maximum delay between requests (seconds)
PAGE_DELAY_MIN = 5.0  # Minimum delay between pages
PAGE_DELAY_MAX = 10.0  # Maximum delay between pages
ROTATE_IP_EVERY_N_PAGES = 3  # Rotate Tor IP every N pages

# User Agents (randomly selected)
USER_AGENTS = [
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:120.0) Gecko/20100101 Firefox/120.0',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0',
    'Mozilla/5.0 (X11; Linux x86_64; rv:120.0) Gecko/20100101 Firefox/120.0',
    'Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:120.0) Gecko/20100101 Firefox/120.0',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:120.0) Gecko/20100101 Firefox/120.0',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:121.0) Gecko/20100101 Firefox/121.0',
]

# 51job City Codes (for location filtering)
CITY_CODES = {
    '北京': '010000',
    '上海': '020000',
    '天津': '050000',
    '重庆': '060000',
    '广东': '030000',
    '广州': '030200',
    '深圳': '040000',
    '江苏': '070000',
    '南京': '070200',
    '苏州': '070300',
    '浙江': '080000',
    '杭州': '080200',
    '宁波': '080300',
    '四川': '090000',
    '成都': '090200',
    '海南': '100000',
    '福建': '110000',
    '厦门': '110300',
    '山东': '120000',
    '青岛': '120300',
    '江西': '130000',
    '广西': '140000',
    '安徽': '150000',
    '河北': '160000',
    '河南': '170000',
    '湖北': '180000',
    '武汉': '180200',
    '湖南': '190000',
    '长沙': '190200',
    '陕西': '200000',
    '西安': '200200',
    '山西': '210000',
    '黑龙江': '220000',
    '辽宁': '230000',
    '大连': '230300',
    '吉林': '240000',
    '云南': '250000',
    '贵州': '260000',
    '甘肃': '270000',
    '内蒙古': '280000',
    '宁夏': '290000',
    '西藏': '300000',
    '新疆': '310000',
    '青海': '320000',
}

# Data Export Settings
DEFAULT_OUTPUT_FORMAT = 'excel'  # 'excel' or 'csv'
OUTPUT_DIRECTORY = 'output'

# Logging
LOG_LEVEL = 'INFO'  # DEBUG, INFO, WARNING, ERROR
LOG_FORMAT = '%(asctime)s - %(levelname)s - %(message)s'
