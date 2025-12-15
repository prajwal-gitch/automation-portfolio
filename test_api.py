from playwright.sync_api import Playwright, expect

def test_get_user(playwright: Playwright):
    # 1. Create the API Request Context (The "Phone" to call the API)
    api_request = playwright.request.new_context(
        base_url="https://reqres.in"
    )

    # 2. Send the Request (GET /api/users/2)
    # We are asking: "Who is user number 2?"
    response = api_request.get("/api/users/2")

    # 3. VERIFY STATUS (Is the API working?)
    # 200 means "OK". 404 means "Not Found". 500 means "Server Error".
    expect(response).to_be_ok()
    
    # 4. VERIFY DATA (Did we get the right person?)
    data = response.json()
    print(f"API Replied: {data}") # Print what we got
    
    # Check if the first_name is "Janet"
    assert data["data"]["first_name"] == "Janet"
    assert data["data"]["last_name"] == "Weaver"