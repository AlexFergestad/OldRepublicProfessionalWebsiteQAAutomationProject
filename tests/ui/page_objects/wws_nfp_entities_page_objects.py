import re

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import Page, expect

class WWS_Not_For_Profit_Entities:
    PAGE_PATH = "/who-we-serve/not-for-profit-entities"


    def __init__(self, page: Page, base_url: str):
        self.page = page

        self.page_url = f"{base_url.rstrip('/')}{self.PAGE_PATH}"
        self.page_heading = page.get_by_role(
            "heading", name="Not-for-profit Entities", exact=True
        )
        self.heading = page.get_by_role("heading", name="Not-for-profit Entities", exact=True)



    def open_page(self):
        self.page.goto(self.page_url)
        self.page.wait_for_load_state("networkidle")


    def verify_page_loaded(self):
        expect(self.page).to_have_url(re.compile(re.escape(self.PAGE_PATH) + r"/?$"))
        expect(self.page_heading).to_be_visible() 


    def verify_page_title(self):
        expect(self.page).to_have_title("Not-For-Profit Entities | Old Republic Professional")


    def verify_page_heading(self):
        expect(self.heading).to_be_visible()
        expect(self.heading).to_have_text("Not-for-profit Entities")

    def verify_intro_paragraphs(self):
        # Verify the first introductory paragraph
        first_paragraph = self.page.locator(
            "p:has-text('Old Republic Professional specializes in providing management liability solutions for not-for-profit organizations.')"
        )
        expect(first_paragraph).to_be_visible()

        # Verify the second introductory paragraph
        second_paragraph = self.page.locator(
            "p:has-text('Our coverage solutions have evolved through decades of underwriting experience and real-world claims activity involving nonprofit organizations and the liability exposures they face. Explore the solutions below to determine whether Old Republic Professional is the right fit for your organization.')"
        )
        expect(second_paragraph).to_be_visible()


