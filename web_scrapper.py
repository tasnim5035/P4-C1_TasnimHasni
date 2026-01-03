from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# 1️Launch Chrome
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()

# 2️Go to login page
driver.get("http://localhost/TP4/view/signup.php")

wait = WebDriverWait(driver, 10)

# 3️Click the LOGIN label to switch interface
login_label = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//div[@class='login']/form/label[text()='Login']"))
)
login_label.click()

# wait a short time for the animation to finish
time.sleep(0.5)

# 4 Now select the login form correctly
login_form = wait.until(
    EC.visibility_of_element_located((By.CSS_SELECTOR, "div.login form"))
)

# 5️Enter credentials ONLY in login form
login_form.find_element(By.NAME, "email").send_keys("tasnim@gmail.com")
login_form.find_element(By.NAME, "password").send_keys("123456123456")

# 6️Click login button inside the login form
login_button = login_form.find_element(By.TAG_NAME, "button")
driver.execute_script("arguments[0].click();", login_button)  # JS click avoids overlay issues

# 7️ Wait until users table appears to confirm login
wait.until(EC.presence_of_element_located((By.TAG_NAME, "table")))

print("✅ Logged in successfully")
# Delete ONLY the last user
delete_buttons = driver.find_elements(By.XPATH, "//button[@title='Delete']")

if delete_buttons:
    last_button = delete_buttons[-1]  # select the last user
    driver.execute_script("arguments[0].click();", last_button)
    print("🗑️ Last user deleted")
    time.sleep(60)

else:
    print("🎉 No users to delete")
