from utils.config import BASE_URL
from playwright.sync_api import expect

class LoginPage:

    def __init__(self, page):
        self.page = page

    def navigate(self):
        self.page.goto(BASE_URL)

    def login(self, username, password):

        #click on login with SSO button link
        self.page.get_by_role("button", name = "Login using SSO").click()

        #sign in with username and password
        self.page.get_by_role("textbox", name = "username").fill(username)
        self.page.get_by_role("textbox", name = "password").fill(password)
        self.page.get_by_role("button", name="submit").click()
        self.page.wait_for_timeout(15000)
        
        cookie_close = self.page. locator(".onetrust-close-btn-handler:visible")
        if cookie_close.is_visible():
            cookie_close.click()

    def is_logged_in(self):

        #click on Home page
        self.page.locator("//img[@alt='All icon']").click

        heading_text = self.page.locator("//h2[normalize-space()='Demand Pursuits']").text_content()
        print(heading_text)
        assert heading_text == "Demand Pursuits"

    def logout_button(self):

        #click on logout_button
        self.page.locator("//span[@class='user-profile-trigger-name false']").click()
        self.page.get_by_text("Logout", exact=True).click()
        self.page.wait_for_timeout(15000)

    def is_logged_out(self):
        login_button = self.page.get_by_role("button", name="Login using SSO")
        expect(login_button).to_be_visible(timeout=10000)

        

