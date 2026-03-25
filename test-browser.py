from playwright.sync_api import sync_playwright

def test_homepage():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        print("Opening Django website...")

        page.goto("http://127.0.0.1:8000")

        page.wait_for_load_state("load")

        content = page.text_content("body")

        print("Page content:", content)

        if "Django + Playwright Demo Working" in content:
            print("TEST PASSED: Homepage loaded successfully")
        else:
            print("TEST FAILED")

        browser.close()


test_homepage()