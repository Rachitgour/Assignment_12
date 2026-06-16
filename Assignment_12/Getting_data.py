from selenium import webdriver
from selenium.webdriver.common.by import By
import time


driver = webdriver.Edge()
driver.get("https://www.amazon.in")
driver.maximize_window()

time.sleep(2)

search_box = driver.find_element(By.XPATH, "//input[@name='field-keywords']")
search_box.send_keys("Samsung")

search_box_01 = driver.find_element(By.XPATH, "//input[@type='submit']")
search_box_01.click()

list = driver.find_elements(By.XPATH, "//h2[@class = 'a-size-medium a-spacing-none a-color-base a-text-normal']")

# 00 products found
print(str(len(list)) + ' items found')

for i in list:
    print(i.text)

driver.quit()