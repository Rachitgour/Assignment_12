from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Edge()
driver.get("https://www.amazon.in")

driver.maximize_window()

time.sleep(5)
select = driver.find_element(By.LINK_TEXT, "Electronics")
select.click()
time.sleep(5)

select_01 = driver.find_element(By.LINK_TEXT, "Audio")
select_01.click()
time.sleep(5)