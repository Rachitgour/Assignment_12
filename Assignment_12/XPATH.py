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

time.sleep(5)