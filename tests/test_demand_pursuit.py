from pages.loginpage import LoginPage
from pages.demand_pursuit import DemandPursuitPage
from utils.config import USERNAME, PASSWORD, CNAME

def test_demandPursuite(page):
    login = LoginPage(page)
    login.navigate()
    login.login(USERNAME, PASSWORD)
    login.is_logged_in()

    demand = DemandPursuitPage(page)
    demand.updateStatus(CNAME)