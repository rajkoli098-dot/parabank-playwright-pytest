from playwright.sync_api import Page

class AccountsOverviewPage:
    def __init__(self, page: Page):
        self.page = page
        self.heading = page.get_by_role("heading", name="Accounts Overview")
        self.account_table = page.locator("//table[@id='accountTable']")
        self.accounts_overview_link = page.get_by_role("link",  name="Accounts Overview")
        self.accounts_row = page.locator("//tr/td/a")
        self.balance_row = page.locator("//tbody/tr[1]/td[2]")
        self.total_balance = page.locator("//tr/td/b[text()='Total']/ancestor::tr/td[2]/b")

    def click_accounts_overview_link(self):
        self.accounts_overview_link.click()