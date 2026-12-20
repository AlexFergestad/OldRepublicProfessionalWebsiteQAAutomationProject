import re

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page

class WWS_Not_For_Profit_Entities:
    PAGE_PATH = "/who-we-serve/not-for-profit-entities"


    def __init__(self, page: Page, base_url: str):
        self.page = page

        self.page_url = f"{base_url.rstrip('/')}{self.PAGE_PATH}"
        self.page_heading = page.get_by_role(
            "heading", name="Not-for-profit Entities", exact=True
        )
        self.heading = page.get_by_role("heading", name="Not-for-profit Entities", exact=True)
        self.view_private_company_team_button = page.get_by_role("button", name="View Private Company Team", exact=True)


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
        # First intro text (span with inline styles, no class)
        first_paragraph = self.page.locator("span").filter(
            has_text="Old Republic Professional specializes in providing management liability solutions"
        ).last
        expect(first_paragraph).to_be_visible()
        expect(first_paragraph).to_contain_text("not-for-profit organizations")

        # Second intro text (div with the right-column class)
        second_paragraph = self.page.locator("div.pwr-sec-txt__right").filter(
            has_text="Our coverage solutions have evolved through decades of underwriting experience"
        )
        expect(second_paragraph).to_be_visible()
        expect(second_paragraph).to_contain_text("right fit for your organization")



    def verify_coverage_area_tiles(self):
        buttons = [
            ("View ORPROtect Coverage Details", "https://www.orprofessional.com/coverages/solutions/orprotect"),
            ("View Excess Coverage Details", "https://www.orprofessional.com/coverages/solutions/excess"),
            ("View D&O Coverage Details", "https://www.orprofessional.com/coverages/directors-and-officers-liability"),
            ("View Altru Coverage Details", "https://www.orprofessional.com/coverages/solutions/altru"),
        ]

        for button_name, expected_url in buttons:
            button = self.page.get_by_role("button", name=button_name, exact=True)

            button.scroll_into_view_if_needed()
            expect(button, f"'{button_name}' button not visible").to_be_visible()
            expect(button).to_have_text(button_name)
            expect(button).to_have_attribute("href", expected_url)

            button.click()
            expect(self.page, f"Wrong URL after clicking '{button_name}'").to_have_url(expected_url)
            self.page.go_back()
            self.page.wait_for_load_state("domcontentloaded")


    def verify_connect_with_us_section(self):
        expect(self.page.get_by_role("heading", name="Connect With Us")).to_be_visible()
        expect(self.view_private_company_team_button).to_be_visible()
        self.view_private_company_team_button.click()
        expect(self.page).to_have_url("https://www.orprofessional.com/team?filter=private-company-underwriters")
                        
        # Waits for the page to load and the animation to end
        self.page.wait_for_timeout(2000)
                
        self.page.go_back()


    def verify_other_segments_tiles(self):
        buttons = [
            ("View Public Company Team", "https://www.orprofessional.com/team?filter=public-company-underwriters"),
            ("View Private Company Team", "https://www.orprofessional.com/team?filter=private-company-underwriters"),
            ("View Real Estate Team", "https://www.orprofessional.com/team?filter=real-estate-underwriters"),
            ("View Construction Team", "https://www.orprofessional.com/team?filter=construction-underwriters"),
        ]

        for button_name, expected_url in buttons:
            button = self.page.get_by_role("button", name=button_name, exact=True)

            button.scroll_into_view_if_needed()
            expect(button, f"'{button_name}' button not visible").to_be_visible()
            expect(button).to_have_text(button_name)
            expect(button).to_have_attribute("href", expected_url)

            button.click()
            expect(self.page, f"Wrong URL after clicking '{button_name}'").to_have_url(expected_url)
            self.page.go_back()
            self.page.wait_for_load_state("domcontentloaded")
