import requests
import os
from bs4 import BeautifulSoup
from urllib.parse import urljoin

# The URL of the website you want to scrape
url = 'http://www.airtalk.com/PDFs/Ver28_manuals/'

# The folder where you want to save the PDFs
download_folder = 'downloaded_pdfs'

# Create the folder if it doesn't exist
if not os.path.exists(download_folder):
    os.makedirs(download_folder)

try:
    # 1. Fetch the webpage content
    print(f"Fetching content from {url}...")
    response = requests.get(url)
    response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)

    # 2. Parse the HTML with Beautiful Soup
    soup = BeautifulSoup(response.text, 'html.parser')

    # 3. Find all anchor (<a>) tags that link to a .pdf file
    pdf_links = []
    for link in soup.find_all('a'):
        href = link.get('href')
        if href and href.endswith('.pdf'):
            # Make sure the link is absolute
            absolute_url = urljoin(url, href)
            pdf_links.append(absolute_url)

    if not pdf_links:
        print("No PDF files found on the page.")
    else:
        print(f"Found {len(pdf_links)} PDF files. Starting download...")

        # 4. Loop through the links and download each file
        for pdf_url in pdf_links:
            try:
                # Get the filename from the URL
                filename = os.path.join(download_folder, pdf_url.split('/')[-1])

                # Download the PDF
                print(f"Downloading {pdf_url}...")
                pdf_response = requests.get(pdf_url)
                pdf_response.raise_for_status()

                # Save the PDF to the folder
                with open(filename, 'wb') as f:
                    f.write(pdf_response.content)
                print(f"Successfully saved {filename}")

            except requests.exceptions.RequestException as e:
                print(f"Failed to download {pdf_url}. Error: {e}")

    print("\nDownload process finished.")

except requests.exceptions.RequestException as e:
    print(f"Failed to fetch the URL {url}. Error: {e}")