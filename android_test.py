from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy

# 1. Define the options (Capabilities)
options = UiAutomator2Options()
options.platform_name = 'Android'
options.automation_name = 'UiAutomator2'
options.device_name = 'emulator-5554'  # Or your physical device ID
options.app = '/path/to/your/application.apk' # Path to your app
# options.app_package = 'com.example.myapp' # Optional: if app is already installed
# options.app_activity = '.MainActivity'    # Optional: if app is already installed

# 2. Initialize the Driver (This connects to the Appium Server)
# Note: Appium 2.0 usually runs on http://127.0.0.1:4723 without /wd/hub
driver = webdriver.Remote('http://127.0.0.1:4723', options=options)

# Set a default wait time for finding elements (e.g., 10 seconds)
driver.implicitly_wait(10)

try:
    # 3. Your Test Logic Goes Here
    print("App launched successfully!")
    
    # Example: Find an element by ID and click it
    # element = driver.find_element(AppiumBy.ID, "com.example.myapp:id/login_button")
    # element.click()

finally:
    # 4. Clean up
    if driver:
        driver.quit()
