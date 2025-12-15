import os
from playwright.sync_api import sync_playwright

print("--- STEP 1: Script has started! ---")

def test_login_success():
    try:
        print("--- STEP 2: Launching Playwright... ---")
        with sync_playwright() as p:
            print("--- STEP 3: Launching Chromium Browser... ---")
            # We add a generic timeout to stop it from freezing
            browser = p.chromium.launch(headless=False, slow_mo=1000) 
            page = browser.new_page()

            print("--- STEP 4: Navigating to website... ---")
            page.goto("https://www.saucedemo.com/")
            
            print("--- STEP 5: Browser is OPEN. Look for it! ---")
            page.fill("#user-name", "standard_user")
            page.fill("#password", "secret_sauce")
            page.click("#login-button")

            if "inventory" in page.url:
                print("✅ SUCCESS: Login worked!")
            
            print("--- STEP 6: Closing in 5 seconds... ---")
            page.wait_for_timeout(5000)
            browser.close()
            
    except Exception as e:
        print("\n❌ ERROR FOUND:")
        print(e)

if __name__ == "__main__":
    test_login_success()