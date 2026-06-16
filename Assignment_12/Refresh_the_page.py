from selenium import webdriver
import time

driver = webdriver.Edge()
driver.get("https://www.google.in")
driver.maximize_window()

time.sleep(2)
driver.refresh()
time.sleep(2)