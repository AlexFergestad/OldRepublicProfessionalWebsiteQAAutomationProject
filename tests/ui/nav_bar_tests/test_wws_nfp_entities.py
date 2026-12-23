import pytest
from playwright.sync_api import Page

from tests.ui.page_objects.wws_nfp_entities_page_objects import WWS_Not_For_Profit_Entities

"""

Who We Serve Not For Profit Entities Page UI Tests
Test Cases: TC-001, TC-002, TC-003, TC-004, TC-005, TC-006, TC-007, TC-008, TC-009

* This page verifies the Who We Serve Not For Profit Entities page of the Old Republic Professional website loads correctly,
has the expected , performance, and accessibility.

"""


"""TC-001: Verify the Who We Serve Not For Profit Entities page loads correctly."""
@pytest.mark.ui
@pytest.mark.wws_not_for_profit_entities
def test_wws_not_for_profit_entities_page_loads(page: Page, base_url):
    not_for_profit_entities = WWS_Not_For_Profit_Entities(page, base_url)
    not_for_profit_entities.open_page()
    not_for_profit_entities.verify_page_loaded()


"""TC-002: Verify the Who We Serve Not For Profit Entities page has the expected title."""
@pytest.mark.ui
@pytest.mark.wws_not_for_profit_entities
def test_wws_not_for_profit_entities_page_title(page: Page, base_url):
    not_for_profit_entities = WWS_Not_For_Profit_Entities(page, base_url)
    not_for_profit_entities.open_page()
    not_for_profit_entities.verify_page_title()


"""TC-003: Verify the Who We Serve Not For Profit Entities page has the expected heading."""
@pytest.mark.ui
@pytest.mark.wws_not_for_profit_entities
def test_wws_not_for_profit_entities_page_heading(page: Page, base_url):
    not_for_profit_entities = WWS_Not_For_Profit_Entities(page, base_url)
    not_for_profit_entities.open_page()
    not_for_profit_entities.verify_page_heading()


"""TC-004: Verify the two introductory paragraphs on the Who We Serve Not For Profit Entities page are visible and contain the expected text."""
@pytest.mark.ui
@pytest.mark.wws_not_for_profit_entities
def test_wws_not_for_profit_entities_intro_paragraphs(page: Page, base_url):
    not_for_profit_entities = WWS_Not_For_Profit_Entities(page, base_url)
    not_for_profit_entities.open_page()
    not_for_profit_entities.verify_intro_paragraphs()


"""TC-005: Verify the Coverage Area Tiles on the Who We Serve Not For Profit Entities page are visible and contain the expected text."""
@pytest.mark.ui
@pytest.mark.wws_not_for_profit_entities
def test_wws_not_for_profit_entities_coverage_area_tiles(page: Page, base_url):
    not_for_profit_entities = WWS_Not_For_Profit_Entities(page, base_url)
    not_for_profit_entities.open_page()
    not_for_profit_entities.verify_coverage_area_tiles()


"""TC-006: Verify Connect With Us section on the Who We Serve Not For Profit Entities page is visible and contains the expected text."""
@pytest.mark.ui
@pytest.mark.wws_not_for_profit_entities
def test_wws_not_for_profit_entities_connect_with_us(page: Page, base_url):
    not_for_profit_entities = WWS_Not_For_Profit_Entities(page, base_url)
    not_for_profit_entities.open_page()
    not_for_profit_entities.verify_connect_with_us_section()


"""TC-007: Verify the Other Segments We Serve Tiles on the Who We Serve Not For Profit Entities page are visible and contain the expected text."""
@pytest.mark.ui
@pytest.mark.wws_not_for_profit_entities
def test_wws_not_for_profit_entities_other_segments_tiles(page: Page, base_url):
    not_for_profit_entities = WWS_Not_For_Profit_Entities(page, base_url)
    not_for_profit_entities.open_page()
    not_for_profit_entities.verify_other_segments_tiles()


"""TC-008: Verify the Performance of the Not-For-Profit Entities Page."""
@pytest.mark.ui
@pytest.mark.wws_not_for_profit_entities
def test_performance_wws_not_for_profit_entities(page: Page, base_url):
    not_for_profit_entities = WWS_Not_For_Profit_Entities(page, base_url)
    not_for_profit_entities.open_page()
    not_for_profit_entities.verify_performance_nfp()


"""TC-009: Verify the Accessibility of the Not-For-Profit Entities page."""
@pytest.mark.ui
@pytest.mark.wws_not_for_profit_entities
def test_accessibility_wws_not_for_profit_entities(page: Page, base_url):
    not_for_profit_entities = WWS_Not_For_Profit_Entities(page, base_url)
    not_for_profit_entities.open_page()
    not_for_profit_entities.verify_acccessibility_nfp()



