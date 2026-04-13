import re
from playwright.sync_api import sync_playwright, expect
import time


with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://dna-preprod.hashedin.com/pursuits")

    page.get_by_role("button", name="Login using SSO").click()
    page.get_by_role("textbox", name="username").fill("hashedintestuser108")
    page.get_by_role("textbox", name="password").fill("Hashedintestuser108@12345")
    page.get_by_role("button", name="submit").click()

    page.wait_for_url("**/pursuits*", timeout=60000)
    page.wait_for_load_state("networkidle")
    page.wait_for_timeout(3000)

     # Close cookie popup
    try:
        page.locator("button[aria-label='Close'], button:has-text('×')").first.click(timeout=3000)
        print("Cookie popup closed")
    except:
        print("Cookie popup not visible")

    #click on left panel
    page.locator("//button[@class='_menuItem_1tt27_90']").click() 

    #click on create pursuit option 
    page.locator("//div[normalize-space()='Create Pursuit']").click()

    # Validate bottom buttons are displayed
    cancel_button = page.get_by_role("button", name="Cancel", exact=True)
    create_button = page.get_by_role("button", name="Create", exact=True)

    expect(cancel_button).to_be_visible(timeout=10000)
    expect(create_button).to_be_visible(timeout=10000)

    print("Validated: Cancel button is displayed")
    print("Validated: Create button is displayed")

    #click on create button on create pursuit page
    create_button.click()
    page.wait_for_timeout(1500)

    error_fields = page.locator("//div[@class='ant-form-item-explain-error']")
    error_count = error_fields.count()

    print("Errored field count:", error_count)
    assert error_count == 9, f"Expected 9 errors, but found {error_count}"

    #click on Add New client button and add client
    page.locator("//span[normalize-space()='Add New Client']").click()

    page.get_by_placeholder("Add New Client").fill("Avinash")

    # select industry
    industry_input = page.locator("#rc_select_14")
    industry_input.wait_for(state="visible")
    industry_input.click()

    # Wait for dropdown and click exact visible option
    industry_dd = page.locator("//div[@title='Consumer']")
    industry_dd.wait_for(state="visible")
    industry_dd.click()

    #select sector
    sector_input = page.locator("//input[@id='rc_select_15']")
    sector_input.wait_for(state="visible")
    sector_input.click()

    # Wait for dropdown and click exact visible option
    sector_dd = page.locator("//div[@title='Automotive, Transportation']")
    sector_dd.wait_for(state="visible")
    sector_dd.click()
    
    #click on save
    page.locator("//span[normalize-space()='Save']").click()
    page.wait_for_timeout(1500)

    #Fill all the details
    page.locator("//input[@placeholder='Enter pursuit name']").fill("pursuit_101")
    page.locator("//input[@id='rc_select_8']").click()
    page.locator("//div[@title='Assets']").click()

    page.locator("//input[@aria-controls='rc_select_9_list']").click()
    page.locator("//div[@title='Test Automation']").click()

    page.locator("//input[@id='rc_select_10']").fill("India")
    page.locator("//div[@title='India']").click()

    page.locator("//input[@id='rc_select_13']").click()
    page.locator("//div[@title='NA']").click()

    #select date
    page.locator("//input[@placeholder='Start date']").click()
    page.locator("//td[@title='2026-04-17']").click()
    page.locator("//td[@title='2026-05-30']").click()
    page.get_by_role("button", name="Done").click()


    page.locator("//input[@placeholder='Enter jupiter ID']").fill("jupiter_101")
    page.locator("//span[normalize-space()='Create']").click()

    page.wait_for_timeout(2000)

    # generic success message validation
    success_msg = page.locator("text='New pursuit is created'")
    expect(success_msg).to_be_visible()
    expect(success_msg).to_have_text("New pursuit is created")

    browser.close()

