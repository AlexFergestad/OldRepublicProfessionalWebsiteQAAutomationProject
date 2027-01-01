import playwright
import pytest
from playwright.sync_api import Page, expect
from axe_playwright_python.sync_playwright import Axe

# Page Objects - relative import from same ui folder
from tests.ui.page_objects.nav_bar_page_objects import NavigationMenu
from tests.ui.page_objects.coverages_page_objects import Coverages


"""

Coverages Main Page UI Tests
Test Cases: TC-001, TC-002, TC-003, TC-004, TC-005, TC-006, TC-007, TC-008, TC-009

* This page verifies the Coverages page of the Old Republic Professional website loads correctly,
has the expected coverage details sections, working Our Solutions and learn more buttons, connect with us button, performance, and accessibility.

"""




"""TC-001: Verify the Coverages page loads correctly."""
@pytest.mark.ui
@pytest.mark.coverages
def test_coverages_page_loads(page: Page, base_url):
    coverages = Coverages(page, base_url)
    coverages.open_page()
    coverages.verify_page_loaded()


"""TC-002: Verify the Coverages page has the expected title."""
@pytest.mark.ui
@pytest.mark.coverages
def test_coverages_page_title(page: Page, base_url):
    coverages = Coverages(page, base_url)
    coverages.open_page()
    coverages.verify_page_title()




    