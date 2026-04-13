from playwright.sync_api import sync_playwright
from pages.loginpage import LoginPage
from pages.create_pursuit import PursuitsPage
from utils.config import USERNAME, PASSWORD


def test_create_pursuit(page):
    login_page = LoginPage(page)
    pursuits_page = PursuitsPage(page)


    login_page.navigate()
    login_page.login(USERNAME, PASSWORD)

    pursuits_page.open_create_pursuit_page()
    pursuits_page.validate_bottom_buttons()
    pursuits_page.validate_mandatory_field_errors()
    pursuits_page.add_new_client()

    pursuits_page.fill_pursuit_form(
        pursuit_name="pursuit_101",
        country="India",
        jupiter_id="jupiter_101"
    )

    pursuits_page.create_pursuit()
    pursuits_page.validate_success_message()