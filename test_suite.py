import re
from playwright.sync_api import Page, expect

# TEST 1: The Happy Path
def test_login_success(page: Page):
    # Setup is done automatically by the 'page' argument!
    
    page.goto("https://www.saucedemo.com/")
    
    # Actions
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    
    # Assertion (The "New Approach" way using expect)
    # This waits automatically if the page is slow!
    expect(page).to_have_url(re.compile("inventory"))

# TEST 2: The Sad Path
def test_login_failure(page: Page):
    page.goto("https://www.saucedemo.com/")
    
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("wrong_pass")
    page.get_by_role("button", name="Login").click()
    
    # Check for error
    expect(page.get_by_text("Epic sadface")).to_be_visible()