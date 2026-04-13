from pages.loginpage import LoginPage
from utils.config import USERNAME, PASSWORD

def test_login(page):
    login = LoginPage(page)
    login.navigate()
    login.login(USERNAME, PASSWORD)
    login.is_logged_in()