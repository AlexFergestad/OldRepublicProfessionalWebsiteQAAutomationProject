import pytest
from playwright.sync_api import Page

from tests.ui.page_objects.wws_financial_institutions_page_objects import (
    WWS_Financial_Institutions,
)

"""

Who We Serve Financial Institutions Page UI Tests
Test Cases: TC-001, TC-002, TC-003, TC-004, TC-005, TC-006, TC-007, TC-008, TC-009

* This page verifies the Who We Serve Financial Institutions page of the Old Republic Professional website loads correctly,
has the expected , performance, and accessibility.

"""

"""TC-001: Verify the Who We Serve Financial Institutions page loads correctly."""
@pytest.mark.ui
@pytest.mark.wws_financial_institutions
def test_wws_financial_institutions_page_loads(page: Page, base_url: str):
    financial_institutions = WWS_Financial_Institutions(page, base_url)
    financial_institutions.open_page()
    financial_institutions.verify_page_loaded()


""""TC-002: Verify the Who We Serve Financial Institutions page has the expected title."""
@pytest.mark.ui
@pytest.mark.wws_financial_institutions
def test_wws_financial_institutions_page_title(page: Page, base_url: str):
    financial_institutions = WWS_Financial_Institutions(page, base_url)
    financial_institutions.open_page()
    financial_institutions.verify_page_title()


"""TC-003: Verify the Who We Serve Financial Institutions page heading and sub-heading."""
@pytest.mark.ui
@pytest.mark.wws_financial_institutions
def test_wws_financial_institutions_page_heading(page: Page, base_url: str):
    financial_institutions = WWS_Financial_Institutions(page, base_url)
    financial_institutions.open_page()
    financial_institutions.verify_page_heading_and_subheading()



"""TC-004: Verify top introductory paragraph content on the Who We Serve Financial Institutions page."""
@pytest.mark.ui
@pytest.mark.wws_financial_institutions
def test_wws_financial_institutions_page_intro_paragraphs(page: Page, base_url: str):
    financial_institutions = WWS_Financial_Institutions(page, base_url)
    financial_institutions.open_page()
    financial_institutions.verify_intro_paragraphs()


"""TC-005: Verify the Coverage Area Tiles in the Who We Serve Financial Institutions page."""
@pytest.mark.ui
@pytest.mark.wws_financial_institutions
def test_wws_financial_institutions_page_coverage_area_tiles(page: Page, base_url: str):
    financial_institutions = WWS_Financial_Institutions(page, base_url)
    financial_institutions.open_page()
    financial_institutions.verify_coverage_area_tiles()


"""TC-006: Verify the Connect With Us Section on the Who We Serve Financial Institutions page."""
@pytest.mark.ui
@pytest.mark.wws_financial_institutions
def test_connect_with_us_section(page: Page, base_url: str):
    financial_institutions = WWS_Financial_Institutions(page, base_url)
    financial_institutions.open_page()
    financial_institutions.verify_connect_with_section()


"""TC-007: Verify the Other Segments We Serve Tiles on the Who We Serve Financial Institutions page."""
@pytest.mark.ui
@pytest.mark.wws_financial_institutions
def test_other_segments_we_serve_tiles(page: Page, base_url: str):
    financial_institutions = WWS_Financial_Institutions(page, base_url)
    financial_institutions.open_page()
    financial_institutions.verify_other_segments_we_serve_tiles()


"""TC-008: Verify Performance of the Financial Institutions Companies Page."""
@pytest.mark.ui
@pytest.mark.wws_financial_institutions
def test_wws_financial_institutions_page_performance(page: Page, base_url: str):
    financial_institutions = WWS_Financial_Institutions(page, base_url)
    financial_institutions.open_page()
    financial_institutions.verify_page_performance()


"""TC-009: Verify Accessibility of the Financial Institutions Companies Page."""
@pytest.mark.ui
@pytest.mark.wws_financial_institutions
def test_wws_financial_institutions_page_accessibility(page: Page, base_url: str):
    financial_institutions = WWS_Financial_Institutions(page, base_url)
    financial_institutions.open_page()
    financial_institutions.verify_page_accessibility()

