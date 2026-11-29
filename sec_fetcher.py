from sec_edgar_downloader import Downloader
from bs4 import BeautifulSoup
import os

def get_10k_text(ticker):
    base_path = f"sec-edgar-filings/{ticker}/10-K"

    if not os.path.exists(base_path):
        dl = Downloader("Bagels", "bagels@email.com")
        dl.get("10-K", ticker, limit=1)

    filing_folder = [f for f in os.listdir(base_path) if not f.startswith('.')][0]

    file_path = f"{base_path}/{filing_folder}/full-submission.txt"

    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    # to locate where the actual 10-K document starts
    start = content.find("<TYPE>10-K")
    end = content.find("</DOCUMENT>", start)
    doc_section = content[start:end]

    # to skip past XBRL block to find readable text
    readable_start = doc_section.find("UNITED STATES")
    if readable_start == -1:
        readable_start = doc_section.find("Item 1.")
    doc_section = doc_section[readable_start:]


    # to strip HTML tags
    soup = BeautifulSoup(doc_section, "html.parser")
    text = soup.get_text()

    lines = [line.strip() for line in text.splitlines() if line.strip()]
    clean_text = "\n".join(lines)

    return clean_text

if __name__ == "__main__":
    text = get_10k_text("AAPL")
    print(text[:3000])
    