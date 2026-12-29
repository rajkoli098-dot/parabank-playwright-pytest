from playwright.sync_api import Page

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

    


