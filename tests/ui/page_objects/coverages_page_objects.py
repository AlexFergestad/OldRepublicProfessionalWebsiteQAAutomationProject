import re

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page

class Coverages:

    SECTIONS = {
        "Public Companies": {
        "tab": "tab1",
        "path": "/who-we-serve/public-companies",
        "description": "public companies",
        },
        "Private Companies": {
        "tab": "tab2",
        "path": "/en/who-we-serve/private-companies",
        "description": "private companies",
        },
        "Financial Institutions": {
        "tab": "tab3",
        "path": "/who-we-serve/financial-institutions",
        "description": "financial institutions",
        },
        "Not-for-Profit Entities": {
        "tab": "tab4",
        "path": "/who-we-serve/not-for-profit-entities",
        "description": "not-for-profit organizations",
        },
    }

    def __init__(self, page: Page, base_url: str):
        self.page = page
        self.base_url = base_url.rstrip("/")

