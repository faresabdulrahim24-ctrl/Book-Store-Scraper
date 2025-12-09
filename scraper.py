import requests
from bs4 import BeautifulSoup
import csv

url = "http://books.toscrape.com"

print("--- Connecting to Website ---")
response = requests.get(url)

soup = BeautifulSoup(response.text, 'html.parser')

books = soup.find_all('article', class_='product_pod')

print(f"Found {len(books)} books. Saving to CSV...")

with open('simple_books.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['Book Title', 'Price'])

    for book in books:
        title = book.h3.a['title']
        price = book.find('p', class_='price_color').text
        writer.writerow([title, price])
        print(f"Saved: {title} - {price}")

print("\n[Done] Check 'simple_books.csv' file.")