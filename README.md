# AliExpress AI Scraper Bot

This bot scrapes product data from AliExpress using AI-powered keyword translation, Selenium-driverless browser automation, and GUI interaction for CAPTCHA solving.

It stores results in an Excel file and supports MacOS with Python 3.

---

## Table of Contents

1. [Requirements](#requirements)
2. [Installation](#installation)
3. [Setup](#setup)
4. [Running the Bot](#running-the-bot)
5. [Excel Output](#excel-output)
6. [Notes](#notes)

---

## Requirements

* macOS 10.15+
* Python 3.11 or later
* Google Chrome (latest version)
* Homebrew (optional, for dependencies)

Python packages used:

* `selenium-driverless`
* `pandas`
* `openpyxl`
* `loguru`
* `pyautogui`
* `beautifulsoup4`
* `playwright`

---

## Installation

1. **Install Python 3**

If Python is not installed, install via Homebrew:

```bash
brew install python@3.11
```

Confirm installation:

```bash
python3 --version
pip3 --version
```

2. **Extract the ZIP file**

* Extract the provided `aliexpress_ai_scraper.zip` into a folder, e.g., `~/aliexpress_ai_scraper`.

```bash
unzip ~/Downloads/aliexpress_ai_scraper.zip -d ~/aliexpress_ai_scraper
cd ~/aliexpress_ai_scraper
```

3. **Create and activate a virtual environment**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

4. **Install dependencies**

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

---

## Setup

1. **Chrome Driver**

Ensure Google Chrome is installed. The `selenium-driverless` package automatically downloads the correct driver.

2. **Check Permissions for GUI Automation**

`pyautogui` requires accessibility access:

* Go to **System Preferences → Security & Privacy → Privacy → Accessibility**
* Add your terminal or IDE to allow controlling your computer

3. **Optional Config**

If needed, you can adjust `config.py` for:

* Default keywords file
* Proxy settings

---

## Running the Bot

1. Activate the virtual environment:

```bash
source .venv/bin/activate
```

2. Run the main script:

```bash
python main.py
```

* The bot will translate keywords, open Chrome, solve slider CAPTCHA, and scrape products.
* Keep the Chrome window **visible and in front** for GUI interactions.

---

## Excel Output

* All scraped data is stored in `scraped_products.xlsx` in the project folder.
* Columns include:

| Keyword | Title | Price | Link | Description |

---

## Notes

* **Browser Visibility**: Chrome must be in front for `pyautogui` slider movements.
* **Delays**: If some CAPTCHAs or pages load slowly, increase `await driver.sleep()` values.
* **Error Handling**: Errors are printed in the console; failed products will be skipped.
* **MacOS Specific**: Tested on macOS; minor adjustments may be needed for other OS.

