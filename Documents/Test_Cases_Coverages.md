# TC-001: Verify the Coverages page loads correctly.
**Priority**: High
**Type**: Functional/Smoke
**Preconditions**:
- Have an internet-connected computer and a supported web browser.

### Steps to Reproduce:
1. Navigate to https://www.orprofessional.com/.
2. Select the "Coverages" button in the nav bar. 
2. Wait for the page to load.

### Expected Result:
- The page loads successfully at `orprofessional.com/coverages`.
- The "Coverages" page loads as expected.

### Actual Result:
**Status**: ✅ Pass
**Automated**: Yes (`tests/ui/nav_bar_tests/test_coverages::test_coverages_page_loads`)








