import re
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.base_page import BasePage
from pages.accounts_overview_page import AccountsOverviewPage
from pages.register_page import RegisterPage
from utils.data_factory import new_customer

def test_tc_reg_01_register_a_new_customer(page: Page):
    login_page = LoginPage(page)
    register_page = RegisterPage(page)
    customer = new_customer()
    login_page.open()
    register_page.click_register_link()
    expect(register_page.heading).to_be_visible()
    register_page.fill_form(customer)
    register_page.click_register_button()
    expect(register_page.welcome_username).to_have_text(f"Welcome {customer.username}")
    expect(register_page.message_successful).to_have_text("Your account was created successfully. You are now logged in.")

def test_tc_reg_02_empty_form(page: Page):
    login_page = LoginPage(page)
    register_page = RegisterPage(page)
    login_page.open()
    register_page.click_register_link()
    expect(register_page.heading).to_be_visible()
    register_page.click_register_button()
    total_errors = register_page.error_messages_rows
    expect(total_errors).to_have_count(10)
    expected_error_text = ["First name is required.", "Last name is required.", "Address is required.",
                           "City is required.", "State is required.", "Zip Code is required.",
                           "Social Security Number is required.", "Username is required.", "Password is required.",
                           "Password confirmation is required."]
    expect(total_errors).to_have_text(expected_error_text)