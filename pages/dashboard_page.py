from playwright.sync_api import expect

class Dashboard:
    def __init__(self,page):
        self.page =page
    def test_dashboard_validation(self):
        categories =["All", "New", "In progress", "Cancelled", "Won", "Deferred"]
        for category in categories:

            expect (self.page.locator(".ant-card", has_text=category)).to_be_visible()
            card = self.page.locator(".ant-card", has_text=category)
            count_text = card.locator("span").nth(1).text_content()
            print(f"{category} count is:", count_text)

    def profile_icon(self):
    #click on user profile
        self.page.locator("//span[@class='user-profile-trigger-name false']").click()

    # Validate user email
        user_email = self.page.locator("//p[@class='user-profile-meta']").first
        email_id = user_email.text_content()
        print("Username : ", email_id)

    def notifications_icon(self):
        self.page.get_by_role("button", name="Notifications").click()
        self.page.wait_for_timeout(1000)
        expect(self.page.get_by_role("button", name="Notifications")).to_be_visible() 

    def applications_icon(self):
        self.page.get_by_role("button", name="Apps").click()
        self.page.wait_for_timeout(1000)
        expect(self.page.get_by_role("button", name="Apps")).to_be_visible()

    def left_panel(self):
        self.page.get_by_role("button", name="Expand menu").click()
        # self.page.locator("div._menuItemsContainer_1tt27_100")
        self.page.wait_for_timeout(1000)
        sidebar=self.page.locator("aside")
        expect(sidebar.get_by_role("button", name="Collapse")).to_be_visible()
        expect(sidebar.get_by_role("button", name="Demand Pursuits")).to_be_visible()
        expect(sidebar.get_by_role("button", name="Create Pursuit")).to_be_visible()
 