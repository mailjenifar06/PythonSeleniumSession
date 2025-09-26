from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
import time


driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.implicitly_wait(5)
driver.maximize_window()

driver.get("https://www.ebay.com/")

main_window = driver.current_window_handle

links = driver.find_elements(By.CSS_SELECTOR, "span.gh-nav-link")[:4]#Click 4 links that open in new windows or tabs
print (len(links))

actions = ActionChains(driver)

# Open links in new tabs using Control+Click (Command+Click on Mac)
for l in links:
    actions.key_down(u'\ue009').click(l).key_up(u'\ue009').perform()  # u'\ue009' is Ctrl key
    time.sleep(1)

time.sleep(3)  # Wait for all tabs to load

# Switch to each window and validate
all_windows = driver.window_handles

for a in all_windows:
    driver.switch_to.window(a)
    time.sleep(1)
    print("-----")
    print("Title:", driver.title)
    print("URL:", driver.current_url)



# Optional: Go back to main window
driver.switch_to.window(main_window)
time.sleep(3)
driver.quit()



