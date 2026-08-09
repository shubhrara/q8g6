import re
from playwright.sync_api import sync_playwright

SEEDS = ["41","42","43","44","45","46","47","48","49","50"]
EXPECTED_TOTAL = 2542591

def main():
    total = 0

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        for seed in SEEDS:
            url = f"https://sanand0.github.io/tdsdata/js_table/?seed={seed}"

            print(f"Opening {url}")

            page.goto(url, wait_until="networkidle")
            page.wait_for_selector("table")

            values = page.locator("table td").all_inner_texts()

            for value in values:
                m = re.search(r"-?\d+(?:\.\d+)?", value)
                if m:
                    total += float(m.group())

        browser.close()

    total = int(round(total))

    print(f"TOTAL_SUM={total}")

    assert total == EXPECTED_TOTAL

    print("Done")

if __name__ == "__main__":
    main()