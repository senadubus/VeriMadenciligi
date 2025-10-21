import requests
from bs4 import BeautifulSoup, Comment


def dr():
    url = 'https://www.dr.com.tr/CokSatanlar/Kitap'
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
    page = requests.get(url, headers=headers)

    soup = BeautifulSoup(page.content, "html.parser")
    #print(soup.prettify()) çalışıyor.
    results = soup.find_all('div', class_='prd-infos')
    #print(results) çalışıyor.
    dr_book_datas = []

    if results:
        for product in results:
            #print(product.text) çalışıyor.
            product_h3 = product.find('h3', class_='seo-heading')
            #print(product_h3) çalışıyor.
            if product_h3:
                book_name = product_h3.find('a').get('title').strip()


            price_div = product.find('div', class_='sale-price')
            if price_div:
                fiyat_yazi = price_div.text.strip()
                price = fiyat_yazi[:-6]

                dr_book_datas.append({
                    "Adı": book_name,
                    "Satış Fiyatı": price
                })

    return dr_book_datas


def kitapyurdu():
    url = 'https://www.kitapyurdu.com/index.php?route=product/best_sellers&list_id=18'
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
    page = requests.get(url, headers=headers)

    soup = BeautifulSoup(page.content, "html.parser")
    results = soup.find_all('div', class_='product-cr')
    kitap_yurdu_book_datas = []

    if results:
        for product in results:
            product_name = product.find('div', class_ ='name ellipsis')
            if product_name and product_name.find('span'):
                book_name = product_name.find('span').text.strip()

            price_div = product.find('div', class_='price-new')
            price_value_span = price_div.find('span', class_='value')
            price_value = price_value_span.text.strip()


            kitap_yurdu_book_datas.append({
                "Adı": book_name,
                "Satış Fiyatı": price_value[:-3],
            })


    return kitap_yurdu_book_datas


if __name__ == '__main__':



    
    dr_datas = dr()
    kitap_yurdu_datas = kitapyurdu()

    print(dr_datas)
    print(kitap_yurdu_datas)





