from playwright.sync_api import Page

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.welcome_text = page.locator("//p[@class='smallText']")
        self.menu_links = page.locator("//div[@id='leftPanel']").get_by_role("link")
        self.logout_link = page.get_by_role("link", name="Log Out")

    def logout(self):
        self.logout_link.click()