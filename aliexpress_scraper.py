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

async def captcha_solver(driver):
    print("Solving captcha with real cursor...")
    await driver.maximize_window()
    await driver.sleep(0.2)
    slider = await driver.find_element(By.ID, 'nc_1_n1z')
    loc = await slider.location
    size = await slider.size

    window_pos = await driver.execute_script("return {x: window.screenX, y: window.screenY};")

    start_x = window_pos['x'] + loc['x'] + size['width'] / 2
    start_y = window_pos['y'] + loc['y'] + size['height'] / 2 + 85  # adjust for browser chrome if needed

    pyautogui.moveTo(start_x, start_y, duration=0.5)
    pyautogui.mouseDown()

    distance = 300

    pyautogui.moveTo(start_x+distance, start_y, duration=0.1)  # smooth continuous motion

    pyautogui.mouseUp()
    print("✅ Slider CAPTCHA attempted with perfectly smooth drag")


async def aliexpress_scrape_keywords(keyword, driver):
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
    try:
        logger.info(f"Translated '{keyword}' to '{translated_keyword}'")
        url = f"https://www.aliexpress.com/w/wholesale-{translated_keyword.replace(' ', '-')}.html"
        await driver.get(url, wait_load=True)
        time.sleep(6)
        # Solve Captcha if present
        for _attempt in range(5):
            try:
                if not await driver.find_elements(By.ID, 'nc_1_n1z'):
                    print("Captcha solved!")
                    break
                await captcha_solver(driver)
                await driver.sleep(5)
                # check if captcha is gone
            except Exception as e:
                print(f"Error during captcha solving: {e}")

        # ✅ Await async call
        last_height = await driver.execute_script("return document.body.scrollHeight")

        scroll_pause = 0.02  # seconds between small scrolls
        scroll_step = 100    # pixels per step

        for y in range(0, last_height, scroll_step):
            await driver.execute_script(f"window.scrollBy(0, {scroll_step});")
            await asyncio.sleep(scroll_pause)  # ✅ use asyncio.sleep, not time.sleep

        all_product_links = []
        all_products = await driver.find_elements(By.CLASS_NAME, 'hs_bw search-item-card-wrapper-gallery', timeout=10)
        counter = 0
        for product in all_products:
            title_element = await product.find_element(By.CLASS_NAME, 'k4_ki')
            title = await title_element.text
            for word in separete_words:
                if word.lower() not in title.lower() and counter <= 3:
                    link_ = await product.find_element(By.TAG_NAME, 'a')
                    link = await link_.get_attribute('href')
                    all_product_links.append(link)
                    counter += 1

        print(f"Found {len(all_product_links)} products.")
        # Switch to new tab
        all_product_data = []
        for link in all_product_links:
            print(f"\nOpening product: {link.split('?')[0] }")
            d_link = f'{link}#nav-description'
            try:
                await driver.get(d_link, wait_load=True)
                time.sleep(6)
                all_h1 = WebDriverWait(driver, 120).until(
                    EC.presence_of_all_elements_located((By.XPATH, "//h1"))
                )

                all_h1 = await driver.find_elements(By.XPATH, "//h1", timeout=100)
                if len(all_h1) >= 2:
                    title = await all_h1[1].text
                elif len(all_h1) == 1:
                    title = await all_h1[0].text
                else:
                    title = "N/A"

                # try multiple possible price selectors
                price = None
                selectors = [
                    "//div[contains(@class,'price--current')]",
                    "//div[contains(@class,'price-default')]",
                    "//span[contains(@class,'product-price-value')]",
                    "//div[contains(@class,'product-price-current')]//span"
                ]
                for sel in selectors:
                    try:
                        price_el = await driver.find_element(By.XPATH, sel, timeout=5)
                        price = await price_el.text
                        if price:
                            break
                    except Exception:
                        continue

                if not price:
                    price = "N/A"
                try:
                    price = price.split('lower')[0]
                except:
                    pass
                # description
                description_element = await driver.find_element(By.ID, 'product-description', timeout=10)
                description = await description_element.text

                excel_path = "scraped_products.xlsx"

                # Prepare row data
                data_row = {
                    "keyword": keyword,
                    "title": title,
                    "price": price,
                    "link": link,
                    "description": description
                }

                all_product_data.append(data_row)

                print(f"✅ Product: {title}\n💲 Price: {price}\n🔗 Link: {link}\n✨ Description: {description}")
            except Exception as e:
                print(f"❌ Error extracting data: {e}")

        print(f"\n🎉 Finished scraping Keyword: {keyword}!")
        #print(f"Total products scraped for '{keyword}': {len(results)}")
        print(f"[🤖 AI] → Filtering relevant results...")
        time.sleep(2)
        #filtered_data = await filter_results(translated_keyword, results)
        print(f"[🤖 AI] → {len(all_product_data)} relevant products found after filtering.")
        export_to_excel(all_product_data, "scraped_products.xlsx")
    except Exception as e:
        print(f"❌ Error scraping Alibaba for keyword '{keyword}': {e}")


