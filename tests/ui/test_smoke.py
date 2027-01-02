import re
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage


def test_smk_01_home_page_opens(page: Page):
    page.goto("https://parabank.parasoft.com/parabank/index.htm")
    expect(page).to_have_title(re.compile("ParaBank"))

def test_smk_02_login_panel_is_complete(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    expect(login_page.username).to_be_visible()
    expect(login_page.password).to_be_visible()
    expect(login_page.login_button).to_be_visible()

def test_smk_03_register_link_works(page: Page):
    page.goto("https://parabank.parasoft.com/parabank/index.htm")
    page.get_by_role("link", name="Register").click()
    expect(page.get_by_role("heading", name="Signing up is easy!")).to_be_visible()

def test_smk_04_admin_page_shows_loan_settings(page: Page):
    page.goto("https://parabank.parasoft.com/parabank/index.htm")
    page.get_by_role("link", name="Admin Page").click()
    expect(page.get_by_text("Loan Provider:")).to_be_visible()
    expect(page.get_by_text("Loan Processor:")).to_be_visible()
