import playwright
import pytest
from playwright.sync_api import Page, expect
from axe_playwright_python.sync_playwright import Axe


"""

Coverages Main Page UI Tests
Test Cases: TC-001, TC-002, TC-003, TC-004, TC-005, TC-006, TC-007, TC-008, TC-009

* This page verifies the Coverages page of the Old Republic Professional website loads correctly,
has the expected coverage details sections, working Our Solutions and learn more buttons, connect with us button, performance, and accessibility.

"""


def open_coverage(page: Page, base_url: str):
    page.goto(base_url)
    NavigationMenu(page).navigate_to_nav_bar_item("Who We Serve")
    page.wait_for_load_state("networkidle")
    return Who_We_Serve(page, base_url)


"""TC-001"""