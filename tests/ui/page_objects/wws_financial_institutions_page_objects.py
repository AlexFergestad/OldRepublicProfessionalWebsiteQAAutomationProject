import re

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import Page, expect


class WWS_Financial_Institutions:
    PAGE_PATH = "/who-we-serve/financial-institutions"

    def __init__(self, page: Page, base_url: str):
        self.page = page
        self.page_url = f"{base_url.rstrip('/')}{self.PAGE_PATH}"
        self.page_heading = page.get_by_role("heading", name="Financial Institutions", level=1)
        self.page_subheading = page.locator("strong").filter(has_text="Specialized underwriting for financial institutions")
        self.intro_paragraph_left = page.locator("span").filter(
            has_text="Old Republic Professional's dedicated Financial Institutions team"
            ).last

        self.intro_paragraph_right = page.locator("div.pwr-sec-txt__right").filter(
            has_text="Backed by decades of underwriting expertise")

        # Tile locators
        self.investpro_paragraph = page.get_by_role("heading", name="InvestPRO", exact=True).locator("xpath=following-sibling::p[1]")
        self.view_investpro_coverage_details_button = page.get_by_role("button", name="View InvestPro Coverage Details", exact=True)
        self.do_paragraph = page.get_by_role("heading", name="Directors & Officers Liability", exact=True).locator("xpath=following-sibling::p[1]")
        self.view_do_coverage_details_button = page.get_by_role("button", name="View D&O Coverage Details", exact=True)
        self.epl_paragraph = page.get_by_role("heading", name="Employment Practices Liability", exact=True).locator("xpath=following-sibling::p[1]")
        self.view_epl_coverage_details_button = page.get_by_role("button", name="View EPL Coverage Details", exact=True)
        self.fiduciary_paragraph = page.get_by_role("heading", name="Fiduciary Liability", exact=True).locator("xpath=following-sibling::p[1]")
        self.view_fiduciary_coverage_details_button = page.get_by_role("button", name="View Fiduciary Coverage Details", exact=True)
        self.excess_paragraph = page.get_by_role("heading", name="Excess", exact=True).locator("xpath=following-sibling::p[1]")
        self.view_excess_coverage_details_button = page.get_by_role("button", name="View Excess Coverage Details", exact=True)
        self.fidelity_bonds_paragraph = page.get_by_role("heading", name="Fidelity Bonds", exact=True).locator("xpath=following-sibling::p[1]")
        self.view_crime_fidelity_coverage_details_button = page.get_by_role("button", name="View Crime/Fidelity Coverage Details", exact=True)

        # Connect With Us section locators
        self.view_financial_institutions_underwriters_btn = page.get_by_role("button", name="View Financial Institutions Underwriters", exact=True)

        # Segments We Serve Tiles locators
        # Tile titles
        self.private_companies_tile = page.locator("span.pwr-image-box__title").filter(has_text="Private Companies").first
        self.public_companies_tile = page.locator("span.pwr-image-box__title").filter(has_text="Public Companies").first
        self.not_for_profit_entities_tile = page.locator("span.pwr-image-box__title").filter(has_text="Not-for-Profit Entities").first

        # Tile links (the <a> wrapping each span, which carries the href)
        self.private_companies_link = self.private_companies_tile.locator("xpath=ancestor::a[1]")
        self.public_companies_link = self.public_companies_tile.locator("xpath=ancestor::a[1]")
        self.not_for_profit_entities_link = self.not_for_profit_entities_tile.locator("xpath=ancestor::a[1]")

    def open_page(self):
        self.page.goto(self.page_url)
        self.page.wait_for_load_state("networkidle")


    def verify_page_loaded(self):
        expect(self.page).to_have_url(re.compile(re.escape(self.PAGE_PATH) + r"/?$"))
        expect(self.page_heading).to_be_visible()

    def verify_page_title(self):
        expect(self.page).to_have_title("Financial Institutions | Old Republic Professional")

    def verify_page_heading_and_subheading(self):
        expect(self.page_heading).to_be_visible()
        expect(self.page_heading).to_have_text("Financial Institutions")
        expect(self.page_subheading).to_be_visible()

    def verify_intro_paragraphs(self):
        expect(self.intro_paragraph_left).to_be_visible()
        expect(self.intro_paragraph_right).to_be_visible()


    def verify_coverage_area_tiles(self):
        
        # InvestPRO Tile
        expect(self.investpro_paragraph).to_be_visible()
        expect(self.investpro_paragraph).to_contain_text("InvestPRO is a comprehensive management and professional liability solution")
        expect(self.investpro_paragraph).to_contain_text("InvestPRO serves investment advisers, asset managers, hedge funds")

        expect(self.view_investpro_coverage_details_button).to_be_visible()
        expect(self.view_investpro_coverage_details_button).to_have_text("View InvestPro Coverage Details")
        expect(self.view_investpro_coverage_details_button).to_have_attribute(
            "href", "https://www.orprofessional.com/coverages/solutions/investpro"
        )
        self.view_investpro_coverage_details_button.click()
        expect(self.page).to_have_url("https://www.orprofessional.com/coverages/solutions/investpro")
        self.page.go_back()

        # Directors & Officers Liability Tile
        expect(self.do_paragraph).to_be_visible()
        expect(self.do_paragraph).to_contain_text("provides D&O coverage for financial institutions on a primary and excess basis")
        expect(self.do_paragraph).to_contain_text("admitted and non-admitted paper")
        expect(self.do_paragraph).to_contain_text("standalone management liability placement")
        expect(self.view_do_coverage_details_button).to_be_visible()
        expect(self.view_do_coverage_details_button).to_have_text("View D&O Coverage Details")
        expect(self.view_do_coverage_details_button).to_have_attribute(
            "href", "https://www.orprofessional.com/coverages/directors-and-officers-liability"
        )

        self.view_do_coverage_details_button.click()
        expect(self.page).to_have_url("https://www.orprofessional.com/coverages/directors-and-officers-liability")
        self.page.go_back()

        # Employment Practices Liability Tile
        expect(self.epl_paragraph).to_be_visible()
        expect(self.epl_paragraph).to_contain_text("provides Employment Practices Liability coverage for financial institutions")
        expect(self.epl_paragraph).to_contain_text("standalone basis or through InvestPRO")
        expect(self.epl_paragraph).to_contain_text("help determine the right approach for your organization")

        expect(self.view_epl_coverage_details_button).to_have_attribute(
            "href", "https://www.orprofessional.com/coverages/employment-practices-liability"
        )
        self.view_epl_coverage_details_button.click()
        expect(self.page).to_have_url("https://www.orprofessional.com/coverages/employment-practices-liability")
        self.page.go_back()

        # Fiduciary Liability Tile
        expect(self.fiduciary_paragraph).to_be_visible()
        expect(self.fiduciary_paragraph).to_contain_text("provides Fiduciary Liability primary coverage on a standalone basis")
        expect(self.fiduciary_paragraph).to_contain_text("administration of employee benefit plans")
        expect(self.fiduciary_paragraph).to_contain_text("plan responsibilities and related obligations")

        expect(self.view_fiduciary_coverage_details_button).to_have_attribute(
        "href", "https://www.orprofessional.com/coverages/fiduciary-liability"
        )
        self.view_fiduciary_coverage_details_button.click()
        expect(self.page).to_have_url("https://www.orprofessional.com/coverages/fiduciary-liability")
        self.page.go_back()
        self.page.wait_for_load_state("domcontentloaded")

        # Excess Tile
        expect(self.excess_paragraph).to_be_visible()
        expect(self.excess_paragraph).to_contain_text("provides excess capacity across its lines of business for financial institutions")
        expect(self.excess_paragraph).to_contain_text("layered program structures above underlying primary coverage")
        expect(self.excess_paragraph).to_contain_text("Contact our team of insurance experts to learn more")

        expect(self.view_excess_coverage_details_button).to_have_attribute(
        "href", "https://www.orprofessional.com/coverages/solutions/excess"
    )
        self.view_excess_coverage_details_button.click()
        expect(self.page).to_have_url("https://www.orprofessional.com/coverages/solutions/excess")
        self.page.go_back()
        self.page.wait_for_load_state("domcontentloaded")

        # Fidelity Bonds Tile
        expect(self.fidelity_bonds_paragraph).to_be_visible()
        expect(self.fidelity_bonds_paragraph).to_contain_text("provides Fidelity Bonds for financial institutions")
        expect(self.fidelity_bonds_paragraph).to_contain_text("dishonest or fraudulent acts")
        expect(self.fidelity_bonds_paragraph).to_contain_text("internal controls")

        expect(self.view_crime_fidelity_coverage_details_button).to_have_attribute(
        "href", "https://www.orprofessional.com/coverages/crime-and-fidelity"
        )
        self.view_crime_fidelity_coverage_details_button.click()
        expect(self.page).to_have_url("https://www.orprofessional.com/coverages/crime-and-fidelity")
        self.page.go_back()
        self.page.wait_for_load_state("domcontentloaded")

    def verify_connect_with_section(self):
        expect(self.page.get_by_role("heading", name="Connect With Us")).to_be_visible()
        expect(self.view_financial_institutions_underwriters_btn).to_be_visible()
        self.view_financial_institutions_underwriters_btn.click()
        expect(self.page).to_have_url("https://www.orprofessional.com/team?filter=financial-institutions-underwriters")
                
        # Waits for the page to load and the animation to end
        self.page.wait_for_timeout(2000)
        
        self.page.go_back()


    def verify_other_segments_we_serve_tiles(self):
        tiles = [
        (self.private_companies_tile, self.private_companies_link, r"/who-we-serve/private-companies/?$"),
        (self.public_companies_tile, self.public_companies_link, r"/who-we-serve/public-companies/?$"),
        (self.not_for_profit_entities_tile, self.not_for_profit_entities_link, r"/who-we-serve/not-for-profit-entities/?$"),
        ]
        
        for tile, link, pattern in tiles:
            tile.scroll_into_view_if_needed()
            expect(tile).to_be_visible()
            expect(link).to_have_attribute("href", re.compile(pattern))
            tile.click()
            expect(self.page).to_have_url(re.compile(pattern))
            self.page.go_back()
            self.page.wait_for_load_state("domcontentloaded")

    def verify_page_performance(self):
        # Implementation for verifying page performance
        self.page.wait_for_timeout(500)
        performance_metrics = self.page.evaluate("""() => {
            const navigation = performance.getEntriesByType('navigation')[0];
            const paints = performance.getEntriesByType('paint');
            const firstContentfulPaint = paints.find(
                entry => entry.name === 'first-contentful-paint'
            );
            const largestContentfulPaintEntries = performance.getEntriesByType(
                'largest-contentful-paint'
            );
            const largestContentfulPaint = largestContentfulPaintEntries.length
                ? largestContentfulPaintEntries[largestContentfulPaintEntries.length - 1]
                : null;
            const cumulativeLayoutShift = performance.getEntriesByType('layout-shift')
                .reduce(
                    (total, entry) => total + (entry.hadRecentInput ? 0 : entry.value),
                    0
                );
        
            return {
                load_time: navigation
                    ? navigation.loadEventEnd - navigation.fetchStart
                    : null,
                first_contentful_paint: firstContentfulPaint
                    ? firstContentfulPaint.startTime
                    : null,
                largest_contentful_paint: largestContentfulPaint
                    ? largestContentfulPaint.startTime
                    : null,
                cumulative_layout_shift: cumulativeLayoutShift
            };
        }""")
        
        load_time = performance_metrics["load_time"]
        first_contentful_paint = performance_metrics["first_contentful_paint"]
        largest_contentful_paint = performance_metrics["largest_contentful_paint"]
        cumulative_layout_shift = performance_metrics["cumulative_layout_shift"]
        
        assert load_time is not None, "Navigation load time metric was unavailable"
        assert load_time < 3000, (
            f"Expected load time < 3000ms, got: {load_time:.0f}ms"
        )
        assert first_contentful_paint is not None, (
            "First contentful paint metric was unavailable"
        )
        assert first_contentful_paint < 2000, (
            "Expected first contentful paint < 2000ms, "
            f"got: {first_contentful_paint:.0f}ms"
        )
        if largest_contentful_paint is not None:
            assert largest_contentful_paint < 2500, (
                "Expected largest contentful paint < 2500ms, "
                f"got: {largest_contentful_paint:.0f}ms"
            )
        else:
            print("Warning: Largest contentful paint metric was unavailable")
        assert cumulative_layout_shift < 0.1, (
            "Expected cumulative layout shift < 0.1, "
            f"got: {cumulative_layout_shift:.3f}"
        )

    def verify_accessibility(self):
        results = Axe().run(self.page)
        violations = results.response["violations"]
        known_violations = {"color-contrast", "input-button-name", "link-name"}
        critical_violations = [
            violation
            for violation in violations
            if violation["impact"] in ("critical", "serious")
            and violation["id"] not in known_violations
            ]
                
        assert not critical_violations, (
            f"Found {len(critical_violations)} new critical/serious accessibility "
            "violation(s): "
            + "\n".join(
                f"  - {violation['id']}: {violation['description']}"
                for violation in critical_violations
            )
        )




