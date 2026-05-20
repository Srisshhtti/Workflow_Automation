import os
import pandas as pd
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

from webdriver_manager.chrome import ChromeDriverManager

# -----------------------------------
# Setup Paths
# -----------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

data_folder = os.path.join(BASE_DIR, "..", "data")

os.makedirs(data_folder, exist_ok=True)

raw_csv_path = os.path.join(data_folder, "raw_jobs.csv")

cleaned_csv_path = os.path.join(data_folder, "cleaned_jobs.csv")

# -----------------------------------
# Launch Chrome
# -----------------------------------
driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

# -----------------------------------
# Open Website
# -----------------------------------
driver.get("https://quotes.toscrape.com")

time.sleep(3)

# -----------------------------------
# Find Quotes
# -----------------------------------
quotes = driver.find_elements(By.CLASS_NAME, "quote")

print(f"\nFound {len(quotes)} quotes\n")

# -----------------------------------
# Store Data
# -----------------------------------
data = []

# -----------------------------------
# Extract Data
# -----------------------------------
for quote in quotes:

    try:
        text = quote.find_element(
            By.CLASS_NAME,
            "text"
        ).text

        author = quote.find_element(
            By.CLASS_NAME,
            "author"
        ).text

        tags = quote.find_element(
            By.CLASS_NAME,
            "tags"
        ).text

        data.append({
            "quote": text,
            "author": author,
            "tags": tags
        })

    except Exception as e:
        print("Error:", e)

# -----------------------------------
# Create DataFrame
# -----------------------------------
raw_df = pd.DataFrame(data)

print(raw_df.head())

# -----------------------------------
# Save Raw CSV
# -----------------------------------
raw_df.to_csv(raw_csv_path, index=False)

print("\nRaw CSV saved successfully!")

# -----------------------------------
# Clean Data
# -----------------------------------
cleaned_df = raw_df.drop_duplicates()

cleaned_df = cleaned_df.dropna()

# -----------------------------------
# Save Cleaned CSV
# -----------------------------------
cleaned_df.to_csv(cleaned_csv_path, index=False)

print("Cleaned CSV saved successfully!")

# -----------------------------------
# Close Browser
# -----------------------------------
driver.quit()