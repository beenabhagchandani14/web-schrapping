import requests
from bs4 import BeautifulSoup
import re

def scrape_company_info(url):
    result = {
        "company_name": None,
        "website": url,
        "phone": None,
        "email": None
    }

    try:
        r = requests.get(url, timeout=10, headers={
            "User-Agent": "Mozilla/5.0"
        })
        soup = BeautifulSoup(r.text, "html.parser")

        # Company name (Title tag)
        title = soup.find("title")
        if title:
            result["company_name"] = title.text.strip()

        # Extract phone
        phones = set(re.findall(r'\+?\d[\d -]{7,15}', r.text))
        if phones:
            result["phone"] = list(phones)[0]

        # Extract emails
        emails = set(re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-z]{2,}', r.text))
        business_emails = [e for e in emails if not e.startswith("info@") or e.startswith("support@") or e.startswith("contact@")]
        if emails:
            result["email"] = list(emails)[0]

    except Exception as e:
        print("Error scraping:", url, e)

    return result

# Example usage:
urls = [
    "https://example-accounting.in",
    "https://example-itsupport.in",
    "https://example-travelbpo.in"
]

for url in urls:
    print(scrape_company_info(url))
