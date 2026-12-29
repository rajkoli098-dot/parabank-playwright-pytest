from playwright.sync_api import Page

class AccountsOverviewPage:
    def __init__(self, page: Page):
        self.page = page
        self.heading = page.get_by_role("heading", name="Accounts Overview")
        self.account_table = page.locator("//table[@id='accountTable']")