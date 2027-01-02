from playwright.sync_api import Page, expect
from utils.data_factory import Customer


class RegisterPage:

    def __init__(self, page: Page):
        self.page = page
        self.register_link = page.get_by_role("link", name="Register")
        self.heading = page.get_by_role("heading", name="Signing up is easy!")
        self.first_name = page.locator("//input[@name='customer.firstName']")
        self.last_name = page.locator("//input[@name='customer.lastName']")
        self.address = page.locator("//input[@name='customer.address.street']")
        self.city = page.locator("//input[@name='customer.address.city']")
        self.state = page.locator("//input[@name='customer.address.state']")
        self.zip_code = page.locator("//input[@name='customer.address.zipCode']")
        self.phone = page.locator("//input[@name='customer.phoneNumber']")
        self.ssn = page.locator("//input[@name='customer.ssn']")
        self.username = page.locator("//input[@name='customer.username']")
        self.password = page.locator("//input[@name='customer.password']")
        self.confirm_password = page.locator("//input[@name='repeatedPassword']")
        self.register_button = page.get_by_role("button", name="Register")
        self.welcome_username = page.locator("//h1[@class='title']")
        self.message_successful = page.locator("//h1[@class='title']/following-sibling::p")
        self.error_messages_rows = page.locator("//tbody/tr/td[03]/span")

    def click_register_link(self):
        self.register_link.click()

    def fill_form(self, customer: Customer, confirm: str | None = None):
        self.first_name.fill(customer.first_name)
        self.last_name.fill(customer.last_name)
        self.address.fill(customer.street)
        self.city.fill(customer.city)
        self.state.fill(customer.state)
        self.zip_code.fill(customer.zip_code)
        self.phone.fill(customer.phone)
        self.ssn.fill(customer.ssn)
        self.username.fill(customer.username)
        self.password.fill(customer.password)
        if confirm is None:
            self.confirm_password.fill(customer.password)
        else:
            self.confirm_password.fill(confirm)

    def click_register_button(self):
        self.register_button.click()

    def errors_received(self, error_count=10, expected_error_text=None):
        if expected_error_text is None:
            expected_error_text = []
        total_errors = self.error_messages_rows
        expect(total_errors).to_have_count(error_count)
        expect(total_errors).to_have_text(expected_error_text)


    


