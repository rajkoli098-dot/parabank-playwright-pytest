import re
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.base_page import BasePage
from pages.accounts_overview_page import AccountsOverviewPage
from pages.register_page import RegisterPage
from utils.data_factory import new_customer

def test_tc_reg_01_register_a_new_customer(page: Page):
    login_page = LoginPage(page)
    base_page = BasePage(page)
    accounts_overview = AccountsOverviewPage(page)
    register_page = RegisterPage(page)
    customer = new_customer()
    login_page.open()
    register_page.click_register_link()
    expect(register_page.heading).to_be_visible()
    register_page.fill_form(customer)
    register_page.click_register_button()
    expect(register_page.welcome_username).to_have_text(f"Welcome {customer.username}")
    expect(register_page.message_successful).to_have_text("Your account was created successfully. You are now logged in.")

