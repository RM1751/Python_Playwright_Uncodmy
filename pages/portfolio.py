from playwright.sync_api import expect


class Footer:

    def __init__(self, page):
        self.page = page

        # Social Media Locators
        self.facebook = page.locator("//img[@alt='Facebook']")
        self.linkedin = page.locator("//img[@alt='LinkedIn']")
        self.instagram = page.locator("//img[contains(@src,'Insta')]")
        self.pinterest = page.locator("//img[contains(@src,'pinterest')]")
        self.twitter = page.locator("//img[@alt='Twitter']")
        self.youtube = page.locator("//img[@alt='Youtube']")
        self.quora = page.locator("//img[@alt='Quora']")

        # Locator + Expected URL
        self.social_media_list = [
            (self.facebook, "facebook.com"),
            (self.linkedin, "linkedin.com"),
            (self.instagram, "instagram.com"),
            (self.pinterest, "pinterest.com"),
            (self.twitter, "x.com"),
            (self.youtube, "youtube.com"),
            (self.quora, "quora.com"),
        ]

    def validate_social_media(self):

        # Scroll to footer
        self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")

        for locator, expected_url in self.social_media_list:

            # Bring element into view
            locator.scroll_into_view_if_needed()
            expect(locator).to_be_visible()

            # Click and wait for new tab
            with self.page.expect_popup() as popup_info:
                locator.click()

            popup = popup_info.value

            # Wait until page loads
            popup.wait_for_load_state("load")

            actual_url = popup.url

            print(f"Expected : {expected_url}")
            print(f"Actual   : {actual_url}")

            # Validate URL
            assert expected_url.lower() in actual_url.lower(), \
                f"Expected '{expected_url}' but got '{actual_url}'"

            # Close child window
            popup.close()

            # Bring focus back to main page
            self.page.bring_to_front()