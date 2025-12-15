import re
from playwright.sync_api import Page, expect

def test_wiki_search(page: Page):
    # 1. Go to Wikipedia
    page.goto("https://www.wikipedia.org/")
    
    # 2. Perform the Search (Your generated steps)
    page.get_by_role("searchbox", name="Search Wikipedia").click()
    page.get_by_role("searchbox", name="Search Wikipedia").fill("Software testing")
    page.get_by_role("button", name="Search").click() 
    
    # 3. VERIFICATION (The most important part)
    # We check if the big heading <h1> says "Software testing"
    expect(page.get_by_role("heading", name="Software testing").first).to_be_visible()