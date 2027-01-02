import pytest
from playwright.sync_api import Page, expect

from pages.accounts_overview_page import AccountsOverviewPage
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from utils.data_factory import Customer, new_customer

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {**browser_context_args, "viewport": {"width": 1366, "height": 768}}

@pytest.fixture
def new_user(page: Page) -> Customer:
    customer = new_customer()
    register_page = RegisterPage(page)
    LoginPage(page).open()
    register_page.click_register_link()
    register_page.fill_form(customer)
    register_page.click_register_button()
    expect(register_page.welcome_username).to_have_text(f"Welcome {customer.username}")
    return customer

@pytest.fixture
def logged_in_page(page: Page, new_user: Customer) -> Page:
    accounts_overview = AccountsOverviewPage(page)
    accounts_overview.click_accounts_overview_link()
    expect(accounts_overview.heading).to_be_visible()
    return page