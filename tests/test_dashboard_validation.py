from pages.loginpage import LoginPage
from pages.dashboard_page import Dashboard
from utils.config import USERNAME, PASSWORD

def test_dashboard_validation(page):
    login = LoginPage(page)
    login.navigate()
    login.login(USERNAME, PASSWORD)
    login.is_logged_in()

    dashboard= Dashboard(page)
    dashboard.test_dashboard_validation()
    dashboard.notifications_icon()
    dashboard.applications_icon()
    dashboard.left_panel()
    dashboard.profile_icon()
 