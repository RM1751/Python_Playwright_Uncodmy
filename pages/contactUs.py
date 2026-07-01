from config import BASE_URL

class Contact:
    def __init__(self, page):
        self.page = page
        self.contact_url = BASE_URL + "contact-us/"
        
        # Locators (visible elements only)
        self.name_field = page.locator("input[name='name']:visible")
        self.email_field = page.locator("input.form-control.email-input:visible")
        self.company_field = page.locator("input[name='company']:visible")
        self.service_dropdown = page.locator("select[name='service']:visible")
        self.phone_field = page.locator("input[name='phone']:visible")
        self.message_field = page.locator("textarea[name='message']:visible")
        self.submit_btn = page.locator("input[name='contact']:visible")

    def open_contact_page(self):
        self.page.goto(self.contact_url)
        self.page.wait_for_load_state("domcontentloaded")
        

    def fill_all_fields(self):
        self.name_field.wait_for(state="visible", timeout=5000)
        self.name_field.fill("Ravi Sharma")
        self.email_field.fill("ravi.testing@gmail.com")
        self.company_field.fill("Trank Technologies")
        self.phone_field.fill("9311397535")
        self.message_field.fill("This is a test message from automation")
        self.service_dropdown.select_option(label="Web Development")

    def click_submit(self):
        self.submit_btn.click()