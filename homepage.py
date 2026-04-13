# import re
# import time
# from playwright.sync_api import sync_playwright, expect

# EXPECTED_CATEGORIES = ["All", "New", "In progress", "Cancelled", "Won", "Deferred"]

# def close_cookie_popup(page):
#     dialog = page.get_by_text("Here’s how we use cookies", exact=False)

#     try:
#         if dialog.is_visible(timeout=3000):
#             close_selectors = [
#                 "button[aria-label='Close']",
#                 "button:has-text('×')",
#                 "button:has-text('✕')"
#             ]

#             for selector in close_selectors:
#                 try:
#                     btn = page.locator(selector).first
#                     if btn.is_visible(timeout=2000):
#                         btn.click(force=True, timeout=3000)
#                         page.wait_for_timeout(1000)
#                         print("Cookie popup closed")
#                         return
#                 except Exception:
#                     pass

#             page.keyboard.press("Escape")
#             page.wait_for_timeout(1000)
#             print("Tried closing popup with Escape")
#     except Exception:
#         print("Cookie popup not visible")

# with sync_playwright() as p:
#     browser = p.chromium.launch(headless=False)
#     page = browser.new_page()
#     page.goto("https://dna-preprod.hashedin.com/pursuits")

#     print("Home page title:", page.title())

#     page.get_by_role("button", name="Login using SSO").click()
#     page.get_by_role("textbox", name="username").fill("hashedintestuser108")
#     page.get_by_role("textbox", name="password").fill("Hashedintestuser108@12345")
#     page.get_by_role("button", name="submit").click()

#     # time.sleep(60)

#     page.wait_for_url("**/pursuits*", timeout=60000)
#     page.wait_for_load_state("networkidle")
#     page.wait_for_timeout(3000)

#     close_cookie_popup(page)

#     heading = page.get_by_text("Demand Pursuits", exact=False)
#     expect(heading).to_be_visible(timeout=15000)
#     print("Heading validated: Demand Pursuits")

#     for category in EXPECTED_CATEGORIES:
#         locator = page.get_by_text(re.compile(rf"^{re.escape(category)}$", re.IGNORECASE)).first
#         expect(locator).to_be_visible(timeout=10000)
#         print(f"Category validated: {category}")

#     browser.close()


import re
from playwright.sync_api import sync_playwright, expect

EXPECTED_CATEGORIES = ["All", "New", "In Progress", "Cancelled", "Won", "Deferred"]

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

    # Validate heading
    expect(page.get_by_text("Demand Pursuits", exact=False)).to_be_visible(timeout=15000)
    print("Heading validated: Demand Pursuits")

    # Validate categories and print counts
    for category in EXPECTED_CATEGORIES:
        label = page.get_by_text(category, exact=True).first
        expect(label).to_be_visible(timeout=10000)

        tab_text = label.locator(
            "xpath=ancestor::*[@role='tab' or self::button or self::div][1]"
        ).inner_text()

        count = re.search(r"\d+", tab_text)
        if count:
            print(f"{category}: {count.group()} cards")
        else:
            raise AssertionError(f"Count not displayed for {category}")
        

    # #click on user profile
    page.locator("//span[@class='user-profile-trigger-name false']").click()

    # Validate user email
    user_email = page.locator("//p[@class='user-profile-meta']").first
    email_id = user_email.text_content()
    print("Username : ", email_id)

    #click on Notofication Icon
    notification_icon = page.locator("//button[@aria-label='Notifications']")
    expect(notification_icon).to_be_visible(timeout=10000)
    notification_icon.click()
    print("Notifications option is available and clicked")

    #click on App Icon
    apps_icon = page.locator("//button[@aria-label='Apps']")
    expect(apps_icon).to_be_visible(timeout=10000)
    apps_icon.click()
    print("Applications option is available and clicked")

    #click on left panel
    page.locator("//button[@class='_menuItem_1tt27_90']").click() 

    left_panel = page.locator("//div[@class='_menuItemsContainer_1tt27_100']")
 
    for button_name in ["Collapse menu", "Demand Pursuits", "Create Pursuit"]:
        button = left_panel.get_by_role("button", name=button_name)
        expect(button).to_be_visible()
        print(f"{button_name} is Available")



    browser.close()