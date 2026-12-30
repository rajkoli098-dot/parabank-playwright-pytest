import re
from dataclasses import replace
from decimal import Decimal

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

def test_tc_reg_03_passwords_differ(page: Page):
    login_page = LoginPage(page)
    register_page = RegisterPage(page)
    login_page.open()
    customer = new_customer()
    register_page.click_register_link()
    expect(register_page.heading).to_be_visible()
    register_page.fill_form(customer, "Abcfr@7168")
    register_page.click_register_button()
    total_errors = register_page.error_messages_rows
    expect(total_errors).to_have_count(1)
    expected_error_text = ["Passwords did not match."]
    expect(total_errors).to_have_text(expected_error_text)

def test_tc_reg_04_username_taken(page: Page):
    login_page = LoginPage(page)
    register_page = RegisterPage(page)
    login_page.open()
    base_page = BasePage(page)
    first = new_customer()
    second = replace(new_customer(), username=first.username)
    register_page.click_register_link()
    expect(register_page.heading).to_be_visible()
    register_page.fill_form(first)
    register_page.click_register_button()
    base_page.logout()
    register_page.click_register_link()
    expect(register_page.heading).to_be_visible()
    register_page.fill_form(second)
    register_page.click_register_button()
    total_errors = register_page.error_messages_rows
    expect(total_errors).to_have_count(1)
    expected_error_text = ["This username already exists."]
    expect(total_errors).to_have_text(expected_error_text)

def test_tc_reg_05_first_account_and_balance(page: Page):
    login_page = LoginPage(page)
    register_page = RegisterPage(page)
    customer = new_customer()
    login_page.open()
    register_page.click_register_link()
    expect(register_page.heading).to_be_visible()
    register_page.fill_form(customer)
    register_page.click_register_button()
    expect(register_page.welcome_username).to_have_text(f"Welcome {customer.username}")
    account_overview = AccountsOverviewPage(page)
    account_overview.click_accounts_overview_link()
    expect(account_overview.heading).to_be_visible()
    expect(account_overview.accounts_row).to_have_count(1)
    expect(account_overview.balance_row).to_have_text("$100.00")
    expect(account_overview.total_balance).to_have_text("$100.00")