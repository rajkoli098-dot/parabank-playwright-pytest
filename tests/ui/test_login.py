import re
from playwright.sync_api import Page, expect

def test_login_01_valid_login(page: Page):
    page.goto("https://parabank.parasoft.com/parabank/index.htm")
    expect(page).to_have_title(re.compile("ParaBank"))
    page.locator("//input[@name='username']").fill("john")
    page.locator("//input[@name='password']").fill("demo")
    page.get_by_role("button", name="Log In").click()
    expect(page.get_by_role("heading", name="Accounts Overview")).to_be_visible()
    expect(page.locator("//p[@class='smallText']")).to_have_text("Welcome John Smith")

def test_login_02_wrong_password(page: Page):
    page.goto("https://parabank.parasoft.com/parabank/index.htm")
    expect(page).to_have_title(re.compile("ParaBank"))
    page.locator("//input[@name='username']").fill("john")
    page.locator("//input[@name='password']").fill("wrong_one")
    page.get_by_role("button", name="Log In").click()
    expect(page.get_by_role("heading", name="Error!")).to_be_visible()
    expect(page.locator("//p[@class='error']")).to_have_text("The username and password could not be verified.")

def test_login_03_both_fields_empty(page: Page):
    page.goto("https://parabank.parasoft.com/parabank/index.htm")
    expect(page).to_have_title(re.compile("ParaBank"))
    page.get_by_role("button", name="Log In").click()
    expect(page.get_by_role("heading", name="Error!")).to_be_visible()
    expect(page.locator("//p[@class='error']")).to_have_text("Please enter a username and password.")

def test_login_04_empty_password(page: Page):
    page.goto("https://parabank.parasoft.com/parabank/index.htm")
    expect(page).to_have_title(re.compile("ParaBank"))
    page.locator("//input[@name='username']").fill("john")
    page.get_by_role("button", name="Log In").click()
    expect(page.get_by_role("heading", name="Error!")).to_be_visible()
    expect(page.locator("//p[@class='error']")).to_have_text("Please enter a username and password.")

def test_login_05_password_is_masked(page: Page):
    page.goto("https://parabank.parasoft.com/parabank/index.htm")
    expect(page).to_have_title(re.compile("ParaBank"))
    page.locator("//input[@name='username']").fill("john")
    page.locator("//input[@name='password']").fill("demo")
    expect(page.locator("//input[@name='password']")).to_have_attribute("type", "password")

def test_login_06_logout_ends_the_session(page: Page):
    page.goto("https://parabank.parasoft.com/parabank/index.htm")
    expect(page).to_have_title(re.compile("ParaBank"))
    page.locator("//input[@name='username']").fill("john")
    page.locator("//input[@name='password']").fill("demo")
    page.get_by_role("button", name="Log In").click()
    expect(page.get_by_role("heading", name="Accounts Overview")).to_be_visible()
    expect(page.locator("//table[@id='accountTable']")).to_be_visible()
    expect(page.locator("//p[@class='smallText']")).to_have_text("Welcome John Smith")
    page.get_by_role("link", name="Log Out").click()
    page.goto("https://parabank.parasoft.com/parabank/overview.htm")
    expect(page.get_by_role("heading", name="Accounts Overview")).not_to_be_visible()
    expect(page.locator("//table[@id='accountTable']")).not_to_be_visible()

def test_login_07_spaces_around_the_username(page: Page):
    page.goto("https://parabank.parasoft.com/parabank/index.htm")
    expect(page).to_have_title(re.compile("ParaBank"))
    page.locator("//input[@name='username']").fill(" john ")
    page.locator("//input[@name='password']").fill("demo")
    page.get_by_role("button", name="Log In").click()
    expect(page.get_by_role("heading", name="Error!")).to_be_visible()
    expect(page.locator("//p[@class='error']")).to_have_text("The username and password could not be verified.")

def test_nav_01_account_services_menu(page: Page):
    page.goto("https://parabank.parasoft.com/parabank/index.htm")
    expect(page).to_have_title(re.compile("ParaBank"))
    page.locator("//input[@name='username']").fill("john")
    page.locator("//input[@name='password']").fill("demo")
    page.get_by_role("button", name="Log In").click()
    expect(page.get_by_role("heading", name="Accounts Overview")).to_be_visible()
    expect(page.locator("//p[@class='smallText']")).to_have_text("Welcome John Smith")
    total_links = page.locator("//div[@id='leftPanel']").get_by_role("link")
    expect(total_links).to_have_count(8)
    expected_link_text = ["Open New Account", "Accounts Overview", "Transfer Funds", "Bill Pay", "Find Transactions", "Update Contact Info", "Request Loan", "Log Out"]
    expect(total_links).to_have_text(expected_link_text)


