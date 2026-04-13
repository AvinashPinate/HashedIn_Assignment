from playwright.sync_api import expect
class DemandPursuitPage:

    def __init__(self, page):
        self.page = page

    def updateStatus(self, cName):
        #  search name
        self.page.locator('//span[@class="anticon anticon-search pursuit-search-icon"]').click()
        self.page.locator("input[placeholder='Search Client, Pursuit, JupiterID']").fill(cName)
        self.page.wait_for_timeout(5000)
        row = self.page.locator("tr.ant-table-row", has_text=f"{cName}")
        expect(row).to_be_visible()
        row.click()
        self.page.wait_for_timeout(5000)

        # Edit button 
        edit_btn = self.page.get_by_role("button", name="Edit team details")
        expect(edit_btn).to_be_visible()
        edit_btn.click()
        self.page.wait_for_timeout(5000)

        modal = self.page.locator(".ant-modal-content").filter(has_text="Change Pursuit Status").first
        expect(modal).to_be_visible()

        status_dropdown = modal.locator(".ant-select-selector").first
        expect(status_dropdown).to_be_visible()
        status_dropdown.click()

        # Pursuit Won
        option = self.page.locator(".ant-select-item-option-content", has_text="Pursuit Won").first
        expect(option).to_be_visible()
        option.click()

        # update status click
        self.page.get_by_role("button", name="Update pursuit status").click()
        # expect(update_btn).to_be_visible()
        # update_btn.click()
        self.page.wait_for_timeout(5000)

        # Edit Reference
        edit_ref = self.page.get_by_role("button", name="Edit Reference")
        expect(edit_ref).to_be_visible()
        edit_ref.click()
        self.page.wait_for_timeout(1500)
        # modal = self.page.locator(".ant-modal css-468pzu sc-fifgRQ dxvzvq").filter(has_text="Edit Reference").first
        # expect(modal).to_be_visible()
        ref=self.page.locator('//div[contains(@data-placeholder,"reference details")]')
        ref.click()
        ref.fill("Test_reference")
        self.page.locator("//div[@class='sc-dSCufm ixJgob']//span[contains(text(),'Update')]").click()

        # self.page.locator("input[placeholder='Please provide the reference details']").click()
        # self.page.locator("input[placeholder='Please provide the reference details']").fill("check new Description")
        self.page.wait_for_timeout(5000)

        #Edit Description
        edit_desc = self.page.get_by_role("button", name="Edit Description")
        expect(edit_desc).to_be_visible()
        edit_desc.click()
        self.page.wait_for_timeout(1500)
        desc=self.page.locator('//div[contains(@data-placeholder,"brief description")]')
        desc.click()
        desc.fill("test_description")
        self.page.locator("//div[@class='sc-ddjGPF iSgHGy']//span[contains(text(),'Update')]").click()

        #Comments
        add_comment = self.page.locator('//textarea[@placeholder="Add a comment..."]')
        add_comment.click()
        add_comment.fill("All Done No changes")
        self.page.get_by_role("button", name="Post").click()
        self.page.wait_for_timeout(1500)

        # Navigate to Demand
        self.page.get_by_role("button", name="Expand menu").click()
        self.page.get_by_role("button", name="Demand Pursuits").click()
        self.page.wait_for_timeout(1000)

        self.page.locator("//img[@alt='Won icon']")




 