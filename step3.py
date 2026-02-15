from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

USERNAME = "بشيرتحديد"
PASSWORD = "123456789"

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 60)

driver.get("https://mandoobexp.com/login.php")

user_el = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='text'], input[name='username']")))
pass_el = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='password'], input[name='password']")))

user_el.clear()
user_el.send_keys(USERNAME)

pass_el.clear()
pass_el.send_keys(PASSWORD)

try:
    btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit'], input[type='submit']")))
    btn.click()
except:
    pass_el.send_keys(Keys.ENTER)

wait.until(lambda d: ("home.php" in d.current_url.lower()) or ("login.php" not in d.current_url.lower()))

time.sleep(2)
driver.get("https://mandoobexp.com/add_newwaslinserter.php?add")
time.sleep(2)

input("تم فتح صفحة إضافة طلب. اضغط Enter للخروج...")
