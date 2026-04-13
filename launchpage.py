from playwright.sync_api import sync_playwright
import time
from playwright.sync_api import expect

with sync_playwright() as playwright:

    #launch browser
    browser = playwright.chromium.launch(headless=False)

    #create a new page
    page = browser.new_page()

    #visit a url
    page.goto("https://dna-preprod.hashedin.com/pursuits")

    #print the page title
    # print(page.title())

    # heading = page.get_by_role("heading",name = "Login to continue")
    # heading.highlight()

    #click on login with SSO button link
    # page.locator("//button[@type='button']").click()
    page.get_by_role("button", name = "Login using SSO").click()

    #print the page URL
    print("URL:", page.url)

    #sign in with username and password
    page.get_by_role("textbox", name = "username").fill("hashedintestuser108")
    page.get_by_role("textbox", name = "password").fill("Hashedintestuser108@12345")
    page.get_by_role("button", name="submit").click()

    #wait for page load
    # page.wait_for_url("**/pursuits/")
    # page.wait_for_load_state("networkidle")
    page.wait_for_timeout(20000)
    print("Home page :", page.title())

    #close popup

    cookie_close = page.locator("button[aria-label='Close']").first
    if cookie_close.is_visible():
        cookie_close.click()

    # #wait for Demand pursuits page to be visible
    # # expect(page.locator("//h2[@class='sc-fqkvVO jxIJWU']")).to_be_visible()

    #click on Home page
    page.locator("//img[@alt='All icon']").click

    heading_text = page.locator("//h2[normalize-space()='Demand Pursuits']").text_content()
    print(heading_text)
    assert heading_text == "Demand Pursuits"


    # time.sleep(50)

    browser.close()



