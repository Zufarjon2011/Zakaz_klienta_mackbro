import requests
from bs4 import BeautifulSoup as BS
from config import *


menu_text = {
    1: 'акксесуары',
    2: 'телефоны Эпл',
    3: 'Айпеды',
    4: 'Макбуки'
}
menu = {
    1: 'aksessuary',
    2: 'smartfony-apple',
    3: 'planshety-apple',
    4: 'noutbuki'
}

print(f"Categories for parsing: ")
for key, value in menu_text.items():
    print(f'{key} - {value}')

number = input("enter num of category [1]: ")
if number:
    number = int(number)
else:
    exit()
if menu.get(number):
    CATEGORY = menu.get(number)
else:
    CATEGORY = "noutbuki"


URL = "https://macbro.uz/collections/"
HOST = URL + CATEGORY

html = requests.get(HOST).text
soup = BS(html, "html.parser")
block = soup.find_all("li", class_="column")
for i in block:
    imya = i.find("a", class_="product-card-title").get_text()
    tsena = i.find("span", class_="amount").get_text()
    img_tag = i.find("img", class_="product-secondary-image")
    pic = img_tag["src"] if img_tag else None
    link = i.find("a", class_="product-featured-image-link aspect-ratio aspect-ratio--adapt")
    link2 = link["href"] if link else None

    print(f'https://macbro.uz/{link2}')
