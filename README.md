# 📚 Automated Book Store Scraper

A Python script designed to extract product information (Title, Price) from [Books to Scrape](http://books.toscrape.com), a sandbox website for web scraping practice.

## 🚀 Features
- Fetches HTML content using **Requests**.
- Parses data using **BeautifulSoup4**.
- Extracts **Book Titles** and **Prices**.
- Exports clean data to a **CSV file** (`simple_books.csv`).

## 🛠️ Technologies Used
- Python 3.x
- BeautifulSoup4
- Requests
- CSV Module

## 📂 Output Sample
The script generates a CSV file with the following structure:

| Book Title | Price |
|------------|-------|
| A Light in the Attic | £51.77 |
| Tipping the Velvet | £53.74 |
| Soumission | £50.10 |

## ⚙️ How to Run
1. Install dependencies:
   ```bash
   pip install requests beautifulsoup4