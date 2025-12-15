from playwright.sync_api import sync_playwright

def test_login_failure():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=1000)
        page = browser.new_page()
        page.goto("https://www.saucedemo.com/")

        # MODERN LOCATORS (The "New Way")
        # We find elements by what they "do" or "say", not their ID.
        print("1. Entering valid user...")
        page.get_by_placeholder("Username").fill("standard_user")
        
        print("2. Entering WRONG password...")
        page.get_by_placeholder("Password").fill("wrong_password_123")
        
        print("3. Clicking Login...")
        page.get_by_role("button", name="Login").click()

        # THE TEST: We expect an error message.
        # We look for text that contains "Epic sadface"
        error_message = page.get_by_text("Epic sadface")
        
        if error_message.is_visible():
            print("✅ TEST PASSED: The system correctly blocked the login.")
        else:
            print("❌ TEST FAILED: No error message appeared!")

        browser.close()

if __name__ == "__main__":
    test_login_failure()