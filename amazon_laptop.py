from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time
import random



driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()

brands = []
models = []
screen_sizes = []
rams = []
cpu_models = []
storages = []
operating_systems = []
prices = []
ratings = []
customer_summaries = []
graphic_card_descriptions = []

next_url = "https://www.amazon.in/s?k=laptops"

for i in range(3):
    driver.get(next_url)
    time.sleep(random.uniform(3, 5))

    try:
        next_btn = driver.find_element(By.XPATH, "//a[@class='s-pagination-item s-pagination-next s-pagination-button s-pagination-button-accessibility s-pagination-separator']")
        next_url = next_btn.get_attribute("href")
    except:
        next_url = None
        break

    laptop_links = driver.find_elements(By.XPATH, "//a[@class='a-link-normal s-line-clamp-2 s-link-style a-text-normal']")
    laptop_urls = [link.get_attribute("href") for link in laptop_links]
    print(len(laptop_urls))

    for laptop_url in laptop_urls:
        driver.get(laptop_url)
        time.sleep(random.uniform(3, 5))

        try:
            brand = driver.find_element(By.XPATH, "//tr[@class='a-spacing-small po-brand']//td[@class='a-span9']//span[contains(@class,'po-break-word')]").text
            print(f"Brand: {brand}")
        except Exception:
            brand = None
        brands.append(brand)

        try:
            model = driver.find_element(By.XPATH, "//tr[@class='a-spacing-small po-model_name']//td[@class='a-span9']//span[contains(@class,'po-break-word')]").text
            print(f"Model: {model}")
        except Exception:
            model = None
        models.append(model)

        try:
            screen_size = driver.find_element(By.XPATH, "//tr[@class='a-spacing-small po-display.size']//td[@class='a-span9']//span[contains(@class,'po-break-word')]").text
            print(f"Screen_size: {screen_size}")
        except Exception:
            screen_size = None
        screen_sizes.append(screen_size)

        try:
            ram = driver.find_element(By.XPATH, "//tr[@class='a-spacing-small po-ram_memory.installed_size']//td[@class='a-span9']//span[contains(@class,'po-break-word')]").text
            print(f"Ram: {ram}")
        except Exception:
            ram = None
        rams.append(ram)

        try:
            cpu_model = driver.find_element(By.XPATH, "//tr[@class='a-spacing-small po-cpu_model.family']//td[@class='a-span9']//span[contains(@class,'po-break-word')]").text
            print(f"Cpu_model: {cpu_model}")
        except Exception:
            cpu_model = None
        cpu_models.append(cpu_model)

        try:
            storage = driver.find_element(By.XPATH, "//tr[@class='a-spacing-small po-hard_disk.size']//td[@class='a-span9']//span[contains(@class,'po-break-word')]").text
            print(f"Storage: {storage}")
        except Exception:
            storage = None
        storages.append(storage)

        try:
            operating_system= driver.find_element(By.XPATH, "//th[@class='a-color-secondary a-size-base prodDetSectionEntry'][contains(text(), 'Operating System')]/../td").text
            print(f"operating_system: {operating_system}")
        except Exception:
            operating_system = None
        operating_systems.append(operating_system)

        try:
            price = driver.find_element(By.XPATH,"//span[@class='a-price aok-align-center reinventPricePriceToPayMargin priceToPay']//span[@class='a-price-whole']").text
            print(f"Price: {price}")
        except Exception:
            price = None
        prices.append(price)


        try:
            rating = driver.find_element(By.XPATH,"//span[@id='acrPopover']//span[@class='a-size-base a-color-base']").text
            print(f"Rating: {rating}")
        except Exception:
            rating = None
        ratings.append(rating)

        try:
            customer_summary = driver.find_element(By.XPATH,"//a[@id='acrCustomerReviewLink']//span[@id='acrCustomerReviewText']").text
            print(f'Customer_summary: {customer_summary}')
        except Exception:
            customer_summary = None
        customer_summaries.append(customer_summary)

        try:
            graphic_card_description = driver.find_element(By.XPATH, "//th[@class='a-color-secondary a-size-base prodDetSectionEntry'][contains(text(), 'Graphics Card Description')]/../td").text
            print(f"Graphic_card_description: {graphic_card_description}")
        except Exception:
            graphic_card_description = None
        graphic_card_descriptions.append(graphic_card_description)


df=pd.DataFrame({
    'brand':brands,
    'model':models,
    'screen_size':screen_sizes,
    'ram':rams,
    'storage':storages,
    'cpu_model':cpu_models,
    'operating_system':operating_systems,
    'price':prices,
    'rating':ratings,
    'customer_summary':customer_summaries,
    'graphic_card_description':graphic_card_descriptions
})

df.to_csv("Amazon_lp.csv", index=False)
driver.quit()
df.info()
