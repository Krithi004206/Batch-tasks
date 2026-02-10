# "Write a python web scraping script to retrieve all data from the below link, 
# https://www.bluestone.com/jewellery.html
# 1. Retrieve the all ornaments and price of it
# 2. Get all rings and chains
# 3. Get the pendents between 10k to 50k"

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time

# Setup Chrome options
options = Options()
options.add_argument("--headless")  # Run in background
options.add_argument("--disable-gpu")

# Automatically download and use correct ChromeDriver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# Now you can open the URL
driver.get("https://www.bluestone.com/jewellery.html")
time.sleep(5)

# --------------------------
# 2. Load All Products (Scroll / Click 'Load More')
# --------------------------
# This may need customization based on actual load more button
while True:
    try:
        load_more = driver.find_element(By.CLASS_NAME, "load-more-btn")
        driver.execute_script("arguments[0].click();", load_more)
        time.sleep(3)
    except:
        break

# --------------------------
# 3. Extract Products
# --------------------------
products = driver.find_elements(By.CLASS_NAME, "product-block")

data = []
for p in products:
    try:
        name = p.find_element(By.CLASS_NAME, "pdp-link").text
        price = p.find_element(By.CLASS_NAME, "final-price").text
        data.append([name, price])
    except:
        continue

df = pd.DataFrame(data, columns=["Ornament", "Price"])

# --------------------------
# 4. Filter Rings and Chains
# --------------------------
rings_chains = df[df['Ornament'].str.contains("Ring|Chain", case=False)]

# --------------------------
# 5. Filter Pendants Between 10k-50k
# --------------------------
pendants = df[df['Ornament'].str.contains("Pendant", case=False)]
pendants['Price_numeric'] = pendants['Price'].replace('[₹,]', '', regex=True).astype(float)
pendants_10k_50k = pendants[(pendants['Price_numeric'] >= 10000) & (pendants['Price_numeric'] <= 50000)]

# --------------------------
# 6. Save to CSV
# --------------------------
df.to_csv("all_ornaments.csv", index=False)
rings_chains.to_csv("rings_chains.csv", index=False)
pendants_10k_50k.to_csv("pendants_10k_50k.csv", index=False)

driver.quit()
