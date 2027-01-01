import re

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page

class Coverages:
    
    PAGE_PATH = "/orprofessional.com/coverages"

    SECTIONS = {
        "Explore Coverages": {
        "tab": "tab1",
        "path": "/who-we-serve/public-companies",
        "description": "public companies",
        },
        "Directors & Officers Liability": {
        "tab": "tab2",
        "path": "/en/who-we-serve/private-companies",
        "description": "private companies",
        },
        "Fiduciary Liability": {
        "tab": "tab3",
        "path": "/who-we-serve/financial-institutions",
        "description": "financial institutions",
        },
        "ORPROtect": {
        "tab": "tab4",
        "path": "/who-we-serve/not-for-profit-entities",
        "description": "not-for-profit organizations",
        },
        "Employment Practices Liability": {
        "tab": "tab4",
        "path": "/who-we-serve/not-for-profit-entities",
        "description": "not-for-profit organizations",
        },
        "Crime/Fidelity": {
        "tab": "tab4",
        "path": "/who-we-serve/not-for-profit-entities",
        "description": "not-for-profit organizations",
        },
        "Claims": {
        "tab": "tab4",
        "path": "/who-we-serve/not-for-profit-entities",
        "description": "not-for-profit organizations",
        }
        
    }

    def __init__(self, page: Page, base_url: str):
        self.page = page
        self.page_url = f"{base_url.rstrip('/')}{self.PAGE_PATH}"
        self.base_url = base_url.rstrip("/")

    def open_page(self):
        self.page.goto(self.page_url)
        self.page.wait_for_load_state("networkidle")

    def verify_page_loaded(self):
        expect(self.page).to_have_url(re.compile(re.escape(self.PAGE_PATH) + r"/?$"))
        expect(self.page_heading).to_be_visible()

    def verify_page_title(self):
        expect(self.page).to_have_title("Not-For-Profit Entities | Old Republic Professional")
