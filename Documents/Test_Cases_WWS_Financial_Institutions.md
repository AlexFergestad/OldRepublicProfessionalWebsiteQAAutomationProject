# TC-001: Verify the Who We Serve Financial Institutions page loads correctly.
**Priority**: High
**Type**: Functional/Smoke
**Preconditions**:
- Have an internet-connected computer and a supported web browser.

### Steps to Reproduce:
1. Navigate to https://www.oldrepublicpro.com/who-we-serve/financial-institutions.
2. Wait for the page to load.

### Expected Result:
- The page loads successfully at `who-we-serve/financial-institutions`.
- The "Financial Institutions" page heading is visible.

### Actual Result:
**Status**: ✅ Pass
**Automated**: Yes (`tests/ui/nav_bar_tests/test_wws_financial_institutions::test_wws_financial_institutions_page_loads`)


# TC-002: Verify the Who We Serve Financial Institutions page has the expected title.
**Priority**: High
**Type**: Functional/Smoke
**Preconditions**:
- Have an internet-connected computer and a supported web browser.

### Steps to Reproduce:
1. Navigate to https://www.oldrepublicpro.com/who-we-serve/financial-institutions.
2. Wait for the page to load.

### Expected Result:
- The page loads successfully at `who-we-serve/financial-institutions`.
- The browser tab title says "Financial Institutions | Old Republic Professional".


### Actual Result:
**Status**: ✅ Pass
**Automated**: Yes (`tests/ui/nav_bar_tests/test_wws_financial_institutions.py::test_wws_financial_institutions_page_title`)


# TC-003: Verify the Who We Serve Financial Institutions page heading and sub-heading.
**Priority**: High
**Type**: Functional/Smoke
**Preconditions**:
- Have an internet-connected computer and a supported web browser.

### Steps to Reproduce:
1. Navigate to https://www.oldrepublicpro.com/who-we-serve/financial-institutions.
2. Wait for the page to load.

### Expected Result:
- The page loads.
- The heading says "Financial Institutions".
- The subheading says "Specialized underwriting for financial institutions".


### Actual Result:
**Status**: ✅ Pass
**Automated**: Yes (`tests/ui/nav_bar_tests/test_wws_financial_institutions.py::test_wws_financial_institutions_page_heading`)


# TC-004: Verify top introductory paragraph content on the Who We Serve Financial Institutions page.
**Priority**: High
**Type**: Functional/Smoke
**Preconditions**:
- Have an internet-connected computer and a supported web browser.

### Steps to Reproduce:
1. Navigate to https://www.oldrepublicpro.com/who-we-serve/financial-institutions.
2. Wait for the page to load.

### Expected Result:
- The page loads.
- The left paragraph says "Old Republic Professional's dedicated Financial Institutions team".
- The right paragraph says "Backed by decades of underwriting expertise".


### Actual Result:
**Status**: ✅ Pass
**Automated**: Yes (`tests/ui/nav_bar_tests/test_wws_financial_institutions.py::test_wws_financial_institutions_page_intro_paragraphs`)


# TC-005: Verify the Coverage Area Tiles in the Who We Serve Financial Institutions page.
**Priority**: High
**Type**: Functional/Smoke
**Preconditions**:
- Have an internet-connected computer and a supported web browser.

### Steps to Reproduce:
1. Navigate to https://www.oldrepublicpro.com/who-we-serve/financial-institutions.
2. Wait for the page to load.
3. Click all five tile links.

### Expected Result:
- The page loads.
- All five tiles text are correct.
- All five tiles links navigate to the correct webpage/url.


### Actual Result:
**Status**: ✅ Pass
**Automated**: Yes (`tests/ui/nav_bar_tests/test_wws_financial_institutions.py::test_wws_financial_institutions_page_coverage_area_tiles`)


# TC-006: Verify the Connect With Us Section on the Who We Serve Financial Institutions page.
**Priority**: High
**Type**: Functional/Smoke
**Preconditions**:
- Have an internet-connected computer and a supported web browser.

### Steps to Reproduce:
1. Navigate to https://www.oldrepublicpro.com/who-we-serve/financial-institutions.
2. Wait for the page to load.
3. Click the "View Financial Institutions Underwriters" button.

### Expected Result:
- The page loads.
- The Connect With Us title and sub paragraph is correct.
- After clicking the button, it correctly navigates to url: "https://www.orprofessional.com/team?filter=financial-institutions-underwriters".


### Actual Result:
**Status**: ✅ Pass
**Automated**: Yes (`tests/ui/nav_bar_tests/test_wws_financial_institutions.py::test_connect_with_us_section`)


# TC-007: Verify the Other Segments We Serve Tiles on the Who We Serve Financial Institutions page.
**Priority**: High
**Type**: Functional/Smoke
**Preconditions**:
- Have an internet-connected computer and a supported web browser.

### Steps to Reproduce:
1. Navigate to https://www.oldrepublicpro.com/who-we-serve/financial-institutions.
2. Wait for the page to load.
3. Click the 3 tiles.

### Expected Result:
- The page loads.
- The 3 Tiles Navigate to the correct urls.


### Actual Result:
**Status**: ✅ Pass
**Automated**: Yes (`tests/ui/nav_bar_tests/test_wws_financial_institutions.py::test_other_segments_we_serve_tiles`)


# TC-008: Verify Performance of the Financial Institutions Companies Page
**Priority**: High
**Type**: Functional/Smoke
**Preconditions**:
- Have an internet-connected computer and a supported web browser.

### Steps to Reproduce:
1. Navigate to https://www.oldrepublicpro.com/who-we-serve/financial-institutions.
2. Wait for the page to load.
3. Measure the page's navigation and rendering performance metrics.

### Expected Result:
- Page load time is less than 3,000 ms.
- First Contentful Paint is less than 2,000 ms.
- Largest Contentful Paint is less than 2,500 ms when the browser provides the metric.
- Cumulative Layout Shift is less than 0.1.


### Actual Result:
**Status**: ✅ Pass
**Automated**: Yes (`tests/ui/nav_bar_tests/test_wws_financial_institutions.py::test_wws_financial_institutions_page_performance`)


# TC-009: Verify Accessibility of the Financial Institutions Companies Page
**Priority**: High
**Type**: Functional/Smoke
**Preconditions**:
- Have an internet-connected computer and a supported web browser.

### Steps to Reproduce:
1. Navigate to https://www.oldrepublicpro.com/who-we-serve/financial-institutions.
2. Wait for the page to load.
3. Measure the page's navigation and rendering performance metrics.

### Expected Result:
- Page load time is less than 3,000 ms.
- First Contentful Paint is less than 2,000 ms.
- Largest Contentful Paint is less than 2,500 ms when the browser provides the metric.
- Cumulative Layout Shift is less than 0.1.


### Actual Result:
**Status**: ✅ Pass
**Automated**: Yes (`tests/ui/nav_bar_tests/test_wws_financial_institutions.py::test_wws_financial_institutions_page_accessibility`)


