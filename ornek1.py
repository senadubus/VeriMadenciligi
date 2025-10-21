"""

Note: If you're facing issues like "403 Forbidden" try adding a browser user agent like below.
You can find your user agent online based on device and browser.


headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
response = requests.get(url, headers=headers)

Note: BeautifulSoup supports different parsers like html.parser, lxml and html5lib. Choose one by specifying it as the second argument.
For Example: soup = BeautifulSoup(response.text, 'html5lib')
"""

import requests
from bs4 import BeautifulSoup

def veri_cekme_orn1():
    url = 'https://www.example.com'
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')

    print(soup.prettify())

if __name__ == '__main__':
    veri_cekme_orn1()






    # catch the html codes of site
    # .text attr makes html content to string
    # html.parser is Python's built-in HTML parser.

    # prints well-formatted HTML
