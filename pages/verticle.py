from config import BASE_URL


class verticle:
    def __init__(self, page):
        self.page = page
        self.verticle     = page.locator('(//a[text()="Verticals"])[1]')
        self.trading      = page.locator("//strong[normalize-space()='Trading']")

        self.stock            = page.locator("//ul[@class='cm-flex cm-flex-wrap']//a[@class='mm-active'][normalize-space()='Stock Trading']")
        self.alogtrading      = page.locator("//ul[@class='cm-flex cm-flex-wrap']//a[normalize-space()='Algo Trading']")
        self.papertrading     = page.locator("//ul[@class='cm-flex cm-flex-wrap']//a[normalize-space()='Paper Trading']")
        self.customtrading    = page.locator("//ul[@class='cm-flex cm-flex-wrap']//a[contains(text(),'Custom')]")
        self.cfdTrading       = page.locator("//ul[@class='cm-flex cm-flex-wrap']//a[normalize-space()='CFD Trading']")
        self.webportaltrading = page.locator("//ul[@class='cm-flex cm-flex-wrap']//a[normalize-space()='Web Portal Trading']")

        self.trading_sublist = [
            self.stock,
            self.alogtrading,
            self.papertrading,
            self.customtrading,
            self.cfdTrading,
            self.webportaltrading
        ]

        self.facebook  = page.locator("//img[@alt='Facebook']")
        self.linkdin   = page.locator("//img[@alt='LinkedIn']")
        self.instagram = page.locator("//img[@src='https://www.tranktechnologies.com/assets/new-assets/Insta.png']")
        self.pintrest  = page.locator("//img[@src='https://www.tranktechnologies.com/assets/new-assets/pinterest.png']")
        self.Twitter   = page.locator("//img[@alt='Twitter']")
        self.youtube   = page.locator("//img[@alt='Youtube']")
        self.Quora     = page.locator("//img[@alt='Quora']")

        self.socialMediaList = [
            self.facebook,
            self.linkdin,
            self.instagram,
            self.pintrest,
            self.Twitter,
            self.youtube,
            self.Quora
        ]

    def trading_click(self):

        for i in self.trading_sublist:

            # -------------------------------------------------------
            # KEY FIX: Go to homepage fresh every iteration
            # WHY? When running all tests together, previous test
            # (test_blog) leaves page on blog/category/web-development
            # go_back() from there won't reach homepage
            # goto(BASE_URL) always starts fresh from homepage ✅
            # -------------------------------------------------------
            self.page.goto(BASE_URL)
            self.page.wait_for_load_state("domcontentloaded")

            # Hover vertical menu to open dropdown
            self.verticle.hover()
            self.page.wait_for_timeout(500)  # Wait for dropdown to open

            # Hover trading to open submenu
            self.trading.hover()
            self.page.wait_for_timeout(500)  # Wait for submenu to open

            # Click the sub item
            i.click()
            self.page.wait_for_load_state("domcontentloaded")

            print(f"Clicked and landed on : {self.page.url}")