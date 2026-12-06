HEADLESS = True
MAX_CONCURRENT = 10

# Supported sites
TARGET_SITES = ["aliexpress"]

# AI relevance threshold
AI_SIMILARITY_THRESHOLD = 0.55

# Proxy settings
USE_PROXIES = False
PROXY_FILE = "config/proxies.txt"

# User-agent settings
ROTATE_USER_AGENT = True
USER_AGENT_LIST = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 13_4) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.4 Safari/605.1.15",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.6167.85 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; rv:123.0) Gecko/20100101 Firefox/123.0",
]
