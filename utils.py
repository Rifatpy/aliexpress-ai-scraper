import random
from config import settings

def get_random_user_agent():
    """Return a random User-Agent string"""
    if not settings.ROTATE_USER_AGENT:
        return settings.USER_AGENT_LIST[0]
    return random.choice(settings.USER_AGENT_LIST)

def load_proxies():
    """Load proxy list from file"""
    if not settings.USE_PROXIES:
        return []
    try:
        with open(settings.PROXY_FILE, "r") as f:
            proxies = [line.strip() for line in f if line.strip()]
        return proxies
    except FileNotFoundError:
        return []

def get_random_proxy():
    """Return a random proxy string"""
    proxies = load_proxies()
    if not proxies:
        return None
    return random.choice(proxies)
