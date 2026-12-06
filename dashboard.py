import streamlit as st
import pandas as pd
import asyncio
from modules.aliexpress_scraper import scrape_keywords
from modules.ai_filter import filter_results
from modules.exporter import export_to_excel
from modules.translator import translate_keywords
from loguru import logger

st.set_page_config(page_title="AI AliExpress Scraper", layout="wide")

st.title("🤖 AI-Powered AliExpress / Alibaba / 1688 Scraper")
st.markdown("Upload your keyword list and start scraping with AI relevance filtering.")

uploaded_file = st.file_uploader("📂 Upload CSV file (with 'keyword' column)", type=["csv"])

if uploaded_file:
    keywords_df = pd.read_csv(uploaded_file)
    keywords = keywords_df["keyword"].tolist()
    st.success(f"Loaded {len(keywords)} keywords.")

    if st.button("🚀 Start Scraping"):
        with st.spinner("Translating & Scraping in progress..."):
            async def run_scraper():
                translated = await translate_keywords(keywords)
                scraped_data = await scrape_keywords(translated)
                filtered = await filter_results(scraped_data)
                export_to_excel(filtered, "data/filtered_results.xlsx")
                return filtered

            results = asyncio.run(run_scraper())
            st.success("✅ Scraping complete!")
            df = pd.DataFrame(results)
            st.dataframe(df)
            st.download_button(
                label="📥 Download Excel",
                data=open("data/filtered_results.xlsx", "rb").read(),
                file_name="filtered_results.xlsx"
            )
