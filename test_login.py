from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()

wait = WebDriverWait(driver, 20)

driver.get("https://tichi-app-webapp-stage.web.app/home")

try:
    # Try to locate an email input
    email = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "input[type='email']")
        )
    )

    email.clear()
    email.send_keys("abc@gmail.com")

    # Continue button
    continue_btn = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(.,'Continue')]")
        )
    )

    continue_btn.click()

    # Validation message
    validation = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//*[contains(text(),'Please enter a valid email')]")
        )
    )

    if validation.is_displayed():
        print("PASS")
    else:
        print("FAIL")

except Exception as e:
    print("Test Failed")
    print(e)

finally:
    driver.quit()