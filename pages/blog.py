# ============================================================
# FILE: pages/blog.py
# ============================================================

from playwright.sync_api import expect
from config import BASE_URL


class Blog:

    def __init__(self, page):
        self.page = page

        # Blog page URL — using BASE_URL from config.py
        self.blog_url = BASE_URL + "blog/"

        # All 12 category locators
        self.app_development         = page.locator("//li[@class='cat-item cat-item-340']//a[normalize-space()='App Development']")
        self.artificial_intelligence = page.locator("//a[@href='https://www.tranktechnologies.com/blog/category/artificial-intelligence/']")
        self.content_marketing       = page.locator("//a[normalize-space()='Content Marketing']")
        self.crm_development         = page.locator("//a[@href='https://www.tranktechnologies.com/blog/category/crm-development/']")
        self.digital_marketing       = page.locator("//a[@href='https://www.tranktechnologies.com/blog/category/digital-marketing/']")
        self.ecommerce_development   = page.locator("//li[@class='cat-item cat-item-373']//a[normalize-space()='ECommerce Development']")
        self.email_marketing         = page.locator("//a[@href='https://www.tranktechnologies.com/blog/category/email-marketing/']")
        self.graphic_design          = page.locator("//li[@class='cat-item cat-item-341']//a[normalize-space()='Graphic Design']")
        self.software_it_company     = page.locator("//a[normalize-space()='Software & IT Company']")
        self.software_development    = page.locator("//a[@href='https://www.tranktechnologies.com/blog/category/software-development/']")
        self.ui_ux_design            = page.locator("//li[@class='cat-item cat-item-342']//a[normalize-space()='UI UX Design']")
        self.web_development         = page.locator("//li[@class='cat-item cat-item-339']//a[normalize-space()='Web Development']")

        # One simple array of all locators
        self.category_list = [
            self.app_development,
            self.artificial_intelligence,
            self.content_marketing,
            self.crm_development,
            self.digital_marketing,
            self.ecommerce_development,
            self.email_marketing,
            self.graphic_design,
            self.software_it_company,
            self.software_development,
            self.ui_ux_design,
            self.web_development,
        ]

    def validate_categories(self):

        for category in self.category_list:

            # Fresh blog page every iteration
            self.page.goto(self.blog_url)
            self.page.wait_for_load_state("domcontentloaded")

            # Read name before clicking
            expected_name = category.first.inner_text().strip()

            # Scroll and check visible
            category.first.scroll_into_view_if_needed()
            expect(category.first).to_be_visible()

            print(f" Clicking : {expected_name}")

            # Click category
            category.first.click()
            self.page.wait_for_load_state("domcontentloaded")

            # Read heading on next page
            heading = self.page.locator("//h1[contains(@class,'page-title')]")
            heading.wait_for(state="visible", timeout=5000)
            actual_heading = heading.inner_text().strip()

            print(f"Expected  : {expected_name}")
            print(f"Got : {actual_heading}")

            # Assert expected name is in heading
            assert expected_name in actual_heading, \
                f"FAIL — Expected '{expected_name}' but got '{actual_heading}'"

            print(f"PASS — {expected_name}")