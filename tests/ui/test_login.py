import re
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.base_page import BasePage
from pages.accounts_overview_page import AccountsOverviewPage

def test_login_01_valid_login(page: Page):
    login_page = LoginPage(page)
    base_page = BasePage(page)
    accounts_overview = AccountsOverviewPage(page)
    login_page.open()
    expect(page).to_have_title(re.compile("ParaBank"))
    login_page.login("john", "demo")
    expect(accounts_overview.heading).to_be_visible()
    expect(base_page.welcome_text).to_have_text("Welcome John Smith")

def test_login_02_wrong_password(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("john", "wrong_one")
    expect(login_page.error).to_be_visible()
    expect(login_page.error_message).to_have_text("The username and password could not be verified.")

def test_login_03_both_fields_empty(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("", "")
    expect(login_page.error).to_be_visible()
    expect(login_page.error_message).to_have_text("Please enter a username and password.")

def test_login_04_empty_password(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("john", "")
    expect(login_page.error).to_be_visible()
    expect(login_page.error_message).to_have_text("Please enter a username and password.")

def test_login_05_password_is_masked(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.username.fill("john")
    login_page.password.fill("demo")
    expect(login_page.password).to_have_attribute("type", "password")

def test_login_06_logout_ends_the_session(page: Page):
    login_page = LoginPage(page)
    account_overview = AccountsOverviewPage(page)
    base_page = BasePage(page)
    login_page.open()
    login_page.login("john", "demo")
    expect(account_overview.heading).to_be_visible()
    expect(account_overview.account_table).to_be_visible()
    expect(base_page.welcome_text).to_have_text("Welcome John Smith")
    base_page.logout()
    page.goto("https://parabank.parasoft.com/parabank/overview.htm")
    expect(account_overview.heading).not_to_be_visible()
    expect(account_overview.account_table).not_to_be_visible()
    expect(login_page.username).to_be_visible()

def test_login_07_spaces_around_the_username(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(" john ", "demo")
    expect(login_page.error).to_be_visible()
    expect(login_page.error_message).to_have_text("The username and password could not be verified.")

def test_nav_01_account_services_menu(page: Page):
    login_page = LoginPage(page)
    base_page = BasePage(page)
    accounts_overview = AccountsOverviewPage(page)
    login_page.open()
    login_page.login("john", "demo")
    expect(accounts_overview.heading).to_be_visible()
    expect(base_page.welcome_text).to_have_text("Welcome John Smith")
    total_links = base_page.menu_links
    expect(total_links).to_have_count(8)
    expected_link_text = ["Open New Account", "Accounts Overview", "Transfer Funds", "Bill Pay", "Find Transactions", "Update Contact Info", "Request Loan", "Log Out"]
    expect(total_links).to_have_text(expected_link_text)


