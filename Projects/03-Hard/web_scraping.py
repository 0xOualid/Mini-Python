### Random Quote Maker ###

import requests
import bs4
import random
import sys

VALID_TYPES = ["science", "life", "love"]
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
}

def get_quote_type():
    """Ask user for a valid quote type."""
    while True:
        quote_type = input(f"What type of quote do you want? {VALID_TYPES}\n==> ").strip().lower()
        if quote_type in VALID_TYPES:
            return quote_type
        if quote_type == "exit":
            print("Goodbye!")
            sys.exit()
        print(f"Invalid choice. Please choose from {VALID_TYPES} or type 'exit'.\n")

def fetch_quotes(quote_type):
    """Fetch quotes from Goodreads for a given type and random page."""
    rand_page = random.randint(1, 20)
    url = f"https://www.goodreads.com/quotes/tag/{quote_type}?page={rand_page}"

    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()  # Raises error for 4xx/5xx responses
    except requests.exceptions.ConnectionError:
        print("No internet connection.")
        sys.exit()
    except requests.exceptions.Timeout:
        print("Request timed out. Try again.")
        sys.exit()
    except requests.exceptions.HTTPError as e:
        print(f"HTTP error: {e}")
        sys.exit()

    soup = bs4.BeautifulSoup(response.text, "html.parser")
    return soup.find_all("div", attrs={"class": "quoteText"})

def display_quote(quotes):
    """Pick and display a random quote."""
    quote = random.choice(quotes)

    # Separate quote text from author
    parts = quote.text.strip().split("―")
    text = parts[0].strip()
    author = f"― {parts[1].strip()}" if len(parts) > 1 else "― Unknown"

    print("\n" + "=" * 70)
    print(f"  {text}")
    print(f"\n  {author}")
    print("=" * 70 + "\n")

def main():
    while True:
        quote_type = get_quote_type()

        print(f"\nFetching a {quote_type} quote...\n")
        quotes = fetch_quotes(quote_type)

        if quotes:
            display_quote(quotes)
        else:
            print("No quotes found for this page. Try again.\n")
            continue

        again = input("Want another quote? (yes/no)\n==> ").strip().lower()
        if again not in ["yes", "y"]:
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()

