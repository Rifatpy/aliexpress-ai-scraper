from playwright.async_api import async_playwright
from bs4 import BeautifulSoup
import asyncio
from loguru import logger
from config import settings
from modules.utils import get_random_proxy, get_random_user_agent
import pandas as pd
from selenium_driverless import webdriver
from selenium_driverless.types.by import By
import asyncio
import pyautogui
import pygetwindow as gw
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

from modules.translator import translate_keywords
from .exporter import export_to_excel
from .ai_filter import filter_results


async def alibaba_scrape_keywords(keyword, driver):
    translated_keyword = await translate_keywords(keyword)
    separete_words = translated_keyword.split(' ')
    if 'men' in translated_keyword.lower():
        separete_words.append('man')
    elif 'man' in translated_keyword.lower():
        separete_words.append('men')
    elif 'women' in translated_keyword.lower():
        separete_words.append('woman')
    elif 'woman' in translated_keyword.lower():
        separete_words.append('women')
    else:
        pass
    logger.info(f"Translated '{keyword}' to '{translated_keyword}'")
    try:
        url = f"https://www.alibaba.com/trade/search?SearchText={translated_keyword}&tab=all&has4Tab=true"
        await driver.get(url, wait_load=True)
        await driver.maximize_window()
        await driver.sleep(0.2)
        time.sleep(6)
        # Solve Captcha if present
        # for _attempt in range(5):
        #     try:
        #         await captcha_solver(driver)
        #         await driver.sleep(5)
        #         # check if captcha is gone
        #         if not await driver.find_elements(By.ID, 'nc_1_n1z'):
        #             print("Captcha solved!")
        #             break
        #     except Exception as e:
        #         print(f"Captcha solving attempt {_attempt+1} failed: {e}")
        # Continue with scraping logic...
        all_products = await driver.find_elements(
            By.CLASS_NAME,
            'fy26-product-card-wrapper gallery-card fy26-product-card searchx-offer-item main-search-gallery'
        )
        counter = 0
        all_product_links = []

        for product in all_products:
            title_element = await product.find_element(By.CLASS_NAME, 'searchx-product-e-title')
            title = await title_element.text  # ✅ await here

            for word in separete_words:
                if word.lower() not in title.lower() and counter <= 3:
                    link_element = await product.find_element(By.TAG_NAME, 'a')
                    link = await link_element.get_attribute('href')  # ✅ await here
                    all_product_links.append(link)
                    counter += 1
            
        # Products data extraction logic here
        results = []
        for product_link in all_product_links:
            print(f"\nOpening product: {link.split('?')[0] }")
            try:
                await driver.get(product_link, wait_load=True)
                time.sleep(3)    
                # Extract product details
                title_element = await driver.find_element(By.CLASS_NAME, 'product-title-container')
                title = await title_element.text
                price_element = await driver.find_element(By.CLASS_NAME, 'price-item')
                price = await price_element.text
                description_element_1 = await driver.find_element(By.CLASS_NAME, 'module_ai_summary')
                description_1 = await description_element_1.text
                description_element_2 = await driver.find_element(By.CLASS_NAME, 'module_description')
                description_2 = await description_element_2.text 
                description = description_1 + "\n" + description_2
                # Append to results list
                results.append({
                    'title': title,
                    'price': price,
                    'Link': product_link,
                    'description': description
                })

                print(f"✅ Product: {title}\n💲 Price: {price}\n🔗 Link: {link}\n✨ Description: {description}")
            except Exception as e:
                print(f"❌ Error extracting data: {e}")
        print(f"\n🎉 Finished scraping Keyword: {keyword}!")
        #print(f"Total products scraped for '{keyword}': {len(results)}")
        print(f"[🤖 AI] → Filtering relevant results...")
        time.sleep(2)
        #filtered_data = await filter_results(translated_keyword, results)
        print(f"[🤖 AI] → {len(results)} relevant products found after filtering.")
        export_to_excel(results, "scraped_products.xlsx")
    except Exception as e:
        print(f"❌ Error scraping Alibaba for keyword '{keyword}': {e}")
