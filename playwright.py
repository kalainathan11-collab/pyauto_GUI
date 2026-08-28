from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.accuweather.com/en/in/bengaluru/204108/weather-forecast/204108")
    page.wait_for_timeout(5000)  # Wait for 5 seconds to ensure the page loads completely
    page.screenshot(path="weather_screenshot.png")  # Take a screenshot of the weather page
    browser.close()