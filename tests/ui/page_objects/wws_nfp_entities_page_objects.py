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
        tiles = [
            ("Private Companies", "https://www.orprofessional.com/en/who-we-serve/private-companies"),
            ("Public Companies", "https://www.orprofessional.com/who-we-serve/public-companies"),
            ("Financial Institutions", "https://www.orprofessional.com/who-we-serve/financial-institutions"),
        ]

        for name, expected_url in tiles:
            tile = self.page.locator("a.pwr-image-box").filter(has_text=name)

            tile.scroll_into_view_if_needed()
            expect(tile, f"'{name}' tile not visible").to_be_visible()
            expect(tile).to_have_attribute("href", expected_url)

            tile.click()
            expect(self.page, f"Wrong URL after clicking '{name}'").to_have_url(expected_url)
            self.page.go_back()
            self.page.wait_for_load_state("domcontentloaded")


    def verify_performance_nfp(self):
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


    def verify_acccessibility_nfp(self):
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



