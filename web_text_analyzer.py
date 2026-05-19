from playwright.sync_api import sync_playwright

# PART 4 & 6: STRING MANIPULATION FUNCTIONS

def count_characters(text):
    """Calculates characters, words, vowels, and consonants."""
    vowels_set = "aeiouAEIOU"
    consonants_set = "bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ"

    total_chars = len(text)
    total_words = len(text.split())

    total_vowels = sum(1 for char in text if char in vowels_set)
    total_consonants = sum(1 for char in text if char in consonants_set)

    return total_chars, total_words, total_vowels, total_consonants


def convert_text(text):
    """Returns conversions for Uppercase, Lowercase, and Title Case."""
    return text.upper(), text.lower(), text.title()


def reverse_text(text):
    """Reverses the full block text and each individual word."""
    reversed_full = text[::-1]
    reversed_words = " ".join([word[::-1] for word in text.split()])
    return reversed_full, reversed_words


def find_important_words(text, target_words):
    """Counts occurrences and pinpoints indices of keyword matches."""
    results = {}
    lower_text = text.lower()
    for word in target_words:
        count = lower_text.count(word.lower())
        positions = []
        start = 0
        while True:
            pos = lower_text.find(word.lower(), start)
            if pos == -1:
                break
            positions.append(pos)
            start = pos + 1
        results[word] = {"count": count, "positions": positions}
    return results


def remove_special_characters(text):
    """Cleans punctuation away leaving alphanumeric characters and spaces."""
    cleaned_chars = [char if char.isalnum() or char.isspace() else "" for char in text]
    return "".join(cleaned_chars).strip()


def validate_link(url, text):
    """Validates security, root domains, and content structure constraints."""
    is_secure = url.startswith("https")
    has_com_domain = ".com" in url
    is_not_empty = len(text.strip()) > 0
    return is_secure and has_com_domain and is_not_empty

# MAIN AUTOMATION WORKFLOW (SYNCHRONOUS)

def main():
    with sync_playwright() as p:
        # Launch headless browser instance
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # PART 2: Open a Website
        url = "https://example.com"
        print(f"Navigating to {url}...")
        page.goto(url)
        page.wait_for_load_state("networkidle")  # Explicit wait

        # PART 3: Extract Text Elements
        page_title = page.title()
        heading_text = page.locator("h1").inner_text()
        paragraph_text = page.locator("p").inner_text()
        combined_text = f"{heading_text} {paragraph_text}"

        # Assertions to confirm accurate extraction properties
        assert len(page_title) > 0, "Page title is missing!"
        assert "Example" in heading_text, "Heading text assertion failed."

        # PART 4: Execute String Manipulations
        t_chars, t_words, t_vowels, t_consonants = count_characters(combined_text)
        upper_t, lower_t, title_t = convert_text(heading_text)
        rev_full, rev_words = reverse_text(paragraph_text)
        word_matches = find_important_words(combined_text, ["domain", "example"])
        clean_text = remove_special_characters(paragraph_text)

        # PART 5: Extract All Links from Webpage
        links_locator = page.locator("a")
        link_count = links_locator.count()

        extracted_links = []
        for i in range(link_count):
            anchor = links_locator.nth(i)
            anchor_text = anchor.inner_text()
            anchor_url = anchor.get_attribute("href")

            # PART 6: String Validation
            if anchor_url and validate_link(anchor_url, anchor_text):
                extracted_links.append((anchor_text, anchor_url))

        # PART 7: Create a Report Generator (.txt output)
        report_filename = "website_analysis_report.txt"
        with open(report_filename, "w", encoding="utf-8") as report:
            report.write("===== WEBSITE TEXT ANALYSIS =====\n\n")
            report.write(f"Page Title: {page_title}\n")
            report.write(f"Extracted Heading: {heading_text}\n\n")

            report.write("--- Task 1: Character Statistics ---\n")
            report.write(f"Total Characters : {t_chars}\n")
            report.write(f"Total Words      : {t_words}\n")
            report.write(f"Total Vowels     : {t_vowels}\n")
            report.write(f"Total Consonants : {t_consonants}\n\n")

            report.write("--- Task 2: Case Conversions (Heading) ---\n")
            report.write(f"UPPERCASE  : {upper_t}\n")
            report.write(f"lowercase  : {lower_t}\n")
            report.write(f"Title Case : {title_t}\n\n")

            report.write("--- Task 3: Text Reversals (Paragraph) ---\n")
            report.write(f"Full Reversal : {rev_full}\n")
            report.write(f"Word Reversal : {rev_words}\n\n")

            report.write("--- Task 4: Target Word Matches ---\n")
            for word, data in word_matches.items():
                report.write(f"'{word}' -> Occurrences: {data['count']}, Indices: {data['positions']}\n")
            report.write("\n")

            report.write("--- Task 5: Clean Alphanumeric Text ---\n")
            report.write(f"{clean_text}\n\n")

            report.write("--- Validated Links Found ---\n")
            for idx, (b_text, b_url) in enumerate(extracted_links, 1):
                report.write(f"{idx}. {b_text} ({b_url})\n")

        print(f"Success! Metrics written to '{report_filename}'.")
        browser.close()


if __name__ == "__main__":
    main()
