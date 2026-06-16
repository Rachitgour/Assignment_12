from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Edge()

driver .get('https://www.google.com')

search_box = driver.find_element(By.NAME, 'q')
search_box.send_keys('ind vs afg')
time.sleep(5)

button = driver.find_element(By.NAME, 'btnK')
button.click()

time.sleep(3)
driver.back()
time.sleep(3)
driver.forward()
time.sleep(3)