import asyncio
from modules.aliexpress_scraper import aliexpress_scrape_keywords
from modules.alibaba_scraper import alibaba_scrape_keywords
from modules.ai_filter import filter_results
from modules.exporter import export_to_excel
from selenium_driverless import webdriver

from loguru import logger
import pandas as pd

async def main():
    logger.info("🚀 Starting AI-powered AliExpress Scraper...")

    # Load keywords
    try:
        with open("data/input_keywords.txt", "r", encoding="utf-8") as f:
            # Read each non-empty line, strip spaces
            keywords = [line.strip() for line in f.readlines() if line.strip()]
    except UnicodeDecodeError:
        with open("data/input_keywords.txt", "r", encoding="latin1") as f:
            keywords = [line.strip() for line in f.readlines() if line.strip()]

    logger.info(f"Loaded {len(keywords)} keywords from text file")

    # Translate (if needed)
    # translated_keywords = await translate_keywords(keywords)
    # logger.info("✅ Keywords translated successfully")

    # Scrape all keywords
    # Initialize Browser
    options = webdriver.ChromeOptions()
    async with webdriver.Chrome(options=options) as driver:
        for keyword in keywords:
            logger.info(f"🔍 Scraping keyword: {keyword}")
            await alibaba_scrape_keywords(keyword, driver)
            await aliexpress_scrape_keywords(keyword, driver)


if __name__ == "__main__":
    asyncio.run(main())
