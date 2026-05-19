from playwright.sync_api import sync_playwright


def run_wikipedia_challenge():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Navigate to Wikipedia
        page.goto("https://wikipedia.org")

        # Locate search input field, fill entry, and press Enter
        page.fill("input[name='search']", "Python Programming")
        page.press("input[name='search']", "Enter")
        page.wait_for_load_state("networkidle")

        # Challenge A: Take screenshot
        page.screenshot(path="page.png")
        print("Page screenshot successfully generated as 'page.png'.")

        # Challenge B: Extract Title Heading and First Paragraph
        first_heading = page.locator("h1#firstHeading").inner_text()
        first_paragraph = page.locator("div.mw-parser-output > p:not(.mw-empty-elt)").first.inner_text()

        print(f"\nExtracted Heading: {first_heading}")
        print(f"Extracted Paragraph Sample: {first_paragraph[:100]}...\n")

        # String Analysis
        words = first_paragraph.split()
        unique_words = set([w.lower().strip(".,()[]:;") for w in words])

        print(f"--- Analysis Metrics for Wikipedia Content ---")
        print(f"Heading Letter Count   : {len(first_heading)}")
        print(f"Paragraph Word Count   : {len(words)}")
        print(f"Unique Word Count      : {len(unique_words)}")

        browser.close()


if __name__ == "__main__":
    run_wikipedia_challenge()
