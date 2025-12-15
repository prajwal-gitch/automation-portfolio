from playwright.sync_api import Page, expect

def test_login_failure(page: Page):
    # Go to the site
    page.goto("https://www.saucedemo.com/")

    # Fill in bad login info
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("wrong_password")
    page.get_by_role("button", name="Login").click()

    # Check for the error message
    expect(page.get_by_text("Epic sadface")).to_be_visible()