from playwright.sync_api import sync_playwright


def generate_hashtag(headline_text):
    """Processes natural text into clean social hashtags using string loops."""
    clean_chars = [char for char in headline_text if char.isalnum() or char.isspace()]
    words = "".join(clean_chars).title().split()
    return "#" + "".join(words)


def run_news_monitor():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Access Wikipedia main portal page
        page.goto("https://wikipedia.org")

        # Extract active elements from "In the news" module
        news_elements = page.locator("div#mp-itn b a")
        count = news_elements.count()

        # Limit display output to top 5 items
        limit = min(count, 5)
        print(f"Processing top {limit} current news trend entries...\n")

        for i in range(limit):
            headline = news_elements.nth(i).inner_text()

            # Synchronous native conversions
            upper_headline = headline.upper()
            lower_headline = headline.lower()
            hashtag_headline = generate_hashtag(headline)

            print(f"Headline [{i + 1}]: {headline}")
            print(f"  [UPPER]  : {upper_headline}")
            print(f"  [lower]  : {lower_headline}")
            print(f"  [HASHTAG]: {hashtag_headline}\n")

        browser.close()


if __name__ == "__main__":
    run_news_monitor()
