from playwright.sync_api import Playwright, expect

def test_safe_todo(playwright: Playwright):
    # We are using JSONPlaceholder which NEVER blocks anyone
    api_context = playwright.request.new_context(
        base_url="https://jsonplaceholder.typicode.com"
    )
    
    print("--- Sending Request to JSONPlaceholder ---")
    response = api_context.get("/todos/1")
    
    expect(response).to_be_ok()
    
    data = response.json()
    print(f"--- DATA RECEIVED: {data} ---")
    
    assert data["id"] == 1